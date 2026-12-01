"""THE 3AM RULES - Rule #2 'Never answer when someone calls your name'."""
import math, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, T, Rz, Rx, Ry, S
import world, cabin, town, timeline as TL
from cast_h import person, pale_thing, thing_pose, ex_thing, stand, plant_feet, ex_fear, ex_neutral, hold_phone, Char
from rig import arm_ik, fingers, head_look, look_at, breathe, blink, smooth, ease, noise1, lerp
import hair, retex
from mh import A
FPS = 30
W = TL.at; WE = TL.end
NIGHT_FOG = (.010, .013, .022)
town.T_OFF = 7.2; town.MARA = -1
SHOP_X = -18.0
MOM = 1                     # mom's house: north side, x=-22


def lerp3(a, b, u): return Vector(a).lerp(Vector(b), u)


class Shot:
    def __init__(s, sid, t0, t1, env='night', door=0.0, fog=None, mist=(60, 200), exposure=0.0, glow=.5, set='town', store=True):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.env = env; s.door = door; s.fog = fog or NIGHT_FOG
        s.mist = mist; s.exposure = exposure; s.glow = glow; s.set = set; s.store = store; s.mara = False

    def ltime(s, t): return t

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


def SL(p):
    """store-local -> world"""
    return town.OBJ['shop_M'] @ Vector(p)


def store_on(ctx):
    import store
    if 'fixtures' not in store.OBJ: store.build()
    mom_porch()
    return store


def mom_porch():
    """mom's house: windows dark, porch light stays on all night"""
    ent = town.WIN_LIGHTS[MOM]
    for m in ent[1]: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0
    town.WIN_LIGHTS[MOM] = (1e9, [], ent[2])


def rain(ctx, lo, hi, n=2600, seed=1): ctx.rain = world.Rain(lo, hi, n=n, seed=seed)


def face_w(c):
    from shots_old import eyes_w
    l, r = eyes_w(c); return (l + r) / 2


def eli(ctx):
    if 'eli' not in ctx.chars:
        tex = retex.variant('male_casualsuit04', '#2E4E6E', None, 'dark')
        tints = dict(hair=dict(mul=(.42, .34, .28)), brows=dict(mul=(.5, .44, .4)), eyes=dict(s=.6, v=.55))
        c = Char('eli', Matrix(), gender=1.0, age=.4, muscle=.45, weight=.4, height=.58, prop=.65, outfit='male_casualsuit04', shoes='shoes03',
                 hairstyle='short03', eye='brown', tints=tints, outfit_tex=tex, skin_tex=A('skins', 'young_caucasian_male', 'young_lightskinned_male_diffuse.png'))
        hair.attach(c, n=28000, melanin=.8, redness=.4, length=(.02, .045), droop=.55, seed=12)
        ctx.chars['eli'] = c
    return ctx.chars['eli']


def eli_M(): return town.OBJ['shop_M'] @ T(-1.65, -2.95, 0) @ Rz(180)


def face_w_thing(c):
    h = c.h; i = h.b.bidx['head']
    return c.c2w(h.G[i][:3, :3] @ (h.head[i] + np.array([0, -.09, .09])) + h.G[i][:3, 3])


def thing_at(ctx, M):
    if 'thing' not in ctx.chars: ctx.chars['thing'] = pale_thing('thing', M)
    c = ctx.chars['thing']; c.M = M; return c


def eli_counter_pose(c, t, look_up=0.0, phone_hand=True, seed=2):
    M = eli_M(); c.M = M
    sp = stand(c, t, seed=seed, sway=.4); plant_feet(c, sp, stance=.12)
    sp['spine_02'] = sp.get('spine_02', []) + [('rx', 8 * (1 - look_up))]
    Mp = None
    if phone_hand:
        c.h.pose(sp); Mp = hold_phone(c, sp, 'r', dist=.3, height=-.28 + .08 * look_up)
    head_look(sp, 0, 22 * (1 - look_up) - 4 * look_up)
    return sp, Mp


# =================================================================== HOOK: the dark aisle
AISLE = (-1.65,)


