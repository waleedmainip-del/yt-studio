"""THE 3AM RULES - Rule #3 'Never let your fire go out'."""
import math, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, T, Rz, Rx, Ry, S
import world, cabin, timeline as TL
from cast_h import pale_thing, thing_pose, ex_thing, stand, plant_feet, ex_fear, ex_neutral, hold_phone, Char
from rig import arm_ik, fingers, head_look, look_at, breathe, blink, smooth, ease, noise1, lerp
import hair, retex
from mh import A
FPS = 30
W = TL.at; WE = TL.end
NIGHT_FOG = (.006, .008, .012)
LOG = Vector((-.2, 1.75, 0))


def lerp3(a, b, u): return Vector(a).lerp(Vector(b), u)


class Shot:
    def __init__(s, sid, t0, t1, env='night', door=0.0, fog=None, mist=(14, 60), exposure=0.0, glow=.6, set='forest'):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.env = env; s.door = door; s.fog = fog or NIGHT_FOG
        s.mist = mist; s.exposure = exposure; s.glow = glow; s.set = set; s.mara = False

    def ltime(s, t): return t

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


def face_w(c):
    from shots_old import eyes_w
    l, r = eyes_w(c); return (l + r) / 2


# ---------------------------------------------------------------- fire schedule (size over the story)
def fire_size(t):
    s = 1.0
    if t > 26.4: s = 1.0 - .4 * smooth((t - 26.4) / 2.6)
    for t0, amp in ((31.2, .35), (33.5, .3), (34.4, .25), (35.6, .3)):          # flare-ups as things get thrown in
        x = t - t0
        if 0 < x < 1.6: s += amp * math.sin(math.pi * min(1, x / .4)) * math.exp(-max(0, x - .4) / .6)
    if t > 30.9: s = min(s, 1.0) * (1 - .35 * smooth((t - 30.9) / 5.8))
    if t > 36.7: s = s * (1 - smooth((t - 36.7) / 1.7))
    return max(0.0, s)


def ring_radius(t): return 4.6 if t < 29.4 else 3.5


RING = [(a, i) for i, a in enumerate((15, 72, 128, 190, 245, 300))]


def creatures(ctx, t):
    import forest_set
    if 'ring_fill' not in forest_set.OBJ:
        L = world.light('AREA', (0, 0, 5.5), (0, 0, 0), 0, '#FF9A5A', 10.0, 'ring_fill'); L.visible_glossy = False
        forest_set.OBJ['ring_fill'] = L
        rim = world.light('SUN', Vector((.3, 1.0, .35)) * 50, (0, 0, 0), .9, '#9DB4F0', 2.0, 'shape_rim'); forest_set.OBJ['shape_rim'] = rim
    forest_set.OBJ['ring_fill'].data.energy = .15 * forest_set.OBJ['fire_light'].data.energy
    out = []
    for ang, i in RING:
        key = 'cr%d' % i
        if key not in ctx.chars: ctx.chars[key] = pale_thing(key, Matrix(), subsurf=0 if i % 2 else 1)
        c = ctx.chars[key]; a = math.radians(ang); r = ring_radius(t) + .25 * math.sin(i * 1.7)
        # back to the fire, facing out into the trees
        c.M = Matrix.Translation((math.cos(a) * r, math.sin(a) * r, 0)) @ Rz(ang + 90) @ Matrix.Diagonal((1.1, 1.1, 1.1, 1))
        sp = thing_pose(c, t, hunch=.8, seed=i); head_look(sp, 0, -4, roll=6 * math.sin(i))
        c.apply(sp, ex_thing(t), M=c.M); out.append(c)
    return out


