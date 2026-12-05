"""THE 3AM RULES - Rule #4 'The Last Train'."""
import math, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, uvsphere, mesh, T, Rz, Rx, Ry, S
import world, timeline as TL
from rig import arm_ik, leg_ik, rest_ankle, fingers, head_look, look_at, breathe, blink, smooth, ease, noise1, lerp, keys
FPS = 30
NIGHT_FOG = (.004, .006, .012)


class Shot:
    def __init__(s, sid, t0, t1, set='car', fog=None, mist=(30, 200), exposure=0.0, glow=.6, glow_thr=.8, **kw):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.set = set; s.fog = fog or NIGHT_FOG
        s.mist = mist; s.exposure = exposure; s.glow = glow; s.glow_thr = glow_thr
        for k, v in kw.items(): setattr(s, k, v)

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


def set_world(color=(.004, .006, .012), strength=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = tuple(color) + (1,); bg.inputs['Strength'].default_value = strength
    return w


def build_set(ctx, S):
    import car
    ctx.car = car
    if S.set == 'car':
        car.build(shell=False)
        set_world()
        if getattr(S, 'passing', False): car.passing_lights()
    elif S.set == 'station':
        import snow
        ctx.snow = snow
        if getattr(S, 'train', True):
            car.train(before=getattr(S, 'cars_before', 1), after=getattr(S, 'cars_after', 1))
            if getattr(S, 'sil', True): car.silhouettes()
        snow.build(trees=getattr(S, 'trees', 330))
        snow.sky(strength=getattr(S, 'sky', .22), moon=getattr(S, 'moon', .55))
        box = getattr(S, 'snowbox', ((-12, -2, -1.5), (16, 12, 7)))
        ctx.snowfall = snow.Snow(box[0], box[1], n=getattr(S, 'flakes', 5000), size=getattr(S, 'flake_size', (.004, .0105)))
    elif S.set == 'wreck':
        import snow
        ctx.snow = snow
        snow.wreck()
        snow.sky(strength=getattr(S, 'sky', .3), moon=getattr(S, 'moon', 1.1))
        box = getattr(S, 'snowbox', ((-6, -1, -1.6), (7, 9, 5)))
        ctx.snowfall = snow.Snow(box[0], box[1], n=getattr(S, 'flakes', 4000), size=getattr(S, 'flake_size', (.004, .0105)))


def cam(ctx, pos, tgt, lens, t, seed, fstop=5.6, focus=None, shake=.003, roll=0.0):
    world.place_camera(ctx.cam, pos, tgt, lens=lens, focus=focus or (Vector(pos) - Vector(tgt)).length, fstop=fstop, shake=shake, t=t, seed=seed, roll=roll)


import cast_t
from cast_h import stand, plant_feet, ex_neutral, ex_fear, alive, Walker


def seatM(car, row, sd, slot):
    x, y, yaw = car.seat(row, sd, slot); return T(x, y, 0) @ Rz(yaw)


def sit(c, t, seed=0, lean=3.0, knees=.12, feet_fwd=.38, hands='lap', seat_h=None):
    """seated on a bench: hips on the cushion, feet flat on the floor, hands resting on the thighs"""
    import car as CAR
    h = c.h; sp = {}
    hip_rest = h.head[h.b.bidx['thigh_l']][2]
    drop = ((seat_h or CAR.SEAT_H) + .085) - (hip_rest - c.ground)
    sp['pelvis'] = [('move', (0, 0, drop)), ('rx', -9)]
    sp['spine_01'] = [('rx', 9 + lean)]; sp['spine_02'] = [('rx', 3)]
    thigh = np.linalg.norm(h.head[h.b.bidx['calf_l']] - h.head[h.b.bidx['thigh_l']])
    calf = np.linalg.norm(rest_ankle(h, 'l') - h.head[h.b.bidx['calf_l']])
    hipz = hip_rest + drop
    for sd, sg in (('l', 1), ('r', -1)):
        a = rest_ankle(h, sd).copy(); a[0] = sg * knees; a[1] = -min(feet_fwd, thigh * .95)
        if hipz - a[2] > calf * 1.04:                       # short legs: the feet hang above the floor
            a[1] = -thigh * .93 - .05 * math.sin(t * 1.3 + seed + sg); a[2] = hipz - calf * .97
        leg_ik(h, sp, sd, a, pole=(sg * .1, -1, .6), foot_yaw=sg * 8)
    breathe(sp, t, .24, 1.0, seed)
    if hands == 'lap':
        h.pose(sp)
        for sd, sg in (('l', 1), ('r', -1)):
            th = h.bone_pos('thigh_' + sd); kn = h.bone_pos('calf_' + sd)
            tgt = th + (kn - th) * .6 + np.array([sg * .01, 0, .085])
            arm_ik(h, sp, sd, tgt, pole=(sg * .7, .5, -.6)); sp['hand_' + sd] = [('aim', (-sg * .25, -1, -.2))]; fingers(sp, sd, 28)
    return sp


def stare(c, sp, target_w, k=1.0, max_twist=60.0, max_head=82.0):
    """turn toward a world point: the spine twists first, the head finishes the turn (people facing away twist right round)"""
    h = c.h; h.pose(sp)
    eye = h.bone_pos('head') + np.array([0, -.08, .09])
    d = c.w2c(target_w) - eye
    yaw = math.degrees(math.atan2(d[0], -d[1])) * k; pitch = -math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))) * k
    tw = max(-max_twist, min(max_twist, yaw * .42))
    if abs(tw) > 1:
        sp['spine_01'] = sp.get('spine_01', []) + [('rz', tw * .45)]; sp['spine_02'] = sp.get('spine_02', []) + [('rz', tw * .55)]
    hy = max(-max_head, min(max_head, yaw - tw))
    head_look(sp, hy, max(-35, min(35, pitch)))
    return yaw - tw - hy          # what the eyes still have to cover


def eyes_w(c):
    h = c.h; o = next(o for p, o in zip(h.proxies, h.objs[1:]) if p['kind'] == 'eyes')
    n = len(o.data.vertices); co = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    return o.matrix_world @ Vector(co[c.eye_idx[0]].mean(0)), o.matrix_world @ Vector(co[c.eye_idx[1]].mean(0))


def face_w(c):
    l, r = eyes_w(c); return (l + r) / 2


def head_w(c, M=None):
    """approximate face position without needing the posed mesh"""
    return c.bone_w('head', M=M) + Vector((0, 0, .1))


# who sits where: name -> (row, side, slot); Lina and the old man on the end bench, everyone else facing them
SEATS = dict(lina=('end', 1, 'w'), oldman=('end', 1, 'a'),
             f_dbl=(0, 1, 'w'), bowtie=(0, 1, 'a'), suit3=(0, -1, 'a'), midi=(0, -1, 'w'),
             skirt=(1, 1, 'w'), dinner=(1, 1, 'a'), flapper=(1, -1, 'a'), dbl_m=(1, -1, 'w'),
             m_char=(2, 1, 'w'), f_suit=(2, 1, 'a'), girl=(2, -1, 'a'), m_eleg=(2, -1, 'w'),
             f_key=(3, 1, 'w'), m_green=(3, 1, 'a'), f_suit2=(3, -1, 'a'), m_tall=(3, -1, 'w'),
             m_dbl2=(4, 1, 'w'), elegant=(4, 1, 'a'), shift=(4, -1, 'a'), m_din2=(4, -1, 'w'),
             f_cami=(5, 1, 'w'), f_knee=(5, 1, 'a'), f_lace=(5, -1, 'a'), f_camel=(5, -1, 'w'),
             f_dbl2=(6, 1, 'a'))
