"""THE 3AM RULES - Ep 1 'Never open the door'. Shots on the final clock (timeline.T). Old horror shots are reused through Remap."""
import math, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, T, Rz, Rx, Ry, S, frame_from
import world, cabin, timeline as TL
import shots_old as O
from shots_old import daniel_at, phone, phone_state, move_phone, face_w, eyes_w, NIGHT_FOG
from cast_h import (daniel, person, stand, plant_feet, ex_fear, ex_neutral, ex_uncanny, ex_creature, Walker, hold_phone)
from rig import arm_ik, fingers, head_look, look_at, breathe, blink, keys, smooth, ease, noise1, lerp
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
STRIKES = []          # (final time, power) - also read by the sound design
W = TL.at; WE = TL.end


def lerp3(a, b, u): return Vector(a).lerp(Vector(b), u)


class Shot:
    def __init__(s, sid, t0, t1, env='night', door=0.0, fog=None, mist=(60, 200), exposure=0.0, glow=.5, set='cabin'):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.env = env; s.door = door; s.fog = fog or (NIGHT_FOG if env == 'night' else (.62, .67, .72))
        s.mist = mist; s.exposure = exposure; s.glow = glow; s.set = set

    def ltime(s, t): return t

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


class Remap(Shot):
    """plays an old shot with a linear time map  t_old = a_old + (t - a_new) * rate"""
    def __init__(s, sid, t0, t1, old, a_new, a_old, rate=1.0, fake_main=False, **kw):
        o = O.SHOTS[old]; s.o = o; s.a_new = a_new; s.a_old = a_old; s.rate = rate; s.fake_main = fake_main
        kk = dict(env=o.env, door=o.door, fog=o.fog, mist=o.mist, exposure=o.exposure, glow=o.glow); kk.update(kw)
        Shot.__init__(s, sid, t0, t1, **kk)
        SHOTS[sid] = s

    def ltime(s, t): return s.a_old + (t - s.a_new) * s.rate

    def setup(s, ctx):
        ctx.fake_main = s.fake_main
        if hasattr(s.o, 'setup'): s.o.setup(ctx)

    def frame(s, ctx, t): s.o.frame(ctx, s.ltime(t))


def strike(ctx, t, p=1.0):
    ctx.L.strike(t, p)


def rain_box(ctx, lo, hi, n=2600, seed=1):
    ctx.rain = world.Rain(lo, hi, n=n, seed=seed)


def mouth_env(t, words):
    """open/close mouth on syllables of the given (start, end) word spans"""
    v = 0.0
    for a, b in words:
        if a <= t <= b: v = max(v, .55 * abs(math.sin(math.pi * (t - a) / max(.08, (b - a) / max(1, round((b - a) / .18))))))
    return v


# ======================================================================= HOOK: two of him
LIV = Vector((0.0, 2.75, cabin.Z0))     # where the two face each other


def two_daniels(ctx):
    a = daniel_at(ctx, 'daniel'); b = daniel_at(ctx, 'fake')
    Ma = Matrix.Translation(LIV + Vector((-.34, 0, 0))) @ Rz(90)
    Mb = Matrix.Translation(LIV + Vector((.34, 0, 0))) @ Rz(-90)
    return a, b, Ma, Mb


def pose_pair(ctx, t, s, point=0.0, talk=None, look=1.0):
    a, b, Ma, Mb = s.a, s.b, s.Ma, s.Mb
    for c, M, sd, seed in ((a, Ma, 'r', 1), (b, Mb, 'l', 2)):
        c.M = M
        sp = stand(c, t, seed=seed, sway=.4); plant_feet(c, sp, stance=.12)
        if point > 0:
            h = c.h; h.pose(sp)
            other = (b if c is a else a)
            tgt_w = other.bone_w('spine_03') if hasattr(other, 'bone_w') else None
            tgt = c.w2c(tgt_w) if tgt_w is not None else h.bone_pos('head') + np.array([0, -.6, -.2])
            sh = h.bone_pos('upperarm_' + sd)
            relax = sh + np.array([(-1 if sd == 'r' else 1) * .05, -.05, -.55])
            aim = sh + (tgt - sh) / np.linalg.norm(tgt - sh) * .44
            arm_ik(h, sp, sd, lerp(relax, aim, smooth(point)), pole=((-1 if sd == 'r' else 1) * .5, .3, -1))
            fingers(sp, sd, 80 * smooth(point), index=4, thumb=30)
        head_look(sp, 0, -2 * look)
        ex = ex_fear(t, .55 if c is a else 0.0, (s.t0 + .4,)) if c is a else ex_uncanny(t, .15)
        if talk is not None:
            ex = dict(ex); ex['mouth-open'] = ex.get('mouth-open', 0) + talk(t)
        c.apply(sp, ex, M=M, gaze=(0, 1))