def noah(ctx, jacket=True):
    key = 'noah_j' if jacket else 'noah_t'
    if key not in ctx.chars:
        tints = dict(hair=dict(mul=(.32, .27, .23)), brows=dict(mul=(.45, .4, .36)), eyes=dict(s=.55, v=.55))
        if jacket:
            o = 'male_casualsuit05'; tints['outfit'] = dict(s=.8, v=.8); tex = None
        else:
            o = 'male_casualsuit06'; tex = retex.variant('male_casualsuit06', '#8C8A82', None, 'dark')
        c = Char(key, Matrix(), gender=1.0, age=.5, muscle=.55, weight=.5, height=.6, prop=.7, outfit=o, shoes='shoes05',
                 hairstyle='short04', eye='brown', tints=tints, outfit_tex=tex, skin_tex=A('skins', 'middleage_caucasian_male', 'middleage_lightskinned_male_diffuse.png'))
        hair.attach(c, n=26000, melanin=.9, redness=.3, length=(.015, .035), droop=.4, seed=21)
        ctx.chars[key] = c
    return ctx.chars[key]


NOAH_M = Matrix.Translation(LOG + Vector((0, .02, 0)))


def seated(c, t, lean=12):
    h = c.h; sp = {}
    hip_rest = h.head[h.b.bidx['thigh_l']][2]; drop = (.34 + .085) - (hip_rest - c.ground)
    sp['pelvis'] = [('move', (0, .02, drop)), ('rx', -6)]
    sp['spine_01'] = [('rx', lean)]; sp['spine_02'] = [('rx', 6)]
    for sd, sg in (('l', 1), ('r', -1)):
        sp['thigh_' + sd] = [('aim', (sg * .18, -1, .1))]; sp['calf_' + sd] = [('aim', (0, .15, -1))]; sp['foot_' + sd] = [('aim', (0, -1, -.35))]
    breathe(sp, t, .25, 1)
    return sp


def forearms_on_knees(c, sp):
    h = c.h; h.pose(sp)
    for sd, sg in (('l', 1), ('r', -1)):
        knee = h.bone_pos('calf_' + sd)
        arm_ik(h, sp, sd, knee + np.array([-sg * .04, -.12, .06]), pole=(sg * .6, .4, -1)); fingers(sp, sd, 40)


def fire_on(t): import forest_set; forest_set.set_fire(t, fire_size(t))


def cam(ctx, pos, tgt, lens, t, seed, fstop=2.8, focus=None, shake=.004):
    world.place_camera(ctx.cam, pos, tgt, lens=lens, focus=focus or (Vector(pos) - Vector(tgt)).length, fstop=fstop, shake=shake, t=t, seed=seed)


# =================================================================== shots
@shot('H1', 0.0, 4.95, exposure=1.0, fog=(.045, .055, .08), mist=(3.5, 24))
class H1:
    """across a dying fire: Noah - and pale shapes at the edge of the light behind him"""
    def setup(s, ctx): s.c = noah(ctx)

    def frame(s, ctx, t):
        import forest_set; forest_set.set_fire(t, .55 + .1 * math.sin(t * 2))
        creatures(ctx, 21.0)
        c = s.c; sp = seated(c, t); forearms_on_knees(c, sp); head_look(sp, 0, 10)
        c.apply(sp, ex_fear(t, .55, (1.4, 3.9), mouth=.1), M=NOAH_M, gaze=(0, 8))
        f = face_w(c); u = ease(t / 4.95)
        pos = Vector((-1.5 + .15 * u, -.55 + .25 * u, .95)); cam(ctx, pos, f + Vector((.25, .35, .25)), 30, t, 1, fstop=11, focus=(pos - f).length + 1.0)


@shot('F1', 4.95, 8.15, exposure=1.6, mist=(60, 300))
class F1:
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = Vector((5.4 - .6 * u, -4.6 + .5 * u, 2.4 - .3 * u)); cam(ctx, pos, (0, .5, .6), 26, t, 2, fstop=8, shake=.008, focus=6)


@shot('F2', 8.15, 12.70, exposure=.5)
class F2:
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0))
        import forest_set
        for k in ('fire_light', 'fire_light2'): forest_set.OBJ[k].data.energy *= .4
        pos = Vector((.0, -1.6 + .35 * u, .78 + .05 * u)); cam(ctx, pos, (0, 0, .48), 40, t, 3, fstop=5.6)


