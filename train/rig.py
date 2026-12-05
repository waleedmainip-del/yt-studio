"""Character wrapper + pose helpers (char space = MakeHuman space converted to Blender axes, front = -Y)."""
import math, numpy as np
from mathutils import Matrix, Vector
import mh
from mh import Human, dress, A

SK = dict(ycm=('young_caucasian_male', 'young_lightskinned_male_diffuse.png'), ycm2=('young_caucasian_male2', 'young_lightskinned_male_diffuse2.png'),
          mcm=('middleage_caucasian_male', 'middleage_lightskinned_male_diffuse.png'), msm=('middleage_asian_male', 'middleage_lightskinned_male_diffuse2.png'))


def smooth(t):
    t = min(1, max(0, t)); return t * t * (3 - 2 * t)


def ease(t):
    t = min(1, max(0, t)); return t * t * t * (t * (6 * t - 15) + 10)


def lerp(a, b, t): return np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t


def keys(t, ks, f=smooth):
    """piecewise interpolation of values (scalars or arrays) at times; ks = [(t0, v0), (t1, v1), ...]"""
    if t <= ks[0][0]: return np.asarray(ks[0][1], float)
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, f((t - t0) / max(1e-6, t1 - t0)))
    return np.asarray(ks[-1][1], float)


def blink(t, times, dur=.16):
    w = 0.0
    for b in times:
        x = (t - b) / dur
        if 0 <= x <= 1: w = max(w, math.sin(math.pi * x) ** .7)
    return w


def noise1(t, seed=0, freq=1.0):
    """smooth 1D value noise in [-1, 1]"""
    x = t * freq + seed * 17.13; i = math.floor(x); f = x - i
    def h(n): return math.sin(n * 127.1 + seed * 311.7) * 43758.5453 % 1.0 * 2 - 1
    u = f * f * (3 - 2 * f); return h(i) * (1 - u) + h(i + 1) * u


class Char:
    def __init__(s, name, M, gender=1.0, age=.5, muscle=.55, weight=.48, height=.62, prop=.7, race=(0, 0, 1), sk='ycm2',
                 outfit='male_casualsuit01', shoes='shoes02', hairstyle='short02', eye='brown', tints=None, wet=False, subsurf=1, brow='eyebrow001', outfit_tex=None, skin_tex=None, skin_fn=None, face=True, skin_rough=None, extra=(), hat=None, lash='eyelashes01'):
        h = Human(gender=gender, age=age, muscle=muscle, weight=weight, height=height, prop=prop, race=race)
        dress(h, outfit, shoes, hairstyle, eye, brow, lash=lash, hat=hat, wet=wet, outfit_tex=outfit_tex, face=face, extra=extra)
        h.auto_mask()
        h.pose({})
        s.ground = float(h.V[:13380, 2].min())
        s.h = h; s.M = M; s.name = name
        if skin_fn is not None: skin_tex = skin_fn(h)
        h.build(name, M, skin_tex=skin_tex or A('skins', SK[sk][0], SK[sk][1]), tints=tints or {}, subsurf=subsurf, shift=(0, 0, -s.ground),
                skin_rough=skin_rough or (.42 if wet else None))
        b = h.b
        s.eye_idx = None
        for p in h.proxies:
            if p['kind'] == 'eyes':
                v = p['V'][:p['d']['nv']]; s.eye_idx = (np.where(v[:, 0] > 0)[0], np.where(v[:, 0] <= 0)[0])
        s.gaze = (0.0, 0.0)

    # ---- coordinate helpers
    def w2c(s, p, M=None):
        M = M or s.M; return np.array(M.inverted() @ Vector(p)) - np.array([0, 0, -s.ground])

    def c2w(s, p, M=None):
        M = M or s.M; return M @ Vector(np.asarray(p, float) + np.array([0, 0, -s.ground]))

    def bone(s, name, tail=False): return s.h.bone_pos(name, tail)

    def bone_w(s, name, tail=False, M=None): return s.c2w(s.bone(name, tail), M)

    def head_frame_w(s, M=None):
        """world matrix of the head bone (rotation from pose, origin at head bone head)"""
        M = M or s.M; h = s.h; i = h.b.bidx['head']
        R = Matrix(h.G[i][:3, :3].tolist()).to_4x4(); R.translation = Vector(s.bone('head') + np.array([0, 0, -s.ground]))
        return M @ R

    def apply(s, spec, expr=None, M=None, gaze=None):
        if M is not None: s.M = M
        s.h.set_expr(expr or {})
        s.h.pose(spec)
        s.h.update()
        if gaze is not None: s.gaze = gaze
        if s.eye_idx is not None and (abs(s.gaze[0]) > .01 or abs(s.gaze[1]) > .01):
            s._rotate_eyes()
        for o in s.h.objs: o.matrix_world = s.M
        for st in getattr(s, 'strands', []): st.update()

    def _rotate_eyes(s):
        h = s.h; o = next(o for p, o in zip(h.proxies, h.objs[1:]) if p['kind'] == 'eyes')
        n = len(o.data.vertices); co = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        Rh = h.G[h.b.bidx['head']][:3, :3]
        yaw, pitch = s.gaze
        Rg = np.array(Matrix.Rotation(math.radians(yaw), 3, 'Z') @ Matrix.Rotation(math.radians(pitch), 3, 'X'))
        Rw = Rh @ Rg @ Rh.T
        for idx in s.eye_idx:
            c = co[idx].mean(0); co[idx] = (co[idx] - c) @ Rw.T + c
        o.data.vertices.foreach_set('co', co.ravel()); o.data.update()


