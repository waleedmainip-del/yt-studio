"""THE 3AM RULES - 'Never look out your window'. Final clock = narration as generated."""
import math, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, T, Rz, Rx, Ry, S
import world, cabin, town, timeline as TL
from cast_h import person, mara, pale_thing, thing_pose, ex_thing, stand, plant_feet, ex_fear, ex_neutral, alive
from rig import arm_ik, fingers, head_look, look_at, breathe, blink, smooth, ease, noise1, lerp
FPS = 30
W = TL.at; WE = TL.end
NIGHT_FOG = (.010, .013, .022)
DUR = TL.duration()

# ---------------------------------------------------------------- world positions (town house #MARA at x=14, north side)
HX = 14.0; FRONT_Y = town.ROAD_W / 2 + 5.5                 # 9.0: front wall line
WIN = Vector((HX + 2.6, FRONT_Y, 1.54))                     # Mara's window (centre of the eye-level gap)
MARA_M = Matrix.Translation((HX + 2.6, FRONT_Y + .52, 0))   # standing at the window, facing the street (-Y)
LAMP_XY = Vector((HX + 2.6, -(town.ROAD_W / 2 + .5), 0))    # the last streetlight
THING_OUT = Matrix.Translation((HX + 2.6 + .15, -(town.ROAD_W / 2 - .25), 0)) @ Rz(180) @ Matrix.Diagonal((1.12, 1.12, 1.12, 1))
THING_IN = Matrix.Translation((HX + 2.6 + .12, FRONT_Y + 1.3, 0)) @ Matrix.Diagonal((1.08, 1.08, 1.08, 1))
THING_WIN = Matrix.Translation((HX + 2.6 + .3, FRONT_Y - .8, 0)) @ Rz(180) @ Matrix.Diagonal((1.12, 1.12, 1.12, 1))   # outside, bent to the glass


def lerp3(a, b, u): return Vector(a).lerp(Vector(b), u)


class Shot:
    def __init__(s, sid, t0, t1, env='night', door=0.0, fog=None, mist=(60, 200), exposure=0.0, glow=.5, set='town', mara=True):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.env = env; s.door = door; s.fog = fog or (NIGHT_FOG if env == 'night' else (.62, .67, .72))
        s.mist = mist; s.exposure = exposure; s.glow = glow; s.set = set; s.mara = mara

    def ltime(s, t): return t

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


def lamps_schedule():
    """every streetlight dies (far ones first) between 18.0 and 19.3 - all except the one across from Mara's house"""
    last = town.OBJ['last_lamp']; others = [L for L in town.OBJ['lamps'] if L is not last]
    others.sort(key=lambda L: -abs(L['x'] - LAMP_XY.x))
    town.LAMP_OFF = {L.name: 18.0 + 1.3 * i / max(1, len(others) - 1) for i, L in enumerate(others)}


def rain(ctx, lo, hi, n=2600, seed=1):
    ctx.rain = world.Rain(lo, hi, n=n, seed=seed)


def street_rain(ctx, seed=1, n=4200):
    rain(ctx, (LAMP_XY.x - 9, LAMP_XY.y - 3, -.2), (LAMP_XY.x + 9, FRONT_Y - .3, 7.5), n=n, seed=seed)


def mara_at(ctx):
    if 'mara' not in ctx.chars: ctx.chars['mara'] = mara('mara', MARA_M)
    return ctx.chars['mara']


def thing_at(ctx, M):
    if 'thing' not in ctx.chars:
        c = pale_thing('thing', M); ctx.chars['thing'] = c
    c = ctx.chars['thing']; c.M = M; return c


def mara_window_pose(c, t, peek=1.0, seed=3, fear=.5, hand=True):
    """Mara at the window: right hand up at the blinds, leaning in to the gap"""
    c.M = MARA_M
    sp = stand(c, t, seed=seed, sway=.45, breath=.3 + .25 * fear, amp=1.0 + .8 * fear); plant_feet(c, sp, stance=.1)
    sp['spine_02'] = sp.get('spine_02', []) + [('rx', 6 * peek)]
    if hand:
        h = c.h; h.pose(sp)
        tgt = c.w2c(WIN + Vector((.13, .3, -.05)))
        arm_ik(h, sp, 'r', tgt, pole=(-.6, .3, -1)); fingers(sp, 'r', 20, index=8, thumb=10)
    head_look(sp, -3, -2)
    alive(sp, t, seed, 1.0, fear)
    return sp