@shot('N1', 12.70, 14.65, exposure=.8)
class N1:
    """Noah laughed at that rule"""
    def setup(s, ctx): s.c = noah(ctx)

    def frame(s, ctx, t):
        fire_on(t); c = s.c; sp = seated(c, t); forearms_on_knees(c, sp); head_look(sp, -6, 6)
        ex = ex_neutral(t, (13.2,)); ex['mouth-corner-puller'] = .55 * smooth((t - 12.9) / .4); ex['mouth-open'] = .12 * smooth((t - 13.1) / .3)
        c.apply(sp, ex, M=NOAH_M, gaze=(-4, 4))
        f = face_w(c); pos = f + Vector((.35, -.75, -.1)); cam(ctx, pos, f, 55, t, 4, fstop=2.2)


@shot('N2', 14.65, 18.05, exposure=.8)
class N2:
    """lost: no signal on his phone"""
    def setup(s, ctx):
        s.c = noah(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        fire_on(t); c = s.c; c.M = NOAH_M; sp = seated(c, t, lean=18); c.h.pose(sp)
        Mp = hold_phone(c, sp, 'r', dist=.3, height=-.3); head_look(sp, 0, 26)
        c.apply(sp, ex_fear(t, .25, (15.4, 17.2), mouth=.05), M=NOAH_M, gaze=(0, 18))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .7, light=.12)
        u = ease((t - s.t0) / (s.t1 - s.t0)); tgt = c.bone_w('spine_03')
        pos = tgt + Vector((-1.4 + .3 * u, -1.6 + .3 * u, .2)); cam(ctx, pos, tgt + Vector((0, 0, .05)), 35, t, 5, fstop=2.8)


@shot('N3', 18.05, 20.65, exposure=.85)
class N3:
    """at three o'clock he noticed them"""
    def setup(s, ctx):
        s.c = noah(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        fire_on(t); c = s.c; c.M = NOAH_M; sp = seated(c, t, lean=12); c.h.pose(sp)
        up = smooth((t - 18.9) / .7)
        Mp = hold_phone(c, sp, 'r', dist=.3, height=-.3); head_look(sp, 18 * up, 26 * (1 - up))
        c.apply(sp, ex_fear(t, .2 + .7 * up, (), mouth=.05 + .15 * up), M=NOAH_M, gaze=(22 * up, 18 * (1 - up)))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .7, light=.12)
        f = face_w(c); pos = f + Vector((.05, -.7, -.05)); cam(ctx, pos, f, 60, t, 6, fstop=2.0)


@shot('C1', 20.65, 26.35, exposure=.9)
class C1:
    """tall shapes just outside the firelight; not moving; waiting"""
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        fire_on(t); creatures(ctx, t)
        u = ease((t - s.t0) / (s.t1 - s.t0)); b = math.radians(24 + 42 * u)
        pos = Vector((-2.1 + .25 * u, -2.1 + .25 * u, 1.45)); tgt = pos + Vector((math.cos(b) * 7, math.sin(b) * 7, .05))
        cam(ctx, pos, tgt, 24, t, 7, fstop=8, focus=6.0)


@shot('C2', 26.35, 28.95, exposure=.6)
class C2:
    """every time the fire got smaller..."""
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        fire_on(t); creatures(ctx, t)
        pos = Vector((.55, -1.25, .72)); cam(ctx, pos, (0, 0, .4), 45, t, 8, fstop=5.6)


@shot('C3', 28.95, 30.90, exposure=.75)
class C3:
    """...they were one step closer"""
    def setup(s, ctx): s.c = noah(ctx)

    def frame(s, ctx, t):
        fire_on(t); creatures(ctx, t)
        c = s.c; sp = seated(c, t); forearms_on_knees(c, sp); head_look(sp, 10, 0); c.apply(sp, ex_fear(t, .9, (), mouth=.25), M=NOAH_M)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = Vector((-.2 - .3 * u, 2.9 + .2 * u, 2.6)); cam(ctx, pos, (.6, -1.2, .6), 24, t, 9, fstop=5.6, focus=4)


def throw_pose(c, sp, k, side='r'):
    """arm swings from the chest toward the fire; k 0..1"""
    h = c.h; h.pose(sp); sg = -1 if side == 'r' else 1
    chest = h.bone_pos('spine_03') + np.array([sg * .15, -.25, .05])
    reach = h.bone_pos('upperarm_' + side) + np.array([sg * .05, -.65, -.35])
    arm_ik(h, sp, side, lerp(chest, reach, k), pole=(sg * .6, .2, -1)); fingers(sp, side, 60 * (1 - k) + 15 * k)


