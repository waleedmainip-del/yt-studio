"""Mara's living room inside town house #MARA: plaster walls, wood floor, sofa, floor lamp, rug, blinds on both front windows."""
import math, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, mesh, T, Rz, Rx, S
import pbr, town, world
OBJ = {}


def local(p): return town.OBJ['houses'][town.MARA]['M'] @ Vector(p)


def build():
    H = town.OBJ['houses'][town.MARA]; M = H['M']; OBJ['M'] = M
    wall = pbr.pbr('mara_wall', 'plaster', size=1.4, hue=.49, sat=.55, val=1.05)
    floor = pbr.pbr('mara_floor', 'floor_wood', size=1.3, sat=.85, val=.75, coat=.05)
    ceil = mat('mara_ceil', '#D8D2C6', .9)
    base = mat('mara_base', '#E8E4DC', .45)
    W, D, Hh = 7.6, 3.4, 2.95          # room spans local x -3.8..3.8, y -3.4..0
    y0 = -3.4
    rbox((W, D, .06), floor, M @ T(0, y0 + D / 2, .03), bevel=0)
    rbox((W, D, .05), ceil, M @ T(0, y0 + D / 2, Hh), bevel=0)
    rbox((.06, D, Hh), wall, M @ T(-W / 2, y0 + D / 2, Hh / 2), bevel=0); rbox((.06, D, Hh), wall, M @ T(W / 2, y0 + D / 2, Hh / 2), bevel=0)
    # back wall with a dark doorway to the hall (x -2.9..-2.0)
    rbox((5.8, .08, Hh), wall, M @ T(.9, 0, Hh / 2), bevel=0)
    rbox((.9, .08, Hh), wall, M @ T(-3.35, 0, Hh / 2), bevel=0)
    rbox((.9, .08, Hh - 2.1), wall, M @ T(-2.45, 0, 2.1 + (Hh - 2.1) / 2), bevel=0)
    rbox((1.2, 1.5, Hh), mat('hall_dark', '#050505', 1.0), M @ T(-2.45, .8, Hh / 2), bevel=0)
    # front wall inner skin (between windows / door) so we don't see raw siding from inside
    for cx, w in ((-3.45, .7), (-1.2, 1.5), (1.2, 1.5), (3.45, .7)):
        rbox((w, .04, Hh), wall, M @ T(cx, y0 + .12, Hh / 2), bevel=0)
    for cx in (-2.6, 2.6):
        rbox((1.0, .04, 1.0), wall, M @ T(cx, y0 + .12, .5), bevel=0); rbox((1.0, .04, Hh - 2.4), wall, M @ T(cx, y0 + .12, 2.4 + (Hh - 2.4) / 2), bevel=0)
        rbox((1.16, .16, .05), base, M @ T(cx, y0 + .2, .98), bevel=.01)                          # sill
    rbox((1.0, .04, 2.1), mat('frontdoor_in', '#3A2A1E', .5), M @ T(0, y0 + .12, 1.05), bevel=.01)
    for x0, x1, yy in ((-W / 2, W / 2, -.07),):
        rbox((x1 - x0, .02, .1), base, M @ T(0, yy, .08), bevel=0)
    # furniture (CC0 scanned props)
    import props
    P = lambda name, x, y, z=0.0, rz=0.0, **kw: props.place(name, M @ T(x, y, z) @ Rz(rz), **kw)
    sx, sy = -.6, -.78
    OBJ['sofa'] = P('sofa', sx, -.5)
    P('coffee_table', sx, -1.85)
    rbox((3.0, 2.1, .012), mat('rug2', '#5A2A24', .95, kind='plaid', h2='#22140F', h3='#A8875A', freq=2.4), M @ T(sx, -1.75, .066), bevel=0)
    P('armchair', -2.55, -2.45, rz=58)
    P('ottoman_01', -2.95, -1.35, rz=12, scale=.8)
    P('basket', -3.3, -3.0, rz=20)
    P('side_table', .72, -.42, rz=-4)
    P('classicconsole_01', -3.47, -1.15, rz=90)
    P('bookshelf', 2.45, -.33)
    P('plant_a', -3.3, -2.9, rz=40, scale=1.15)
    props.place_part('plant_b', 'calathea_orbifolia_01_a', M @ T(3.3, -.75, 0) @ Rz(30), scale=1.3)
    P('boots', .85, -3.05, rz=0, scale=.5)
    P('modern_ceiling_lamp_01', sx, -1.85, 2.0)
    bpy.context.view_layer.update()
    # things on surfaces (dropped onto whatever is below)
    def on(name, x, y, rz=0.0, **kw):
        w = local((x, y, 0)); z = props.drop_z(w.x, w.y, M.translation.z + 2.6)
        return props.place(name, Matrix.Translation((w.x, w.y, (z or 0) + .002)) @ M.to_3x3().to_4x4() @ Rz(rz), **kw)
    on('tea_set_01', sx + .1, -1.9, rz=15, scale=.55)
    on('vase', .62, -.35, rz=0, scale=1.3)
    on('standing_picture_frame_01', .85, -.48, rz=-25, scale=1.2)
    on('tv', -3.47, -1.1, rz=90, scale=1.15)
    on('pillow', sx - .45, -.45, rz=8, scale=.75)
    # books on every shelf of the bookshelf: scan down through the boards
    bx, by = 2.45, -.36; w = local((bx, by, 0)); zt = M.translation.z + 2.3; k = 0
    while True:
        z = props.drop_z(w.x, w.y, zt)
        if z is None or z < M.translation.z + .15: break
        for dx in (-.33, .3):
            if k % 3 != 2 or dx < 0:
                props.place('book_encyclopedia_set_01', Matrix.Translation(local((bx + dx, by, 0)).to_2d().to_3d() + Vector((0, 0, z + .002))) @ M.to_3x3().to_4x4() @ Rz(180 + 3 * k), scale=.95)
        k += 1; zt = z - .05
    # walls: frames, a clock stopped at 3:00, dark wainscot under a rail
    P('frame', -1.45, -.045, 1.62, anchor='back')
    props.place('hanging_picture_frame_02', M @ T(.2, -.045, 1.58), anchor='back')
    props.place('hanging_picture_frame_01', M @ T(-3.765, -2.3, 1.62) @ Rz(90), anchor='back', scale=.8)
    props.place('hanging_picture_frame_03', M @ T(3.765, -1.9, 1.6) @ Rz(-90), anchor='back')
    clock(M @ T(-.62, -.045, 2.22))
    wain = mat('wainscot', '#26332F', .55, kind='wood', sc=3); rail = mat('rail', '#D8D0C0', .4)
    for (cx, cy, ww, rz_) in ((.9, -.06, 5.8, 0), (-3.35, -.06, .9, 0), (-3.755, -1.7, 3.3, 90), (3.755, -1.7, 3.3, 90),
                              (-3.45, -3.26, .7, 0), (-1.2, -3.26, 1.5, 0), (1.2, -3.26, 1.5, 0), (3.45, -3.26, .7, 0), (-2.6, -3.26, 1.0, 0), (2.6, -3.26, 1.0, 0)):
        R = Rz(rz_)
        rbox((ww, .012, .9), wain, M @ T(cx, cy, .45) @ R, bevel=0)
        rbox((ww, .03, .04), rail, M @ T(cx, cy, .92) @ R, bevel=.005)
        rbox((ww, .02, .1), rail, M @ T(cx, cy, .08) @ R, bevel=0)
    # heavy curtains on both front windows + rods
    velvet = mat('curtain', '#3A0F12', .85, kind='fabric', sc=2.0)
    for wcx in (-2.6, 2.6):
        cyl(.014, 1.9, mat('rod', '#2A2420', .3, metal=.8), M @ T(wcx, -3.16, 2.55) @ lib.Ry(90), seg=10)
        for sd in (-1, 1): curtain(M @ T(wcx + sd * .78, -3.13, 2.53), .5, 2.46, velvet, seed=int(wcx * 10) + sd)
    # cold moonlight through both windows (the blinds cut it into stripes)
    for wcx in (-2.6, 2.6):
        world.light('AREA', local((wcx + .9, -5.2, 2.7)), local((wcx - .5, -1.6, .2)), 140, '#6F8CD8', .5, 'moon_win')
    # floor lamp behind Mara's window spot
    lp = (1.55, -1.25); OBJ['lamp_xy'] = lp
    metal = mat('lampmetal', '#1C1C1E', .35, metal=.7)
    cyl(.16, .03, metal, M @ T(lp[0], lp[1], .07), seg=24); cyl(.012, 1.55, metal, M @ T(lp[0], lp[1], .85), seg=10)
    shade = mat('mara_shade', '#EADCC0', .8, sss=.6, sssr=(1, .8, .5), ssss=.05, emit=1.6, emitc='#FFC88A')
    cyl(.22, .32, shade, M @ T(lp[0], lp[1], 1.68), seg=32, r2=.15, caps=False)
    OBJ['lamp_pos'] = local((lp[0], lp[1], 1.62)); OBJ['shade'] = shade
    OBJ['lamp'] = world.light('POINT', OBJ['lamp_pos'], OBJ['lamp_pos'] + Vector((0, 0, -1)), 70, '#FFB878', .08, 'mara_lamp')
    OBJ['lamp_up'] = world.light('AREA', local((lp[0], lp[1], 2.6)), local((lp[0], lp[1], 0)), 25, '#FFC896', 1.0, 'mara_lamp_bounce')
    # blinds on both front windows (slats tilt open/closed; a gap can be pushed open)
    slat = mat('slat', '#E6E0D4', .45)
    OBJ['blinds'] = {}
    for cx in (-2.6, 2.6):
        sl = []
        for k in range(30):
            z = 2.38 - k * .046
            o = rbox((1.02, .045, .004), slat, Matrix(), bevel=0); sl.append((o, z))
        OBJ['blinds'][cx] = sl
        rbox((1.08, .06, .05), slat, M @ T(cx, y0 + .2, 2.42), bevel=.01)
    set_blinds(-2.6, 25, 0.0); set_blinds(2.6, 25, 0.0)