def pane_mirror(strength=.45):
    """an inside pane on Mara's window: normally invisible, in the reveal shots it reflects the room like night glass does"""
    m = bpy.data.materials.new('nightglass'); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED': N.remove(n)
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tr = N.new('ShaderNodeBsdfTransparent'); gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .015
    mx = N.new('ShaderNodeMixShader'); mx.inputs['Fac'].default_value = strength
    L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs['Surface'])
    rbox((1.0, .004, 1.4), m, Matrix.Translation(WIN + Vector((0, .05, .08))), bevel=0)
    return m


# =================================================================== HOOK
@shot('H1', 0.0, 3.45, exposure=.8, mist=(40, 220), glow=.7)
class H1:
    """cold open: a dark living room, the blinds up - and a pale, eyeless face bent down to the glass, looking in"""
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 20, raised=1.0)
        lamps_schedule()
        s.k = thing_at(ctx, THING_WIN)
        s.key = world.light('AREA', WIN + Vector((-.3, .9, .5)), WIN + Vector((0, -.6, .55)), 11, '#FFC08A', .5, 'h1_key'); s.key.visible_glossy = False
        s.rim = world.light('SPOT', WIN + Vector((.4, -3.6, 2.6)), WIN + Vector((0, -.7, .5)), 260, '#7FA0E8', .1, 'h1_rim'); s.rim.data.spot_size = math.radians(35); s.rim.visible_glossy = False
        rain(ctx, WIN + Vector((-2.2, -3.4, -1.6)), WIN + Vector((2.2, -.1, 2.6)), n=3000, seed=2)

    def frame(s, ctx, t):
        look = smooth((t - 2.9) / .45)
        sk = thing_pose(s.k, t, hunch=2.9 + .2 * look, seed=4)
        head_look(sk, 0, -38 + 6 * look, roll=-16 + 34 * look)
        s.k.apply(sk, ex_thing(t, .15 + .25 * look), M=THING_WIN)
        f = face_w_thing(s.k); u = ease(t / 3.45)
        pos = WIN + Vector((.22, 1.7 - .6 * u, -.15))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.12)), lens=32 + 10 * u, focus=(pos - f).length, fstop=8, shake=.003, t=t, seed=1)
        ctx.rain.update(t, pos)


def face_w(c):
    from shots_old import eyes_w
    l, r = eyes_w(c); return (l + r) / 2


@shot('H2', 3.45, 5.85, exposure=.9, mist=(25, 160), glow=.8)
class H2:
    """under the streetlight: the thing lifts its eyeless face"""
    def setup(s, ctx):
        s.c = thing_at(ctx, THING_OUT); lamps_schedule(); street_rain(ctx, 3)

    def frame(s, ctx, t):
        c = s.c; lift = smooth((t - 3.7) / 1.6)
        sp = thing_pose(c, t, hunch=1.0 - .5 * lift)
        head_look(sp, 0, -22 + 30 * lift, roll=6 * (1 - lift))
        c.apply(sp, ex_thing(t, 0.0), M=THING_OUT)
        hd = c.bone_w('head') + Vector((0, 0, .1)); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = hd + Vector((.25, 3.6 - .5 * u, -.55))
        world.place_camera(ctx.cam, pos, hd + Vector((0, 0, -.35)), lens=50, focus=(pos - hd).length, fstop=2.8, shake=.004, t=t, seed=2)
        ctx.rain.update(t, pos)


# =================================================================== TOWN
@shot('T1', 5.85, 9.10, exposure=1.0, mist=(25, 260), glow=.9)
class T1:
    def setup(s, ctx):
        lamps_schedule(); rain(ctx, (-40, -14, -.2), (-6, 14, 12), n=5200, seed=21)

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((-42, -1.6, 3.6), (-38.5, -1.4, 3.3), u)
        world.place_camera(ctx.cam, pos, (0, 1.0, 2.2), lens=30, fstop=8, focus=20, shake=.01, t=t, seed=31)
        ctx.rain.update(t, pos)


