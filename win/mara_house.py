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
    # furniture
    fab = mat('sofa_fab', '#5A5048', .9, kind='fabric', sc=.7)
    sx, sy = -.6, -.75
    rbox((2.2, .9, .42), fab, M @ T(sx, sy, .27), bevel=.06); rbox((2.2, .22, .55), fab, M @ T(sx, sy + .36, .7), bevel=.08)
    for dx in (-1.0, 1.0): rbox((.2, .9, .6), fab, M @ T(sx + dx, sy, .35), bevel=.07)
    for dx in (-.5, .5): rbox((.95, .7, .14), mat('cushion2', '#6A5E52', .95, kind='fabric'), M @ T(sx + dx, sy - .05, .54), bevel=.06)
    wood = pbr.pbr('mara_table', 'floor_wood', size=.6, val=.55)
    rbox((1.1, .55, .05), wood, M @ T(sx, -1.75, .42), bevel=.01)
    for dx in (-.48, .48):
        for dy in (-.22, .22): rbox((.04, .04, .4), wood, M @ T(sx + dx, -1.75 + dy, .2), bevel=0)
    rbox((2.6, 1.8, .012), mat('rug2', '#6B3A2E', .95, kind='plaid', h2='#2A1C16', h3='#B89A6A', freq=3.0), M @ T(sx, -1.6, .066), bevel=0)
    cyl(.045, .1, mat('mug2', '#D9D2C4', .3), M @ T(sx + .3, -1.7, .5), seg=16)
    # floor lamp behind Mara's window spot
    lp = (1.55, -1.25); OBJ['lamp_xy'] = lp
    metal = mat('lampmetal', '#1C1C1E', .35, metal=.7)
    cyl(.16, .03, metal, M @ T(lp[0], lp[1], .07), seg=24); cyl(.012, 1.55, metal, M @ T(lp[0], lp[1], .85), seg=10)
    shade = mat('mara_shade', '#EADCC0', .8, sss=.6, sssr=(1, .8, .5), ssss=.05, emit=1.6, emitc='#FFC88A')
    cyl(.22, .32, shade, M @ T(lp[0], lp[1], 1.68), seg=32, r2=.15, caps=False)
    OBJ['lamp_pos'] = local((lp[0], lp[1], 1.62)); OBJ['shade'] = shade
    OBJ['lamp'] = world.light('POINT', OBJ['lamp_pos'], OBJ['lamp_pos'] + Vector((0, 0, -1)), 70, '#FFB878', .08, 'mara_lamp')
    OBJ['lamp_up'] = world.light('AREA', local((lp[0], lp[1], 2.6)), local((lp[0], lp[1], 0)), 25, '#FFC896', 1.0, 'mara_lamp_bounce')
    # pictures + plant + shelf
    for k, (px, pz, w, h, c) in enumerate(((-.9, 1.75, .7, .5, '#3E5A6E'), (.2, 1.85, .45, .6, '#7A6040'), (2.4, 1.7, .5, .4, '#5D6B4A'))):
        rbox((w + .06, .03, h + .06), mat('pframe%d' % k, '#1A1512', .5), M @ T(px, -.06, pz), bevel=.01)
        rbox((w, .01, h), mat('pic%d' % k, c, .7, kind='fabric', sc=3), M @ T(px, -.08, pz), bevel=0)
    pot = mat('pot', '#8A4A32', .6); leaf = mat('leaf2', '#2E4A26', .7, kind='canopy')
    cyl(.16, .3, pot, M @ T(-3.35, -2.9, .2), seg=20)
    o = lib.sphere(.32, leaf, M @ T(-3.35, -2.9, .62), sc=(1, 1, 1.3), sub=3); lib.lumpy(o, .1, 6, 2)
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
