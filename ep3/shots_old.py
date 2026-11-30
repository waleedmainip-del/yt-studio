"""Shot list for 'Don't Open the Door'. Times are seconds on the final timeline (30 fps)."""
import math, numpy as np, bpy, os
from mathutils import Vector, Matrix
import lib
from lib import *
import cabin, world, cast_h, rig
from cabin import Z0, DOOR, PEEP_Z, TABLE, HALL
from rig import keys, smooth, ease, noise1, blink, head_look, arm_ik, fingers, relaxed_arms, breathe, leg_ik, rest_ankle
from cast_h import (daniel, ex_neutral, ex_fear, ex_uncanny, ex_focus, stand, plant_feet, seated_typing, at_peephole,
                    hold_phone, Walker)

FPS = 30
KNOCKS = [11.55, 12.10, 12.68]
FLASH = 18.30
OUT_T = 37.55     # lamp dies
FLASH2 = 38.42    # lightning in the dark (two silhouettes)
HERE = os.path.dirname(os.path.abspath(__file__))
NIGHT_FOG = (.010, .013, .022)


class Shot:
    def __init__(s, sid, t0, t1, env='night', door=0.0, fog=None, mist=(60, 200), exposure=0.0, glow=.5):
        s.id = sid; s.t0 = t0; s.t1 = t1; s.env = env; s.door = door; s.fog = fog or (NIGHT_FOG if env == 'night' else (.62, .67, .72))
        s.mist = mist; s.exposure = exposure; s.glow = glow

    @property
    def frames(s): return range(int(round(s.t0 * FPS)), int(round(s.t1 * FPS)))


SHOTS = {}


def shot(sid, t0, t1, **kw):
    def deco(cls):
        K = type('Shot' + sid, (cls, Shot), {})
        o = K(sid, t0, t1, **kw); SHOTS[sid] = o; return cls
    return deco


# ------------------------------------------------------------------ shared builders
def phone(M):
    before = set(bpy.data.objects.keys())
    body = mat('phone_body', '#15171A', .3, metal=.3, coat=.5)
    rbox((.074, .009, .155), body, M, bevel=.008, name='phone')
    rbox((.07, .0092, .151), mat('phone_rim', '#3A3D42', .25, metal=.9), M, bevel=.007, name='phone_rim')
    scr = bpy.data.materials.new('phone_screen'); nt = scr.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); em.name = 'em'
    tx = N.new('ShaderNodeTexImage'); tx.name = 'tx'; tx.image = bpy.data.images.load(os.path.join(HERE, 'tex', 'phone_lock.png'), check_existing=True)
    gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .05; gl.inputs['Color'].default_value = (.05, .05, .05, 1)
    ad = N.new('ShaderNodeAddShader')
    L.new(tx.outputs['Color'], em.inputs['Color']); L.new(em.outputs[0], ad.inputs[0]); L.new(gl.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], out.inputs['Surface'])
    em.inputs['Strength'].default_value = 0.0
    cabin.uv_plane(.066, .143, scr, M @ T(0, -.0052, 0), 'phone_screen')
    lt = world.light('AREA', (M @ Vector((0, -.05, 0))), (M @ Vector((0, -1, 0))), 0.0, '#CFDCFF', .08, 'phone_light')
    parts = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before]
    return dict(mat=scr, light=lt, M0=M.copy(), parts=parts, base={o.name: o.matrix_world.copy() for o in parts})


def phone_state(ph, state, strength=1.0, light=0.0):
    nt = ph['mat'].node_tree
    if state == 'off':
        nt.nodes['em'].inputs['Strength'].default_value = 0.0; ph['light'].data.energy = 0.0; return
    nt.nodes['tx'].image = bpy.data.images.load(os.path.join(HERE, 'tex', 'phone_%s.png' % state), check_existing=True)
    nt.nodes['em'].inputs['Strength'].default_value = 1.6 * strength
    ph['light'].data.energy = 4.0 * strength * light


def move_phone(ph, M):
    D = M @ ph['M0'].inverted()
    for o in ph['parts']: o.matrix_world = D @ ph['base'][o.name]


def daniel_at(ctx, name='daniel', wet=False, subsurf=1):
    fake = name in ('double', 'inside', 'fake') or (name == 'daniel' and getattr(ctx, 'fake_main', False))
    if name not in ctx.chars:
        ctx.chars[name] = daniel(name, Matrix(), wet=wet, subsurf=subsurf, fake=fake)
    return ctx.chars[name]