@shot('T3', 9.10, 12.60, exposure=.7, mist=(20, 120), mara=False)
class T3:
    """a father pulls his son away from their window and yanks the curtain shut"""
    def setup(s, ctx):
        lamps_schedule()
        Mh = town.OBJ['houses'][3]['M']; s.Mh = Mh
        s.son = person('son', Matrix(), 'son'); s.dad = person('father', Matrix(), 'father')
        s.Ms = Mh @ T(2.55, -2.95, 0); s.Md = Mh @ T(2.95, -2.2, 0) @ Rz(-15)
        cm = mat('curtain_t3', '#A8875E', .9, kind='fabric', sss=.2)
        s.cur = rbox((1.0, .02, 1.5), cm, Mh @ T(2.6, -3.25, 1.75), bevel=0)
        s.k0 = 10.75
        rain(ctx, (-2, -14, -.2), (8, -6, 7), n=3200, seed=22)

    def frame(s, ctx, t):
        k = smooth((t - s.k0) / .4)
        dad_in = smooth((t - (s.k0 - .9)) / .6)
        for c, M, seed in ((s.son, s.Ms, 6), (s.dad, s.Md, 7)):
            c.M = M; sp = stand(c, t, seed=seed); plant_feet(c, sp, stance=.1)
            h = c.h; h.pose(sp)
            if c is s.son:
                head_look(sp, 6 * k, 4 - 8 * k)
                arm_ik(h, sp, 'l', h.bone_pos('head') + np.array([.18, -.28, -.35]), pole=(.6, .3, -1)); fingers(sp, 'l', 40)
                c.apply(sp, ex_fear(t, .3 + .6 * k, (9.8,), mouth=.2), M=M @ T(0, .18 * k, 0), gaze=(0, 4))
            else:
                head_look(sp, 10, 0)
                arm_ik(h, sp, 'r', h.bone_pos('head') + np.array([-.25 + .2 * k, -.45, -.25]), pole=(-.6, .2, -1)); fingers(sp, 'r', 60)
                c.apply(sp, ex_fear(t, .8, (), mouth=.3), M=M @ T(0, .6 * (1 - dad_in), 0), gaze=(-8, 0))
        cw = .05 + .95 * smooth((t - (s.k0 + .25)) / .3)
        s.cur.matrix_world = s.Mh @ T(2.1 + .5 * cw, -3.25, 1.75) @ S(cw, 1, 1)
        win = s.Mh @ Vector((2.6, -3.5, 1.7)); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = win + Vector((-.3, -2.1 + .4 * u, -.2))
        world.place_camera(ctx.cam, pos, win + Vector((0, 0, -.1)), lens=50, focus=(pos - win).length, fstop=2.8, shake=.006, t=t, seed=33)
        ctx.rain.update(t, pos)


# =================================================================== MARA
SOFA = Matrix.Translation((HX - .6, FRONT_Y + 3.5 - .6, 0))