def pair_lights(ctx, s):
    s.key = world.light('AREA', LIV + Vector((-2.4, -1.2, 2.3)), LIV + Vector((0, 0, 1.5)), 22, '#7C93D6', 1.6, 'pair_key')
    s.rim = world.light('AREA', LIV + Vector((1.8, 1.4, 2.1)), LIV + Vector((0, 0, 1.5)), 30, '#9DB2E8', .8, 'pair_rim')


@shot('H1', 0.0, 3.50, exposure=.85, mist=(60, 200), glow=.7)
class H1:
    def setup(s, ctx):
        s.a, s.b, s.Ma, s.Mb = two_daniels(ctx); pair_lights(ctx, s); ctx.lamp_level = 0.0
        for tt, p in ((0.05, .55), (1.45, .8), (2.85, .65)): strike(ctx, tt, p); STRIKES.append((tt, p))

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        pose_pair(ctx, t, s)
        u = ease(t / 3.5)
        pos = lerp3(LIV + Vector((0, -1.45, 1.58)), LIV + Vector((0, -1.15, 1.6)), u)
        world.place_camera(ctx.cam, pos, LIV + Vector((0, 0, 1.55)), lens=38, focus=1.3, fstop=3.2, shake=.004, t=t, seed=1)


# ======================================================================= TOWN
@shot('T1', 3.50, 6.25, set='town', exposure=1.0, mist=(25, 260), glow=.9)
class T1:
    def setup(s, ctx):
        rain_box(ctx, (-40, -14, -.2), (-6, 14, 12), n=5200, seed=21)

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((-42, -1.6, 3.6), (-38.5, -1.4, 3.3), u)
        world.place_camera(ctx.cam, pos, (0, 1.0, 2.2), lens=30, fstop=8, focus=20, shake=.01, t=t, seed=31)
        ctx.rain.update(t, pos)


@shot('T2', 6.25, 9.10, exposure=.75, mist=(60, 200))
class T2:
    """old woman slides the bolt on her front door"""
    def setup(s, ctx):
        s.c = person('old_woman', Matrix(), 'old_woman'); ctx.lamp_level = .7
        brass = cabin.MATS.get('brass') or mat('brass2', '#B08A3C', .3, metal=1)
        bx = cabin.DOOR['x'] - .28; s.bz = cabin.Z0 + 1.32
        s.plate = rbox((.14, .03, .06), brass, T(bx + .16, .05, s.bz), bevel=.005)
        s.bolt = rbox((.22, .025, .025), brass, T(bx, .05, s.bz), bevel=.004)
        s.knob = cyl(.012, .05, brass, T(bx, .07, s.bz) @ Rx(90), seg=12)
        s.bx = bx
        s.M = Matrix.Translation((cabin.DOOR['x'] - .05, .5, cabin.Z0)) @ Rz(180)
        s.warm = world.light('AREA', (cabin.DOOR['x'] + .9, 1.4, cabin.Z0 + 2.2), (cabin.DOOR['x'], .4, cabin.Z0 + 1.4), 18, '#FFB878', .6, 'ow_key')

    def frame(s, ctx, t):
        ctx.lamp_level = .7
        c = s.c; c.M = s.M
        slide = smooth((t - 7.55) / .35)
        dx = -.13 + .13 * slide
        for o, ox in ((s.bolt, 0), (s.knob, 0)): o.matrix_world = T(s.bx + dx + ox, .05 + (.02 if o is s.knob else 0), s.bz) @ (Rx(90) if o is s.knob else Matrix())
        sp = stand(c, t, seed=5, sway=.3); plant_feet(c, sp, stance=.1)
        h = c.h; h.pose(sp)
        kw = Vector((s.bx + dx, .1, s.bz))
        arm_ik(h, sp, 'r', c.w2c(kw) + np.array([0, 0, -.02]), pole=(-.6, .3, -1))
        fingers(sp, 'r', 50, thumb=25)
        look_at(c, sp, Vector((cabin.DOOR['x'], -.2, cabin.PEEP_Z)), .8)
        c.apply(sp, ex_fear(t, .75, (6.9, 8.4), mouth=.15, breath=.6), M=s.M, gaze=(0, 2))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0))
        mid = f.lerp(Vector((s.bx, .05, s.bz)), .45)
        pos = mid + Vector((.75, .75 - .1 * u, .08))
        world.place_camera(ctx.cam, pos, mid, lens=32, focus=(pos - mid).length, fstop=4, shake=.005, t=t, seed=32)