@shot('H1', 0.0, 4.90, exposure=.47)
class H1:
    """the back aisle, lights dying - and a long grey face leans out from behind the last shelf"""
    def setup(s, ctx):
        st = store_on(ctx); s.st = st
        s.k = thing_at(ctx, town.OBJ['shop_M'] @ T(-.6, 2.35, 0) @ Rz(-30))
        s.rim = world.light('SPOT', SL((-1.0, 3.3, 3.2)), SL((-1.1, 2.3, 2.2)), 120, '#BFD4FF', .1, 'h1_rim'); s.rim.data.energy = 45; s.rim.data.spot_size = math.radians(40)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=0.0, dead_after=1.2)
        peek = smooth((t - .6) / 1.8)
        Mk = town.OBJ['shop_M'] @ T(-.55 - .5 * peek, 2.35, 0) @ Rz(-25 - 15 * peek)
        sp = thing_pose(s.k, t, hunch=1.3 + .3 * peek, seed=6); head_look(sp, -10 * peek, -18, roll=-24 * peek)
        s.k.apply(sp, ex_thing(t, .2 + .2 * smooth((t - 3.6) / .4)), M=Mk)
        u = ease(t / 4.9)
        f = face_w_thing(s.k)
        pos = SL((-1.62, -1.2 + 1.5 * u, 1.55 + .1 * u)); tgt = f.lerp(SL((-1.5, 2.4, 1.6)), .3)
        world.place_camera(ctx.cam, pos, tgt, lens=32 + 10 * u, focus=(pos - f).length, fstop=8, shake=.004, t=t, seed=1)


@shot('T1', 4.90, 8.00, exposure=1.0, mist=(25, 260), glow=.9, store=False)
class T1:
    def setup(s, ctx): rain(ctx, (-40, -14, -.2), (-6, 14, 12), n=5200, seed=21)

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((-42, -1.6, 3.6), (-38.5, -1.4, 3.3), u)
        world.place_camera(ctx.cam, pos, (0, 1.0, 2.2), lens=30, fstop=8, focus=20, shake=.01, t=t, seed=31)
        ctx.rain.update(t, pos)


@shot('SX', 8.00, 12.40, exposure=.95, mist=(20, 160), glow=.8)
class SX:
    """the store at night from the street, Eli alone inside"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx)
        rain(ctx, SL((-6, -14, -.2)), SL((6, -3.7, 6)), n=4000, seed=3)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=99)
        sp, Mp = eli_counter_pose(s.c, t); s.c.apply(sp, ex_neutral(t, (9.1, 11.6)), M=eli_M(), gaze=(0, 12))
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.0, -11.5 + 4.0 * u, 1.55)); tgt = SL((-1.4, -2.9, 1.5))
        world.place_camera(ctx.cam, pos, tgt, lens=35, focus=(pos - tgt).length, fstop=4, shake=.006, t=t, seed=2)
        ctx.rain.update(t, pos)


@shot('EL', 12.40, 16.40, exposure=.55)
class EL:
    """night shift, alone: wide from the back of the store"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        s.st.flicker(t, t_on=99)
        sp, Mp = eli_counter_pose(s.c, t); s.c.apply(sp, ex_neutral(t, (13.3, 15.7)), M=eli_M(), gaze=(0, 14))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .7, light=.1)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.62, 2.75 - .6 * u, 1.75)); tgt = SL((-1.62, -2.6, 1.25))
        world.place_camera(ctx.cam, pos, tgt, lens=30, focus=(pos - tgt).length, fstop=8, shake=.003, t=t, seed=3)


@shot('FL', 16.40, 20.40, exposure=.55)
class FL:
    """the back-aisle tube starts to flicker"""
    def setup(s, ctx): s.st = store_on(ctx)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=99)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.65, .1 + .4 * u, .9)); tgt = SL((-1.65, 2.6, 3.0))
        world.place_camera(ctx.cam, pos, tgt, lens=24, focus=(pos - tgt).length, fstop=4, shake=.004, t=t, seed=4)


@shot('HE', 20.40, 24.60, exposure=.55)
class HE:
    """'Eli? Sweetheart, are you there?' - he looks up from his phone"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        up = smooth((t - 21.85) / .4)
        sp, Mp = eli_counter_pose(s.c, t, look_up=up); s.c.apply(sp, ex_fear(t, .2 + .6 * up, (21.2,), mouth=.1 + .15 * up), M=eli_M(), gaze=(0, 14 * (1 - up)))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .7, light=.1)
        f = face_w(s.c); u = ease((t - s.t0) / (s.t1 - s.t0))
        fw = (eli_M().to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = f + fw * (.75 - .15 * u) + Vector((0, 0, -.04))
        world.place_camera(ctx.cam, pos, f, lens=55, focus=(pos - f).length, fstop=2.2, shake=.003, t=t, seed=5)


@shot('AI', 24.60, 28.10, exposure=.55)
class AI:
    """his mother's voice, coming from the dark aisle (his POV)"""
    def setup(s, ctx): s.st = store_on(ctx)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.62, -2.75, 1.62)); tgt = SL((-1.65, 2.8, 1.35))
        world.place_camera(ctx.cam, pos, tgt, lens=35 + 25 * u, focus=(pos - tgt).length, fstop=4, shake=.004, t=t, seed=6)