@shot('B1', 30.90, 33.35, exposure=.75)
class B1:
    """he burned every stick he could find"""
    def setup(s, ctx):
        s.c = noah(ctx)
        s.stick = cyl(.02, .5, mat('stick', '#3A2A1C', .8, kind='wood', sc=4), Matrix(), seg=8)

    def frame(s, ctx, t):
        fire_on(t); creatures(ctx, t)
        c = s.c; sp = seated(c, t, lean=22); k = smooth((t - 31.0) / .35)
        throw_pose(c, sp, k); head_look(sp, 0, 20); c.apply(sp, ex_fear(t, .8, (), mouth=.2, breath=1), M=NOAH_M, gaze=(0, 12))
        hp = c.bone_w('hand_r'); fly = smooth((t - 31.3) / .3)
        p = hp.lerp(Vector((0, 0, .25)), fly) if k > .9 else hp
        s.stick.matrix_world = Matrix.Translation(p) @ Rz(30) @ Ry(70 + 40 * fly)
        u = ease((t - s.t0) / (s.t1 - s.t0)); pos = Vector((1.2 - .2 * u, .4, .7)); cam(ctx, pos, (-.1, .8, .55), 32, t, 10, fstop=3.2)


class BurnItem:
    def burn_frame(s, ctx, t, obj, seed):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0))
        obj.matrix_world = s.M0 @ S(1, 1, max(.2, 1 - .5 * u))
        pos = Vector((.8, -1.15 + .15 * u, .95)); cam(ctx, pos, (0, 0, .25), 45, t, seed, fstop=8)


@shot('B2', 33.35, 34.15, exposure=.65)
class B2(BurnItem):
    """his map"""
    def setup(s, ctx):
        s.M0 = T(.05, .02, .2) @ Rx(-30) @ Rz(20)
        s.o = rbox((.42, .3, .003), mat('map', '#C8B88A', .8, kind='fabric', sc=6), s.M0, bevel=0)

    def frame(s, ctx, t): s.burn_frame(ctx, t, s.o, 11)


@shot('B3', 34.15, 35.25, exposure=.55)
class B3(BurnItem):
    """his backpack"""
    def setup(s, ctx):
        s.M0 = T(-.05, .05, .25) @ Rz(30) @ Ry(20)
        s.o = rbox((.32, .2, .42), mat('pack', '#1C2B22', .9, kind='fabric', sc=5), s.M0, bevel=.06)

    def frame(s, ctx, t): s.burn_frame(ctx, t, s.o, 12)


@shot('B4', 35.25, 36.70, exposure=.8)
class B4:
    """even his jacket - he sits there in a T-shirt"""
    def setup(s, ctx): s.c = noah(ctx, jacket=False)

    def frame(s, ctx, t):
        fire_on(t); creatures(ctx, t)
        c = s.c; sp = seated(c, t, lean=16); k = smooth((t - 35.35) / .35)
        throw_pose(c, sp, 1 - .3 * k); head_look(sp, 0, 18); c.apply(sp, ex_fear(t, 1.0, (), mouth=.25, breath=1.4), M=NOAH_M, gaze=(0, 10))
        tgt = c.bone_w('spine_03'); pos = tgt + Vector((.9, -1.5, .1)); cam(ctx, pos, tgt, 35, t, 13, fstop=2.8)


@shot('D1', 36.70, 39.30, exposure=.55)
class D1:
    """then the last flame died"""
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = Vector((.0, -1.05 + .2 * u, .62)); cam(ctx, pos, (0, 0, .2), 55, t, 14, fstop=5.6)