@shot('T3', 9.10, 10.10, set='town', exposure=.7, mist=(20, 120))
class T3:
    """father pulls his son back from the window and yanks the curtain shut (seen from the rainy yard)"""
    def setup(s, ctx):
        import town
        Mh = town.OBJ['houses'][3]['M']; s.Mh = Mh
        s.son = person('son', Matrix(), 'son'); s.dad = person('father', Matrix(), 'father')
        s.Ms = Mh @ T(2.55, -2.95, 0) @ Rz(0); s.Md = Mh @ T(2.95, -2.45, 0) @ Rz(-15)
        cm = mat('curtain_t3', '#A8875E', .9, kind='fabric', sss=.2)
        s.cur = rbox((1.0, .02, 1.5), cm, Mh @ T(2.6, -3.25, 1.75), bevel=0)
        rain_box(ctx, (-2, -14, -.2), (8, -6, 7), n=3200, seed=22)

    def frame(s, ctx, t):
        k = smooth((t - 9.45) / .35)
        for c, M, seed in ((s.son, s.Ms, 6), (s.dad, s.Md, 7)):
            c.M = M; sp = stand(c, t, seed=seed); plant_feet(c, sp, stance=.1)
            h = c.h; h.pose(sp)
            if c is s.son:
                head_look(sp, 6 * k, 4 - 8 * k)
                arm_ik(h, sp, 'l', h.bone_pos('head') + np.array([.18, -.28, -.35]), pole=(.6, .3, -1)); fingers(sp, 'l', 40)
                c.apply(sp, ex_fear(t, .5 + .4 * k, (9.3,), mouth=.2), M=M @ T(0, .18 * k, 0), gaze=(0, 4))
            else:
                head_look(sp, 10, 0)
                arm_ik(h, sp, 'r', h.bone_pos('head') + np.array([-.25 + .2 * k, -.45, -.25]), pole=(-.6, .2, -1)); fingers(sp, 'r', 60)
                c.apply(sp, ex_fear(t, .8, (), mouth=.3), M=M, gaze=(-8, 0))
        cw = .05 + .95 * smooth((t - 9.6) / .3)
        s.cur.matrix_world = s.Mh @ T(2.1 + .5 * cw, -3.25, 1.75) @ S(cw, 1, 1)
        win = s.Mh @ Vector((2.6, -3.5, 1.7))
        pos = win + Vector((-.3, -1.7, -.2))
        world.place_camera(ctx.cam, pos, win + Vector((0, 0, -.1)), lens=50, focus=(pos - win).length, fstop=2.8, shake=.006, t=t, seed=33)
        ctx.rain.update(t, pos)


@shot('T4', 10.10, 11.15, set='town', exposure=.8, mist=(15, 100))
class T4:
    """police officer knocking at a dark house; red/blue lights wash over the porch; nobody answers"""
    def setup(s, ctx):
        import town
        hs = town.OBJ['houses'][5]; s.door = Vector(hs['door']); s.cop = person('cop', Matrix(), 'cop')
        s.M = Matrix.Translation(s.door + Vector((-.1, -1.15, 0))) @ Rz(180)
        s.red = world.light('AREA', s.door + Vector((-4, -9, 1.6)), s.door, 0, '#FF1E1E', 1.2, 'cop_red')
        s.blue = world.light('AREA', s.door + Vector((-2.5, -9, 1.6)), s.door, 0, '#2A4BFF', 1.2, 'cop_blue')
        s.fl = world.light('SPOT', s.door + Vector((.25, -1.0, 1.25)), s.door + Vector((0, 0, 1.3)), 60, '#FFF4E0', .03, 'flashlight')
        s.fl.data.spot_size = math.radians(28); s.fl.data.spot_blend = .5
        rain_box(ctx, s.door + Vector((-5, -6, -.2)), s.door + Vector((4, 0, 6)), n=3000, seed=23)

    def frame(s, ctx, t):
        ph = (t * 2.4) % 1.0
        s.red.data.energy = 380 * (1 if ph < .5 else .05); s.blue.data.energy = 650 * (1 if ph >= .5 else .05)
        c = s.cop; c.M = s.M
        sp = stand(c, t, seed=8); plant_feet(c, sp, stance=.13)
        h = c.h; h.pose(sp)
        kn = 0.0
        for k0 in (10.30, 10.62, 10.92): kn = max(kn, math.exp(-((t - k0) / .06) ** 2))
        arm_ik(h, sp, 'r', h.bone_pos('head') + np.array([-.12, -.42 - .08 * kn, -.15]), pole=(-.6, .3, -1)); fingers(sp, 'r', 85)
        arm_ik(h, sp, 'l', h.bone_pos('head') + np.array([.2, -.3, -.4]), pole=(.6, .2, -1)); fingers(sp, 'l', 70)
        head_look(sp, 0, 6)
        c.apply(sp, ex_neutral(t), M=s.M)
        pos = s.door + Vector((.55, -3.4, 1.05))
        world.place_camera(ctx.cam, pos, s.door + Vector((0, 0, 1.35)), lens=40, focus=2.3, fstop=2.8, shake=.006, t=t, seed=34)
        ctx.rain.update(t, pos)