def eyes_w(c):
    h = c.h; o = next(o for p, o in zip(h.proxies, h.objs[1:]) if p['kind'] == 'eyes')
    n = len(o.data.vertices); co = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    l = o.matrix_world @ Vector(co[c.eye_idx[0]].mean(0)); r = o.matrix_world @ Vector(co[c.eye_idx[1]].mean(0))
    return l, r


def face_w(c):
    """world position between the eyes"""
    l, r = eyes_w(c); return (l + r) / 2


def solve_root_for(c, sp_fn, want_w, M_base, iters=3, point='face'):
    """shift root (world XY) so the chosen face point lands at want_w"""
    M = M_base.copy()
    for _ in range(iters):
        c.M = M; sp = sp_fn(M); c.apply(sp, M=M)
        cur = face_w(c) if point == 'face' else eyes_w(c)[1]
        d = Vector(want_w) - cur
        M = Matrix.Translation((d.x, d.y, 0)) @ M
    return M


# ------------------------------------------------------------------ S01 hook: the cabin in the storm
@shot('01', 0.0, 3.70, mist=(7, 60), exposure=1.35)
class S01:
    def setup(s, ctx):
        ctx.rain = world.Rain((-6, -12.5, -.2), (5, -1.2, 6), n=2400, seed=1)
        ctx.L.strike(3.05, .3)

    def frame(s, ctx, t):
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((-3.4, -11.2, .85), (-2.6, -8.9, 1.05), ease(u))
        world.place_camera(ctx.cam, pos, (.3, .2, 1.9), lens=30, focus=9.5, fstop=4, shake=.015, t=t, seed=1)
        ctx.rain.update(t, pos)


def lerp3(a, b, u): return Vector(a).lerp(Vector(b), u)


# ------------------------------------------------------------------ S02 Daniel typing at night
@shot('02', 3.70, 5.62, mist=(60, 200), exposure=0.55)
class S02:
    def setup(s, ctx):
        c = daniel_at(ctx)
        ch = cabin.OBJ['chair']
        s.seat = ch.translation + Vector((0, 0, .51))
        s.M = Matrix.Translation(Vector((s.seat.x, s.seat.y + .04, Z0))) @ Matrix.Rotation(math.radians(186), 4, 'Z')
        s.kb = Vector((TABLE.x + .12, TABLE.y - .14, Z0 + .795))

    def frame(s, ctx, t):
        c = ctx.chars['daniel']; c.M = s.M
        sp = seated_typing(c, t, None, s.kb, .51 - .0)
        c.apply(sp, ex_focus(t, (4.35,)), M=s.M, gaze=(0, -8))
        u = (t - s.t0) / (s.t1 - s.t0)
        f = face_w(c)
        pos = lerp3((-2.72, 2.92, 1.68), (-2.6, 2.75, 1.64), ease(u))
        world.place_camera(ctx.cam, pos, f + Vector((.3, -.3, -.12)), lens=32, focus=(pos - f).length, fstop=2.0, shake=.006, t=t, seed=2)


# ------------------------------------------------------------------ S03 aerial: end of a forest road
@shot('03', 5.62, 9.18, mist=(6, 70), exposure=1.5, glow=.8)
class S03:
    """ground level, far down the forest road: the cabin's one lit window at the end of it"""
    def setup(s, ctx):
        ctx.L.strike(8.55, .35)
        ctx.rain = world.Rain((-5, -34, -.2), (5, -14, 6), n=2600, seed=3)

    def frame(s, ctx, t):
        u = (t - s.t0) / (s.t1 - s.t0)
        y0, y1 = -31.0, -27.5
        pos = lerp3((cabin.road_x(y0) - .55, y0, 1.45), (cabin.road_x(y1) - .5, y1, 1.5), ease(u))
        world.place_camera(ctx.cam, pos, (DOOR['x'] - .4, 0.0, 1.9), lens=55, focus=29, fstop=5.6, shake=.01, t=t, seed=3)
        ctx.rain.update(t, pos)