# far rows: mirrored copies of people from the near rows (name, row, side, slot) - a mirrored copy sits on the opposite side so it still looks down the aisle
CLONES = [('suit3', 6, 1, 'w'), ('f_suit', 6, -1, 'a'), ('dinner', 6, -1, 'w'), ('m_green', 7, -1, 'a'), ('elegant', 7, -1, 'w'), ('flapper', 7, 1, 'a'), ('m_tall', 7, 1, 'w'),
          ('bowtie', 8, -1, 'a'), ('f_key', 8, -1, 'w'), ('shift', 8, 1, 'a'), ('m_din2', 8, 1, 'w'), ('f_knee', 9, -1, 'a'), ('m_char', 9, -1, 'w'), ('f_suit2', 9, 1, 'a')]


def board(ctx, names, strands=(), clones=False):
    car = ctx.car
    for n in names:
        if n in ctx.chars: continue
        M = seatM(car, *SEATS[n]); c = cast_t.make(n, M, strands=n in strands, subsurf=1 if SEATS[n][0] in ('end', 0, 1) else 0); c.seatM = M; ctx.chars[n] = c
    if clones:
        for n, row, sd, slot in CLONES:
            if n not in ctx.chars: continue
            src = ctx.chars[n]; M = seatM(car, row, sd, slot) @ Matrix.Diagonal((-1, 1, 1, 1)) if SEATS[n][1] != sd else seatM(car, row, sd, slot)
            for o in src.h.objs:
                o2 = o.copy(); bpy.context.scene.collection.objects.link(o2); o2.matrix_world = M; o2['clone'] = True
    return ctx.chars


def passengers(ctx, t, target=None, exclude=(), k=1.0, expr=None, tilt=0.0):
    """everyone seated; with a target they all turn and stare at it"""
    for i, (n, c) in enumerate(ctx.chars.items()):
        if n in exclude: continue
        sp = sit(c, t, seed=i * 7, dangle=(n == 'girl')) if False else sit(c, t, seed=i * 7)
        g = None
        if target is not None:
            rest = stare(c, sp, target, k=k); g = (max(-28, min(28, rest)), 0.0)
            if tilt: sp['head'] = sp.get('head', []) + [('ry', tilt * (1 if i % 2 else -1))]
        else: alive(sp, t, i * 5, .8)
        c.apply(sp, expr(n, t) if expr else ex_neutral(t, blinks=()), M=c.seatM, gaze=g)


# ====================================================================== helpers for standing people
def face(x, y, z, th):
    """world matrix of a standing character at (x, y, z) facing the direction th (degrees, 0 = +x, 90 = +y)"""
    return T(x, y, z) @ Rz(th + 90)


def toward(a, b): return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def eye_h(c): return float(c.h.head[c.h.b.bidx['head']][2] - c.ground) + .1


def face_pt(c, M): return M.translation + Vector((0, 0, eye_h(c)))


def talk(t, words, amp=.45):
    """mouth opening that follows the narrator's quoted words (word start times)"""
    m = 0.0
    for w in words: m = max(m, math.exp(-((t - (w + .09)) / .085) ** 2))
    return amp * m


def ex_smile(t, k=1.0, blinks=(), open_=0.0, sad=0.0):
    b = blink(t, blinks)
    return {'eye-left-closure': b + .12 * k, 'eye-right-closure': b + .12 * k, 'mouth-corner-puller': .75 * k, 'mouth-elevation': .2 * k, 'mouth-open': open_,
            'eyebrows-left-inner-up': .5 * sad, 'eyebrows-right-inner-up': .5 * sad, 'eyebrows-left-extern-up': .1 * k, 'eyebrows-right-extern-up': .1 * k}


def ex_stare(t, k=1.0):
    return {'eye-left-opened-up': .3 * k, 'eye-right-opened-up': .3 * k, 'mouth-compression': .12}


def ex_awe(t, k=1.0, blinks=(), mouth=.22):
    b = blink(t, blinks)
    return {'eye-left-closure': b * .9, 'eye-right-closure': b * .9, 'eyebrows-left-inner-up': .8 * k, 'eyebrows-right-inner-up': .8 * k, 'eyebrows-left-up': .25 * k,
            'eyebrows-right-up': .25 * k, 'eye-left-opened-up': .35 * k * (1 - b), 'eye-right-opened-up': .35 * k * (1 - b), 'mouth-open': mouth * k}


def standing(c, t, M, seed=0, look=None, expr=None, k=1.0, sway=.5, gaze=None, extra=None):
    c.M = M
    sp = stand(c, t, seed=seed, sway=sway); plant_feet(c, sp)
    if extra: extra(sp)
    if look is not None: look_at(c, sp, look, k=k)
    alive(sp, t, seed * 3 + 1, .7)
    c.apply(sp, expr if expr is not None else ex_neutral(t, blinks=(1.3 + seed * .37 % 2.0, 4.1 + seed * .21 % 1.5)), M=M, gaze=gaze)
    return sp


def pair_hands(a, b, t, Ma, Mb, zh=1.02, seed=0, ea=None, eb=None, bend_a=0.0, bend_b=0.0, k=1.0):
    """a and b face each other, hands joined between them (a's underneath, b's on top - never through each other)"""
    a.M = Ma; b.M = Mb
    pa = Ma.translation; pb = Mb.translation; mid = (pa + pb) / 2; d = pb - pa; d.z = 0; d.normalize()
    for c, M, sgn, dz, sd0, bend, ex, other, Mo in ((a, Ma, -1, -.022, seed, bend_a, ea, b, Mb), (b, Mb, 1, .022, seed + 5, bend_b, eb, a, Ma)):
        sp = stand(c, t, arms=False, seed=sd0, sway=0)
        if bend: sp['spine_01'] = sp.get('spine_01', []) + [('rx', bend * .5)]; sp['spine_02'] = sp.get('spine_02', []) + [('rx', bend * .5)]
        plant_feet(c, sp)
        lat0 = M.to_3x3() @ Vector((1, 0, 0))
        for sd, sg in (('l', 1), ('r', -1)):
            tgt = mid + d * (sgn * .095) + lat0 * (sg * .1) + Vector((0, 0, zh + dz))
            if k < 1.0:
                c.h.pose(sp); cur = c.c2w(c.h.bone_pos('hand_' + sd), M); tgt = cur.lerp(tgt, smooth(k))
            arm_ik(c.h, sp, sd, c.w2c(tgt, M), pole=(sg * .7, .35, -1))
            sp['hand_' + sd] = [('aim', (-sg * .18, -1, .05))]; fingers(sp, sd, 26)
        look_at(c, sp, face_pt(other, Mo), k=.9); alive(sp, t, sd0 * 3, .5)
        c.apply(sp, ex if ex is not None else ex_smile(t, .8), M=M)