@shot('M1', 12.60, 15.90, exposure=.85, mist=(60, 200))
class M1:
    """Mara on the sofa, phone in hand, rolls her eyes at the town's rule"""
    def setup(s, ctx):
        lamps_schedule()
        s.c = mara_at(ctx)
        from shots_old import phone
        s.ph = phone(Matrix())
        rain(ctx, (HX - 4, FRONT_Y - 3, -.2), (HX + 4, FRONT_Y - .2, 4), n=1500, seed=5)

    def frame(s, ctx, t):
        from cast_h import seated_typing
        from shots_old import move_phone, phone_state
        c = s.c; c.M = SOFA
        sp = {}
        h = c.h
        if not hasattr(s, 'seat'):
            import props; s.seat = props.drop_z(SOFA.translation.x, SOFA.translation.y, 2.0) or .45
        hip_rest = h.head[h.b.bidx['thigh_l']][2]; drop = (s.seat + .07) - (hip_rest - c.ground)
        sp['pelvis'] = [('move', (0, .0, drop)), ('rx', -10)]
        sp['spine_01'] = [('rx', 12)]; sp['spine_02'] = [('rx', 6)]
        from rig import leg_ik, rest_ankle
        for sd, sg in (('l', 1), ('r', -1)):
            a = rest_ankle(h, sd).copy(); a[0] = sg * (.12 if sd == 'l' else .17); a[1] = -.5 - (.06 if sd == 'r' else 0)
            leg_ik(h, sp, sd, a, pole=(sg * .12, -1, .5), foot_yaw=sg * 10)
        breathe(sp, t, .28, 1.3)
        from cast_h import hold_phone
        h.pose(sp); Mp = hold_phone(c, sp, 'r', dist=.32, height=-.2)
        sp['upperarm_l'] = [('aim', (.25, -.3, -1))]; sp['lowerarm_l'] = [('aim', (-.2, -.8, -.3))]; fingers(sp, 'l', 35)
        roll = smooth((t - 14.0) / .5) * (1 - smooth((t - 15.2) / .4))
        head_look(sp, 4, 14 - 10 * roll); alive(sp, t, 7, .8)
        ex = ex_neutral(t, (13.2, 15.5)); ex['mouth-corner-puller'] = .35 * smooth((t - 14.4) / .5); ex['eyebrows-left-up'] = .3 * roll
        c.apply(sp, ex, M=SOFA, gaze=(6 * roll, 22 * roll))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', .7, light=.15)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = c.bone_w('spine_03') + Vector((0, 0, .1))
        pos = tgt + Vector((-1.6 + .3 * u, -2.6 + .5 * u, .15))
        world.place_camera(ctx.cam, pos, tgt, lens=35, focus=(pos - tgt).length, fstop=2.8, shake=.004, t=t, seed=41)


@shot('SL', 15.90, 21.25, exposure=1.0, mist=(30, 220), glow=.9, mara=True)
class SL:
    """the streetlights die one by one - all except one"""
    def setup(s, ctx):
        lamps_schedule(); rain(ctx, (HX - 10, -6, -.2), (HX + 30, 4, 8), n=5200, seed=6)

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = lerp3((HX - 9, 1.6, .55), (HX - 8.2, 1.5, .6), u)
        world.place_camera(ctx.cam, pos, (HX + 14, -.8, 2.6), lens=28, fstop=8, focus=25, shake=.006, t=t, seed=42)
        ctx.rain.update(t, pos)


@shot('BL', 21.25, 23.30, exposure=1.0, mist=(40, 200))
class BL:
    """her fingers part the slats"""
    def setup(s, ctx):
        lamps_schedule(); s.c = mara_at(ctx)
        rain(ctx, WIN + Vector((-3, -8, -1.6)), WIN + Vector((3, -.2, 3)), n=2600, seed=7)

    def frame(s, ctx, t):
        import mara_house
        g = smooth((t - 21.55) / .5)
        c = s.c; sp = mara_window_pose(c, t, peek=g)
        c.apply(sp, ex_fear(t, .35, (22.4,), mouth=.05), M=MARA_M, gaze=(0, -3))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0)); mara_house.set_blinds(2.6, 70, gap=2.2 * g, gap_z=f.z - .01)
        pos = f + Vector((.32, .42 - .1 * u, .02))
        world.place_camera(ctx.cam, pos, WIN + Vector((.05, 0, 0)), lens=40, focus=(pos - WIN).length, fstop=11, shake=.004, t=t, seed=43)
        ctx.rain.update(t, pos)


class POV:
    """through the gap in the blinds: telephoto on the last streetlight"""
    def pov_setup(s, ctx, thing=True):
        import mara_house; mara_house.set_blinds(2.6, 10, gap=2.4, gap_z=WIN.z)
        for o in bpy.data.objects:
            if o.type == 'MESH' and o.active_material and 'glass' in o.active_material.name.lower() and (o.matrix_world.translation - WIN).length < 1.6: o.hide_render = True
        lamps_schedule(); street_rain(ctx, 8)
        s.c = thing_at(ctx, THING_OUT) if thing else None

    def pov_cam(s, ctx, t, lens=70, push=.0):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = WIN + Vector((.24, .5 - push * u, .0))
        tgt = LAMP_XY + Vector((0, 0, 1.55))
        world.place_camera(ctx.cam, pos, tgt, lens=lens, focus=(pos - tgt).length, fstop=22.0, shake=.003, t=t, seed=44)
        ctx.rain.update(t, pos)