@shot('T5', 11.15, 12.25, set='town', exposure=.75, mist=(20, 120))
class T5:
    """shopkeeper flips OPEN to CLOSED and the store goes dark"""
    def setup(s, ctx):
        import town
        s.town = town; s.c = person('shopkeeper', Matrix(), 'shopkeeper')
        Ms = town.OBJ['shop_M']; s.Ms = Ms
        s.M = Ms @ T(-1.2, -3.5 + .75, 0)
        rain_box(ctx, Ms @ Vector((-4, -10, -.2)), Ms @ Vector((4, -3.6, 5)), n=2600, seed=24)

    def frame(s, ctx, t):
        flip = smooth((t - 11.45) / .3)
        s.town.set_sign(180 * flip)
        off = 1.0 - smooth((t - 11.95) / .06)
        for L in s.town.OBJ['shop_lights']: L.data.energy = L['base'] * off
        c = s.c; c.M = s.M
        sp = stand(c, t, seed=9); plant_feet(c, sp, stance=.12)
        h = c.h; h.pose(sp)
        card = s.town.OBJ['sign'][3]
        arm_ik(h, sp, 'r', c.w2c(card) + np.array([.0, .08, .05]), pole=(-.6, .4, -1)); fingers(sp, 'r', 45, thumb=30)
        look_at(c, sp, s.Ms @ Vector((0, -9, 1.4)), .7)
        c.apply(sp, ex_fear(t, .7, (11.3,), mouth=.2), M=s.M, gaze=(0, 3))
        win = s.town.OBJ['shop_window']
        pos = s.Ms @ Vector((-1.6, -3.5 - 2.6, 1.55))
        world.place_camera(ctx.cam, pos, s.Ms @ Vector((-1.15, -3.0, 1.75)), lens=45, focus=2.8, fstop=2.8, shake=.005, t=t, seed=35)
        ctx.rain.update(t, pos)


# ======================================================================= DANIEL (old shots, re-timed)
Remap('D1', 12.25, 13.75, '01', 12.25, 1.4)                                   # his cabin at the end of the forest road
Remap('D2', 13.75, 15.30, '02', 13.75, 3.9)                                   # at the laptop, the rule is a joke
Remap('D3', 15.30, 17.55, '04', 15.30, 9.25, rate=.72)                        # clock 3:07
Remap('D4', 17.55, 19.20, '05', W('three'), 11.50, rate=(12.56 - 11.50) / (W('knocks') - W('three')))   # three slow knocks
Remap('D5', 19.20, 20.40, '06', 19.20, 13.45)                                 # to the peephole
Remap('D6', 20.40, 26.30, '07', W('lightning'), 18.30, rate=(18.30 - 15.0) / (W('lightning') - 20.40))   # back turned, flash, facing him
Remap('D7', 26.30, 27.40, '09', 26.30, 21.05, rate=.78)                       # same face (the fake: scar on the other side)
Remap('D8', 27.40, 28.25, '10', 27.40, 21.90)                                 # same shirt
Remap('D9', 28.25, 29.25, '11', 28.25, 22.75, rate=.87)                       # same scar
Remap('D10', 29.25, 30.65, '13', 29.25, 24.70)                                # phone lights up on the table
Remap('D11', 30.65, 32.60, '14', 30.65, 26.15, rate=.95)                      # his face in the phone light
Remap('D12', 32.60, 34.30, '15', 32.60, 28.2)                                 # "Don't open the door. He's not me."


# ======================================================================= POLICE CALL
HALLP = Vector(((cabin.HALL['x0'] + cabin.HALL['x1']) / 2, cabin.HALL['y'] + .85, cabin.Z0))