def set_blinds(cx, tilt=25.0, gap=0.0, gap_z=1.62, raised=0.0):
    """tilt in degrees (0 = open slats, 80 = closed); gap pushes two slats apart at gap_z (fingers peeking); raised lifts the whole stack"""
    M = OBJ['M']
    for o, z in OBJ['blinds'][cx]:
        zz = z
        if raised > 0: zz = max(z, 2.4 - (2.4 - z) * (1 - raised) - .002)
        dz = 0.0
        if gap > 0:
            d = z - gap_z
            if abs(d) < .07: dz = math.copysign(.035 * gap, d) if d != 0 else .035 * gap
        o.matrix_world = M @ T(cx, -3.4 + .2, zz + dz) @ Rx(tilt * (1 - .6 * gap * (abs(z - gap_z) < .07)))


def window_world(cx=2.6, z=1.62): return local((cx, -3.4, z))


def clock(Mw):
    """the wall clock, hands set to 3:00"""
    import props
    objs = props.real('clock', Mw, anchor='center')
    for o in objs:
        nm = o.name.lower()
        if 'hand' not in nm: continue
        me = o.data; c0 = o.matrix_world.translation if False else Mw.translation
        far = max((o.matrix_world @ v.co for v in me.vertices), key=lambda p: (p - c0).length)
        d = far - c0; ax = Mw.to_3x3() @ Vector((1, 0, 0)); az = Mw.to_3x3() @ Vector((0, 0, 1))
        cur = math.atan2(d.dot(az), d.dot(ax))
        tgt = 0.0 if 'hours' in nm else (math.pi / 2 if 'minute' in nm else math.radians(90 - 6 * 7))
        R = Matrix.Rotation(cur - tgt, 4, Mw.to_3x3() @ Vector((0, 1, 0)))
        o.matrix_world = Matrix.Translation(c0) @ R @ Matrix.Translation(-c0) @ o.matrix_world
    return objs


def curtain(Mw, w, h, m, nx=64, nz=28, seed=0):
    """a heavy drape: vertical folds that deepen toward the floor"""
    import random
    r = random.Random(seed); ph = r.uniform(0, 6.28)
    V = []; F = []
    for j in range(nz + 1):
        z = -h * j / nz; depth = .045 + .045 * (j / nz)
        for i in range(nx + 1):
            x = -w / 2 + w * i / nx
            y = depth * math.sin(2 * math.pi * x / (w / 4.5) + ph + .4 * math.sin(z * 2.1)) + .014 * math.sin(2 * math.pi * x / (w / 11) + ph * 2 + z)
            V.append((x, y, z))
    for j in range(nz):
        for i in range(nx):
            a = j * (nx + 1) + i; F.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = mesh(V, F, m, Mw, name='curtain')
    for p in o.data.polygons: p.use_smooth = True
    return o