@shot('CR1', 23.30, 27.45, exposure=1.5, mist=(25, 180), glow=.9)
class CR1(POV):
    def setup(s, ctx): s.pov_setup(ctx)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -8); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        s.pov_cam(ctx, t, lens=55 + 25 * ease((t - s.t0) / (s.t1 - s.t0)))


class Near:
    """close coverage of the thing under the lamp (it stays perfectly dry: no drops land on it)"""
    def near_setup(s, ctx):
        lamps_schedule(); s.c = thing_at(ctx, THING_OUT); street_rain(ctx, 9, n=3400)


@shot('CR2', 27.45, 30.15, exposure=1.0, mist=(20, 150), glow=.8)
class CR2(Near):
    def setup(s, ctx): s.near_setup(ctx)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -8); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        hd = s.c.bone_w('head'); ft = s.c.M.translation; u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = Vector((ft.x - .7 + .25 * u, ft.y + 1.9 - .3 * u, .22))
        tgt = Vector((ft.x, ft.y, hd.z * (.55 + .35 * u)))
        world.place_camera(ctx.cam, pos, tgt, lens=20, focus=(pos - tgt).length, fstop=8, shake=.004, t=t, seed=45)
        ctx.rain.update(t, pos)


@shot('CR3', 30.15, 32.50, exposure=1.0, mist=(20, 150), glow=.8)
class CR3(Near):
    def setup(s, ctx): s.near_setup(ctx)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -8); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        a = s.c.bone_w('spine_02'); b = s.c.bone_w('neck_01'); u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = a.lerp(b, u)
        fw = (THING_OUT.to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = tgt + fw * .95 + Vector((.32, 0, -.1))
        world.place_camera(ctx.cam, pos, tgt, lens=45, focus=(pos - tgt).length, fstop=8, shake=.003, t=t, seed=46)
        ctx.rain.update(t, pos)


@shot('CR4', 32.50, 34.05, exposure=1.05, mist=(20, 150), glow=.8)
class CR4(Near):
    """and no eyes"""
    def setup(s, ctx): s.near_setup(ctx)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, 4); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        f = face_w_thing(s.c); u = ease((t - s.t0) / (s.t1 - s.t0))
        fw = (THING_OUT.to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = f + fw * (.62 - .15 * u) + Vector((.04, 0, -.03))
        world.place_camera(ctx.cam, pos, f, lens=60, focus=(pos - f).length, fstop=2.2, shake=.003, t=t, seed=47)
        ctx.rain.update(t, pos)


def face_w_thing(c):
    h = c.h; i = h.b.bidx['head']
    p = c.c2w(h.G[i][:3, :3] @ (h.head[i] + np.array([0, -.09, .09])) + h.G[i][:3, 3])
    return p


@shot('CR5', 34.05, 36.15, exposure=.6, mist=(25, 200), glow=.9)
class CR5:
    """from behind it: it is facing her lit window"""
    def setup(s, ctx):
        lamps_schedule(); s.c = thing_at(ctx, THING_OUT); street_rain(ctx, 10)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -2); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        hd = s.c.bone_w('head'); u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = hd + Vector((-.55 + .15 * u, -1.6 + .25 * u, .15))
        world.place_camera(ctx.cam, pos, WIN + Vector((0, 0, .2)), lens=35, focus=(pos - WIN).length, fstop=5.6, shake=.004, t=t, seed=48)
        ctx.rain.update(t, pos)


@shot('CR6', 36.15, 40.85, exposure=1.5, mist=(25, 180), glow=.9)
class CR6(POV):
    """it slowly raises one long finger and points at her"""
    def setup(s, ctx): s.pov_setup(ctx)

    def frame(s, ctx, t):
        pt = smooth((t - 36.6) / (W('pointed') - 36.6))
        sp = thing_pose(s.c, t, hunch=1 - .4 * pt, point=pt, side='r', target=s.c.w2c(WIN))
        head_look(sp, 0, -4 + 4 * pt); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        s.pov_cam(ctx, t, lens=80 + 25 * ease((t - s.t0) / (s.t1 - s.t0)))