# ------------------------------------------------------------------ S04 clock 3:07
@shot('04', 9.18, 10.80, exposure=0.60)
class S04:
    def setup(s, ctx):
        cp = cabin.OBJ['clock_c']; s.cp = cp
        dark = mat('hands', '#141210', .4, metal=.4)
        red = mat('sechand', '#8A1B16', .4)
        def hand(L, w, ang, m, dy):
            a = math.radians(ang)
            d = Vector((-math.sin(a), 0, math.cos(a)))
            M = T(cp + Vector((0, .03 + dy, 0)) + d * L * .38) @ Matrix.Rotation(-a, 4, 'Y')
            return rbox((w, .003, L), m, M, bevel=0)
        hand(.12, .012, (3 + 7 / 60) * 30, dark, .002)
        hand(.16, .008, 7 * 6 + 27 / 60 * 6, dark, .004)
        s.sec = hand(.17, .003, 0, red, .006); s.sec_base = s.sec.matrix_world.copy()
        sphere(.008, dark, T(cp + Vector((0, .04, 0))))

    def frame(s, ctx, t):
        sec = 27 + math.floor((t - s.t0) * 1.0 + .5)
        a = math.radians(sec * 6)
        L = .17; d = Vector((-math.sin(a), 0, math.cos(a)))
        s.sec.matrix_world = T(s.cp + Vector((0, .036, 0)) + d * L * .38) @ Matrix.Rotation(-a, 4, 'Y')
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((-.47, 1.0, 2.47), (-.5, .8, 2.5), ease(u))
        world.place_camera(ctx.cam, pos, s.cp + Vector((0, 0, -.01)), lens=55, focus=(pos - s.cp).length, fstop=2.8, shake=.004, t=t, seed=4)


# ------------------------------------------------------------------ S05 the knocks (door from inside)
@shot('05', 10.80, 13.38, exposure=0.60)
class S05:
    def setup(s, ctx):
        c = daniel_at(ctx, 'double', wet=True, subsurf=0)
        s.M = Matrix.Translation((DOOR['x'] + .02, -.42, Z0)) @ Matrix.Rotation(math.pi, 4, 'Z')
        s.parts = cabin.OBJ['door_parts']
        s.base = {o.name: o.matrix_world.copy() for o in s.parts}
        dust = mat('dust', '#CFC6B8', .9, alpha=.9)
        rng = np.random.default_rng(4)
        s.dust = []
        for k in range(26):
            p = Vector((DOOR['x'] + rng.uniform(-.45, .45), .3 + rng.uniform(0, .08), Z0 + DOOR['h'] + .04))
            o = sphere(.0018 + rng.random() * .002, dust, T(p), sub=1); o.visible_shadow = False
            s.dust.append((o, p, KNOCKS[k % 3] + rng.uniform(0, .1), rng.uniform(.25, .5)))

    def frame(s, ctx, t):
        c = ctx.chars['double']
        sp = stand(c, t, seed=5)
        c.apply(sp, ex_uncanny(t), M=s.M)
        jit = 0.0
        for kt in KNOCKS:
            x = t - kt
            if 0 <= x < .25: jit += math.exp(-x / .04) * math.sin(x * 140)
        R = Matrix.Translation((0, .0015 * jit, 0)) @ Matrix.Rotation(math.radians(.08 * jit), 4, 'X')
        piv = Vector((DOOR['x'], .22, Z0 + 1.0))
        D = T(piv) @ R @ T(-piv)
        for o in s.parts: o.matrix_world = D @ s.base[o.name]
        for o, p, t0, sp_ in s.dust:
            x = t - t0
            if x < 0: o.matrix_world = T(p) @ Matrix.Scale(.001, 4)
            else: o.matrix_world = T(p + Vector((noise1(t, hash(o.name) % 97, 2) * .02, .05 * x, -sp_ * x - .5 * x * x * .4)))
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((1.55, 2.45, 1.38), (1.35, 1.95, 1.42), ease(u))
        world.place_camera(ctx.cam, pos, (DOOR['x'] - .05, .2, 1.32), lens=38, focus=(pos - Vector((DOOR['x'], .22, 1.4))).length, fstop=2.8, shake=.008, t=t, seed=5)


# ------------------------------------------------------------------ S06 Daniel at the peephole
def peephole_root(c, t, pull=0.0):
    knob = Vector((DOOR['x'] + DOOR['w'] / 2 - .1, .2, Z0 + DOOR['h'] / 2 - .08))
    door_pt = Vector((DOOR['x'] - .27, .19, PEEP_Z + .06))
    want = Vector((DOOR['x'], .135 + .03, PEEP_Z))
    fn = lambda M: at_peephole(c, t, knob_world=knob, door_pt_world=door_pt, pull=pull)
    M0 = Matrix.Translation((DOOR['x'] + .03, .45, Z0))
    return solve_root_for(c, fn, want, M0, point='reye'), fn


