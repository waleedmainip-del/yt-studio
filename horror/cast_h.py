"""Daniel and his doubles + pose builders."""
import math, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import *
import rig
from rig import Char, arm_ik, leg_ik, fingers, relaxed_arms, head_look, look_at, breathe, blink, keys, smooth, ease, noise1, rest_ankle
import retex, cabin

DANIEL_SHIRT = '#5E2A28'


def daniel(name, M, wet=False, subsurf=1):
    tex = retex.variant('male_casualsuit02', DANIEL_SHIRT, '#3A2A22', 'dark')
    tints = dict(hair=dict(mul=(.42, .36, .32)), brows=dict(mul=(.5, .45, .42)))
    if wet:
        tints['hair'] = dict(mul=(.3, .27, .25)); tints['outfit'] = dict(v=.72, s=1.05); tints['skin'] = dict(v=.9, s=.85)
    c = Char(name, M, gender=1.0, age=.52, muscle=.56, weight=.46, height=.64, prop=.72, sk='ycm2',
             outfit='male_casualsuit02', shoes='shoes02', hairstyle='short02', eye='brown', tints=tints, wet=wet, subsurf=subsurf, outfit_tex=tex)
    add_scar(c, wet)
    return c


def add_scar(c, wet=False):
    """small healed scar on the left side of the chin, skinned to the nearest face vertex"""
    h = c.h; V = h.V
    face = np.arange(13380)
    # chin region: below mouth, front-most
    hz = h.bone_pos('head')[2]
    cand = face[(V[face, 2] > hz - .095) & (V[face, 2] < hz - .055) & (np.abs(V[face, 0]) < .035)]
    cand = cand[np.argsort(V[cand, 1])][:40]
    p0 = V[cand[np.argmin(np.abs(V[cand, 0] - .012))]]
    pts = []; idx = []
    for k in range(9):
        u = k / 8
        q = p0 + np.array([.016 * (u - .5) * 2.2, 0, .02 * (u - .5) * 2 + .003 * math.sin(u * 6)])
        j = cand[np.argmin(np.linalg.norm(V[cand] - q, axis=1))]
        idx.append(j); pts.append(q)
    c.scar_idx = np.array(idx)
    pts = np.array(pts); pts[:, 1] = V[c.scar_idx][:, 1] - .0008
    m = mat('scar', '#9E4F4A' if not wet else '#8E4642', .3)
    verts = []; faces = []
    n = len(pts); w = .0028
    for i in range(n):
        verts += [pts[i] + np.array([0, 0, w]), pts[i] - np.array([0, 0, w]), pts[i] + np.array([0, -.0018, 0])]
    for i in range(n - 1):
        a = 3 * i; b = 3 * (i + 1)
        faces += [(a, b, b + 2, a + 2), (a + 2, b + 2, b + 1, a + 1)]
    c.scar_n = len(verts)
    o = mesh([tuple(v) for v in verts], faces, m, name=c.name + '_scar', smooth=True)
    c.scar_obj = o; c.scar_rest = np.array(verts) - np.repeat(V[c.scar_idx], 3, axis=0)
    c.scar_vidx = np.repeat(c.scar_idx, 3)
    orig_apply = c.apply

    def apply(spec, expr=None, M=None, gaze=None):
        orig_apply(spec, expr, M, gaze)
        Vc = getattr(h, 'Vcur', h.V)
        base_pts = Vc[c.scar_vidx] + c.scar_rest
        W = h.b.W[c.scar_vidx]
        P = h.skin(base_pts, W) + h.shift
        o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update(); o.matrix_world = c.M
    c.apply = apply


# ------------------------------------------------------------------ expressions
def ex_neutral(t, blinks=(), worry=0.0):
    b = blink(t, blinks)
    return {'eye-left-closure': b, 'eye-right-closure': b, 'eyebrows-left-inner-up': .25 * worry, 'eyebrows-right-inner-up': .25 * worry}


def ex_fear(t, k=1.0, blinks=(), mouth=.25, breath=0.0):
    b = blink(t, blinks)
    m = mouth * k + breath * .08 * (1 + math.sin(t * 2 * math.pi * .9))
    return {'eye-left-closure': b * .9, 'eye-right-closure': b * .9,
            'eyebrows-left-inner-up': .9 * k, 'eyebrows-right-inner-up': .9 * k, 'eyebrows-left-up': .35 * k, 'eyebrows-right-up': .35 * k,
            'eye-left-opened-up': .55 * k * (1 - b), 'eye-right-opened-up': .55 * k * (1 - b), 'mouth-open': m, 'mouth-depression': .25 * k,
            'neck-platysma': .3 * k}


def ex_uncanny(t, smile=.28, k=1.0):
    """the double: never blinks, eyes a touch too wide, a faint smile"""
    return {'eye-left-opened-up': .35 * k, 'eye-right-opened-up': .35 * k, 'mouth-corner-puller': smile * k, 'mouth-compression': .25 * k,
            'eyebrows-left-down': .15 * k, 'eyebrows-right-down': .15 * k}