def phone_at_ear(c, sp, side='r'):
    h = c.h; sg = -1 if side == 'r' else 1; h.pose(sp)
    hd = h.bone_pos('head')
    arm_ik(h, sp, side, hd + np.array([sg * .085, -.035, -.02]), pole=(sg * .7, .2, -1))
    sp['hand_' + side] = [('aim', (sg * .1, .15, 1))]
    fingers(sp, side, 55, thumb=25); h.pose(sp)
    w = h.bone_pos('hand_' + side)
    Mp = Matrix.Translation(Vector(w + np.array([sg * .02, -.03, .06]))) @ Rz(90 * -sg) @ Rx(80)
    return c.M @ Matrix.Translation((0, 0, -c.ground)) @ Mp


@shot('P1', 34.30, 37.40, exposure=.8)
class P1:
    def setup(s, ctx):
        s.c = daniel_at(ctx); s.ph = phone(Matrix()); ctx.lamp_level = .8
        s.M = Matrix.Translation(HALLP + Vector((0, -.2, 0))) @ Rz(0)
        s.key = world.light('AREA', HALLP + Vector((-.9, -1.6, 2.1)), HALLP + Vector((0, 0, 1.5)), 45, '#FFBE85', .7, 'p_key')
        s.rim = world.light('AREA', HALLP + Vector((.3, 1.6, 2.0)), HALLP + Vector((0, 0, 1.6)), 25, '#8FA6E0', .5, 'p_rim')

    def frame(s, ctx, t):
        ctx.lamp_level = .8
        c = s.c; c.M = s.M
        sp = stand(c, t, seed=11, sway=.8); plant_feet(c, sp, stance=.12)
        head_look(sp, 8 * noise1(t, 4, .4), 4)
        Mp = phone_at_ear(c, sp, 'r'); move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .6, light=.0)
        c.apply(sp, ex_fear(t, .6, (35.2, 36.6), mouth=.2, breath=1), M=s.M, gaze=(-6 * noise1(t, 2, .6), 0))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + Vector((.3, -2.0 + .5 * u, -.3))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.35)), lens=40, focus=(pos - f).length, fstop=2.4, shake=.008, t=t, seed=41)


@shot('P2', 37.40, 41.25, exposure=.8)
class P2:
    def setup(s, ctx):
        s.c = daniel_at(ctx); s.ph = phone(Matrix()); ctx.lamp_level = .8
        s.M = Matrix.Translation(HALLP + Vector((0, -.2, 0)))
        s.key = world.light('AREA', HALLP + Vector((-.9, -1.6, 2.1)), HALLP + Vector((0, 0, 1.5)), 40, '#FFBE85', .7, 'p_key')
        s.rim = world.light('AREA', HALLP + Vector((.3, 1.6, 2.0)), HALLP + Vector((0, 0, 1.6)), 25, '#8FA6E0', .5, 'p_rim')

    def frame(s, ctx, t):
        ctx.lamp_level = .8
        c = s.c; c.M = s.M
        sp = stand(c, t, seed=11, sway=.3); plant_feet(c, sp, stance=.12)
        freeze = smooth((t - W('inside')) / .25)
        head_look(sp, -14 * freeze, 3)
        Mp = phone_at_ear(c, sp, 'r'); move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .6, light=.0)
        c.apply(sp, ex_fear(t, .75 + .25 * freeze, (38.3,), mouth=.15 + .2 * freeze, breath=1), M=s.M, gaze=(-30 * freeze, -2))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + Vector((.1, -.95 + .4 * u, -.03))
        world.place_camera(ctx.cam, pos, f + Vector((.02, 0, -.04)), lens=55, focus=(pos - f).length, fstop=2.0, shake=.004, t=t, seed=42)