@shot('06', 13.38, 15.00, exposure=0.60)
class S06:
    def setup(s, ctx):
        c = daniel_at(ctx)
        s.M, s.fn = peephole_root(c, s.t0)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        u = (t - s.t0) / (s.t1 - s.t0)
        c.M = s.M; sp = s.fn(s.M); c.apply(sp, ex_fear(t, .45, (13.9,)), M=s.M, gaze=(0, 3))
        f = face_w(c)
        pos = lerp3((-.52, 1.05, 2.06), (-.32, .85, 2.06), ease(u))
        world.place_camera(ctx.cam, pos, f + Vector((.08, -.04, -.02)), lens=42, focus=(pos - f).length, fstop=2.2, shake=.006, t=t, seed=6)


# ------------------------------------------------------------------ S07 peephole POV (back turned -> lightning -> facing)
@shot('07', 15.00, 21.05, mist=(3, 26), exposure=.35, glow=.7)
class S07:
    def setup(s, ctx):
        c = daniel_at(ctx, 'double', wet=True)
        ctx.rain = world.Rain((-2.2, -4.5, -.1), (3.4, -.35, 3.4), n=2600, seed=7)
        ctx.L.strike(FLASH, 1.0)

    def frame(s, ctx, t):
        c = ctx.chars['double']
        if t < FLASH + .07:
            M = Matrix.Translation((DOOR['x'] + .1, -1.6, Z0)) @ Matrix.Rotation(math.radians(8), 4, 'Z')
            sp = stand(c, t, seed=9, sway=1.4); head_look(sp, 0, 14)
            c.apply(sp, {}, M=M)
        else:
            x = t - FLASH
            y = -.5 + .06 * ease(min(1, x / 2.6))
            M = Matrix.Translation((DOOR['x'] + .01, y, Z0)) @ Matrix.Rotation(math.pi, 4, 'Z')
            sp = stand(c, t, seed=9, sway=.3); head_look(sp, 0, 9, roll=4 * ease(min(1, x / 2.2)))
            sp['spine_01'] = sp.get('spine_01', []) + [('rx', 4 * ease(min(1, x / 2.6)))]
            c.apply(sp, ex_uncanny(t, .22 + .1 * ease(min(1, x / 2.5))), M=M)
        pos = Vector((DOOR['x'], -.03, PEEP_Z))
        world.fisheye(ctx.cam, pos, pos + Vector((0, -1, -.06)), fov=128)
        ctx.rain.update(t, pos)


# ------------------------------------------------------------------ S09 ECU 'same face'
@shot('09', 21.05, 21.90, mist=(4, 30), exposure=.3, glow=.6)
class S09:
    def setup(s, ctx):
        daniel_at(ctx, 'double', wet=True)
        ctx.rain = world.Rain((-1.5, -3.5, -.1), (2.6, -.4, 3.2), n=1800, seed=9)

    def frame(s, ctx, t):
        c = ctx.chars['double']
        M = Matrix.Translation((DOOR['x'] + .01, -.46, Z0)) @ Matrix.Rotation(math.pi, 4, 'Z')
        sp = stand(c, t, seed=9, sway=.25); head_look(sp, 0, 9, roll=4); sp['spine_01'] = sp.get('spine_01', []) + [('rx', 4)]
        c.apply(sp, ex_uncanny(t, .32), M=M)
        f = face_w(c); u = (t - s.t0) / (s.t1 - s.t0)
        pos = f + Vector((.02, .3 - .05 * ease(u), .01))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.015)), lens=62, focus=(pos - f).length, fstop=2.0, shake=.003, t=t, seed=9)
        ctx.rain.update(t, pos)


# ------------------------------------------------------------------ S10 Daniel recoils from the peephole ('same shirt')
@shot('10', 21.90, 22.75, exposure=0.60)
class S10:
    def setup(s, ctx):
        daniel_at(ctx)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']; u = (t - s.t0) / (s.t1 - s.t0)
        pull = ease(min(1, u * 1.6))
        M, fn = peephole_root(c, t, pull=0.0)
        c.M = M; sp2 = at_peephole(c, t, knob_world=None, door_pt_world=None, pull=pull, hand_on_door=False)
        sp2['pelvis'] = [('move', (0, .12 * pull, 0))] + sp2.get('pelvis', [])
        c.apply(sp2, ex_fear(t, .6 + .4 * pull, (), mouth=.35, breath=1), M=M, gaze=(0, 0))
        f = face_w(c)
        pos = Vector((DOOR['x'] - .85, .42, 1.98))
        world.place_camera(ctx.cam, pos, f + Vector((.05, .12, -.14)), lens=34, focus=(pos - f).length, fstop=2.4, shake=.01, t=t, seed=10)