def ex_focus(t, blinks=()):
    b = blink(t, blinks)
    return {'eye-left-closure': b, 'eye-right-closure': b, 'eyebrows-left-down': .15, 'eyebrows-right-down': .15, 'mouth-compression': .15}


# ------------------------------------------------------------------ pose builders (return spec)
def stand(c, t, arms=True, breath=.22, amp=1.0, seed=0, sway=1.0):
    sp = {}
    if arms: relaxed_arms(sp, out=.16, fwd=.03, curl=20)
    breathe(sp, t, breath, amp, seed)
    sp['spine_01'] = [('ry', .6 * sway * noise1(t, seed, .35)), ('rx', .5 * noise1(t, seed + 3, .3))]
    sp['pelvis'] = [('ry', -.6 * sway * noise1(t, seed, .35))]
    return sp


def plant_feet(c, sp, stance=.12, back=0.0, yaw=0.0, pelvis_move=(0, 0, 0), knee_bend=0.0):
    """keep both feet planted at their rest spot (optionally offset) while the pelvis moves"""
    h = c.h
    sp['pelvis'] = sp.get('pelvis', []) + [('move', tuple(pelvis_move))]
    for sd, sg in (('l', 1), ('r', -1)):
        a = rest_ankle(h, sd).copy(); a[0] = sg * stance
        if sd == 'r': a[1] += back
        leg_ik(h, sp, sd, a, pole=(sg * .1, -1, .1), foot_yaw=sg * 6 + yaw)
    return sp


def seated_typing(c, t, chairM, kb_world, seat_h):
    """Daniel sitting on the chair, hands on the laptop keyboard"""
    h = c.h; sp = {}
    hip_rest = h.bone_pos('thigh_l')[2]
    drop = (seat_h + .085) - (hip_rest - c.ground)
    sp['pelvis'] = [('move', (0, .02, drop)), ('rx', -4)]
    sp['spine_01'] = [('rx', 10)]; sp['spine_02'] = [('rx', 5)]
    breathe(sp, t, .2, .8)
    for sd, sg in (('l', 1), ('r', -1)):
        a = rest_ankle(h, sd).copy(); a[0] = sg * .13; a[1] = -.42; a[2] = rest_ankle(h, sd)[2]
        leg_ik(h, sp, sd, a, pole=(sg * .15, -1, .6), foot_yaw=sg * 8)
    kb = c.w2c(kb_world)
    for sd, sg in (('l', 1), ('r', -1)):
        tgt = kb + np.array([sg * .09, .085, .03])
        arm_ik(h, sp, sd, tgt, pole=(sg * 1, .4, -.6))
        sp['hand_' + sd] = [('aim', (-sg * .15, -1, -.32))]
        ph = t * 7.0 + (0 if sd == 'l' else 1.7)
        c1 = 22 + 14 * max(0, math.sin(ph)); c2 = 22 + 14 * max(0, math.sin(ph + 2.1))
        for f, cc in (('index', c1), ('middle', c2), ('ring', 26), ('pinky', 30)):
            for k, mm in ((1, 1), (2, 1.1), (3, .6)): sp['%s_%02d_%s' % (f, k, sd)] = [('curl', cc * mm)]
        sp['thumb_02_' + sd] = [('curl', 12)]
    head_look(sp, 0, 16)
    return sp


def at_peephole(c, t, lean=1.0, hand_on_door=True, knob_world=None, door_pt_world=None, pull=0.0, breath_amp=1.4):
    """standing at the door, bending so his right eye meets the peephole"""
    h = c.h; sp = {}
    breathe(sp, t, .45, breath_amp)
    sp['spine_01'] = [('rx', 6 * lean * (1 - pull))]; sp['spine_02'] = [('rx', 5 * lean * (1 - pull))]
    plant_feet(c, sp, stance=.13, back=.12)
    head_look(sp, -8 * (1 - pull), 10 * lean * (1 - pull) - 6 * pull, roll=-6 * (1 - pull))
    if hand_on_door and door_pt_world is not None:
        arm_ik(h, sp, 'r', c.w2c(door_pt_world), pole=(-1, .2, -.6)); sp['hand_r'] = [('aim', (0, -.35, 1))]; fingers(sp, 'r', 6)
    else:
        relaxed_arms(sp)
    if knob_world is not None:
        arm_ik(h, sp, 'l', c.w2c(knob_world), pole=(1, .3, -1)); sp['hand_l'] = [('aim', (.2, -.6, -.6))]; fingers(sp, 'l', 50)
    return sp