# ======================================================================= MIRROR
@shot('M1', 41.25, 44.35, exposure=.85)
class M1:
    """camera sees Daniel; the mirror sees his double standing in the same spot - and the double keeps smiling"""
    def setup(s, ctx):
        ctx.lamp_level = .8
        x0 = cabin.HALL['x0'] + .02; s.my = cabin.HALL['y'] + 1.1; s.mz = cabin.Z0 + 1.55
        fr = mat('mframe', '#2A1E15', .5, kind='wood', sc=3)
        rbox((.04, .64, .9), fr, T(x0 + .02, s.my, s.mz), bevel=.01)
        mm = bpy.data.materials.new('mirror'); bs = next(n for n in mm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        bs.inputs['Base Color'].default_value = (.9, .9, .9, 1); bs.inputs['Metallic'].default_value = 1.0; bs.inputs['Roughness'].default_value = .03
        rbox((.01, .56, .82), mm, T(x0 + .045, s.my, s.mz), bevel=0)
        s.c = daniel_at(ctx); s.r = daniel(  'reflection', Matrix())
        for o in s.c.h.objs + [st.obj for st in getattr(s.c, 'strands', [])]: o.visible_glossy = False
        for o in s.r.h.objs + [st.obj for st in getattr(s.r, 'strands', [])]: o.visible_camera = bool(os.environ.get('SHOWREF')); o.visible_shadow = False; o.visible_diffuse = False
        if os.environ.get('SHOWREF'):
            for o in s.c.h.objs + [st.obj for st in getattr(s.c, 'strands', [])]: o.hide_render = True
        s.M = Matrix.Translation((x0 + .62, s.my + .05, cabin.Z0)) @ Rz(-90)
        s.key = world.light('AREA', (x0 + .9, s.my - .6, cabin.Z0 + 2.3), (x0 + .5, s.my, cabin.Z0 + 1.5), 18, '#FFC890', .6, 'hall_key')
        s.sconce = world.light('AREA', (x0 + .22, s.my - .55, cabin.Z0 + 1.95), (x0 + .62, s.my + .05, cabin.Z0 + 1.6), 14, '#FFC890', .25, 'sconce')
        rbox((.08, .1, .16), mat('sconce_shade', '#E8D2A8', .8, emit=2.0, emitc='#FFC890'), T(x0 + .05, s.my - .55, cabin.Z0 + 1.95), bevel=.02)

    def frame(s, ctx, t):
        ctx.lamp_level = .8
        stop = smooth((t - W('kept')) / .3)
        for c, ex in ((s.c, ex_fear(t, .35 + .6 * stop, (42.0, 43.0), mouth=.1 + .15 * stop)),
                      (s.r, dict(ex_fear(t, .35 * (1 - stop), (42.0,), mouth=.1), **{'mouth-corner-puller': .9 * stop, 'mouth-retraction': .3 * stop}))):
            c.M = s.M
            sp = stand(c, t, seed=12, sway=.2); plant_feet(c, sp, stance=.12)
            head_look(sp, 0, 2); c.apply(sp, ex, M=s.M, gaze=(0, 0))
        f = face_w(s.c); u = ease((t - s.t0) / (s.t1 - s.t0))
        x0 = cabin.HALL['x0'] + .05
        pos = Vector((x0 + 1.0, s.my + .27 - .04 * u, f.z + .03))
        mpt = Vector((x0, s.my + .13, f.z - .02))
        world.place_camera(ctx.cam, pos, mpt, lens=32, focus=(pos - mpt).length + .62, fstop=4, shake=.004, t=t, seed=43)


Remap('C1', 44.35, 46.80, '16', 44.35, 30.55)                                 # the knocking starts again, he turns


@shot('C2', 46.80, 48.35, exposure=.75)
class C2:
    """the closet door in the living room shakes with knocks from inside"""
    def setup(s, ctx):
        ctx.lamp_level = .7
        s.p = Vector((1.85, cabin.HALL['y'] - .06, cabin.Z0))
        wood = cabin.MATS.get('doorwood') or mat('cdoor', '#4E3220', .55)
        trim = cabin.MATS.get('trim') or mat('ctrim', '#3C2718', .6)
        for dx, w, h in ((-.47, .08, 2.08), (.47, .08, 2.08)): rbox((w, .1, h), trim, T(s.p.x + dx, s.p.y, s.p.z + h / 2), bevel=.01)
        rbox((1.02, .1, .08), trim, T(s.p.x, s.p.y, s.p.z + 2.08), bevel=.01)
        s.door = rbox((.84, .045, 2.02), wood, Matrix(), bevel=.01)
        s.knob = cyl(.03, .05, cabin.MATS.get('brass') or mat('kb', '#B08A3C', .3, metal=1), Matrix(), seg=16)
        s.hinge = Vector((s.p.x - .42, s.p.y + .03, s.p.z + .02))
        s.knocks = [W('inside') + .02, W('closet') - .05, W('closet') + .25]
        s.key = world.light('AREA', s.p + Vector((-1.3, -1.8, 2.2)), s.p + Vector((0, 0, 1.1)), 40, '#FFC28A', 1.0, 'cl_key')

    def frame(s, ctx, t):
        ctx.lamp_level = .7
        kk = 0.0
        for k0 in s.knocks:
            x = t - k0
            if 0 <= x < .25: kk = max(kk, math.exp(-x / .05) * math.cos(x * 90))
        ang = -1.2 * kk
        Md = Matrix.Translation(s.hinge) @ Rz(ang) @ T(.42, 0, 1.01)
        s.door.matrix_world = Md; s.knob.matrix_world = Matrix.Translation(s.hinge) @ Rz(ang) @ T(.74, -.05, .98) @ Rx(90)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = s.p + Vector((0, 0, 1.15))
        pos = tgt + Vector((.35, -2.1 + .45 * u, -.35))
        world.place_camera(ctx.cam, pos, tgt, lens=35, focus=(pos - tgt).length, fstop=2.8, shake=.01 + .02 * abs(kk), t=t, seed=44)


Remap('L1', 48.35, 51.60, '19', W('out'), 37.55, rate=(38.42 - 37.55) / (W('lightning', n=1) - W('out')))   # lights out, flash: two of him


@shot('TW', 51.60, 54.20, exposure=.9, glow=.7)
class TW:
    def setup(s, ctx):
        s.a, s.b, s.Ma, s.Mb = two_daniels(ctx); pair_lights(ctx, s); ctx.lamp_level = 0.0
        for tt, p in ((51.62, .7), (53.0, .5)): strike(ctx, tt, p); STRIKES.append((tt, p))

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        pose_pair(ctx, t, s, point=smooth((t - W('pointed')) / .45))
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3(LIV + Vector((-.2, -2.1, 1.45)), LIV + Vector((0, -1.7, 1.5)), u)
        world.place_camera(ctx.cam, pos, LIV + Vector((0, 0, 1.4)), lens=28, focus=1.9, fstop=4, shake=.006, t=t, seed=45)


@shot('TW2', 54.20, 56.20, exposure=.95, glow=.7)
class TW2:
    def setup(s, ctx):
        s.a, s.b, s.Ma, s.Mb = two_daniels(ctx); pair_lights(ctx, s); ctx.lamp_level = 0.0
        s.words = [(W("he's"), WE("he's", 'the', 'fake'))]
        strike(ctx, 55.35, .9); STRIKES.append((55.35, .9))

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        pose_pair(ctx, t, s, point=1.0, talk=lambda tt: mouth_env(tt, s.words))
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3(LIV + Vector((0, -.85, 1.66)), LIV + Vector((0, -.62, 1.66)), u)
        world.place_camera(ctx.cam, pos, LIV + Vector((0, 0, 1.64)), lens=26, focus=.75, fstop=3.5, shake=.004, t=t, seed=46)


# ======================================================================= THE OTHERS
CREEP = [('old_woman', (-12.2, 1.2), 15), ('shopkeeper', (-13.4, 4.6), -10), ('father', (-12.8, 7.9), 5), ('cop', (-14.6, -1.4), 20),
         ('old_woman', (-15.8, 6.2), -25), ('father', (-16.2, 2.8), 0), ('shopkeeper', (-11.6, 10.6), 30)]


def creatures(ctx, which=None, sub=0):
    out = []
    for i, (who, (x, y), yaw) in enumerate(CREEP):
        if which is not None and i not in which: continue
        key = 'cr%d' % i
        if key not in ctx.chars:
            M = Matrix.Translation((x, y, -.05)) @ Rz(90 + yaw) @ Matrix.Diagonal((.8, .8, 1.3, 1))
            c = person(key, M, who, subsurf=sub, creature=True); c.M0 = M; ctx.chars[key] = c
        out.append(ctx.chars[key])
    return out


def pose_creature(c, t, k=1.0, seed=0, tilt=1.0):
    sp = stand(c, t, seed=seed, sway=.15, breath=.05)
    for sd, sg in (('l', 1), ('r', -1)):
        sp['upperarm_' + sd] = [('aim', (sg * .08, .02, -1))]; sp['lowerarm_' + sd] = [('aim', (sg * .03, -.05, -1))]; fingers(sp, sd, 10)
    head_look(sp, 6 * math.sin(seed), -6, roll=(22 + 8 * math.sin(seed * 2)) * tilt)
    c.apply(sp, ex_creature(t, k), M=c.M0, gaze=(0, 0))


@shot('X1', 56.20, 58.40, exposure=.6, mist=(8, 60), glow=.9)
class X1:
    def setup(s, ctx):
        s.cs = creatures(ctx)
        for tt, p in ((56.45, .45), (57.55, .3)): strike(ctx, tt, p); STRIKES.append((tt, p))
        rain_box(ctx, (-11, -1, -.2), (-2.5, 9, 6), n=3000, seed=25)

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        for i, c in enumerate(s.cs): pose_creature(c, t, seed=i)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((cabin.X0 - .35, 3.6, cabin.Z0 + 1.45), (cabin.X0 - .55, 3.6, cabin.Z0 + 1.45), u)
        world.place_camera(ctx.cam, pos, (-13, 4.2, 1.5), lens=30, focus=10, fstop=5.6, shake=.006, t=t, seed=51)
        ctx.rain.update(t, pos)


@shot('X2', 58.40, 59.80, exposure=.65, mist=(6, 45), glow=.9)
class X2:
    def setup(s, ctx):
        s.cs = creatures(ctx, which=[0, 1, 3])
        strike(ctx, 58.55, .4); STRIKES.append((58.55, .4))
        rain_box(ctx, (-11, -2, -.2), (-5, 6, 6), n=2600, seed=26)

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        for i, c in zip((0, 1, 3), s.cs): pose_creature(c, t, seed=i)
        tgt = Vector((-12.2, 1.2, 2.2)); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((-7.6, 2.6, 1.0), (-7.9, 2.55, 1.05), u)
        world.place_camera(ctx.cam, pos, tgt, lens=40, focus=(pos - tgt).length, fstop=4, shake=.006, t=t, seed=52)
        ctx.rain.update(t, pos)


@shot('X3', 59.80, 61.35, exposure=.75, mist=(4, 30), glow=.8)
class X3:
    def setup(s, ctx):
        s.c = creatures(ctx, which=[0], sub=1)[0]
        strike(ctx, 59.9, .35); STRIKES.append((59.9, .35))
        rain_box(ctx, (-12, -1, .5), (-9, 3, 4.5), n=2200, seed=27)
        s.key = world.light('AREA', (-10.0, -1.0, 3.6), (-12.2, 1.2, 2.4), 110, '#8EA6E6', 1.5, 'cr_key')

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        pose_creature(s.c, t, k=.6 + .4 * smooth((t - 60.3) / .8), seed=0)
        f = face_w(s.c); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + Vector((1.15 - .25 * u, -.55, -.12))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.05)), lens=60, focus=(pos - f).length, fstop=2.4, shake=.004, t=t, seed=53)
        ctx.rain.update(t, pos)