@shot('MF', 40.85, 43.60, exposure=.8, mist=(40, 200))
class MF:
    """Mara froze (seen from outside, through the wet glass and the gap) - kept sharp"""
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 70, gap=1.0, gap_z=WIN.z)
        lamps_schedule(); s.c = mara_at(ctx)
        s.street = world.light('AREA', WIN + Vector((.4, -3.2, .5)), WIN, 9, '#FFC08A', .6, 'mf_street')
        rain(ctx, WIN + Vector((-1.2, -2.4, -1.4)), WIN + Vector((1.2, -.15, 1.4)), n=2400, seed=11)

    def frame(s, ctx, t):
        import mara_house
        c = s.c; sp = mara_window_pose(c, t, peek=1.0)
        c.apply(sp, ex_fear(t, .95, (), mouth=.22, breath=1.0), M=MARA_M, gaze=(0, -4))
        f = face_w(c); u = ease((t - s.t0) / (s.t1 - s.t0)); mara_house.set_blinds(2.6, 70, gap=2.2, gap_z=f.z - .01)
        pos = f + Vector((-.06, -1.25 + .3 * u, -.03))
        world.place_camera(ctx.cam, pos, f, lens=60, focus=(pos - f).length, fstop=11, shake=.002, t=t, seed=49)
        ctx.rain.update(t, pos)


@shot('RN', 43.60, 47.05, exposure=1.05, mist=(15, 120), glow=1.0)
class RN:
    """it was pouring rain: the lamp cone, the puddles"""
    def setup(s, ctx):
        lamps_schedule(); rain(ctx, LAMP_XY + Vector((-3, -2.5, -.2)), LAMP_XY + Vector((3, 2.5, 5)), n=6000, seed=12)
        s.c = thing_at(ctx, THING_OUT)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -6); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = LAMP_XY + Vector((-.2, .5, .1 + 2.2 * u))
        pos = LAMP_XY + Vector((-2.4, 2.6, .25 + .5 * u))
        world.place_camera(ctx.cam, pos, tgt, lens=35, focus=(pos - tgt).length, fstop=2.8, shake=.004, t=t, seed=50)
        ctx.rain.update(t, pos)


@shot('DRY', 47.05, 49.65, exposure=1.05, mist=(15, 120), glow=.9)
class DRY(Near):
    """...but it was completely dry"""
    def setup(s, ctx): s.near_setup(ctx)

    def frame(s, ctx, t):
        sp = thing_pose(s.c, t); head_look(sp, 0, -6); s.c.apply(sp, ex_thing(t), M=THING_OUT)
        sh = s.c.bone_w('spine_03'); u = ease((t - s.t0) / (s.t1 - s.t0))
        fw = (THING_OUT.to_3x3() @ Vector((0, -1, 0))).normalized()
        pos = sh + fw * (1.9 - .35 * u) + Vector((1.1, 0, -.25))
        world.place_camera(ctx.cam, pos, sh + Vector((0, 0, -.1)), lens=35, focus=(pos - sh).length, fstop=8, shake=.003, t=t, seed=51)
        ctx.rain.update(t, pos)


@shot('NV', 49.65, 51.85, exposure=1.5, mist=(25, 180), glow=.9)
class NV(POV):
    """...because it was never outside: the same view, nothing under the lamp"""
    def setup(s, ctx): s.pov_setup(ctx, thing=False)

    def frame(s, ctx, t): s.pov_cam(ctx, t, lens=95)


LAMP_W = Vector((HX + 1.55, FRONT_Y + 3.5 - 1.25, 1.68))


@shot('LMP', 51.85, 53.10, exposure=.95, mist=(60, 200))
class LMP:
    """her lamp was on"""
    def setup(s, ctx):
        lamps_schedule(); s.c = mara_at(ctx)

    def frame(s, ctx, t):
        c = s.c; sp = mara_window_pose(c, t); c.apply(sp, ex_fear(t, .9, (), mouth=.2), M=MARA_M)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = LAMP_W + Vector((-.27 + .1 * u, 1.15 - .15 * u, -.22))
        tgt = MARA_M.translation + Vector((0, 0, 1.35))
        world.place_camera(ctx.cam, pos, tgt, lens=32, focus=(pos - tgt).length, fstop=8, shake=.003, t=t, seed=52)


