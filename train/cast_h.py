"""Daniel and his doubles + pose builders."""
import math, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import *
import rig
from rig import Char, arm_ik, leg_ik, fingers, relaxed_arms, head_look, look_at, breathe, blink, keys, smooth, ease, noise1, rest_ankle
import retex, hair, cabin, os
from mh import A
from rig import SK
HERE = os.path.dirname(os.path.abspath(__file__))

DANIEL_SHIRT = '#5E2A28'


def daniel(name, M, wet=False, subsurf=1, fake=False, strands=True):
    """fake=True: the copy. Identical except the scar is mirrored (other side of the chin) - the episode's clue."""
    tex = retex.variant('male_casualsuit02', DANIEL_SHIRT, '#3A2A22', 'dark')
    tints = dict(hair=dict(mul=(.36, .3, .27)), brows=dict(mul=(.5, .45, .42)), eyes=dict(s=.6, v=.5))
    if wet:
        tints['hair'] = dict(mul=(.26, .23, .21)); tints['outfit'] = dict(v=.72, s=1.05); tints['skin'] = dict(v=.9, s=.85)
    skin = os.path.join(HERE, 'tex', 'daniel_skin_fake.png' if fake else 'daniel_skin.png')
    c = Char(name, M, gender=1.0, age=.52, muscle=.56, weight=.46, height=.64, prop=.72, sk='ycm2',
             outfit='male_casualsuit02', shoes='shoes02', hairstyle='short02', eye='brown', tints=tints, wet=wet, subsurf=subsurf, outfit_tex=tex,
             skin_tex=skin, skin_fn=lambda h: scar_texture(h, A('skins', *SK['ycm2']), skin, mirror=fake)[0] if not os.path.exists(skin) else skin)
    c.fake = fake
    if strands: hair.attach(c, n=30000, melanin=.95 if wet else .93, redness=.22, frizz=.0016, lift=.003 if not wet else .0015, droop=.45 if not wet else .7, seed=7)
    return c


PEOPLE = dict(
    old_woman=dict(kw=dict(gender=0.0, age=.95, muscle=.3, weight=.56, height=.34, prop=.5), skin=('old_caucasian_female', 'old_lightskinned_female_diffuse.png'),
                   outfit=('female_elegantsuit01', dict(s=.55, v=.75)), shoes='shoes04', hair='bob02', hair_tint=dict(s=.05, v=.95),
                   strands=dict(melanin=.15, redness=.05, gray=.8, length=(.02, .045), droop=.8, lift=.002, frizz=.001, n=24000)),
    father=dict(kw=dict(gender=1.0, age=.62, muscle=.55, weight=.62, height=.6, prop=.65), skin=('middleage_caucasian_male', 'middleage_lightskinned_male_diffuse.png'),
                outfit=('male_casualsuit01', dict(v=.85)), shoes='shoes01', hair='short04', hair_tint=dict(mul=(.3, .27, .25)),
                strands=dict(melanin=.9, redness=.3, length=(.015, .035), droop=.4, n=26000)),
    son=dict(kw=dict(gender=1.0, age=.2, muscle=.4, weight=.45, height=.55, prop=.5), skin=('young_asian_male', 'young_lightskinned_male_diffuse3.png'),
             outfit=('male_casualsuit06', ('#7E2F2C', None, 'blue')), shoes='shoes02', hair='short03', hair_tint=dict(mul=(.55, .45, .35)),
             strands=dict(melanin=.6, redness=.45, length=(.02, .045), droop=.55, n=26000)),
    shopkeeper=dict(kw=dict(gender=1.0, age=.8, muscle=.4, weight=.8, height=.5, prop=.55), skin=('old_caucasian_male', 'old_lightskinned_male_diffuse.png'),
                    outfit=('male_worksuit01', dict(s=.6, v=.7)), shoes='shoes03', hair='short01', hair_tint=dict(s=.1, v=1.2),
                    strands=dict(melanin=.3, redness=.15, gray=.8, length=(.01, .025), droop=.5, n=18000)),
    cop=dict(kw=dict(gender=1.0, age=.5, muscle=.68, weight=.55, height=.66, prop=.7), skin=('middleage_african_male', 'middleage_darkskinned_male_diffuse.png'),
             outfit=('male_casualsuit05', dict(h=225, s=.5, v=.38)), shoes='shoes05', hair='short02', hair_tint=dict(mul=(.15, .14, .13)),
             strands=dict(melanin=1.0, redness=.1, length=(.006, .014), droop=.3, n=14000)),
)