def mom_house(): return town.OBJ['houses'][MOM]


@shot('MH', 28.10, 32.30, exposure=.9, mist=(20, 160), glow=.8, store=False)
class MH:
    """but his mother was at home, asleep"""
    def setup(s, ctx):
        mom_porch(); d = Vector(mom_house()['door'])
        rain(ctx, d + Vector((-6, -12, -.2)), d + Vector((6, -.5, 7)), n=4200, seed=7)

    def frame(s, ctx, t):
        d = Vector(mom_house()['door']); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = d + Vector((-3.0 + .6 * u, -9.5 + 1.5 * u, 1.6)); tgt = d + Vector((0, 0, 1.8))
        world.place_camera(ctx.cam, pos, tgt, lens=30, focus=(pos - tgt).length, fstop=5.6, shake=.006, t=t, seed=8)
        ctx.rain.update(t, pos)


@shot('CL', 32.30, 36.00, exposure=.55)
class CL:
    """'Eli. Answer me.' - something tall crosses the back of the store"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx); s.k = thing_at(ctx, Matrix())

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        sp, Mp = eli_counter_pose(s.c, t, look_up=1.0, phone_hand=False)
        s.c.apply(sp, ex_fear(t, .85, (), mouth=.15, breath=1), M=eli_M(), gaze=(0, -2))
        rise = smooth((t - 33.1) / 2.4)
        Mk = town.OBJ['shop_M'] @ T(-1.65, 2.45, 0)
        sk = thing_pose(s.k, t, hunch=1.0); sk['pelvis'] = [('move', (0, 0, -1.05 * (1 - rise)))]
        head_look(sk, 0, -6, roll=-10 * rise); s.k.apply(sk, ex_thing(t), M=Mk)
        hd = s.c.bone_w('head'); fw = (eli_M().to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = hd - fw * .55 + Vector((.18, 0, .12)) * 1.0
        world.place_camera(ctx.cam, pos, SL((-1.65, 2.6, 1.5)), lens=40, focus=5.2, fstop=3.5, shake=.004, t=t, seed=9)


@shot('LA', 36.00, 38.80, exposure=.55)
class LA:
    """then it laughed, exactly like her"""
    def setup(s, ctx): s.st = store_on(ctx); s.c = eli(ctx)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        sp, Mp = eli_counter_pose(s.c, t, look_up=1.0, phone_hand=False)
        s.c.apply(sp, ex_fear(t, 1.0, (), mouth=.3, breath=1.2), M=eli_M(), gaze=(4 * noise1(t, 3, 3), -2))
        f = face_w(s.c); fw = (eli_M().to_3x3() @ Vector((0, -1, 0))).normalized(); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + fw * (.5 - .12 * u) + Vector((.08, 0, -.02))
        world.place_camera(ctx.cam, pos, f, lens=70, focus=(pos - f).length, fstop=2.0, shake=.004, t=t, seed=10)


@shot('CM', 38.80, 42.00, exposure=.55)
class CM:
    """he covers his mouth and doesn't make a sound"""
    def setup(s, ctx): s.st = store_on(ctx); s.c = eli(ctx)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        c = s.c; sp, Mp = eli_counter_pose(c, t, look_up=1.0, phone_hand=False)
        k = smooth((t - 39.1) / .45)
        h = c.h; h.pose(sp)
        mouth = c.w2c(face_w(c)) + np.array([0, -.07, -.08])
        rest = h.bone_pos('upperarm_r') + np.array([-.05, -.05, -.5])
        arm_ik(h, sp, 'r', lerp(rest, mouth + np.array([-.07, -.05, -.11]), k), pole=(-.6, .2, -1)); fingers(sp, 'r', 15, thumb=10)
        if k > .3: sp['hand_r'] = [('aim', (.55, -.35, .75))]
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.0, breath=1.2), M=eli_M(), gaze=(0, -2))
        f = face_w(c); fw = (eli_M().to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = f + fw * .8 + Vector((-.2, 0, -.05))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.06)), lens=50, focus=(pos - f).length, fstop=2.4, shake=.004, t=t, seed=11)