@shot('MIR', 53.10, 56.00, exposure=1.0, mist=(60, 200))
class MIR:
    """a window at night is a mirror: in the glass, behind her shoulder, it stands"""
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 18, gap=0.0, raised=.8)
        lamps_schedule(); s.c = mara_at(ctx); s.k = thing_at(ctx, THING_IN @ T(0, .3, 0)); s.MK = s.k.M; pane_mirror(.5)
        s.fill = world.light('AREA', WIN + Vector((-.6, .15, .7)), WIN + Vector((0, 1.3, .4)), 18, '#9FB2D8', .5, 'mir_fill')
        rain(ctx, WIN + Vector((-3, -8, -1.6)), WIN + Vector((3, -.3, 3)), n=2000, seed=13)

    def frame(s, ctx, t):
        c = s.c; sp = mara_window_pose(c, t, peek=.3, hand=False); c.apply(sp, ex_fear(t, .95, (), mouth=.25, breath=1), M=MARA_M, gaze=(0, -2))
        tgt_m = c.bone_w('neck_01')
        sk = thing_pose(s.k, t, hunch=1.3, point=.85, side='r', target=s.k.w2c(tgt_m + Vector((0, .05, .05))))
        head_look(sk, 0, -18); s.k.apply(sk, ex_thing(t, .1), M=s.MK)
        u = ease((t - s.t0) / (s.t1 - s.t0))
        hd = c.bone_w('head')
        pos = Vector((hd.x - .26, hd.y + .42 - .06 * u, hd.z + .1))
        world.place_camera(ctx.cam, pos, WIN + Vector((.02, 0, .08)), lens=35, focus=(pos - WIN).length * 2, fstop=4.5, shake=.003, t=t, seed=53)
        ctx.rain.update(t, pos)


@shot('BEH', 56.00, 58.55, exposure=.95, mist=(60, 200))
class BEH:
    """it was standing right behind her"""
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 70, gap=1.0, gap_z=WIN.z)
        lamps_schedule(); s.c = mara_at(ctx); s.k = thing_at(ctx, THING_IN)

    def frame(s, ctx, t):
        import mara_house
        c = s.c; sp = mara_window_pose(c, t, peek=1.0); c.apply(sp, ex_fear(t, .9, (), mouth=.2, breath=1), M=MARA_M, gaze=(0, -4))
        tgt_m = c.bone_w('neck_01')
        lean = smooth((t - 56.3) / 1.6)
        sk = thing_pose(s.k, t, hunch=1.2 + .6 * lean, point=.9, side='r', target=s.k.w2c(tgt_m + Vector((0, .04, .04))))
        head_look(sk, 0, -20 - 15 * lean); s.k.apply(sk, ex_thing(t, .15 + .4 * lean), M=THING_IN)
        fl = 1.0 if t < 58.15 else (0.0 if t > 58.32 else .3 * abs(math.sin(t * 90)))
        mara_house.OBJ['lamp'].data.energy = 70 * fl; mara_house.OBJ['lamp_up'].data.energy = 25 * fl
        mara_house.OBJ['shade'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.6 * fl
        u = ease((t - s.t0) / (s.t1 - s.t0))
        tgt = WIN + Vector((.05, .7, -.1))
        pos = tgt + Vector((-2.3 + .4 * u, 1.55 - .2 * u, -.05))
        world.place_camera(ctx.cam, pos, tgt, lens=28, focus=(pos - tgt).length, fstop=4, shake=.004, t=t, seed=54)


# =================================================================== MORNING
@shot('MR1', 58.55, 61.30, env='dawn', exposure=.2, mist=(40, 200), glow=.4)
class MR1:
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 0, raised=1.0); mara_house.set_blinds(-2.6, 0, raised=1.0)
        s.day = world.light('AREA', (HX, FRONT_Y - 2.0, 2.0), (HX, FRONT_Y + 2, 1.0), 900, '#C9D6E6', 6.0, 'day_spill')

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = Vector((HX - 3.2 + .4 * u, FRONT_Y + 3.15, 1.65)); tgt = Vector((HX + 1.5, FRONT_Y + .5, 1.2))
        world.place_camera(ctx.cam, pos, tgt, lens=24, focus=(pos - tgt).length, fstop=5.6, shake=.002, t=t, seed=61)