def person(name, M, who, subsurf=1, strands=True, creature=False):
    """townsfolk; creature=True -> the thing wearing this person's face and clothes (grey, black eyes, barefoot, no strand hair)"""
    d = PEOPLE[who]; o, look = d['outfit']
    tints = dict(hair=d['hair_tint'], brows=dict(mul=(.5, .45, .42)), eyes=dict(s=.55, v=.55))
    tex = None
    if isinstance(look, tuple): tex = retex.variant(o, *look)
    else: tints['outfit'] = dict(look)
    if creature:
        tints['skin'] = dict(s=.1, v=.8); tints['eyes'] = dict(s=0, v=.03); tints['hair'] = dict(s=.04, v=.5)
        tints['outfit'] = dict(s=.25, v=.42); tex = None
    c = Char(name, M, **d['kw'], outfit=o, shoes=None if creature else d['shoes'], hairstyle=d['hair'], eye='brown', tints=tints, subsurf=subsurf,
             outfit_tex=tex, skin_tex=A('skins', *d['skin']))
    if strands and not creature:
        st = dict(d['strands']); n = st.pop('n', 24000)
        hair.attach(c, n=n, seed=sum(map(ord, who)), **st)
    c.who = who
    return c


def ex_creature(t, k=1.0):
    """wide stretched grin, no blinking, brows flat - wearing someone's face"""
    return {'mouth-open': .3 * k, 'mouth-corner-puller': 1.0 * k, 'mouth-retraction': .85 * k, 'mouth-upward-retraction': .35 * k,
            'eye-left-opened-up': .9 * k, 'eye-right-opened-up': .9 * k, 'eyebrows-left-down': .3 * k, 'eyebrows-right-down': .3 * k}