def hold_phone(c, sp, side='r', dist=.33, height=-.1, across=.0, tilt=60):
    """phone in front of the chest; returns the world matrix of the phone (screen facing the face)"""
    h = c.h; sg = -1 if side == 'r' else 1
    h.pose(sp)
    head = h.bone_pos('head')
    tgt = head + np.array([sg * .07 + across, -dist, height - .06])
    arm_ik(h, sp, side, tgt, pole=(sg * .6, .4, -1))
    sp['hand_' + side] = [('aim', (-sg * .25, -.55, .75))]
    fingers(sp, side, 55, thumb=20)
    h.pose(sp)
    w = h.bone_pos('hand_' + side); tip = h.bone_pos('middle_01_' + side)
    eye = head + np.array([0, -.09, .08])
    ctr = w + (tip - w) * .9 + np.array([-sg * .01, -.01, 0])
    n = eye - ctr; n /= np.linalg.norm(n)
    up = tip - w; up = up - n * up.dot(n); up /= np.linalg.norm(up)
    x = np.cross(up, n)
    R = Matrix((tuple(x), tuple(n * -1), tuple(up))).transposed()  # phone local -Y faces the eye, +Z along the fingers
    Mp = R.to_4x4(); Mp.translation = Vector(ctr)
    return c.M @ Matrix.Translation((0, 0, -c.ground)) @ Mp


class Walker:
    """event-based footsteps; feet stay planted between swings (no sliding)"""
    def __init__(s, c, steps, start_side='l', t0=0.0, step_T=.6, stride=.62, stance=.11, direction=(0, -1), lift=.09):
        h = c.h; s.c = c; s.stance = stance; s.lift = lift
        d = np.array([direction[0], direction[1], 0.0]); d /= np.linalg.norm(d); s.d = d
        side_v = np.array([-d[1], d[0], 0.0])        # char-space left of travel direction (for direction -y: +x)
        a_rest = {sd: rest_ankle(h, sd) for sd in 'lr'}
        s.pos = {}; s.ev = []
        for sd, sg in (('l', 1), ('r', -1)):
            p = a_rest[sd].copy(); p[0] = 0; p[1] = 0; p = p + side_v * sg * stance; p[2] = a_rest[sd][2]
            s.pos[sd] = p
        cur = dict(s.pos); side = start_side; tt = t0
        for k, length in enumerate(steps):
            other = 'r' if side == 'l' else 'l'
            target = cur[other] + d * length; target = target - side_v * (1 if other == 'l' else -1) * stance + side_v * (1 if side == 'l' else -1) * stance
            target[2] = a_rest[side][2]
            s.ev.append((side, tt, tt + step_T * .62, cur[side].copy(), target.copy()))
            cur[side] = target; tt += step_T; side = other
        s.end = tt

    def feet(s, t):
        out = {}
        for sd in 'lr':
            p = s.pos[sd]; pitch = 0.0
            for side, a, b, p0, p1 in s.ev:
                if side != sd: continue
                if t >= b: p = p1
                elif a <= t < b:
                    u = (t - a) / (b - a); e = smooth(u)
                    p = p0 + (p1 - p0) * e; p = p.copy(); p[2] += s.lift * math.sin(math.pi * u)
                    pitch = -18 * math.sin(math.pi * u) + 10 * math.sin(2 * math.pi * u)
                elif t < a: break
            out[sd] = (np.array(p), pitch)
        return out

    def pose(s, t, sp=None, arm_swing=1.0):
        c = s.c; h = c.h; sp = sp if sp is not None else {}
        F = s.feet(t)
        # pelvis follows the (smoothed) feet midpoint, bobbing up mid-swing
        acc = np.zeros(3); n = 0
        for dt in np.linspace(-.18, .18, 7):
            g = s.feet(t + dt); acc += (g['l'][0] + g['r'][0]) / 2; n += 1
        mid = acc / n
        rest_mid = (s.pos['l'] + s.pos['r']) / 2
        mv = mid - rest_mid; mv[2] = 0
        swing = 0.0; lat = 0.0
        for side, a, b, p0, p1 in s.ev:
            if a <= t < b:
                u = (t - a) / (b - a); swing = math.sin(math.pi * u); lat = (1 if side == 'r' else -1) * .022 * swing
        mv[2] = .012 * swing - .012
        mv = mv + np.array([-s.d[1], s.d[0], 0]) * lat
        sp['pelvis'] = sp.get('pelvis', []) + [('move', tuple(mv)), ('ry', lat * 120)]
        for sd, sg in (('l', 1), ('r', -1)):
            p, pitch = F[sd]
            leg_ik(h, sp, sd, p, pole=(sg * .1, -1, .15), foot_yaw=sg * 5, foot_pitch=pitch)
        # arms swing opposite to legs
        diff = (F['l'][0] - F['r'][0]).dot(s.d)
        for sd, sg in (('l', 1), ('r', -1)):
            sw = -sg * diff * .55 * arm_swing
            sp['upperarm_' + sd] = [('aim', (sg * .14, -sw * 1.0 + .03, -1))]
            sp['lowerarm_' + sd] = [('aim', (sg * .08, -sw * 1.3 - .12, -1))]
            fingers(sp, sd, 22)
        sp['spine_02'] = sp.get('spine_02', []) + [('rz', diff * 9)]
        return sp