@shot('X4', 61.35, 63.55, exposure=.75, mist=(4, 30), glow=.8)
class X4:
    def setup(s, ctx):
        s.cs = creatures(ctx, which=[1, 3], sub=1)
        strike(ctx, 61.5, .35); strike(ctx, 62.55, .25); STRIKES.extend([(61.5, .35), (62.55, .25)])
        rain_box(ctx, (-15, -3, .5), (-10, 6, 4.5), n=2600, seed=28)
        s.key = world.light('AREA', (-10.5, 2.0, 3.8), (-13.4, 3.0, 2.4), 110, '#8EA6E6', 1.5, 'cr_key2')

    def frame(s, ctx, t):
        ctx.lamp_level = 0.0
        for i, c in zip((1, 3), s.cs): pose_creature(c, t, seed=i)
        fa = face_w(s.cs[0]); fb = face_w(s.cs[1]); u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = fa.lerp(fb, u)
        pos = tgt + Vector((1.6, -.35, -.15))
        world.place_camera(ctx.cam, pos, tgt, lens=55, focus=(pos - tgt).length, fstop=2.8, shake=.005, t=t, seed=54)
        ctx.rain.update(t, pos)


# ======================================================================= MORNING
Remap('E1', 63.55, 66.25, '20', 63.55, 39.3)
Remap('E2', 66.25, 68.20, '21', 66.25, 42.1)
Remap('E3', 68.20, 70.00, '22', 68.20, 44.45, fake_main=True)