@shot('D2', 39.30, 42.20, exposure=1.5)
class D2:
    """and the forest went completely silent"""
    def setup(s, ctx):
        s.c = noah(ctx, jacket=False)
        s.moonkey = world.light('AREA', NOAH_M @ Vector((.9, -1.2, 2.2)), NOAH_M @ Vector((0, 0, 1.1)), 6, '#8FA6E0', 1.0, 'moonkey')

    def frame(s, ctx, t):
        fire_on(t); c = s.c; sp = seated(c, t, lean=8); forearms_on_knees(c, sp); head_look(sp, 0, 4)
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.3, breath=1.5), M=NOAH_M, gaze=(10 * noise1(t, 2, 1.5), 0))
        f = face_w(c); pos = f + Vector((.1, -.8, -.12)); cam(ctx, pos, f, 50, t, 15, fstop=2.0)


def phone_light(ctx, name='flash'):
    L = world.light('SPOT', (0, 0, 1), (0, -1, 1), 0, '#F2F4FF', .02, name)
    L.data.spot_size = math.radians(50); L.data.spot_blend = .3; return L


def aim_light(L, p, tgt, e):
    d = (Vector(p) - Vector(tgt)).normalized()
    M = lib.frame_from(d).to_4x4(); M.translation = Vector(p); L.matrix_world = M; L.data.energy = e


@shot('L1', 42.20, 44.25, exposure=1.0)
class L1:
    """Noah turned on his phone light"""
    def setup(s, ctx):
        s.c = noah(ctx, jacket=False); s.L = phone_light(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        fire_on(t); c = s.c; c.M = NOAH_M; sp = seated(c, t, lean=4); c.h.pose(sp)
        Mp = hold_phone(c, sp, 'r', dist=.45, height=-.05); head_look(sp, -10, 0)
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.25, breath=1.3), M=NOAH_M, gaze=(-10, 0))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .4, light=.05)
        on = 1.0 if t > 42.9 else 0.0; p = Mp.translation
        aim_light(s.L, p, p + Mp.to_3x3() @ Vector((0, 1, 0)) * -1 + Vector((-.6, -1, 0)), 520 * on)
        f = face_w(c); pos = f + Vector((.55, -.9, -.1)); cam(ctx, pos, f + Vector((-.1, 0, -.12)), 40, t, 16, fstop=2.4)


@shot('L2', 44.25, 47.15, exposure=1.0)
class L2:
    """they were gone; the clearing was empty (the beam sweeps)"""
    def setup(s, ctx): s.L = phone_light(ctx)

    def frame(s, ctx, t):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0)); a = math.radians(-120 + 150 * u)
        p = LOG + Vector((.1, -.3, 1.05)); tgt = Vector((math.cos(a) * 5, math.sin(a) * 5, 1.2))
        aim_light(s.L, p, tgt, 520)
        cam(ctx, p + Vector((0, .15, .12)), tgt + Vector((0, 0, .1)), 28, t, 17, fstop=4, focus=5)


@shot('L3', 47.15, 49.25, exposure=1.0)
class L3:
    """then he looked down"""
    def setup(s, ctx):
        s.c = noah(ctx, jacket=False); s.L = phone_light(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())
        import forest_set; forest_set.footprints()

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        fire_on(t); c = s.c; c.M = NOAH_M; dn = smooth((t - 47.3) / .8)
        sp = seated(c, t, lean=10 + 20 * dn); c.h.pose(sp)
        Mp = hold_phone(c, sp, 'r', dist=.4, height=-.15 - .2 * dn); head_look(sp, 0, 10 + 30 * dn)
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.25, breath=1.3), M=NOAH_M, gaze=(0, 20 * dn))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .4, light=.05)
        p = Mp.translation; aim_light(s.L, p, Vector((.2, .2 - .6 * dn, 0)) if dn > .1 else p + Vector((-.6, -1, 0)), 520)
        tgt = c.bone_w('head'); pos = tgt + Vector((-.9, -1.4, .5)); cam(ctx, pos, tgt + Vector((0, 0, -.3)), 30, t, 18, fstop=2.8)