# ------------------------------------------------------------------ S11 macro scar
@shot('11', 22.75, 23.62, mist=(4, 30), exposure=.3, glow=.6)
class S11:
    def setup(s, ctx):
        daniel_at(ctx, 'double', wet=True)

    def frame(s, ctx, t):
        c = ctx.chars['double']
        M = Matrix.Translation((DOOR['x'] + .01, -.46, Z0)) @ Matrix.Rotation(math.pi, 4, 'Z')
        sp = stand(c, t, seed=9, sway=.2); head_look(sp, 0, 9, roll=4); sp['spine_01'] = sp.get('spine_01', []) + [('rx', 4)]
        c.apply(sp, ex_uncanny(t, .32), M=M)
        l, r = eyes_w(c); fc = (l + r) / 2
        hm = c.h.G[c.h.b.bidx['head']][:3, :3]
        R3 = c.M.to_3x3() @ Matrix(hm.tolist())
        sx = -1 if getattr(c, 'fake', False) else 1
        p = fc + R3 @ Vector((-.012 * sx, -.035, -.112))
        u = (t - s.t0) / (s.t1 - s.t0)
        hm = c.h.G[c.h.b.bidx['head']][:3, :3]
        fwd = (c.M.to_3x3() @ Matrix(hm.tolist()) @ Vector((0, -1, 0))).normalized()
        pos = p + fwd * (.34 - .05 * ease(u)) + Vector((.1 * sx, 0, .05))
        world.place_camera(ctx.cam, pos, p + Vector((0, 0, .025)), lens=75, focus=(pos - p).length, fstop=5.6, shake=.002, t=t, seed=11)


# ------------------------------------------------------------------ S12 backing away ('It was Daniel.')
@shot('12', 23.62, 24.65, exposure=0.60)
class S12:
    def setup(s, ctx):
        c = daniel_at(ctx)
        s.M = Matrix.Translation((DOOR['x'] - .02, .78, Z0))
        s.w = Walker(c, [-.32, -.26], start_side='r', t0=s.t0 + .05, step_T=.45, stance=.12, direction=(0, -1), lift=.05)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        sp = {}; breathe(sp, t, .7, 2.0)
        s.w.pose(t, sp, arm_swing=.2)
        for sd, sg in (('l', 1), ('r', -1)):
            sp['upperarm_' + sd] = [('aim', (sg * .28, -.25, -1))]; sp['lowerarm_' + sd] = [('aim', (sg * .1, -.7, -.5))]; fingers(sp, sd, 30)
        sp['spine_01'] = sp.get('spine_01', []) + [('rx', -5)]
        head_look(sp, 0, 4)
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.45, breath=1), M=s.M, gaze=(0, 2))
        f = face_w(c); u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((DOOR['x'] - 1.05, .42, 1.72), (DOOR['x'] - 1.0, .4, 1.7), ease(u))
        world.place_camera(ctx.cam, pos, f + Vector((-.05, .1, -.22)), lens=28, focus=(pos - f).length, fstop=2.8, shake=.014, t=t, seed=12)


# ------------------------------------------------------------------ S13 phone lights up on the table
@shot('13', 24.65, 26.15, exposure=0.60)
class S13:
    def setup(s, ctx):
        s.ph = phone(cabin.OBJ['phone_rest'] @ Matrix.Rotation(math.radians(-90), 4, 'X') @ T(0, -.0046, 0))
        s.M0 = s.ph['M0']

    def frame(s, ctx, t):
        on = t > 24.85
        phone_state(s.ph, 'lock' if on else 'off', smooth(min(1, (t - 24.85) / .12)) if on else 0)
        buzz = 0.0
        for a, b in ((24.86, 25.35), (25.85, 26.3)):
            if a <= t < b: buzz = 1.0
        D = Matrix.Translation((.0008 * buzz * math.sin(t * 900), .0008 * buzz * math.cos(t * 700), 0)) @ Matrix.Rotation(math.radians(.25 * buzz * math.sin(t * 1100)), 4, 'Z')
        move_phone(s.ph, D @ s.M0)
        p = s.M0.translation
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((p.x + .3, p.y - .26, p.z + .2), (p.x + .26, p.y - .21, p.z + .16), ease(u))
        world.place_camera(ctx.cam, pos, p + Vector((0, .01, .0)), lens=50, focus=(pos - p).length, fstop=2.0, shake=.003, t=t, seed=13)