# ------------------------------------------------------------------ pose helpers (all char space)
def _two_bone(h, sp, b1, b2, b3, target, pole):
    h.pose(sp); bx = h.b.bidx
    S = h.bone_pos(b1)
    l1 = np.linalg.norm(h.head[bx[b2]] - h.head[bx[b1]]); l2 = np.linalg.norm(h.head[bx[b3]] - h.head[bx[b2]])
    d = np.asarray(target, float) - S; dist = np.linalg.norm(d); dn = d / max(dist, 1e-6); dist = min(dist, (l1 + l2) * .995)
    ca = (l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist); a = math.acos(max(-1, min(1, ca)))
    pv = np.asarray(pole, float); pv = pv - dn * pv.dot(dn); pv /= max(np.linalg.norm(pv), 1e-6)
    E = S + dn * l1 * math.cos(a) + pv * l1 * math.sin(a)
    sp[b1] = sp.get('_pre_' + b1, []) + [('aim', tuple(E - S))]; sp[b2] = [('aim', tuple(S + dn * dist - E))]
    return S + dn * dist


def arm_ik(h, sp, side, target, pole):
    """target = wrist position (hand bone head)"""
    return _two_bone(h, sp, 'upperarm_' + side, 'lowerarm_' + side, 'hand_' + side, target, pole)


def leg_ik(h, sp, side, ankle, pole=(0, -1, 0), foot_yaw=0.0, foot_pitch=0.0):
    r = _two_bone(h, sp, 'thigh_' + side, 'calf_' + side, 'foot_' + side, ankle, pole)
    i = h.b.bidx['foot_' + side]; d = h.tail[i] - h.head[i]
    R = np.array(Matrix.Rotation(math.radians(foot_yaw), 3, 'Z') @ Matrix.Rotation(math.radians(foot_pitch), 3, 'X'))
    sp['foot_' + side] = [('aim', tuple(R @ d))]
    return r


def rest_ankle(h, side): return h.head[h.b.bidx['foot_' + side]].copy()


def fingers(sp, side, curl=22, index=None, thumb=8):
    for f in ('index', 'middle', 'ring', 'pinky'):
        c0 = index if (f == 'index' and index is not None) else curl
        for k, c in ((1, c0), (2, c0 * 1.1), (3, c0 * .6)):
            sp['%s_%02d_%s' % (f, k, side)] = [('curl', c)]
    sp['thumb_02_' + side] = [('curl', thumb)]


def relaxed_arms(sp, out=.17, fwd=.04, elbow=(.1, -.2), curl=22):
    for sd, sg in (('l', 1), ('r', -1)):
        sp['upperarm_' + sd] = [('aim', (sg * out, fwd, -1))]
        sp['lowerarm_' + sd] = [('aim', (sg * elbow[0], elbow[1], -1))]
        fingers(sp, sd, curl)


def head_look(sp, yaw=0.0, pitch=0.0, roll=0.0, spine=(.15, .3, .55)):
    """distribute a head turn over spine_03 / neck / head. yaw + = turn to character's left; pitch + = look down"""
    acc = 0
    for bone, f in zip(('spine_03', 'neck_01', 'head'), spine):
        ax = (math.cos(math.radians(acc)), math.sin(math.radians(acc)), 0)
        sp[bone] = sp.get(bone, []) + [('axis', ax, pitch * f), ('rz', yaw * f)]
        acc += yaw * f
    if roll: sp['head'] = sp['head'] + [('ry', roll)]


def look_at(c, sp, target_w, k=1.0, extra_pitch=0.0):
    """aim head toward a world point; returns (yaw, pitch) actually used"""
    h = c.h; h.pose(sp)
    eye = h.bone_pos('head') + np.array([0, -.08, .09]) * 1.0
    t = c.w2c(target_w)
    d = t - eye
    yaw = math.degrees(math.atan2(d[0], -d[1])); pitch = -math.degrees(math.atan2(d[2], math.hypot(d[0], d[1])))
    yaw = max(-80, min(80, yaw)) * k; pitch = max(-45, min(40, pitch + extra_pitch)) * k
    head_look(sp, yaw, pitch)
    return yaw, pitch


def breathe(sp, t, rate=.25, amp=1.0, seed=0):
    ph = math.sin(2 * math.pi * rate * t + seed)
    sp['spine_02'] = sp.get('spine_02', []) + [('rx', -.8 * amp * ph)]
    sp['spine_03'] = sp.get('spine_03', []) + [('rx', -.6 * amp * ph)]
    for sd, sg in (('l', 1), ('r', -1)):
        sp['clavicle_' + sd] = sp.get('clavicle_' + sd, []) + [('ry', sg * .7 * amp * ph)]