def scar_texture(h, skin_path, out_path, mirror=False):
    """paint a healed scar on the left side of the chin directly into the skin texture (moves with the face)"""
    from PIL import Image, ImageDraw, ImageFilter
    import mh
    b = mh.base(); V = h.V
    hz = h.bone_pos('head')[2]
    face = np.arange(13380)
    sel = face[(V[face, 2] > hz - .11) & (V[face, 2] < hz - .04) & (np.abs(V[face, 0]) < .05)]
    P = V[sel[np.argmin(V[sel, 1] + np.abs(V[sel, 0]) * .5 + np.abs(V[sel, 2] - (hz - .08)) * .3)]]
    uv_of = {}
    for vs, ts, g in b.faces:
        if g != 'body': continue
        for v, tt in zip(vs, ts):
            if v not in uv_of: uv_of[v] = b.UV[tt]
    near = sel[np.argsort(np.linalg.norm(V[sel] - P, axis=1))][:80]
    near = np.array([v for v in near if v in uv_of])
    def uv_at(q):
        d = np.linalg.norm(V[near] - q, axis=1); k = np.argsort(d)[:4]; w = 1 / (d[k] + 1e-4); w /= w.sum()
        return (np.array([uv_of[v] for v in near[k]]) * w[:, None]).sum(0)
    sx = -1 if mirror else 1
    S = P + np.array([-.004 * sx, 0, -.013]); E = P + np.array([-.019 * sx, 0, .005])
    pts = [S + (E - S) * u + np.array([0, 0, .0015 * math.sin(u * 5)]) for u in np.linspace(0, 1, 12)]
    uvs = [uv_at(q) for q in pts]
    im = Image.open(skin_path).convert('RGB'); W, H = im.size
    a, bb = near[0], near[1]
    ppm = np.linalg.norm((np.array(uv_of[a]) - np.array(uv_of[bb])) * [W, H]) / max(1e-6, np.linalg.norm(V[a] - V[bb]))
    px = [(u * W, (1 - v) * H) for u, v in uvs]
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    wid = max(2, int(.0034 * ppm))
    d.line(px, fill=(214, 150, 140, 150), width=int(wid * 2.2), joint='curve')
    d.line(px, fill=(165, 88, 82, 230), width=wid, joint='curve')
    d.line(px, fill=(120, 58, 55, 200), width=max(1, wid // 3), joint='curve')
    for k in range(0, len(px) - 1, 2):   # suture marks
        x0, y0 = px[k]; x1, y1 = px[k + 1]; dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) + 1e-6
        nx, ny = -dy / L * wid * 1.6, dx / L * wid * 1.6
        d.line([(x0 - nx, y0 - ny), (x0 + nx, y0 + ny)], fill=(175, 105, 98, 120), width=max(1, wid // 3))
    ov = ov.filter(ImageFilter.GaussianBlur(max(1, wid * .35)))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); im.save(out_path)
    return out_path, P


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
    if arms: relaxed_arms(sp, out=.16, fwd=.03, curl=34)
    breathe(sp, t, breath, amp, seed)
    sp['spine_01'] = [('ry', .6 * sway * noise1(t, seed, .35)), ('rx', .5 * noise1(t, seed + 3, .3))]
    sp['pelvis'] = [('ry', -.6 * sway * noise1(t, seed, .35))]
    return sp


def alive(sp, t, seed=0, k=1.0, fear=0.0):
    """small living motion on top of any pose: head/neck drift, shoulder settle, and (with fear) a fine tremble in the hands"""
    def add(b, *ops): sp[b] = sp.get(b, []) + list(ops)
    add('neck_01', ('rz', 2.2 * k * noise1(t, seed + 31, .45)), ('rx', 1.6 * k * noise1(t, seed + 32, .38)))
    add('head', ('rz', 2.8 * k * noise1(t, seed + 33, .55)), ('rx', 2.0 * k * noise1(t, seed + 34, .5)), ('ry', 1.5 * k * noise1(t, seed + 35, .4)))
    for sd, sg in (('l', 1), ('r', -1)):
        add('clavicle_' + sd, ('rx', 1.2 * k * noise1(t, seed + 40 + sg, .3)))
        if fear > 0:
            add('hand_' + sd, ('rx', 1.6 * fear * noise1(t, seed + 50 + sg, 7.0)), ('rz', 1.2 * fear * noise1(t, seed + 52 + sg, 8.5)))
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
    hip_rest = h.head[h.b.bidx['thigh_l']][2]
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
            fingers(sp, sd, 36, thumb=14)
        sp['spine_02'] = sp.get('spine_02', []) + [('rz', diff * 9)]
        return sp


# ====================================================================== series cast
def mara(name, M, subsurf=1, strands=True):
    tex = retex.variant('female_sportsuit01', '#556B7A', None, 'black')
    tints = dict(hair=dict(mul=(.3, .24, .2)), brows=dict(mul=(.45, .38, .33)), eyes=dict(s=.6, v=.55))
    c = Char(name, M, gender=0.0, age=.42, muscle=.45, weight=.45, height=.5, prop=.6, outfit='female_sportsuit01', shoes='shoes02',
             hairstyle='ponytail01', eye='brown', tints=tints, subsurf=subsurf, outfit_tex=tex,
             skin_tex=A('skins', 'young_caucasian_female2', 'young_lightskinned_female_diffuse2.png'))
    if strands: hair.attach(c, n=30000, melanin=.88, redness=.35, length=(.025, .06), droop=.7, lift=.002, frizz=.0012, seed=31)
    return c


def _arm_stretch(c, k_arm=1.45, k_fing=1.9, k_neck=1.5, k_head=1.0, k_hw=1.0):
    """post-skin hook: lengthen arms (along shoulder->wrist), fingers (along knuckle->tip), neck; optionally a longer, narrower skull.
    Applied to the body and to every proxy (eyes, teeth...) using each mesh's own bone weights."""
    h = c.h; b = h.b
    names = b.bones
    def cols(pred): return [i for i, n in enumerate(names) if pred(n)]
    side_c = {}
    for sd in 'lr':
        arm = cols(lambda n, sd=sd: n.endswith('_' + sd) and any(n.startswith(p) for p in ('upperarm', 'lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky')))
        fing = cols(lambda n, sd=sd: n.endswith('_' + sd) and any(n.startswith(p) for p in ('index', 'middle', 'ring', 'pinky')))
        side_c[sd] = (arm, fing)
    neck_c = cols(lambda n: n.startswith('neck') or n == 'head'); head_c = cols(lambda n: n == 'head')
    def post(hh, Vp, W=None):
        W = hh.b.W if W is None else W
        V = Vp.copy()
        for sd in 'lr':
            ac, fc = side_c[sd]; arm = W[:, ac].sum(1); fing = W[:, fc].sum(1)
            S0 = hh.bone_pos('upperarm_' + sd); Wr = hh.bone_pos('hand_' + sd)
            d = Wr - S0; L = np.linalg.norm(d); d /= max(L, 1e-6)
            x = np.clip(((Vp - S0) @ d), 0, None)
            V += ((k_arm - 1) * x * arm)[:, None] * d[None, :]
            K = hh.bone_pos('middle_01_' + sd); Tp = hh.bone_pos('middle_03_' + sd, tail=True)
            df = Tp - K; df /= max(np.linalg.norm(df), 1e-6)
            xf = np.clip(((Vp - K) @ df), 0, None)
            V += ((k_fing - 1) * xf * fing)[:, None] * df[None, :]
        N0 = hh.bone_pos('neck_01'); H0 = hh.bone_pos('head')
        dn = H0 - N0; ln = np.linalg.norm(dn); dn /= max(ln, 1e-6)
        xn = np.clip(((Vp - N0) @ dn) / max(ln, 1e-6), 0, 1)
        neckw = W[:, neck_c].sum(1)
        V += ((k_neck - 1) * ln * xn * np.clip(neckw * 4, 0, 1))[:, None] * dn[None, :]
        if k_head != 1.0 or k_hw != 1.0:
            hw = np.clip(W[:, head_c].sum(1) * 1.5, 0, 1)
            rel = Vp - H0; along = np.clip(rel @ dn, 0, None)
            lat = rel - np.outer(rel @ dn, dn)
            V += (hw * along * (k_head - 1))[:, None] * dn[None, :] + hw[:, None] * lat * (k_hw - 1)
        return V
    h.post = post


def pale_thing(name, M, subsurf=1):
    """the creature: too tall, grey skin over bone, arms past the knees, long fingers, no eyes (sealed lids)"""
    tints = dict(skin=dict(s=.06, v=.3, mul=(.78, .9, 1.0)), brows=dict(v=0))
    c = Char(name, M, gender=1.0, age=.9, muscle=0.0, weight=0.0, height=1.0, prop=1.0, outfit=None, shoes=None, hairstyle=None,
             tints=tints, subsurf=subsurf, skin_tex=A('skins', 'old_caucasian_male', 'old_lightskinned_male_diffuse.png'), face=True, skin_rough=.75)
    _arm_stretch(c, k_head=1.26, k_hw=.86)
    c.creature = True
    thing_skin(c)
    # no eyes: the eyeballs become two black voids; no brows, no lashes; old yellowed teeth
    void = mat('thing_void', '#000000', 1.0, spec=0.0)
    teeth = mat('thing_teeth', '#6E6450', .45)
    for p, o in zip(c.h.proxies, c.h.objs[1:]):
        if p['kind'] in ('brows', 'lashes'): o.hide_render = True; o.hide_viewport = True
        elif p['kind'] == 'eyes':
            for i in range(len(o.data.materials)): o.data.materials[i] = void
        elif p['kind'] == 'teeth':
            for i in range(len(o.data.materials)): o.data.materials[i] = teeth
    return c


def thing_skin(c):
    """realistic creature skin: sick grey-violet mottling, dark veins, stretched wrinkles, bony lumps, a thin wet film"""
    import mh
    key = 'thing_skin'
    m = bpy.data.materials.get(key)
    if m is None:
        m = bpy.data.materials.new(key); nt = m.node_tree; N = nt.nodes; L = nt.links
        bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
        def node(t, **kw):
            n = N.new(t)
            for k, v in kw.items():
                if k.startswith('i_'): n.inputs[k[2:].replace('_', ' ')].default_value = v
                else: setattr(n, k, v)
            return n
        def math_(op, a, b=None, clamp=False):
            n = node('ShaderNodeMath', operation=op, use_clamp=clamp)
            for i, v in enumerate((a, b)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L.new(v, n.inputs[i])
            return n.outputs[0]
        def mix(fac, a, b, blend='MIX'):
            n = node('ShaderNodeMix', data_type='RGBA', blend_type=blend)
            ids = {x.identifier: x for x in n.inputs}
            if isinstance(fac, (int, float)): ids['Factor_Float'].default_value = fac
            else: L.new(fac, ids['Factor_Float'])
            for sl, v in (('A_Color', a), ('B_Color', b)):
                if isinstance(v, tuple): ids[sl].default_value = v + (1,) if len(v) == 3 else v
                else: L.new(v, ids[sl])
            return next(o for o in n.outputs if o.identifier == 'Result_Color')
        tc = node('ShaderNodeTexCoord'); uv = tc.outputs['UV']
        hh = c.h; sh = hh.shift
        sep = node('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs['Vector'])
        img = node('ShaderNodeTexImage'); img.image = mh._img(A('skins', 'old_caucasian_male', 'old_lightskinned_male_diffuse.png')); L.new(uv, img.inputs['Vector'])
        hsv = node('ShaderNodeHueSaturation', i_Saturation=.12, i_Value=.9); L.new(img.outputs['Color'], hsv.inputs['Color'])
        base = mix(1.0, hsv.outputs['Color'], (.6, .58, .53), 'MULTIPLY')
        # large mottling: bruise-violet and jaundiced patches
        n1 = node('ShaderNodeTexNoise', i_Scale=14.0, i_Detail=8.0, i_Roughness=.62); L.new(uv, n1.inputs['Vector'])
        n2 = node('ShaderNodeTexNoise', i_Scale=34.0, i_Detail=6.0, i_Roughness=.55); L.new(uv, n2.inputs['Vector'])
        bruise = math_('POWER', math_('MULTIPLY', math_('SUBTRACT', n1.outputs['Fac'], .42), 2.6, True), 1.4)
        jaund = math_('MULTIPLY', math_('SUBTRACT', n2.outputs['Fac'], .55), 3.0, True)
        col = mix(math_('MULTIPLY', bruise, .6), base, (.32, .26, .31))
        col = mix(math_('MULTIPLY', jaund, .25), col, (.55, .52, .4))
        # veins: distorted voronoi edges
        vdist = node('ShaderNodeTexNoise', i_Scale=9.0, i_Detail=4.0); L.new(uv, vdist.inputs['Vector'])
        vec = node('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); L.new(vdist.outputs['Color'], vec.inputs[0]); vec.inputs[1].default_value = (.035, .035, .035); L.new(uv, vec.inputs[2])
        vo = node('ShaderNodeTexVoronoi', feature='DISTANCE_TO_EDGE', i_Scale=42.0); L.new(vec.outputs[0], vo.inputs['Vector'])
        vein = math_('SUBTRACT', 1.0, math_('DIVIDE', vo.outputs['Distance'], .022), True)
        vmask = math_('MULTIPLY', vein, math_('MULTIPLY', math_('SUBTRACT', n2.outputs['Fac'], .35), 2.2, True))
        col = mix(math_('MULTIPLY', vmask, .7), col, (.17, .13, .24))
        # grime: dark cavities (AO) and filthy feet / shins
        ao = node('ShaderNodeAmbientOcclusion', samples=8, inside=False); ao.inputs['Distance'].default_value = .06
        col = mix(.75, col, ao.outputs['Color'], 'MULTIPLY')
        dz = node('ShaderNodeMapRange', interpolation_type='LINEAR', clamp=True); L.new(sep.outputs['Z'], dz.inputs['Value'])
        dz.inputs['From Min'].default_value = .6; dz.inputs['From Max'].default_value = .04; dz.inputs['To Min'].default_value = 0; dz.inputs['To Max'].default_value = 1
        col = mix(math_('MULTIPLY', dz.outputs['Result'], math_('ADD', .45, math_('MULTIPLY', n2.outputs['Fac'], .5))), col, (.09, .075, .06))
        L.new(col, bs.inputs['Base Color'])
        # ribs: bands across the front of the chest (object space = the character's own space)
        hh = c.h; sh = hh.shift
        z0 = float(hh.bone_pos('spine_01')[2] + sh[2]) + .05; z1 = float(hh.bone_pos('spine_03')[2] + sh[2]) + .1; yf = float(hh.bone_pos('spine_02')[1] + sh[1])
        zr = node('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); L.new(sep.outputs['Z'], zr.inputs['Value'])
        zr.inputs['From Min'].default_value = z0; zr.inputs['From Max'].default_value = z0 + .08; zr.inputs['To Min'].default_value = 0; zr.inputs['To Max'].default_value = 1
        zr2 = node('ShaderNodeMapRange', interpolation_type='LINEAR', clamp=True); L.new(sep.outputs['Z'], zr2.inputs['Value'])
        zr2.inputs['From Min'].default_value = z1; zr2.inputs['From Max'].default_value = z1 - .1; zr2.inputs['To Min'].default_value = 0; zr2.inputs['To Max'].default_value = 1
        yr = node('ShaderNodeMapRange', interpolation_type='LINEAR', clamp=True); L.new(sep.outputs['Y'], yr.inputs['Value'])
        yr.inputs['From Min'].default_value = yf + .02; yr.inputs['From Max'].default_value = yf - .06; yr.inputs['To Min'].default_value = 0; yr.inputs['To Max'].default_value = 1
        xr = node('ShaderNodeMapRange', interpolation_type='LINEAR', clamp=True); L.new(math_('ABSOLUTE', math_('SUBTRACT', sep.outputs['X'], float(sh[0]))), xr.inputs['Value'])
        xr.inputs['From Min'].default_value = .15; xr.inputs['From Max'].default_value = .07; xr.inputs['To Min'].default_value = 0; xr.inputs['To Max'].default_value = 1
        rmask = math_('MULTIPLY', math_('MULTIPLY', math_('MULTIPLY', zr.outputs['Result'], zr2.outputs['Result']), yr.outputs['Result']), xr.outputs['Result'])
        rw = node('ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z', i_Scale=9.0, i_Distortion=.6, i_Detail=0.0); L.new(tc.outputs['Object'], rw.inputs['Vector'])
        ribs = math_('MULTIPLY', rw.outputs['Fac'], math_('MULTIPLY', rmask, 3.0))
        # height: stretched wrinkles + lumps + raised veins + pores
        wv = node('ShaderNodeTexWave', wave_type='BANDS', bands_direction='Y', i_Scale=150.0, i_Distortion=10.0, i_Detail=4.0, i_Detail_Scale=2.0); L.new(uv, wv.inputs['Vector'])
        po = node('ShaderNodeTexVoronoi', i_Scale=700.0); L.new(uv, po.inputs['Vector'])
        h = math_('ADD', math_('MULTIPLY', wv.outputs['Fac'], .18), math_('MULTIPLY', n1.outputs['Fac'], .25))
        h = math_('ADD', h, math_('MULTIPLY', vmask, .6)); h = math_('ADD', h, math_('MULTIPLY', po.outputs['Distance'], .12))
        h = math_('ADD', h, ribs)
        bp = node('ShaderNodeBump', i_Strength=.4, i_Distance=.004); L.new(h, bp.inputs['Height']); L.new(bp.outputs['Normal'], bs.inputs['Normal'])
        # roughness: dry skin with wet slick patches
        rr = node('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = .42; rr.inputs['To Max'].default_value = .72
        L.new(n2.outputs['Fac'], rr.inputs['Value']); L.new(rr.outputs['Result'], bs.inputs['Roughness'])
        bs.inputs['Specular IOR Level'].default_value = .38
        bs.inputs['Coat Weight'].default_value = .08; bs.inputs['Coat Roughness'].default_value = .3
        bs.inputs['Subsurface Weight'].default_value = .08; bs.inputs['Subsurface Radius'].default_value = (.7, .3, .3); bs.inputs['Subsurface Scale'].default_value = .008
    o = c.h.body_obj
    for i in range(len(o.data.materials)): o.data.materials[i] = m


def ex_thing(t, mouth=0.0):
    m = max(mouth, .34 + .06 * math.sin(t * 1.3))
    return {'eye-left-closure': 0.0, 'eye-right-closure': 0.0, 'eye-left-opened-up': .8, 'eye-right-opened-up': .8,
            'mouth-open': m, 'mouth-retraction': .9 * m, 'mouth-upward-retraction': .7 * m, 'mouth-depression-retraction': .5 * m,
            'eyebrows-left-down': .5, 'eyebrows-right-down': .5, 'nose-compression': .6, 'neck-platysma': .8, 'nose-left-dilatation': .5, 'nose-right-dilatation': .5}


def twitch(t, seed=0, rate=.55):
    """sudden unnatural head snaps: snap in ~0.07 s, hold, then ease back"""
    import random
    y = p = r = 0.0
    for k in range(int(t * rate) - 2, int(t * rate) + 1):
        rnd = random.Random(seed * 7919 + k * 104729)
        te = (k + rnd.uniform(.1, .7)) / rate; d = t - te
        if d < 0: continue
        hold = rnd.uniform(.25, .7); a = 1.0 if d > .07 else d / .07
        if d > hold: a = max(0.0, 1 - (d - hold) / .5); a = a * a * (3 - 2 * a)
        y += a * rnd.uniform(-14, 14); p += a * rnd.uniform(-8, 10); r += a * rnd.choice((-1, 1)) * rnd.uniform(8, 22)
    return y, p, r


def thing_pose(c, t, hunch=1.0, point=0.0, side='r', target=None, seed=0):
    """hunched, arms hanging straight; optional slow point with one long finger"""
    sp = {}
    breathe(sp, t, .2, 1.8, seed)
    sp['spine_01'] = [('rx', 8 * hunch)]; sp['spine_02'] = [('rx', 10 * hunch)]; sp['spine_03'] = [('rx', 6 * hunch)]
    sp['neck_01'] = [('rx', -12 * hunch)]
    ty, tp, tr = twitch(t, seed)
    sp['head'] = [('rz', ty), ('rx', tp), ('ry', tr)]
    for sd, sg in (('l', 1), ('r', -1)):
        sw = 1.5 * noise1(t, seed + (3 if sd == 'l' else 7), .35)
        sp['clavicle_' + sd] = [('rx', 3 * noise1(t, seed + 11 + sg, .5))]
        sp['upperarm_' + sd] = [('aim', (sg * .12 + .02 * sw, -.05 + .03 * sw, -1))]; sp['lowerarm_' + sd] = [('aim', (sg * .1, -.04 + .04 * sw, -1))]
        sp['hand_' + sd] = [('aim', (sg * .08, -.02 + .1 * noise1(t, seed + 5 + sg, .6), -1))]
        for fi, f in enumerate(('index', 'middle', 'ring', 'pinky')):
            cw = 18 * noise1(t, seed + 20 + fi * 3 + (0 if sd == 'l' else 40), .8)
            for k in (1, 2, 3): sp['%s_%02d_%s' % (f, k, sd)] = [('curl', 8 + 4 * k + cw * (.6 + .3 * k))]
    if point > 0 and target is not None:
        h = c.h; h.pose(sp); sg = -1 if side == 'r' else 1
        sh = h.bone_pos('upperarm_' + side); d = np.asarray(target, float) - sh; d /= np.linalg.norm(d)
        hang = np.array([sg * .12, -.05, -1.0]); hang /= np.linalg.norm(hang)
        a = hang * (1 - point) + d * point; a /= np.linalg.norm(a)
        sp['upperarm_' + side] = [('aim', tuple(a))]; sp['lowerarm_' + side] = [('aim', tuple(a))]; sp['hand_' + side] = [('aim', tuple(a))]
        for f in ('middle', 'ring', 'pinky'):
            for k in (1, 2, 3): sp['%s_%02d_%s' % (f, k, side)] = [('curl', (6 + 3 * k) * (1 - point) + 85 * point)]
        for k in (1, 2, 3): sp['index_%02d_%s' % (k, side)] = [('aim', tuple(a))]
        sp['thumb_02_' + side] = [('curl', 40 * point)]
    return sp