# ------------------------------------------------------------------ Daniel with the phone (S14, S15, S16, S18, S19)
D_PHONE_POS = Vector((-.72, 1.95, Z0))


def daniel_phone_pose(c, t, head=(0, 12), turn_eyes=0.0, fear=.4, extra=None):
    sp = stand(c, t, arms=True, breath=.55, amp=1.8, seed=14, sway=.6)
    if extra: extra(sp)
    head_look(sp, head[0], head[1])
    Mp = hold_phone(c, sp, 'r', dist=.3, height=-.12)
    sp['upperarm_l'] = [('aim', (.22, -.05, -1))]; sp['lowerarm_l'] = [('aim', (.1, -.35, -1))]; fingers(sp, 'l', 35)
    return sp, Mp


@shot('14', 26.15, 28.00, exposure=0.65)
class S14:
    def setup(s, ctx):
        daniel_at(ctx); s.M = Matrix.Translation(D_PHONE_POS) @ Matrix.Rotation(math.radians(-8), 4, 'Z')
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        c.M = s.M; sp, Mp = daniel_phone_pose(c, t, head=(0, 16))
        c.apply(sp, ex_fear(t, .55, (26.9,), mouth=.2, breath=1), M=s.M, gaze=(0, 10))
        move_phone(s.ph, Mp); phone_state(s.ph, 'lock', 1.0)
        f = face_w(c); u = (t - s.t0) / (s.t1 - s.t0)
        pos = f + Vector((.1, -.62 + .08 * ease(u), -.04))
        world.place_camera(ctx.cam, pos, f + Vector((.02, 0, -.06)), lens=50, focus=(pos - f).length, fstop=2.0, shake=.006, t=t, seed=14)


@shot('15', 28.00, 30.00, exposure=0.65)
class S15:
    def setup(s, ctx):
        daniel_at(ctx); s.M = Matrix.Translation(D_PHONE_POS) @ Matrix.Rotation(math.radians(-8), 4, 'Z')
        s.ph = phone(Matrix())

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        c.M = s.M; sp, Mp = daniel_phone_pose(c, t, head=(0, 16))
        c.apply(sp, ex_fear(t, .6), M=s.M, gaze=(0, 10))
        move_phone(s.ph, Mp); phone_state(s.ph, 'typing' if t < 28.45 else 'msg', 1.0, light=0.0)
        p = Mp.translation; n = (Mp.to_3x3() @ Vector((0, -1, 0))).normalized(); up = (Mp.to_3x3() @ Vector((0, 0, 1))).normalized()
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = p + n * (.24 - .05 * ease(u)) + up * .03
        world.place_camera(ctx.cam, pos, p + up * .012, lens=50, focus=(pos - p).length, fstop=2.8, shake=.002, t=t, seed=15)


@shot('16', 30.00, 33.70, exposure=0.65)
class S16:
    def setup(s, ctx):
        daniel_at(ctx); s.M = Matrix.Translation(D_PHONE_POS) @ Matrix.Rotation(math.radians(-8), 4, 'Z')
        s.ph = phone(Matrix())
        sil = daniel_at(ctx, 'inside', subsurf=0)
        s.Ms = Matrix.Translation(((HALL['x0'] + HALL['x1']) / 2 + .05, 6.25, Z0))

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        turn = smooth((t - 31.9) / 1.2)
        c.M = s.M; sp, Mp = daniel_phone_pose(c, t, head=(18 * turn, 16 - 10 * turn))
        c.apply(sp, ex_fear(t, .7 + .3 * turn, (30.6,), mouth=.25), M=s.M, gaze=(32 * smooth((t - 31.0) / .5), 6 - 6 * turn))
        move_phone(s.ph, Mp); phone_state(s.ph, 'msg', 1.0)
        sc = ctx.chars['inside']; sp2 = stand(sc, t, seed=21, sway=.2); head_look(sp2, 0, 6)
        sc.apply(sp2, {}, M=s.Ms)
        f = face_w(c); u = (t - s.t0) / (s.t1 - s.t0)
        pos = f + Vector((-.12, -1.0 + .2 * ease(u), -.02))
        hall = Vector(((HALL['x0'] + HALL['x1']) / 2, 6.1, 1.7))
        rack = smooth((t - 32.3) / .7)
        fd = (pos - f).length * (1 - rack) + (pos - hall).length * rack
        world.place_camera(ctx.cam, pos, f + Vector((.1, 0, -.1)), lens=36, focus=fd, fstop=2.0, shake=.006, t=t, seed=16)