def pair_arms(a, b, t, Ma, Mb, seed=0, ea=None, eb=None):
    """a holds b by the upper arms (hands on the outside of the sleeves); b's arms hang"""
    a.M = Ma; b.M = Mb
    spb = stand(b, t, seed=seed + 5, sway=0); plant_feet(b, spb); look_at(b, spb, face_pt(a, Ma), k=.9); alive(spb, t, seed, .5)
    b.apply(spb, eb if eb is not None else ex_smile(t, .8, sad=.5), M=Mb)
    spa = stand(a, t, arms=False, seed=seed, sway=0); plant_feet(a, spa)
    latb = Mb.to_3x3() @ Vector((1, 0, 0)); fwdb = Mb.to_3x3() @ Vector((0, -1, 0))
    for sd, sg in (('l', 1), ('r', -1)):
        osd = 'r' if sd == 'l' else 'l'                                  # a's left hand goes to b's right arm
        p0 = b.c2w(b.h.bone_pos('upperarm_' + osd), Mb); p1 = b.c2w(b.h.bone_pos('lowerarm_' + osd), Mb)
        tgt = p0.lerp(p1, .55) + latb * (-sg * .075) + fwdb * .04
        arm_ik(a.h, spa, sd, a.w2c(tgt, Ma), pole=(sg * .8, .3, -.8))
        spa['hand_' + sd] = [('aim', (-sg * .35, -1, -.1))]; fingers(spa, sd, 38)
    look_at(a, spa, face_pt(b, Mb), k=.9); alive(spa, t, seed * 3, .5)
    a.apply(spa, ea if ea is not None else ex_smile(t, .9), M=Ma)


def make_chars(ctx, names, strands=(), far=()):
    for n in names:
        if n not in ctx.chars: ctx.chars[n] = cast_t.make(n, Matrix(), strands=n in strands, subsurf=0 if n in far else 1)
    return ctx.chars


# where the ones who wait stand (x, metres back from the platform edge)
WAIT = dict(wife=(-.875, 1.9), grandma=(1.6, 3.05), husband=(3.3, 1.75), father=(5.4, 2.85), w_tier=(7.4, 1.85), w_fsuit=(9.6, 2.75),
            w_din=(11.3, 1.5), w_cami=(12.6, 2.4), w_suit=(4.4, 3.7), w_knee=(8.6, 3.5), w_dbl=(13.6, 1.7), w_boy=(6.4, 4.0))
MOTHER = (-.9, 3.4)
NIGHT = dict(set='station', exposure=1.0, mist=(12, 130), fog=(.012, .02, .04), glow=.9, glow_thr=1.0)
WARMCAR = dict(set='car', exposure=.3, glow=.7, glow_thr=1.0)


def lamp_dip(t, t0, depth=.5, dur=.22):
    x = (t - t0) / dur
    return 1.0 - depth * (math.exp(-(x * 2.2) ** 2) if abs(x) < 3 else 0.0)


# ====================================================================== THE FILM
@shot('S01', 0.0, 3.0, texlimit=2048, **WARMCAR)
class S01:
    """the hook: you wake at the end of the carriage - and every passenger is looking at you"""
    def setup(s, ctx): board(ctx, [n for n in SEATS if n not in ('lina', 'oldman')], clones=True)

    def frame(s, ctx, t):
        car = ctx.car
        pos = Vector((.72 + .2 * t, .0, 1.6 - .012 * t))
        tilt = 7.0 * smooth((t - .35) / .9)
        passengers(ctx, t, target=pos, expr=lambda n, tt: ex_stare(tt), tilt=tilt)
        car.lamps(lamp_dip(t, 2.05, .55) * lamp_dip(t, 2.38, .3))
        cam(ctx, pos, Vector((car.L * .5, 0, .5)), 21, t, 1, fstop=8, focus=4.5, shake=.004)


@shot('S02', 3.0, 5.36, **WARMCAR)
class S02:
    """Lina, wide awake now, looking from face to face"""
    def setup(s, ctx): board(ctx, ['lina', 'oldman'], strands=('lina', 'oldman'))

    def frame(s, ctx, t):
        car = ctx.car; u = t - s.t0; L_ = ctx.chars['lina']; O = ctx.chars['oldman']
        sp = sit(L_, t, seed=3, lean=-2); yaw = keys(u, [(0, 6), (.5, -24), (1.1, -24), (1.55, 16), (2.0, 10), (2.36, -8)])
        head_look(sp, yaw, 2); alive(sp, t, 4, .8, fear=.6)
        sp['clavicle_l'] = sp.get('clavicle_l', []) + [('rx', 3)]
        L_.apply(sp, ex_fear(t, .62, blinks=(3.42, 4.7), mouth=.16, breath=1.0), M=L_.seatM, gaze=(yaw * .5, -2))
        so = sit(O, t, seed=9); head_look(so, 20 * smooth((u - 1.6) / .8), 4); alive(so, t, 7, .5)
        O.apply(so, ex_smile(t, .25 * smooth((u - 1.5) / .8)), M=O.seatM)
        fc = face_w(L_)
        pos = Vector((1.34 - .1 * smooth(u / 2.36), .66, 1.24)); cam(ctx, pos, fc + Vector((0, .0, -.06)), 42, t, 2, fstop=5.6, focus=(pos - fc).length, shake=.003)


@shot('S03', 5.36, 7.84, texlimit=2048, **WARMCAR)
class S03:
    """the old man beside her turns - and smiles"""
    def setup(s, ctx): board(ctx, ['lina', 'oldman', 'suit3', 'midi', 'flapper', 'dbl_m'], strands=('lina', 'oldman'))

    def frame(s, ctx, t):
        car = ctx.car; u = t - s.t0; L_ = ctx.chars['lina']; O = ctx.chars['oldman']
        k = smooth((u - .15) / .95)
        so = sit(O, t, seed=9, lean=1); head_look(so, 58 * k, 3 * k); alive(so, t, 7, .4)
        so['spine_02'] = so.get('spine_02', []) + [('rz', 14 * k)]
        O.apply(so, ex_smile(t, .2 + .75 * smooth((u - .7) / .8), blinks=(5.5, 7.3)), M=O.seatM, gaze=(14 * k, 0))
        sp = sit(L_, t, seed=3, lean=-2); head_look(sp, -30 * smooth((u - .5) / .6), 3); alive(sp, t, 4, .8, fear=.5)
        L_.apply(sp, ex_fear(t, .55, blinks=(6.0,), mouth=.12, breath=1.0), M=L_.seatM, gaze=(-12, 0))
        passengers(ctx, t, target=face_w(L_), exclude=('lina', 'oldman'), expr=lambda n, tt: ex_stare(tt))
        fo = face_w(O)
        pos = Vector((1.52 - .06 * u, 1.24, 1.25)); cam(ctx, pos, fo.lerp(face_w(L_), .5) + Vector((0, 0, -.06)), 29, t, 3, fstop=5.6, focus=(pos - fo).length, shake=.003)


@shot('S04', 7.84, 9.6, texlimit=2048, **WARMCAR)
class S04:
    """'You're the last one, dear.'"""
    W_ = (7.84, 8.08, 8.32, 8.56, 8.84)

    def setup(s, ctx): board(ctx, ['lina', 'oldman', 'suit3', 'midi', 'flapper', 'dbl_m'], strands=('oldman',))

    def frame(s, ctx, t):
        car = ctx.car; u = t - s.t0; L_ = ctx.chars['lina']; O = ctx.chars['oldman']
        so = sit(O, t, seed=9, lean=2); head_look(so, 60, -7 + 3 * math.sin(u * 2.2)); alive(so, t, 7, .5)
        so['spine_02'] = so.get('spine_02', []) + [('rz', 15)]
        O.apply(so, ex_smile(t, .85, blinks=(8.7,), open_=talk(t, s.W_, .4)), M=O.seatM, gaze=(12, 0))
        sp = sit(L_, t, seed=3, lean=-2); head_look(sp, -32, 3); L_.apply(sp, ex_fear(t, .5, mouth=.1), M=L_.seatM, gaze=(-10, 0))
        passengers(ctx, t, target=face_w(L_), exclude=('lina', 'oldman'), expr=lambda n, tt: ex_stare(tt))
        fo = face_w(O)
        pos = Vector((.80 - .03 * u, 1.17, 1.25)); cam(ctx, pos, fo + Vector((0, 0, -.045)), 40, t, 4, fstop=5.6, focus=(pos - fo).length, shake=.002)