@shot('E4', 70.00, 74.54, env='dawn', door=82, mist=(4.0, 45), exposure=.1, glow=.4)
class E4:
    """he stops on the road and turns his head - the scar is on the wrong side - and smiles"""
    def setup(s, ctx):
        ctx.fake_main = True; c = daniel_at(ctx)
        steps = [.55, .6, .6, .6, .58, .3]
        s.w = Walker(c, steps, start_side='l', t0=44.45, step_T=.56, stance=.11, direction=(0, -1), lift=.08)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        tw = 47.6 + (t - 70.0) * .5           # walker clock (slows into a stop)
        sp = {}; s.w.pose(min(tw, 48.2), sp); breathe(sp, t, .3, 1)
        turn = ease((t - 70.25) / 1.6)
        sp['spine_02'] = sp.get('spine_02', []) + [('rz', 12 * turn)]
        head_look(sp, 70 * turn, 4 - 6 * turn)
        sm = smooth((t - 71.6) / .8)
        ex = dict(ex_uncanny(t, .1, k=turn)); ex['mouth-corner-puller'] = .55 * sm
        c.apply(sp, ex, M=O.WALK_M, gaze=(25 * turn, 2))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + Vector((.95 - .25 * u, -.55 + .1 * u, -.05))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.04)), lens=58, focus=(pos - f).length, fstop=2.6, shake=.003, t=t, seed=55)