@shot('MR2', 61.30, 62.85, env='dawn', exposure=.2, mist=(40, 200), glow=.5)
class MR2:
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 0, raised=1.0); mara_house.set_blinds(-2.6, 0, raised=1.0)
        s.day = world.light('AREA', (HX, FRONT_Y - 2.0, 2.0), (HX, FRONT_Y + 2, 1.0), 900, '#C9D6E6', 6.0, 'day_spill')

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = LAMP_W + Vector((-1.7 + .2 * u, 1.05, -.15)); tgt = LAMP_W + Vector((.5, -1.0, -.45))
        world.place_camera(ctx.cam, pos, tgt, lens=26, focus=(pos - tgt).length, fstop=8, shake=.002, t=t, seed=62)


@shot('MR3', 62.85, 64.98, env='dawn', exposure=.2, mist=(40, 200), glow=.4)
class MR3:
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 0, raised=1.0); mara_house.set_blinds(-2.6, 0, raised=1.0)
        s.day = world.light('AREA', (HX, FRONT_Y - 2.0, 2.0), (HX, FRONT_Y + 2, 1.0), 900, '#C9D6E6', 6.0, 'day_spill')
        # long finger streaks left on the inside of the glass
        sm = bpy.data.materials.new('smear'); bs = next(n for n in sm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        bs.inputs['Base Color'].default_value = (.8, .8, .8, 1); bs.inputs['Alpha'].default_value = .18; bs.inputs['Roughness'].default_value = .5
        for k in range(4):
            rbox((.012, .002, .32 - .04 * abs(k - 1.5)), sm, Matrix.Translation(WIN + Vector((-.05 + .035 * k, .07, -.1 - .02 * abs(k - 1.5)))) @ Ry(8), bevel=0)

    def frame(s, ctx, t):
        u = ease((t - s.t0) / (s.t1 - s.t0))
        pos = WIN + Vector((-.25, 2.2 - .9 * u, -.05)); world.place_camera(ctx.cam, pos, WIN + Vector((0, 0, -.05)), lens=35, focus=(pos - WIN).length - .1, fstop=3.5, shake=.002, t=t, seed=63)


@shot('END', 64.98, 70.40, exposure=1.0, mist=(60, 200))
class END:
    """you, looking at a dark window. In the glass, behind you, it leans in."""
    def setup(s, ctx):
        import mara_house; mara_house.set_blinds(2.6, 18, raised=.85)
        lamps_schedule(); pane_mirror(.55)
        s.cam_pos = WIN + Vector((.0, .95, -.02))
        s.key = world.light('AREA', WIN + Vector((.5, .25, .9)), WIN + Vector((-.2, 1.9, .5)), 30, '#A9BCE0', .6, 'end_key')
        s.k = thing_at(ctx, Matrix.Translation((WIN.x - .3, WIN.y + 1.75, 0)) @ Matrix.Diagonal((1.08, 1.08, 1.08, 1)))
        rain(ctx, WIN + Vector((-3, -8, -1.6)), WIN + Vector((3, -.3, 3)), n=2000, seed=14)

    def frame(s, ctx, t):
        lean = smooth((t - 65.6) / 3.2)
        sk = thing_pose(s.k, t, hunch=1.0 + 1.0 * lean)
        head_look(sk, 8 * lean, -10 - 25 * lean, roll=10 * lean)
        s.k.apply(sk, ex_thing(t, .5 * smooth((t - 67.8) / 1.2)), M=s.k.M)
        world.place_camera(ctx.cam, s.cam_pos, WIN + Vector((0, 0, .05)), lens=40, focus=1.2, fstop=4, shake=.002, t=t, seed=64)
        ctx.rain.update(t, s.cam_pos)