# ------------------------------------------------------------------ S17 floorboard: feet step into the moonlight
@shot('17', 33.70, 35.60, exposure=0.9)
class S17:
    def setup(s, ctx):
        c = daniel_at(ctx, 'inside', subsurf=0)
        s.M = Matrix.Translation(((HALL['x0'] + HALL['x1']) / 2, 6.35, Z0))
        s.w = Walker(c, [.58], start_side='l', t0=34.25, step_T=.7, stance=.1, direction=(0, -1), lift=.06)

    def frame(s, ctx, t):
        c = ctx.chars['inside']
        sp = {}; s.w.pose(t, sp, arm_swing=.3); breathe(sp, t, .3, 1)
        c.apply(sp, {}, M=s.M)
        hx = (HALL['x0'] + HALL['x1']) / 2
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((hx - .12, 4.7, Z0 + .09), (hx - .11, 4.82, Z0 + .09), ease(u))
        world.place_camera(ctx.cam, pos, (hx + .02, 5.9, Z0 + .22), lens=30, focus=1.2, fstop=2.2, shake=.004, t=t, seed=17)


# ------------------------------------------------------------------ S18 'don't turn around'
@shot('18', 35.60, 37.20, exposure=0.70)
class S18:
    def setup(s, ctx):
        daniel_at(ctx); s.M = Matrix.Translation(D_PHONE_POS) @ Matrix.Rotation(math.radians(-8), 4, 'Z')
        s.ph = phone(Matrix())
        daniel_at(ctx, 'inside', subsurf=1)
        s.kick = world.light('AREA', (0, 0, 0), (0, 0, -1), 0.0, '#9FB4E0', .25, 'kicker')

    def frame(s, ctx, t):
        c = ctx.chars['daniel']; d = ctx.chars['inside']
        c.M = s.M; sp, Mp = daniel_phone_pose(c, t, head=(4, 14))
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.3, breath=1), M=s.M, gaze=(26 * smooth((t - 36.1) / .3), 2))
        move_phone(s.ph, Mp); phone_state(s.ph, 'msg', 1.0)
        u = smooth((t - s.t0) / 1.4)
        Md = s.M @ Matrix.Translation((.17, .42 - .1 * u, 0)) @ Matrix.Rotation(math.radians(-6), 4, 'Z')
        sp2 = stand(d, t, seed=22, sway=.15)
        sp2['spine_01'] = [('rx', 10 * u)]; sp2['spine_02'] = [('rx', 8 * u)]
        head_look(sp2, -16 * u, 8 * u, roll=-8 * u)
        d.apply(sp2, ex_uncanny(t, .18), M=Md)
        fd = face_w(d)
        f = face_w(c)
        s.kick.matrix_world = (lambda p: (lambda M: M)(Matrix.Translation(p) @ frame_from((p - fd).normalized()).to_4x4()))(fd + Vector((.35, -.45, .1)))
        s.kick.data.energy = 1.4 * u
        pos = f + Vector((-.04, -.5, -.01))
        world.place_camera(ctx.cam, pos, f + Vector((.09, 0, -.03)), lens=52, focus=(pos - f).length + .05, fstop=2.6, shake=.004, t=t, seed=18)


# ------------------------------------------------------------------ S19 the lights go out (+ flash: two silhouettes)
@shot('19', 37.20, 39.30, exposure=0.65)
class S19:
    def setup(s, ctx):
        daniel_at(ctx); s.M = Matrix.Translation(D_PHONE_POS) @ Matrix.Rotation(math.radians(-8), 4, 'Z')
        s.ph = phone(Matrix())
        daniel_at(ctx, 'inside', subsurf=0)
        ctx.L.strike(FLASH2, .85)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']; d = ctx.chars['inside']
        c.M = s.M; sp, Mp = daniel_phone_pose(c, t, head=(4, 14))
        c.apply(sp, ex_fear(t, 1.0, (), mouth=.3), M=s.M)
        move_phone(s.ph, Mp)
        Md = s.M @ Matrix.Translation((.17, .32, 0)) @ Matrix.Rotation(math.radians(-6), 4, 'Z')
        sp2 = stand(d, t, seed=22, sway=.1); sp2['spine_01'] = [('rx', 10)]; sp2['spine_02'] = [('rx', 8)]; head_look(sp2, -16, 8, roll=-8)
        d.apply(sp2, ex_uncanny(t, .18), M=Md)
        # flicker then out
        x = t - 37.2; lamp = 1.0
        if x > .05: lamp = .35 + .65 * (noise1(t, 7, 22) > -.1)
        if t > OUT_T: lamp = 0.0
        ctx.lamp_level = lamp
        phone_state(s.ph, 'msg' if t < OUT_T + .05 else 'off', 1.0)
        f = face_w(c)
        pos = Vector((-.2, .55, 1.75))
        world.place_camera(ctx.cam, pos, f + Vector((.15, .2, -.35)), lens=30, focus=(pos - f).length, fstop=2.8, shake=.008, t=t, seed=19)