@shot('SB', 42.00, 47.70, exposure=.55)
class SB:
    """the voice stops; something long and gray slides back into the shadows"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.k = thing_at(ctx, Matrix())

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        back = smooth((t - 44.2) / 2.6)
        Mk = town.OBJ['shop_M'] @ T(-1.45 - 1.35 * back, 2.75 + .1 * back, 0) @ Rz(-8 - 30 * back)
        sk = thing_pose(s.k, t, hunch=1.3); head_look(sk, 0, -12, roll=-16 * (1 - back)); s.k.apply(sk, ex_thing(t, .05), M=Mk)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.55, -1.2 + .5 * u, 1.5)); tgt = SL((-1.65, 2.6, 2.1))
        world.place_camera(ctx.cam, pos, tgt, lens=38, focus=(pos - tgt).length, fstop=8, shake=.003, t=t, seed=12)


@shot('RL', 47.70, 49.00, exposure=.55)
class RL:
    def setup(s, ctx): s.st = store_on(ctx); s.c = eli(ctx)

    def frame(s, ctx, t):
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        sp, Mp = eli_counter_pose(s.c, t, look_up=.6, phone_hand=False)
        sp['spine_02'] = sp.get('spine_02', []) + [('rx', 10 * smooth((t - 47.9) / .6))]
        s.c.apply(sp, ex_fear(t, .5, (48.5,), mouth=.25, breath=1.4), M=eli_M(), gaze=(0, 6))
        f = face_w(s.c); fw = (eli_M().to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = f + fw * 1.4 + Vector((.5, 0, -.15))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.25)), lens=40, focus=(pos - f).length, fstop=2.8, shake=.004, t=t, seed=13)


@shot('PH', 49.00, 51.55, exposure=.55)
class PH:
    """until his phone rang. It was his mom."""
    def setup(s, ctx):
        s.st = store_on(ctx)
        from shots_old import phone
        s.P = SL((-1.3, -2.25, 1.06)); s.M0 = Matrix.Translation(s.P) @ Rz(200) @ Rx(-90)
        s.ph = phone(s.M0)

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        on = t > 49.6
        bz = 1.0 if on and (t % 1.0) < .55 else 0.0
        D = Matrix.Translation((.0009 * bz * math.sin(t * 900), .0009 * bz * math.cos(t * 700), 0))
        move_phone(s.ph, D @ s.M0); phone_state(s.ph, 'call' if on else 'off', 1.0, light=.6)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = s.P + Vector((.25, .3 - .05 * u, .3 - .06 * u))
        world.place_camera(ctx.cam, pos, s.P, lens=50, focus=(pos - s.P).length, fstop=2.0, shake=.002, t=t, seed=14)


def phone_at_ear(c, sp, side='r'):
    h = c.h; sg = -1 if side == 'r' else 1; h.pose(sp)
    import shots as _s
    c.apply(sp, M=c.M); ear = c.w2c(_s.face_w(c)) + np.array([sg * .085, .06, -.03])
    arm_ik(h, sp, side, ear + np.array([0, -.03, -.13]), pole=(sg * .7, .2, -1))
    sp['hand_' + side] = [('aim', (sg * .1, .15, 1))]
    fingers(sp, side, 55, thumb=25); h.pose(sp)
    w = h.bone_pos('hand_' + side)
    Mp = Matrix.Translation(Vector(w + np.array([sg * .02, -.01, .08]))) @ Rz(90 * -sg) @ Rx(15)
    return c.M @ Matrix.Translation((0, 0, -c.ground)) @ Mp


@shot('PC', 51.55, 54.60, exposure=.55)
class PC:
    """'Eli, honey... you just called me from the porch.'"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        c = s.c; M = eli_M(); c.M = M
        sp = stand(c, t, seed=4, sway=.3); plant_feet(c, sp, stance=.12); head_look(sp, -6, 4)
        Mp = phone_at_ear(c, sp, 'r'); move_phone(s.ph, Mp); phone_state(s.ph, 'call', .4, light=0)
        dread = smooth((t - 53.3) / .8)
        c.apply(sp, ex_fear(t, .4 + .6 * dread, (52.4,), mouth=.1 + .2 * dread), M=M, gaze=(-10 * dread, 2))
        f = face_w(c); fw = (M.to_3x3() @ Vector((0, -1, 0))).normalized(); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = f + fw * (.85 - .25 * u) + Vector((.15, 0, -.03))
        world.place_camera(ctx.cam, pos, f, lens=55, focus=(pos - f).length, fstop=2.2, shake=.004, t=t, seed=15)