@shot('S05', 9.6, 11.68, passing=True, **WARMCAR)
class S05:
    """'We couldn't arrive until you woke.' - and outside, lanterns begin to slide past the glass"""
    def setup(s, ctx):
        board(ctx, ['lina', 'oldman'], strands=('lina',))
        import snow
        car = ctx.car; ctx.snowfall = snow.Snow((-1.5, car.HW + .1, .2), (3.0, car.HW + 2.4, 2.6), n=1800, wind=(-1.6, .1), size=(.004, .011))

    def frame(s, ctx, t):
        car = ctx.car; u = t - s.t0; L_ = ctx.chars['lina']; O = ctx.chars['oldman']
        car.slide_lights(.8 * max(0, 14.6 - t) ** 2)
        k = smooth((u - .45) / .7)
        sp = sit(L_, t, seed=3, lean=-1); head_look(sp, -30 + 98 * k, 3 - 5 * k); alive(sp, t, 4, .7, fear=.4)
        sp['spine_02'] = sp.get('spine_02', []) + [('rz', 16 * k)]
        L_.apply(sp, ex_awe(t, .8, blinks=(10.05,), mouth=.2), M=L_.seatM, gaze=(-10 + 26 * k, 2))
        so = sit(O, t, seed=9, lean=2); head_look(so, 60 - 50 * smooth((u - 1.0) / .8), 3); O.apply(so, ex_smile(t, .7, open_=talk(t, (9.6, 9.76, 10.04, 10.4, 10.72, 10.88), .35)), M=O.seatM)
        fc = face_w(L_)
        pos = Vector((1.0 - .1 * u, car.HW + .95, 1.3)); cam(ctx, pos, fc + Vector((.1, 0, -.03)), 46, t, 5, fstop=5.6, focus=(pos - fc).length, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


def train_dx(t, stop=14.6, a=1.6): return -.5 * a * max(0.0, stop - t) ** 2


def waiting_crowd(ctx, t, names, look=None, pos=None, expr=None):
    sn = ctx.snow
    for i, n in enumerate(names):
        c = ctx.chars[n]; x, dy = (pos or WAIT)[n] if n != 'mother' else MOTHER
        M = face(x, sn.PLAT_Y0 + dy, sn.PLAT_Z, -90 + (8 * math.sin(i * 2.3)))
        standing(c, t, M, seed=i * 4 + 2, look=look(n, M) if look else None, expr=expr(n, t) if expr else None, k=.8)


@shot('S06', 11.68, 14.92, texlimit=2048, snowbox=((-12, 1.2, -.3), (10, 8.5, 5.5)), flakes=6500, cars_after=2, **NIGHT)
class S06:
    """the train slides into a station with no name: lanterns, snow, and pale figures waiting along the platform"""
    NEAR = dict(w_suit=(-6.4, 1.55), w_boy=(-4.7, 2.5), w_knee=(-3.2, 1.75))

    def setup(s, ctx): make_chars(ctx, list(WAIT) + ['mother'], far=('w_din', 'w_cami', 'w_dbl', 'w_fsuit', 'w_tier', 'father', 'husband', 'grandma'))

    def frame(s, ctx, t):
        car = ctx.car; sn = ctx.snow; u = t - s.t0
        dx = train_dx(t); car.move(dx); sn.flicker(t)
        door = Vector((-.875 + dx, car.HW, 1.4))
        pos_ = dict(WAIT); pos_.update(s.NEAR)
        waiting_crowd(ctx, t, list(WAIT) + ['mother'], look=lambda n, M: door, pos=pos_)
        pos = Vector((-9.4 + .5 * u, sn.PLAT_Y0 + 1.28, sn.PLAT_Z + 1.32)); cam(ctx, pos, Vector((3.0, sn.PLAT_Y0 + 1.75, sn.PLAT_Z + 2.05)), 27, t, 6, fstop=8, focus=8.0, shake=.004)
        ctx.snowfall.update(t, ctx.cam)


@shot('S08', 14.92, 17.36, texlimit=2048, snowbox=((-6, 1.2, -.3), (12, 8.5, 5.5)), flakes=6000, **NIGHT)
class S08:
    """the doors open - and someone is waiting for every passenger"""
    def setup(s, ctx):
        make_chars(ctx, ['oldman', 'wife', 'girl', 'grandma', 'm_eleg', 'f_dbl', 'husband', 'bowtie', 'father', 'dinner', 'w_tier', 'suit3', 'w_fsuit', 'w_din', 'w_cami', 'w_suit', 'w_knee', 'w_dbl', 'w_boy'],
                   far=('dinner', 'w_tier', 'suit3', 'w_fsuit', 'w_din', 'w_cami', 'w_suit', 'w_knee', 'w_dbl', 'w_boy'))
        O = ctx.chars['oldman']; s.M0 = face(-.875, .95, 0, 90); O.M = s.M0
        s.walk = Walker(O, [.5, .56, .5, .28], start_side='r', t0=15.25, step_T=.5, direction=(0, -1), stance=.1)

    def frame(s, ctx, t):
        car = ctx.car; sn = ctx.snow; u = t - s.t0; C = ctx.chars; z = sn.PLAT_Z; y0 = sn.PLAT_Y0
        car.move(0.0); sn.flicker(t)
        car.set_doors(car.OBJ['doors_a'], smooth((t - 14.8) / .75), sd=1); car.set_doors(car.OBJ['doors_b'], smooth((t - 14.9) / .75), sd=1)
        # the old man steps down to his wife; her hands come up to meet his
        O = C['oldman']; Wf = C['wife']; Mw = face(WAIT['wife'][0], y0 + WAIT['wife'][1], z, -90)
        sp = s.walk.pose(t, {}, arm_swing=.6 * (1 - smooth((t - 16.3) / .5)))
        sw = stand(Wf, t, arms=False, seed=3, sway=0); plant_feet(Wf, sw); Wf.M = Mw
        reach = smooth((t - 16.3) / .7)
        # their hands meet half way between them: his underneath, hers resting on top
        O.h.pose(sp); pO = O.c2w(O.h.bone_pos('pelvis'), s.M0); base_o = {sd: O.h.bone_pos('hand_' + sd).copy() for sd in 'lr'}
        rel = stand(Wf, t, seed=3, sway=0); Wf.h.pose(rel); pW = Wf.c2w(Wf.h.bone_pos('pelvis'), Mw); base_w = {sd: Wf.h.bone_pos('hand_' + sd).copy() for sd in 'lr'}
        mid = (pO + pW) / 2; mid.z = z + 1.0; d = (pW - pO); d.z = 0; d.normalize()
        for c, spc, M, sgn, dz, base in ((O, sp, s.M0, -1, -.024, base_o), (Wf, sw, Mw, 1, .024, base_w)):
            lat = M.to_3x3() @ Vector((1, 0, 0))
            for sd, sg in (('l', 1), ('r', -1)):
                tgt = c.w2c(mid + d * (sgn * .1) + lat * (sg * .1) + Vector((0, 0, dz)), M)
                arm_ik(c.h, spc, sd, lerp(base[sd], tgt, reach), pole=(sg * .9, .5, -.7)); fingers(spc, sd, 26)
                if reach > .5: spc['hand_' + sd] = [('aim', (-sg * .18, -1, .05))]
        look_at(O, sp, face_pt(Wf, Mw), k=.9); alive(sp, t, 5, .4)
        O.apply(sp, ex_smile(t, .95, blinks=(15.6,), sad=.5), M=s.M0)
        look_at(Wf, sw, face_pt(O, s.M0) + Vector((0, 1.2 * smooth((t - 15.25) / 2.0), 0)), k=.9)
        Wf.apply(sw, ex_smile(t, .9, sad=.7), M=Mw)
        # the others, already found
        def P(n, back): x, dy = WAIT[n]; return face(x, y0 + dy - back, z, 90), face(x, y0 + dy, z, -90)
        Ma, Mb = P('grandma', .62); pair_hands(C['girl'], C['grandma'], t, Ma, Mb, zh=.66, seed=1, bend_b=38, ea=ex_smile(t, 1.0, open_=.15))
        standing(C['m_eleg'], t, face(WAIT['grandma'][0] + .75, y0 + WAIT['grandma'][1] - .75, z, 120), seed=8, look=face_pt(C['grandma'], Mb), expr=ex_smile(t, .7, sad=.4))
        Ma, Mb = P('husband', .78); pair_arms(C['husband'], C['f_dbl'], t, Mb, Ma, seed=2)
        Ma, Mb = P('father', .9); pair_hands(C['bowtie'], C['father'], t, Ma, Mb, zh=1.0, seed=3)
        Ma, Mb = P('w_tier', .88); pair_hands(C['dinner'], C['w_tier'], t, Ma, Mb, zh=1.12, seed=4)
        Ma, Mb = P('w_fsuit', .8); pair_arms(C['suit3'], C['w_fsuit'], t, Ma, Mb, seed=5)
        doorb = Vector((car.L + .875, car.HW, 1.4))
        waiting_crowd(ctx, t, ['w_din', 'w_cami', 'w_suit', 'w_knee', 'w_dbl', 'w_boy'], look=lambda n, M: doorb, expr=lambda n, tt: ex_smile(tt, .35))
        pos = Vector((-3.75 + .3 * u, y0 + 2.25 - .05 * u, z + 1.46)); cam(ctx, pos, Vector((1.0, y0 + .98, z + 1.3)), 25, t, 8, fstop=8, focus=3.6, shake=.004)
        ctx.snowfall.update(t, ctx.cam)


def lina_door(L_, t, M, look, k_awe=1.0, blinks=(), reach=0.0, reach_pt=None):
    L_.M = M
    sp = stand(L_, t, seed=2, sway=.4, arms=reach <= 0); plant_feet(L_, sp, stance=.1)
    if reach > 0:
        base = stand(L_, t, seed=2, sway=.4); L_.h.pose(base); cur_l = L_.h.bone_pos('hand_l').copy(); cur_r = L_.h.bone_pos('hand_r').copy()
        for sd, cur, rr in (('l', cur_l, 0.0), ('r', cur_r, reach)):
            sg = 1 if sd == 'l' else -1
            if rr > 0 and reach_pt is not None:
                arm_ik(L_.h, sp, sd, lerp(cur, L_.w2c(reach_pt, M), smooth(rr)), pole=(sg * .6, .4, -1)); sp['hand_' + sd] = [('aim', (0, -.6, .8))]; fingers(sp, sd, 8)
            else:
                arm_ik(L_.h, sp, sd, cur, pole=(sg * .6, .4, -1)); fingers(sp, sd, 30)
    look_at(L_, sp, look, k=.95); alive(sp, t, 6, .6, fear=.3)
    L_.apply(sp, ex_awe(t, k_awe, blinks=blinks, mouth=.2), M=M)
    return sp


def mother_pose(Mo, t, M, look, shake=0.0, smile=.8, blinks=(), speak=0.0):
    Mo.M = M
    sp = stand(Mo, t, arms=False, seed=5, sway=.35); plant_feet(Mo, sp)
    Mo.h.pose(sp); pel = Mo.h.bone_pos('pelvis')
    for sd, sg in (('l', 1), ('r', -1)):                                    # hands folded in front of her, one over the other
        arm_ik(Mo.h, sp, sd, pel + np.array([sg * .045, -.2, .1 + (.03 if sd == 'l' else 0)]), pole=(sg * 1, .3, -.5)); sp['hand_' + sd] = [('aim', (-sg * .8, -.45, -.2))]; fingers(sp, sd, 32)
    yaw, pitch = look_at(Mo, sp, look, k=.95)
    if shake: sp['head'] = sp.get('head', []) + [('rz', shake)]
    alive(sp, t, 9, .4)
    Mo.apply(sp, ex_smile(t, smile, blinks=blinks, sad=.9, open_=speak), M=M)
    return sp


def door_glow(ctx, power=70.0):
    """the open carriage door, as a soft warm light on whoever stands in front of it (for shots that leave the train unbuilt)"""
    Lg = world.light('AREA', (-.875, 1.75, 1.7), (MOTHER[0], ctx.snow.PLAT_Y0 + MOTHER[1], 1.45), power, '#FFC58A', 1.3, 'doorglow'); return Lg


def old_couple(ctx, t, t0, y_start=2.8):
    """the old man and his wife walking away together down the lantern path"""
    sn = ctx.snow; C = ctx.chars
    for n, dx, side in (('oldman', -.3, 'l'), ('wife', .3, 'r')):
        c = C[n]
        if not hasattr(c, 'pathwalk'):
            y = sn.PLAT_Y1 + y_start; x = sn.path_x(y) + dx; c.pathM = face(x, y, sn.hgt(x, y) - .035, 90); c.M = c.pathM
            c.pathwalk = Walker(c, [.44] * 14, start_side=side, t0=t0, step_T=.62, direction=(0, -1), stance=.09)
        sp = c.pathwalk.pose(t, {}, arm_swing=.5); alive(sp, t, 11, .3)
        c.apply(sp, ex_neutral(t), M=c.pathM)


@shot('S09', 17.36, 18.48, snowbox=((-4, 1.3, -.3), (3, 6, 4)), flakes=3800, trees=120, sil=False, **NIGHT)
class S09:
    """'For Lina...' - she comes to the open door and looks out"""
    def setup(s, ctx): make_chars(ctx, ['lina'], strands=('lina',))

    def frame(s, ctx, t):
        car = ctx.car; sn = ctx.snow; u = t - s.t0; L_ = ctx.chars['lina']
        car.move(0.0); sn.flicker(t); car.set_doors(car.OBJ['doors_a'], 1.0, sd=1)
        M = face(-.875, 1.02, 0, 90)
        k = smooth((u - .25) / .5)
        look = Vector((1.6 - 2.5 * k, sn.PLAT_Y0 + 3.4, 1.45))
        lina_door(L_, t, M, look, k_awe=.5 + .5 * k, blinks=(17.62,))
        fc = face_w(L_)
        pos = Vector((-.62 - .03 * u, sn.PLAT_Y0 + 2.3 - .3 * u, 1.42)); cam(ctx, pos, fc + Vector((0, 0, -.2)), 44, t, 9, fstop=5.6, focus=(pos - fc).length, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


@shot('S10', 18.48, 19.56, train=False, snowbox=((-5, 2.0, -.6), (4, 22, 5)), flakes=7000, **NIGHT)
class S10:
    """'...her mother.' - alone under a lantern, where the path goes off into the trees"""
    def setup(s, ctx):
        make_chars(ctx, ['mother', 'oldman', 'wife'], strands=('mother',)); door_glow(ctx)

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0; Mo = ctx.chars['mother']; sn.flicker(t)
        M = face(MOTHER[0], sn.PLAT_Y0 + MOTHER[1], sn.PLAT_Z, -90)
        pos = Vector((-.86, 1.75 + .32 * u, 1.5))
        mother_pose(Mo, t, M, pos, smile=.35 + .5 * smooth(u / .8), blinks=(18.95,))
        old_couple(ctx, t, 17.0, y_start=6.5)
        cam(ctx, pos, face_pt(Mo, M) + Vector((.1, 0, -.42)), 52, t, 10, fstop=5.6, focus=(pos - M.translation).length, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


@shot('S11', 19.56, 20.88, train=False, snowbox=((-4, 2.5, -.3), (3, 14, 4)), flakes=5000, trees=200, **NIGHT)
class S11:
    """'Not yet, my love.' - she shakes her head, and smiles"""
    def setup(s, ctx):
        make_chars(ctx, ['mother'], strands=('mother',)); door_glow(ctx)

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0; Mo = ctx.chars['mother']; sn.flicker(t)
        M = face(MOTHER[0], sn.PLAT_Y0 + MOTHER[1], sn.PLAT_Z, -90)
        door = Vector((-.875, 1.2, 1.52))
        sh = 9.5 * math.sin((u - .1) * 2 * math.pi / .82) * smooth(u / .25) * (1 - smooth((u - 1.0) / .3))
        mother_pose(Mo, t, M, door, shake=sh, smile=.62, blinks=(20.55,), speak=talk(t, (19.56, 19.76, 20.0, 20.32), .16))
        fc = face_w(Mo)
        pos = Vector((-.52, sn.PLAT_Y0 + MOTHER[1] - 1.22 + .05 * u, 1.5)); cam(ctx, pos, fc + Vector((0, 0, -.04)), 66, t, 11, fstop=5.6, focus=(pos - fc).length, shake=.002)
        ctx.snowfall.update(t, ctx.cam)


@shot('S12', 20.88, 22.32, snowbox=((-4, 1.5, -.3), (3, 14, 4)), flakes=5000, trees=200, cars_before=0, cars_after=0, sil=False, **NIGHT)
class S12:
    """'This isn't your stop.' - the doors close between them"""
    def setup(s, ctx): make_chars(ctx, ['lina', 'mother'], strands=('lina',))

    def frame(s, ctx, t):
        car = ctx.car; sn = ctx.snow; u = t - s.t0; L_ = ctx.chars['lina']; Mo = ctx.chars['mother']
        car.move(0.0); sn.flicker(t)
        dk = 1 - smooth((t - 21.05) / 1.05); car.set_doors(car.OBJ['doors_a'], dk, sd=1)
        Mm = face(MOTHER[0], sn.PLAT_Y0 + MOTHER[1], sn.PLAT_Z, -90)
        Ml = face(-.92, .8, 0, 90)
        mother_pose(Mo, t, Mm, Vector((-.8, 1.0, 1.5)), smile=.8, speak=talk(t, (20.88, 21.04, 21.28, 21.64), .28))
        lina_door(L_, t, Ml, face_pt(Mo, Mm), k_awe=.9, reach=smooth((u - .2) / .7), reach_pt=Vector((-.76, 1.2, 1.36)))
        pos = Vector((-.2 - .04 * u, -.95 + .12 * u, 1.6)); cam(ctx, pos, Vector((-.78, 4.6, 1.3)), 34, t, 12, fstop=5.6, focus=4.8, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


def lying(c, t, M, eyes=1.0, gasp=0.0, seed=0):
    """on her back in the snow"""
    h = c.h; sp = {}
    for sd, sg, ua, la in (('l', 1, (.75, .02, -.62), (.28, -.1, -.95)), ('r', -1, (.5, .0, -.86), (.62, -.16, .78))):
        sp['upperarm_' + sd] = [('aim', (sg * ua[0], ua[1], ua[2]))]; sp['lowerarm_' + sd] = [('aim', (sg * la[0], la[1], la[2]))]; fingers(sp, sd, 30 if sd == 'l' else 18)
    a = rest_ankle(h, 'r').copy(); a[0] -= .1; a[1] -= .1; a[2] += .2; leg_ik(h, sp, 'r', a, pole=(-.4, -1, .2), foot_yaw=-25)
    a = rest_ankle(h, 'l').copy(); a[0] += .06; leg_ik(h, sp, 'l', a, pole=(.3, -1, .1), foot_yaw=22)
    head_look(sp, -9 + 3 * gasp, -4 * gasp); breathe(sp, t, .5 + .5 * gasp, 1.0 + 1.6 * gasp, seed)
    ex = {'eye-left-closure': eyes, 'eye-right-closure': eyes, 'mouth-open': .08 + .3 * gasp * (.6 + .4 * math.sin(t * 9)), 'eyebrows-left-inner-up': .7 * gasp, 'eyebrows-right-inner-up': .7 * gasp,
          'eye-left-opened-up': .5 * gasp * (1 - eyes), 'eye-right-opened-up': .5 * gasp * (1 - eyes)}
    c.apply(sp, ex, M=M)


LIE = (0.0, 2.35)


def lieM(sn): return T(LIE[0], LIE[1], sn.GROUND + .085) @ Rx(-90)


@shot('S13', 22.32, 24.16, set='wreck', exposure=1.35, mist=(8, 90), fog=(.02, .03, .05), glow=.8, glow_thr=1.0, snowbox=((-1.6, 1.6, -1.7), (1.6, 5.0, .6)), flakes=1500, flake_size=(.004, .01))
class S13:
    """Lina wakes in the snow"""
    def setup(s, ctx):
        make_chars(ctx, ['lina'], strands=('lina',)); sn = ctx.snow
        s.red = world.light('AREA', (-3.2, 3.2, sn.GROUND + 1.6), (0, 3.6, sn.GROUND), 900, '#FF3020', 1.5, 'cu_red')
        s.blue = world.light('AREA', (-2.6, 5.2, sn.GROUND + 1.8), (0, 3.6, sn.GROUND), 900, '#3060FF', 1.5, 'cu_blue')
        s.torch = world.light('SPOT', (2.8, 1.0, sn.GROUND + 1.5), (0, 3.9, sn.GROUND), 0, '#FFF4E0', .05, 'cu_torch'); s.torch.data.spot_size = math.radians(16); s.torch.data.spot_blend = .35

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0; L_ = ctx.chars['lina']
        ph = (t * 2.2) % 1.0; s.red.data.energy = 900 * (1.0 if ph < .25 else .03); s.blue.data.energy = 900 * (1.0 if .5 <= ph < .75 else .03); sn.strobe(t)
        op = smooth((u - .42) / .12); lying(L_, t, lieM(sn), eyes=1 - op, gasp=op * (1 - .4 * smooth((u - 1.0) / .8)))
        k = smooth((u - 1.05) / .7); tx = -2.4 + 2.5 * k
        s.torch.data.energy = 5200 * smooth((u - .95) / .25)
        d = (Vector((tx, LIE[1] + 1.52, sn.GROUND + .1)) - s.torch.location).normalized(); s.torch.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        z = sn.GROUND + 1.62 - .16 * smooth(u / 1.84)
        ctx.cam.matrix_world = T(LIE[0] + .02, LIE[1] + 1.24, z) @ Rz(-4 + 1.5 * u); ctx.cam.data.type = 'PERSP'; ctx.cam.data.lens = 36
        ctx.cam.data.dof.use_dof = True; ctx.cam.data.dof.focus_distance = z - sn.GROUND - .16; ctx.cam.data.dof.aperture_fstop = 5.6
        ctx.snowfall.update(t, ctx.cam)


@shot('S14', 24.16, 27.12, set='wreck', exposure=1.2, mist=(8, 90), fog=(.02, .03, .05), glow=1.0, glow_thr=1.0, snowbox=((-9, 0, -1.6), (4, 7, 3.5)), flakes=5200)
class S14:
    """a rescuer's light finds her: 'This one's breathing!'"""
    def setup(s, ctx):
        make_chars(ctx, ['lina', 'rescuer'], strands=('lina',)); sn = ctx.snow
        s.torch = world.light('SPOT', (0, 0, 0), (0, 0, -1), 420, '#FFF4E0', .03, 'torch'); s.torch.data.spot_size = math.radians(40); s.torch.data.spot_blend = .5
        s.lens = uvsphere(.03, mat('torchlens', '#FFFFFF', .2, emit=26.0, emitc='#FFF1D8'), T(0, 0, 0), sc=(1, 1, .3), u=14, v=8, name='torchlens')
        s.body = cyl(.021, .17, mat('torchbody', '#1A1A1C', .4, metal=.6), T(0, 0, 0), seg=12)
        s.far = [world.light('POINT', (x, y, sn.GROUND + 1.3), (0, 0, 0), 160, '#FFF4E0', .05, 'fartorch') for x, y in ((-13, 6.5), (-20, 4.0), (-8.5, 9.5))]
        for Lf in s.far: Lf.visible_camera = True
        s.bounce = world.light('AREA', (.75, LIE[1] + 1.0, sn.GROUND + .2), (-.8, LIE[1] + 1.2, sn.GROUND + 1.15), 9, '#E8EEFF', .9, 'snowbounce')

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0; L_ = ctx.chars['lina']; R_ = ctx.chars['rescuer']; sn.strobe(t)
        lying(L_, t, lieM(sn), eyes=.0, gasp=.55 + .2 * math.sin(t * 5))
        Mr = face(-.86, LIE[1] + 1.18, sn.GROUND - .02, 0); R_.M = Mr
        turn = smooth((t - 25.35) / .32)
        sp = {}; breathe(sp, t, .5, 1.6, 3)
        sp['spine_01'] = [('rx', 20 - 8 * turn), ('rz', -9 * turn)]; sp['spine_02'] = [('rx', 12 - 6 * turn), ('rz', -9 * turn)]
        plant_feet(R_, sp, stance=.2, pelvis_move=(0, .1, -.5))
        R_.h.pose(sp); pel = R_.h.bone_pos('pelvis')
        chest = R_.w2c(Vector((LIE[0] - .18, LIE[1] + 1.22, sn.GROUND + .34)), Mr)
        arm_ik(R_.h, sp, 'l', chest, pole=(.8, .3, -.4)); sp['hand_l'] = [('aim', (.1, -.8, -.6))]; fingers(sp, 'l', 14)
        hold = pel + np.array([-.3, -.3, .26]); arm_ik(R_.h, sp, 'r', hold, pole=(-.9, .3, -.5)); fingers(sp, 'r', 62, thumb=30)
        head_look(sp, -40 * turn, 22 - 32 * turn); alive(sp, t, 5, .5)
        R_.apply(sp, {'mouth-open': .75 * turn * (.75 + .25 * math.sin(t * 13)), 'eyebrows-left-up': .5 * turn, 'eyebrows-right-up': .5 * turn, 'eye-left-opened-up': .3, 'eye-right-opened-up': .3, 'neck-platysma': .5 * turn}, M=Mr)
        hw = R_.c2w(R_.h.bone_pos('hand_r'), Mr)
        aim0 = Vector((LIE[0], LIE[1] + 1.5, sn.GROUND + .15)); cpos = Vector((1.55 - .12 * u, LIE[1] + .78, sn.GROUND + .34))
        aim = aim0.lerp(cpos + Vector((.0, .12, .08)), math.exp(-((t - 25.42) / .15) ** 2))
        d = (aim - hw).normalized(); q = d.to_track_quat('-Z', 'Y'); tip = hw + d * .12
        s.torch.matrix_world = Matrix.Translation(tip) @ q.to_matrix().to_4x4(); s.lens.matrix_world = Matrix.Translation(tip) @ q.to_matrix().to_4x4()
        s.body.matrix_world = Matrix.Translation(hw + d * .03) @ q.to_matrix().to_4x4()
        for i, Lf in enumerate(s.far): Lf.data.energy = 160 * (1 + .4 * math.sin(t * 3 + i * 2))
        fr = R_.c2w(R_.h.bone_pos('head'), Mr)
        cam(ctx, cpos, fr.lerp(Vector((LIE[0], LIE[1] + 1.5, sn.GROUND + .2)), .42), 30, t, 14, fstop=5.6, focus=(cpos - fr).length * .8, shake=.006)
        ctx.snowfall.update(t, ctx.cam)


@shot('S15', 27.12, 28.92, set='wreck', exposure=.85, mist=(14, 110), fog=(.02, .03, .05), glow=1.0, glow_thr=1.0, snowbox=((-16, -6, -1.6), (26, 14, 10)), flakes=9000, flake_size=(.008, .022), moon=.8)
class S15:
    """forty-three boarded: the eleven-forty, off the rails and dark in the snow"""
    def setup(s, ctx):
        make_chars(ctx, ['lina', 'rescuer']); sn = ctx.snow
        s.far = [world.light('POINT', (x, y, sn.GROUND + 1.3), (0, 0, 0), 420, '#FFF4E0', .06, 'fartorch') for x, y in ((-.9, 3.4), (-13, 6.5), (-20, 4.0), (-8.5, 9.5), (6, 7.5), (14, 6))]
        for Lf in s.far: Lf.visible_camera = True

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0; sn.strobe(t)
        lying(ctx.chars['lina'], t, lieM(sn), eyes=0.0, gasp=.4)
        Mr = face(-.86, LIE[1] + 1.18, sn.GROUND - .02, 0); R_ = ctx.chars['rescuer']
        sp = {}; sp['spine_01'] = [('rx', 20)]; sp['spine_02'] = [('rx', 12)]; plant_feet(R_, sp, stance=.2, pelvis_move=(0, .1, -.5)); R_.apply(sp, {}, M=Mr)
        for i, Lf in enumerate(s.far): Lf.data.energy = 420 * (1 + .4 * math.sin(t * 3 + i * 2))
        pos = Vector((24.5 - .6 * u, 9.5, sn.GROUND + 7.4 + .3 * u)); cam(ctx, pos, Vector((-9.0, .6, sn.GROUND + .3)), 24, t, 15, fstop=8, focus=24.0, shake=.004)
        ctx.snowfall.update(t, ctx.cam)


def die_out(t, t0, t1, order_x=(-34, 38)):
    """lanterns going dark one after another, the far ones first"""
    def f(Lg):
        x = Lg.location.x
        far = max(0.0, min(1.0, (x - order_x[0]) / (order_x[1] - order_x[0])))
        if Lg['grp'] == 'path': far = 1.0
        td = t1 - (t1 - t0) * far + .12 * math.sin(Lg['seed'] * 12.9898)
        return (1 - smooth((t - td) / .16)) * (1.0 if t < td - .25 else (.55 + .45 * math.sin(t * 43 + Lg['seed'])))
    return f


def panes_follow(sn):
    """lantern glass glows only as bright as its flame"""
    ks = [Lg.get('k', 1.0) for Lg in sn.OBJ.get('lanterns', [])]
    for em in sn.OBJ.get('panes', []): em.inputs['Strength'].default_value = 2.6 * (sum(ks) / max(1, len(ks)))


@shot('S16', 28.92, 30.64, train=False, snowbox=((-12, 1.2, -.3), (10, 8.5, 5.5)), flakes=6500, **NIGHT)
class S16:
    """only one came home: the platform empty, the lanterns going out one by one"""
    def setup(s, ctx):
        sn = ctx.snow; s.em = []
        for Lg in sn.OBJ['lanterns']:
            p = Lg.location
            o = uvsphere(.085, mat('lflame%d' % Lg['seed'], '#FFE2B0', .3, emit=9.0, emitc='#FFB25E'), T(p.x, p.y, p.z), u=10, v=6, name='lflame'); s.em.append((o, Lg))
        for em in sn.OBJ.get('panes', []): em.inputs['Strength'].default_value = 0.0

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0
        f = die_out(t, 29.05, 30.35); sn.flicker(t, out=dict(plat=f, canopy=f, path=f, mother=f, sign=lambda Lg: 1.0))
        for o, Lg in s.em: o.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9.0 * Lg.get('k', 1.0)
        dim = 1 - smooth((t - 29.5) / .7)
        for nm, base in (('winglow', 3.2), ('curtain', .9), ('bulb', 28.0)):
            mt = bpy.data.materials.get(nm)
            if mt: mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = base * dim
        for o in bpy.data.objects:
            if o.name.startswith('stwin_light'): o.data.energy = 26 * dim
        pos = Vector((-8.9 + .35 * u, sn.PLAT_Y0 + 1.28, sn.PLAT_Z + 1.32)); cam(ctx, pos, Vector((3.0, sn.PLAT_Y0 + 1.75, sn.PLAT_Z + 2.05)), 27, t, 6, fstop=8, focus=8.0, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


def last_light(ctx, t, level=1.0):
    """every lantern dark but the one beside the name board"""
    sn = ctx.snow; sn.flicker(t, out=dict(plat=lambda L: 0.0, canopy=lambda L: 0.0, path=lambda L: 0.0, mother=lambda L: 0.0, sign=lambda L: level))
    for nm in ('winglow', 'curtain', 'bulb'):
        mt = bpy.data.materials.get(nm)
        if mt: mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.0
    for o in bpy.data.objects:
        if o.name.startswith('stwin_light'): o.data.energy = 0.0


def one_pane(sn):
    """glass: dark everywhere except the sign lantern (which gets its own emissive flame)"""
    for em in sn.OBJ.get('panes', []): em.inputs['Strength'].default_value = 0.0
    Lg = next(l for l in sn.OBJ['lanterns'] if l['grp'] == 'sign'); p = Lg.location
    return uvsphere(.07, mat('signflame', '#FFE2B0', .3, emit=16.0, emitc='#FFB25E'), T(p.x, p.y, p.z), u=10, v=6, name='signflame'), Lg


@shot('S17', 30.64, 33.68, train=False, exposure=1.25, mist=(12, 130), fog=(.012, .02, .04), glow=.9, glow_thr=1.0, set='station', snowbox=((-4, 1.5, -.3), (5, 9, 6)), flakes=6000, trees=260, moon=.9)
class S17:
    """the name board - blank - and one last lantern"""
    def setup(s, ctx): s.flame, s.Lg = one_pane(ctx.snow)

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0
        gut = .8 + .2 * math.sin(t * 17) * math.sin(t * 5.3)
        last_light(ctx, t, gut); s.flame.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 16.0 * gut
        piv = sn.OBJ['sign_pivot']; ang = 2.4 * math.sin(t * 1.9) + .8 * math.sin(t * 3.3 + 1)
        sn.OBJ['sign'].matrix_world = T(piv.x, piv.y, piv.z) @ Rx(ang) @ T(-piv.x, -piv.y, -piv.z) @ T(piv.x, piv.y, piv.z)
        sp_ = sn.OBJ['sign_pos']
        pos = Vector((sp_.x - 3.0 + .3 * u, sp_.y - 2.9 + .12 * u, sn.PLAT_Z + 1.4)); cam(ctx, pos, sp_ + Vector((0, -.42, -.12)), 33, t, 17, fstop=5.6, focus=(pos - sp_).length, shake=.003)
        ctx.snowfall.update(t, ctx.cam)


@shot('S18', 33.68, 35.04, set='car', exposure=.3, glow=.7, glow_thr=1.0)
class S18:
    """stay in your seat: the carriage empty, its lamps dying toward you"""
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        car = ctx.car; u = t - s.t0
        Ls = [l for l in car.OBJ['lights'] if l.name.startswith('car_light')]
        lev = []
        for l in Ls:
            x = l.location.x; td = 34.75 - .95 * (x / car.L)
            k = (1 - smooth((t - td) / .1)) * (1.0 if t < td - .2 else .6 + .4 * math.sin(t * 47 + x)); l.data.energy = l['base'] * k; lev.append(k)
        g = sum(lev) / len(lev)
        for key, base in (('carlamp', 9.0), ('carsconce', 5.0)):
            mt = bpy.data.materials.get(key)
            if mt: mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = base * g
        for l in car.OBJ['lights']:
            if l.name.startswith('vest_light'): l.data.energy = l['base'] * g
        pos = Vector((.95 + .3 * u, .0, 1.5)); cam(ctx, pos, Vector((car.L * .5, 0, .62)), 19, t, 1, fstop=8, focus=4.5, shake=.003)


@shot('S19', 35.04, 38.88, train=False, exposure=1.3, mist=(18, 150), fog=(.012, .02, .04), glow=.9, glow_thr=1.0, set='station', snowbox=((-20, -5, -1.5), (14, 9, 7)), flakes=9000, moon=1.0)
class S19:
    """the station in the dark, one lantern left burning under the blank sign (title card)"""
    def setup(s, ctx): s.flame, s.Lg = one_pane(ctx.snow)

    def frame(s, ctx, t):
        sn = ctx.snow; u = t - s.t0
        gut = .85 + .15 * math.sin(t * 17) * math.sin(t * 5.3)
        last_light(ctx, t, gut * 2.2); s.flame.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 22.0 * gut
        pos = Vector((-17.5 - .5 * u, -.1, sn.RAIL_Z + 1.55 + .08 * u)); cam(ctx, pos, Vector((8.0, 1.5, 1.1)), 26, t, 19, fstop=8, focus=18.0, shake=.002)
        ctx.snowfall.update(t, ctx.cam)