# ------------------------------------------------------------------ S20 dawn: the front door is wide open
@shot('20', 39.30, 42.00, env='dawn', door=82, mist=(2.5, 22), exposure=0.6, glow=.6)
class S20:
    def frame(s, ctx, t):
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((1.15, 3.6, 1.58), (1.0, 3.05, 1.55), ease(u))
        world.place_camera(ctx.cam, pos, (DOOR['x'] - .05, -.5, 1.3), lens=28, focus=3.0, fstop=4, shake=.006, t=t, seed=20)


@shot('21', 42.00, 44.40, env='dawn', door=82, mist=(2.5, 22), exposure=0.6, glow=.5)
class S21:
    def frame(s, ctx, t):
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((DOOR['x'] - .55, .75, Z0 + .62), (DOOR['x'] - .5, 2.35, Z0 + .6), ease(u))
        world.place_camera(ctx.cam, pos, pos + Vector((.42, 1.0, -.55)), lens=26, focus=.8, fstop=3.2, shake=.004, t=t, seed=21)


# ------------------------------------------------------------------ S22/S23 dawn road: only one walked out
WALK_M = Matrix.Translation((DOOR['x'] - .05, -3.4, 0))


@shot('22', 44.40, 46.85, env='dawn', door=82, mist=(2.0, 20), exposure=.1, glow=.4)
class S22:
    def setup(s, ctx):
        c = daniel_at(ctx)
        steps = [.55, .6, .6, .6, .58, .3]
        s.w = Walker(c, steps, start_side='l', t0=s.t0 + .05, step_T=.56, stance=.11, direction=(0, -1), lift=.08)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        sp = {}; s.w.pose(t, sp); breathe(sp, t, .3, 1)
        head_look(sp, 0, 6)
        c.apply(sp, ex_neutral(t), M=WALK_M)
        u = (t - s.t0) / (s.t1 - s.t0)
        pos = lerp3((DOOR['x'] + .1, -1.9, Z0 + 1.2), (DOOR['x'] + .1, -2.3, Z0 + 1.15), ease(u))
        tgt = WALK_M @ Vector((0, -1.8, 1.0))
        world.place_camera(ctx.cam, pos, tgt, lens=40, focus=(pos - tgt).length, fstop=4, shake=.006, t=t, seed=22)


@shot('23', 46.85, 48.10, env='dawn', door=82, mist=(4.0, 45), exposure=.1, glow=.4)
class S23:
    def setup(s, ctx):
        c = daniel_at(ctx)
        steps = [.55, .6, .6, .6, .58, .3]
        s.w = Walker(c, steps, start_side='l', t0=44.45, step_T=.56, stance=.11, direction=(0, -1), lift=.08)

    def frame(s, ctx, t):
        c = ctx.chars['daniel']
        sp = {}; s.w.pose(t, sp); breathe(sp, t, .3, 1)
        turn = ease((t - 46.95) / 1.25)
        sp['spine_02'] = sp.get('spine_02', []) + [('rz', -10 * turn)]
        head_look(sp, -62 * turn, 6 - 4 * turn)
        c.apply(sp, ex_uncanny(t, .12 * turn, k=turn), M=WALK_M, gaze=(-25 * turn, 0))
        u = (t - s.t0) / (s.t1 - s.t0)
        f = face_w(c)
        pos = lerp3((DOOR['x'] + .1, -2.45, Z0 + 1.15), (DOOR['x'] + .1, -2.75, Z0 + 1.12), ease(u))
        world.place_camera(ctx.cam, pos, f + Vector((0, 0, -.25)), lens=60, focus=(pos - f).length, fstop=3.5, shake=.004, t=t, seed=23)