@shot('FP', 49.25, 54.70, exposure=1.0)
class FP:
    """in the mud around the dead fire: dozens of long, thin footprints"""
    def setup(s, ctx):
        s.L = phone_light(ctx); import forest_set; forest_set.footprints()

    def frame(s, ctx, t):
        fire_on(t); u = ease((t - s.t0) / (s.t1 - s.t0))
        p = LOG + Vector((.1, -.4, 1.0)); aim_light(s.L, p, Vector((.4, -1.2 + .3 * u, 0)), 600)
        pos = Vector((.9, -1.0 - .6 * u, .35 + 1.6 * u)); cam(ctx, pos, Vector((.3, -2.0 + .8 * u, 0)), 28, t, 19, fstop=4)


@shot('FA', 54.70, 57.25, exposure=1.05)
class FA:
    """all of them... facing away from him (top-down)"""
    def setup(s, ctx):
        s.c = noah(ctx, jacket=False); s.L = phone_light(ctx); import forest_set; forest_set.footprints()
        s.top = world.light('AREA', (0, 0, 9), (0, 0, 0), 700, '#9FB0D8', 6, 'moon_top')

    def frame(s, ctx, t):
        fire_on(t); c = s.c; sp = seated(c, t, lean=26); forearms_on_knees(c, sp); head_look(sp, 0, 30); c.apply(sp, ex_fear(t, 1.0, (), mouth=.3), M=NOAH_M)
        p = LOG + Vector((.1, -.35, .9)); aim_light(s.L, p, Vector((0, -.6, 0)), 600)
        u = ease((t - s.t0) / (s.t1 - s.t0)); pos = Vector((.0, -.6, 6.5 + 2.5 * u))
        cam(ctx, pos, Vector((0, .0, 0)), 24, t, 20, fstop=8, focus=7)


@shot('FB', 57.25, 59.25, exposure=.55)
class FB:
    """they were never waiting to get in (the fire again: they stand with their backs to it, facing the forest)"""
    def setup(s, ctx): pass

    def frame(s, ctx, t):
        import forest_set; forest_set.set_fire(t, .9)
        cs = creatures(ctx, 21.0)
        u = ease((t - s.t0) / (s.t1 - s.t0)); c = cs[1]
        a = math.radians(72); d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0))
        pos = -d * (1.7 - .5 * u) + n * .55 + Vector((0, 0, .85 + .1 * u)); tgt = c.bone_w('spine_03') + Vector((0, 0, .1))
        cam(ctx, pos, tgt, 32, t, 21, fstop=4, focus=(pos - tgt).length)


@shot('EY', 59.25, 61.40, exposure=1.4, mist=(60, 300))
class EY:
    """they were keeping something else out"""
    def setup(s, ctx):
        import forest_set; s.eyes = forest_set.giant_eyes()

    def frame(s, ctx, t):
        fire_on(t); op = smooth((t - 59.9) / .9)
        for e in s.eyes: e.scale = (1, 1, max(.02, op))
        b = (s.eyes[0].matrix_world.translation + s.eyes[1].matrix_world.translation) / 2; u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = b + .6 * (Vector((-2.2, -4.6, 1.5)) - b); cam(ctx, pos, b + Vector((0, 0, -.7 + .6 * u)), 40 + 18 * u, t, 22, fstop=5.6, focus=(pos - b).length)


@shot('EN', 61.40, 69.68, exposure=1.6, mist=(60, 300))
class EN:
    """and now, nothing was: Noah, a tiny light in the dark - and the eyes behind him"""
    def setup(s, ctx):
        s.c = noah(ctx, jacket=False); s.L = phone_light(ctx); import forest_set; forest_set.footprints(); s.eyes = forest_set.giant_eyes()

    def frame(s, ctx, t):
        fire_on(t); c = s.c; sp = seated(c, t, lean=8); forearms_on_knees(c, sp); head_look(sp, -20, 0); c.apply(sp, ex_fear(t, 1.0, (), mouth=.3, breath=1.5), M=NOAH_M)
        p = LOG + Vector((.1, -.35, 1.0)); aim_light(s.L, p, Vector((-3.6, 2.8, .3)), 120)
        u = ease((t - s.t0) / (s.t1 - s.t0)); pos = Vector((-2.2 - .8 * u, -4.6 - 1.0 * u, 1.5 + .3 * u))
        cam(ctx, pos, Vector((4.2, 6.2, 2.6)), 26, t, 23, fstop=8, focus=9)