def porch_thing(ctx):
    d = Vector(mom_house()['door'])
    return thing_at(ctx, Matrix.Translation(d + Vector((.0, -.55, 0))) @ Matrix.Diagonal((1.08, 1.08, 1.08, 1)))


@shot('PO', 54.60, 58.10, exposure=1.35, mist=(20, 160), glow=.8, store=False)
class PO:
    """...on her porch, it waits at the door"""
    def setup(s, ctx):
        mom_porch(); s.k = porch_thing(ctx); d = Vector(mom_house()['door'])
        rain(ctx, d + Vector((-5, -10, -.2)), d + Vector((5, -.6, 7)), n=4200, seed=16)

    def frame(s, ctx, t):
        sk = thing_pose(s.k, t, hunch=1.1); head_look(sk, 0, 10, roll=8 * smooth((t - 56.4) / 1.0)); s.k.apply(sk, ex_thing(t), M=s.k.M)
        d = Vector(mom_house()['door']); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = d + Vector((-1.6 + .5 * u, -6.5 + 2.0 * u, 1.5)); tgt = d + Vector((0, 0, 1.7))
        world.place_camera(ctx.cam, pos, tgt, lens=32, focus=(pos - tgt).length, fstop=4, shake=.005, t=t, seed=16)
        ctx.rain.update(t, pos)


@shot('DO', 58.10, 62.75, exposure=1.3, mist=(20, 160), glow=.9, store=False)
class DO:
    """so it found someone who would: the door opens, warm light spills out over it"""
    def setup(s, ctx):
        mom_porch(); s.k = porch_thing(ctx); d = Vector(mom_house()['door']); s.d = d
        for o in bpy.data.objects:                      # hide the house's own door slab, replace with a hinged one
            if o.type == 'MESH' and o.active_material and o.active_material.name.startswith('pbr_door_t') and (o.matrix_world.translation - d).length < .4:
                o.hide_render = True
        import pbr
        s.door = rbox((1.0, .06, 2.1), pbr.pbr('door_t', 'floor_wood', size=.9, val=.45), Matrix(), bevel=.01)
        s.hinge = d + Vector((-.5, .12, 0))
        s.inside = world.light('POINT', d + Vector((.2, 1.6, 1.9)), d, 0, '#FFB46A', .15, 'mom_hall')
        rbox((2.4, 2.4, 2.6), mat('hall_mom', '#4A3A2C', .8), Matrix.Translation(d + Vector((0, 1.4, 1.3))), bevel=0).visible_camera = True
        rain(ctx, d + Vector((-4, -8, -.2)), d + Vector((4, -.6, 6)), n=3200, seed=17)

    def frame(s, ctx, t):
        op = smooth((t - 59.4) / 1.8)
        s.door.matrix_world = Matrix.Translation(s.hinge) @ Rz(-95 * op) @ T(.5, 0, 1.05)
        s.inside.data.energy = 450 * min(1, op * 3)
        lean = smooth((t - 60.6) / 1.4)
        sk = thing_pose(s.k, t, hunch=1.1 + .6 * lean); head_look(sk, 0, 6 - 20 * lean); s.k.apply(sk, ex_thing(t, .25 * lean), M=s.k.M)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = s.d + Vector((-1.25 + .2 * u, -2.6 + .4 * u, 1.35)); tgt = s.d + Vector((.15, .2, 1.6))
        world.place_camera(ctx.cam, pos, tgt, lens=28, focus=(pos - tgt).length, fstop=3.2, shake=.004, t=t, seed=17)
        ctx.rain.update(t, pos)


@shot('EN', 62.75, 68.10, exposure=.55)
class EN:
    """back in the store: Eli, phone at his ear, alone - seen from the dark aisle"""
    def setup(s, ctx):
        s.st = store_on(ctx); s.c = eli(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        from shots_old import move_phone, phone_state
        s.st.flicker(t, t_on=17.4, dead_after=24.0)
        c = s.c; M = eli_M(); c.M = M
        sp = stand(c, t, seed=4, sway=.2); plant_feet(c, sp, stance=.12); head_look(sp, -4, 0)
        Mp = phone_at_ear(c, sp, 'r'); move_phone(s.ph, Mp); phone_state(s.ph, 'call', .3, light=0)
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.25, breath=1), M=M, gaze=(0, 0))
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = SL((-1.65, 2.3 - 1.2 * u, 1.75)); tgt = SL((-1.65, -2.9, 1.55))
        world.place_camera(ctx.cam, pos, tgt, lens=30, focus=(pos - tgt).length, fstop=4, shake=.003, t=t, seed=18)
