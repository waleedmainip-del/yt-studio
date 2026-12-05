"""The station with no name: a timber halt in a fir forest, deep snow, night - lit only by lanterns.
World = car space: the train runs along x, the platform is on +y, the carriage floor is z = 0 (rail top at -car.RAIL_DROP)."""
import math, random, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib, world, pbr, props, car
from lib import *

OBJ = {}
RAIL_Z = -car.RAIL_DROP
GROUND = RAIL_Z - .2
PLAT_Y0 = car.HW + .2; PLAT_D = 5.4; PLAT_Y1 = PLAT_Y0 + PLAT_D; PLAT_Z = -.012
PLAT_X0, PLAT_X1 = -34.0, 38.0
CAN_X0, CAN_X1 = 2.2, 14.2; CAN_Y0 = PLAT_Y0 + .7; CAN_H = 2.95          # canopy in front of the station house
HOUSE_X0, HOUSE_X1 = 3.0, 13.4; HOUSE_D = 4.2
PATH_X = -1.0                                                            # the lantern path leaves the platform opposite door A
WARM = '#FFB25E'


def mats():
    if 'M' in OBJ: return OBJ['M']
    M = dict(
        snow=snow_mat('snow', 2.6),
        snow2=snow_mat('snow_soft', 4.0, bump=.5),
        planks=pbr.pbr('deck', 'dark_planks', size=1.7, val=.75, rough_mul=.9),
        timber=pbr.pbr('timber', 'log_wall', size=.9, hue=.51, sat=1.15, val=.42),
        timber2=pbr.pbr('timber2', 'log_wall', size=.7, hue=.51, sat=1.1, val=.28),
        wall=pbr.pbr('stwall', 'siding', size=1.25, hue=.52, sat=1.1, val=.62),
        trim=mat('sttrim', '#C9BFA3', .6),
        green=mat('stgreen', '#243A30', .5, coat=.2),
        roof=pbr.pbr('stroof', 'shingles', size=1.3, val=.5),
        iron=mat('iron', '#0E0F11', .5, metal=.9),
        steel=mat('railsteel', '#4A4E55', .3, metal=1.0),
        sleeper=mat('sleeper', '#1E1712', .9, kind='wood', sc=5.0),
        ballast=patchy('ballast', 'gravel', 1.4, .45, snow=.62),
        sign=sign_mat(),
        glow=mat('winglow', '#FFD9A0', .5, emit=3.2, emitc='#FFB86A'),
        curtain=mat('curtain', '#E8D9B8', .9, emit=.9, emitc='#FFC98A'),
        bulb=mat('bulb', '#FFE2B0', .3, emit=28.0, emitc='#FFC070'),
        ice=ice_mat(),
    )
    OBJ['M'] = M; return M


def snow_mat(name, size, bump=1.0):
    m = pbr.pbr(name, 'snow', size=size, val=1.0, normal=bump)
    bs = m.node_tree.nodes['Principled BSDF']
    try:
        bs.inputs['Subsurface Weight'].default_value = .25; bs.inputs['Subsurface Radius'].default_value = (.4, .6, 1.0); bs.inputs['Subsurface Scale'].default_value = .03
    except Exception: pass
    bs.inputs['Sheen Weight'].default_value = .3
    return m


def patchy(name, asset, size, val, snow=.5):
    """a scanned ground with snow lying on it in patches"""
    m = pbr.pbr(name, asset, size=size, val=val); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N['Principled BSDF']; src = bs.inputs['Base Color'].links[0].from_socket
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 5
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = snow - .08; cr.color_ramp.elements[1].position = snow + .04
    L.new(nz.outputs['Fac'], cr.inputs['Fac'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; ids = {s.identifier: s for s in mx.inputs}
    L.new(cr.outputs['Color'], ids['Factor_Float']); ids['A_Color'].default_value = (.82, .86, .92, 1); L.new(src, ids['B_Color'])
    L.new(next(o for o in mx.outputs if o.identifier == 'Result_Color'), bs.inputs['Base Color'])
    return m


def sign_mat():
    """the name board: old cream paint, weathered - and no name on it"""
    m = bpy.data.materials.new('signboard'); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord')
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 3.0; n1.inputs['Detail'].default_value = 8; n1.inputs['Roughness'].default_value = .7
    L.new(tc.outputs['Object'], n1.inputs['Vector'])
    cr = N.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].position = .32; e[0].color = (.32, .27, .2, 1); e[1].position = .62; e[1].color = (.78, .73, .6, 1)
    L.new(n1.outputs['Fac'], cr.inputs['Fac']); L.new(cr.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = .75
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; L.new(n1.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m


def ice_mat():
    m = bpy.data.materials.new('ice'); bs = m.node_tree.nodes['Principled BSDF']
    bs.inputs['Base Color'].default_value = (.85, .93, 1, 1); bs.inputs['Roughness'].default_value = .08
    bs.inputs['Transmission Weight'].default_value = .85; bs.inputs['IOR'].default_value = 1.31
    return m


def pane_mat(strength=7.0, color=WARM, name='lanternpane'):
    """lantern glass: lets the flame's light through and glows itself"""
    key = (name, strength, color)
    if key in OBJ: return OBJ[key]
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED': N.remove(n)
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission'); em.inputs['Color'].default_value = hexc(color); em.inputs['Strength'].default_value = strength
    ad = N.new('ShaderNodeAddShader'); L.new(tr.outputs[0], ad.inputs[0]); L.new(em.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], out.inputs['Surface'])
    m['base'] = strength; OBJ[key] = m; OBJ.setdefault('panes', []).append(em)
    return m


def lantern(M, s=1.0, power=22.0, group='plat', color=WARM, pane=2.6):
    """a square iron lantern (origin = top ring); returns its point light"""
    m = mats(); w = .17 * s; h = .30 * s
    cyl(.012 * s, .03 * s, m['iron'], M @ T(0, 0, -.015 * s), seg=8)
    cyl(.02 * s, .14 * s, m['iron'], M @ T(0, 0, -.10 * s), seg=4, r2=w * .78, smooth=False)                    # pitched cap
    rbox((w * 1.25, w * 1.25, .012 * s), m['iron'], M @ T(0, 0, -.175 * s), bevel=0)
    for sx in (-1, 1):
        for sy in (-1, 1): rbox((.012 * s, .012 * s, h), m['iron'], M @ T(sx * w / 2, sy * w / 2, -.175 * s - h / 2), bevel=0)
    rbox((w * 1.15, w * 1.15, .02 * s), m['iron'], M @ T(0, 0, -.175 * s - h - .01 * s), bevel=0)
    pm = pane_mat(pane, color)
    for a in range(4):
        mesh([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], pm, M @ T(0, 0, -.175 * s - h / 2) @ Rz(90 * a) @ T(0, -w / 2 + .002, 0), name='pane')
    p = M @ Vector((0, 0, -.175 * s - h * .55))
    Lg = world.light('POINT', tuple(p), tuple(p - Vector((0, 0, 1))), power, color, .035 * s, 'lantern_' + group)
    Lg['base'] = power; Lg['grp'] = group; Lg['seed'] = len(OBJ.setdefault('lanterns', []))
    OBJ['lanterns'].append(Lg)
    return Lg


def post_lantern(x, y, z0, h=3.0, side=1, group='plat', power=30.0, yaw=0.0, snow=True):
    """timber post with an iron bracket and a hanging lantern"""
    m = mats(); M0 = T(x, y, z0) @ Rz(yaw)
    rbox((.13, .13, h), m['timber'], M0 @ T(0, 0, h / 2), bevel=.012)
    rbox((.2, .2, .22), m['timber2'], M0 @ T(0, 0, .11), bevel=.02)
    rbox((.62, .05, .05), m['iron'], M0 @ T(side * .3, 0, h - .22), bevel=0)
    rbox((.45, .03, .03), m['iron'], M0 @ T(side * .2, 0, h - .42) @ Ry(-side * 42), bevel=0)
    if snow: sn = rbox((.2, .2, .08), m['snow2'], M0 @ T(0, 0, h + .03), bevel=.035, seg=3)
    cyl(.004, .12, m['iron'], M0 @ T(side * .56, 0, h - .3), seg=6)
    return lantern(M0 @ T(side * .56, 0, h - .36), 1.25, power, group)


# ---------------------------------------------------------------- ground, track, forest
def hgt(x, y):
    """snow surface: flat by the track and platform, rolling away into low hills"""
    d = max(0.0, abs(y) - 6.0)
    r = math.hypot(x * .55, y)
    hill = 5.5 * (1 - math.exp(-((max(0, r - 34)) / 30) ** 2)) + .9 * math.sin(x * .07 + 1.3) * math.cos(y * .06) * min(1, d / 14)
    lump = .12 * math.sin(x * .9 + y * .7) * math.sin(y * 1.1 - x * .4) * min(1, d / 3)
    return GROUND + hill * min(1, d / 22) + lump


def ground(ext=110.0, step=1.25):
    m = mats(); n = int(2 * ext / step) + 1
    xs = np.linspace(-ext, ext, n); V = []; F = []
    for j, y in enumerate(xs):
        for i, x in enumerate(xs): V.append((x, y, hgt(x, y)))
    for j in range(n - 1):
        for i in range(n - 1):
            a = j * n + i; F.append((a, a + 1, a + n + 1, a + n))
    o = mesh(V, F, m['snow'], smooth=True, name='snowground', angle=180); OBJ['ground'] = o
    return o


def track(x0=-110.0, x1=110.0):
    m = mats()
    rbox((x1 - x0, 3.3, .3), m['ballast'], T((x0 + x1) / 2, 0, RAIL_Z - .29), bevel=.06)
    for sy in (-1, 1):
        rbox((x1 - x0, .07, .15), m['steel'], T((x0 + x1) / 2, sy * .7175, RAIL_Z - .075), bevel=.012)
    sl = rbox((.24, 2.5, .13), m['sleeper'], T(0, 0, RAIL_Z - .2), bevel=.012, name='sleeper')
    x = x0 + .3
    while x < x1:
        if x != 0:
            o = sl.copy(); lib.COL.objects.link(o); o.matrix_world = T(x, 0, RAIL_Z - .2)
        x += .62


def snowify(mt, amount=.62):
    """snow lies on everything that faces the sky"""
    if mt.get('snowy'): return
    nt = mt.node_tree; N = nt.nodes; L = nt.links
    bs = next((n for n in N if n.type == 'BSDF_PRINCIPLED'), None)
    if bs is None: return
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep.inputs[0])
    tc = N.new('ShaderNodeTexCoord'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 3
    L.new(tc.outputs['Object'], nz.inputs['Vector'])
    ad = N.new('ShaderNodeMath'); ad.operation = 'ADD'; L.new(sep.outputs['Z'], ad.inputs[0])
    sc = N.new('ShaderNodeMath'); sc.operation = 'MULTIPLY'; sc.inputs[1].default_value = .5; L.new(nz.outputs['Fac'], sc.inputs[0]); L.new(sc.outputs[0], ad.inputs[1])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 1.0 - amount; cr.color_ramp.elements[1].position = 1.0 - amount + .22
    L.new(ad.outputs[0], cr.inputs['Fac'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; ids = {s.identifier: s for s in mx.inputs}
    L.new(cr.outputs['Color'], ids['Factor_Float']); ids['B_Color'].default_value = (.86, .9, .96, 1)
    if bs.inputs['Base Color'].is_linked: L.new(bs.inputs['Base Color'].links[0].from_socket, ids['A_Color'])
    else: ids['A_Color'].default_value = bs.inputs['Base Color'].default_value
    L.new(next(o for o in mx.outputs if o.identifier == 'Result_Color'), bs.inputs['Base Color'])
    mt['snowy'] = True


def forest(n=330, seed=5, keepout=()):
    r = random.Random(seed); parts = ['fir_sapling_medium_a_LOD0', 'fir_sapling_medium_b_LOD0', 'fir_sapling_medium_c_LOD0']
    for p in parts:
        col, mn, mx, meshes = props.load_part('fir_sapling_medium', p)
        for o in meshes:
            for mt in o.data.materials: snowify(mt)
    placed = 0; tries = 0; pts = []
    while placed < n and tries < n * 30:
        tries += 1
        rad = 9 + 92 * r.random() ** .75; ang = r.uniform(0, 2 * math.pi)
        x = rad * math.cos(ang) * 1.25; y = rad * math.sin(ang)
        if abs(y) < 5.2: continue                                                          # the track corridor
        if PLAT_X0 - 1 < x < PLAT_X1 + 1 and -1 < y < PLAT_Y1 + 1.5: continue              # platform
        if HOUSE_X0 - 2 < x < HOUSE_X1 + 2 and y < PLAT_Y1 + HOUSE_D + 2.5 and y > 0: continue
        if abs(x - path_x(y)) < 2.6 and y > 0: continue                                    # the lantern path
        if any(a <= x <= b and c <= y <= d for a, b, c, d in keepout): continue
        if any((x - px) ** 2 + (y - py) ** 2 < 2.4 ** 2 for px, py in pts): continue
        s = r.uniform(.95, 1.9) * (1.25 if rad > 45 else 1.0)
        props.place_part('fir_sapling_medium', r.choice(parts), T(x, y, hgt(x, y) - .12) @ Rz(r.uniform(0, 360)), scale=s)
        pts.append((x, y)); placed += 1
    for k in range(64):
        if k < 40: x = r.uniform(PLAT_X0, PLAT_X1); y = r.uniform(PLAT_Y1 + 2.6, PLAT_Y1 + 11)
        else: x = r.uniform(PLAT_X0, PLAT_X1); y = -r.uniform(5.6, 15)
        if HOUSE_X0 - 2.5 < x < HOUSE_X1 + 2.5 and 0 < y < PLAT_Y1 + HOUSE_D + 3: continue
        if abs(x - path_x(y)) < 2.8 and y > 0: continue
        if any(a_ <= x <= b_ and c_ <= y <= d_ for a_, b_, c_, d_ in keepout): continue
        if any((x - px) ** 2 + (y - py) ** 2 < 2.2 ** 2 for px, py in pts): continue
        props.place_part('fir_sapling_medium', r.choice(parts), T(x, y, hgt(x, y) - .12) @ Rz(r.uniform(0, 360)), scale=r.uniform(1.25, 2.3)); pts.append((x, y))
    # a few little firs near the platform ends
    try:
        for p in ('fir_sapling_a', 'fir_sapling_b', 'fir_sapling_c'):
            col, mn, mx, meshes = props.load_part('fir_sapling', p)
            for o in meshes:
                for mt in o.data.materials: snowify(mt)
        for k in range(26):
            x = r.uniform(-30, 34); y = r.choice((r.uniform(-9, -4.2), r.uniform(PLAT_Y1 + 1.2, PLAT_Y1 + 8)))
            if HOUSE_X0 - 1.5 < x < HOUSE_X1 + 1.5 and y > 0: continue
            if abs(x - path_x(y)) < 1.8 and y > 0: continue
            props.place_part('fir_sapling', r.choice(('fir_sapling_a', 'fir_sapling_b', 'fir_sapling_c')), T(x, y, hgt(x, y) - .04) @ Rz(r.uniform(0, 360)), scale=r.uniform(1.0, 2.2))
    except Exception as e: print('small firs', e)
    return pts


def path_x(y): return PATH_X - 2.2 * math.sin(max(0, y - PLAT_Y1) * .09) - .02 * max(0, y - PLAT_Y1) ** 1.3


# ---------------------------------------------------------------- platform + station
def snow_slab(x0, x1, y0, y1, z, th=.07, seed=0, m=None):
    o = rbox((x1 - x0, y1 - y0, th), m or mats()['snow2'], T((x0 + x1) / 2, (y0 + y1) / 2, z + th / 2), bevel=min(.03, th * .45), seg=3, name='snowslab')
    return o


def platform():
    m = mats(); Lx = PLAT_X1 - PLAT_X0; xc = (PLAT_X0 + PLAT_X1) / 2; yc = (PLAT_Y0 + PLAT_Y1) / 2
    rbox((Lx, PLAT_D, .16), m['planks'], T(xc, yc, PLAT_Z - .08), bevel=.01)
    rbox((Lx, .2, .26), m['timber2'], T(xc, PLAT_Y0 + .1, PLAT_Z - .2), bevel=.02)                          # edge beam
    rbox((Lx, .05, .012), mat('edgepaint', '#D8D2BC', .7), T(xc, PLAT_Y0 + .32, PLAT_Z + .002), bevel=0)   # worn white edge line
    x = PLAT_X0 + .5
    while x < PLAT_X1:
        for y in (PLAT_Y0 + .25, yc, PLAT_Y1 - .25):
            rbox((.2, .2, PLAT_Z - GROUND + .3), m['timber2'], T(x, y, (PLAT_Z + GROUND - .3) / 2 - .08), bevel=.015)
        x += 3.0
    rbox((Lx, .06, 1.0), m['timber2'], T(xc, PLAT_Y0 + .28, PLAT_Z - .7), bevel=0)                           # skirt boards under the edge
    # snow lies on the open parts of the deck (swept clear by the edge and under the canopy)
    for a, b in ((PLAT_X0, CAN_X0 - .4), (CAN_X1 + .4, PLAT_X1)):
        snow_slab(a, b, PLAT_Y0 + .62, PLAT_Y1, PLAT_Z, .045, m=m['snow'])
    snow_slab(CAN_X0 - .6, CAN_X1 + .6, PLAT_Y0 + .62, CAN_Y0 + .3, PLAT_Z, .03, m=m['snow'])
    # back fence with snow caps (open at the path and the house)
    x = PLAT_X0
    while x < PLAT_X1 - .1:
        seg = (x, min(x + 2.4, PLAT_X1))
        if not (PATH_X - 1.5 < (seg[0] + seg[1]) / 2 < PATH_X + 1.5) and not (HOUSE_X0 - .2 < (seg[0] + seg[1]) / 2 < HOUSE_X1 + .2):
            rbox((.1, .1, 1.05), m['timber'], T(seg[0], PLAT_Y1 - .06, PLAT_Z + .52), bevel=.01)
            for z in (.45, .92): rbox((seg[1] - seg[0], .06, .09), m['timber'], T((seg[0] + seg[1]) / 2, PLAT_Y1 - .06, PLAT_Z + z), bevel=.008)
            snow_slab(seg[0], seg[1], PLAT_Y1 - .1, PLAT_Y1 - .02, PLAT_Z + .96, .05)
        x += 2.4
    # steps down to the lantern path
    for k in range(5):
        rbox((2.4, .34, .2), m['planks'], T(PATH_X, PLAT_Y1 + .17 + k * .34, PLAT_Z - .1 - (k + 1) * (PLAT_Z - GROUND) / 6), bevel=.012)
        snow_slab(PATH_X - 1.2, PATH_X + 1.2, PLAT_Y1 + k * .34, PLAT_Y1 + (k + 1) * .34, PLAT_Z - (k + 1) * (PLAT_Z - GROUND) / 6, .03, m=m['snow'])


def canopy():
    """open timber shelter in front of the station house: lantern rows, fairy lights, the blank name board"""
    m = mats(); y0 = CAN_Y0; y1 = PLAT_Y1 + .1; zc = PLAT_Z + CAN_H; n = 4
    xs = [CAN_X0 + (CAN_X1 - CAN_X0) * i / (n - 1) for i in range(n)]
    for x in xs:
        rbox((.16, .16, CAN_H), m['timber'], T(x, y0, PLAT_Z + CAN_H / 2), bevel=.015)
        rbox((.26, .26, .3), m['timber2'], T(x, y0, PLAT_Z + .15), bevel=.02)
        for sx in (-1, 1): rbox((.7, .07, .07), m['timber'], T(x + sx * .24, y0, zc - .3) @ Ry(sx * 45), bevel=.008)           # braces
        rbox((.12, y1 - y0 + .5, .16), m['timber'], T(x, (y0 + y1) / 2 - .2, zc + .2) @ Rx(-7), bevel=.01)                       # rafters
    rbox((CAN_X1 - CAN_X0 + .6, .16, .2), m['timber'], T((CAN_X0 + CAN_X1) / 2, y0, zc), bevel=.015)
    Lx = CAN_X1 - CAN_X0 + 1.2; D = y1 - y0 + 1.0; rise = D * math.tan(math.radians(7))
    rbox((Lx, D / math.cos(math.radians(7)), .05), m['roof'], T((CAN_X0 + CAN_X1) / 2, (y0 + y1) / 2 - .25, zc + .33) @ Rx(-7), bevel=.01)
    sn = rbox((Lx + .1, D / math.cos(math.radians(7)) + .12, .17), m['snow2'], T((CAN_X0 + CAN_X1) / 2, (y0 + y1) / 2 - .25, zc + .44) @ Rx(-7), bevel=.07, seg=4, name='roofsnow')
    r = random.Random(4); ye = y0 - .5 - .1; ze = zc + .33 - (D / 2 + .1) * math.sin(math.radians(7)) + .02
    x = CAN_X0 - .5
    while x < CAN_X1 + .5:                                                                                                       # icicles on the eave
        ln = r.uniform(.06, .34); cyl(.012 + ln * .03, ln, m['ice'], T(x, ye + .28, ze - ln / 2 - .03), seg=6, r2=.002)
        x += r.uniform(.07, .22)
    # lanterns: two rows under the roof
    for i in range(6):
        x = CAN_X0 + .9 + i * (CAN_X1 - CAN_X0 - 1.8) / 5
        for y in (y0 + 1.0, y0 + 3.1):
            cyl(.004, .34, m['iron'], T(x, y, zc - .02), seg=6)
            lantern(T(x, y, zc - .19), 1.2, 20.0, 'canopy')
    # fairy lights swagged along the front beam
    for i in range(n - 1):
        a = xs[i]; b = xs[i + 1]
        for k in range(1, 14):
            u = k / 14; x = a + (b - a) * u; z = zc - .14 - .32 * math.sin(math.pi * u)
            uvsphere(.022, m['bulb'], T(x, y0 - .1, z), u=8, v=6, name='fairy')
    # the name board, hanging from the end rafter - with nothing written on it
    sx = CAN_X0 - .04; sy = y0 + 2.0; sz = PLAT_Z + 2.42
    root = bpy.data.objects.new('sign_root', None); lib.COL.objects.link(root); root.matrix_world = T(sx, sy, zc + .1)
    parts = [rbox((.05, 2.3, .56), m['sign'], T(sx, sy, sz), bevel=.006, name='signboard')]
    for dz in (-.3, .3): parts.append(rbox((.07, 2.42, .06), m['green'], T(sx, sy, sz + dz), bevel=.01))
    for dy in (-1.18, 1.18): parts.append(rbox((.07, .06, .66), m['green'], T(sx, sy + dy, sz), bevel=.01))
    for dy in (-.9, .9): parts.append(cyl(.006, zc + .1 - sz - .3, m['iron'], T(sx, sy + dy, (zc + .1 + sz + .3) / 2), seg=6))
    parts.append(rbox((.1, 2.44, .05), m['snow2'], T(sx, sy, sz + .35), bevel=.022, seg=3))
    for p in parts:
        mw = p.matrix_world.copy(); p.parent = root; p.matrix_world = mw
    OBJ['sign'] = root; OBJ['sign_pos'] = Vector((sx, sy, sz)); OBJ['sign_pivot'] = Vector((sx, sy, zc + .1))
    lantern(T(sx - .12, sy - 1.5, sz + .25), 1.1, 14.0, 'sign')


def house():
    """the little station building: weathered boards, warm windows, a snow-heavy roof"""
    m = mats(); x0, x1 = HOUSE_X0, HOUSE_X1; y0 = PLAT_Y1 + .1; y1 = y0 + HOUSE_D; h = 3.0; z0 = PLAT_Z
    xc = (x0 + x1) / 2; yc = (y0 + y1) / 2
    rbox((x1 - x0, HOUSE_D, h), m['wall'], T(xc, yc, z0 + h / 2), bevel=.01)
    rbox((x1 - x0 + .1, HOUSE_D + .1, .35), m['timber2'], T(xc, yc, z0 + .1), bevel=.02)
    for x in (x0, x1):
        for y in (y0, y1): rbox((.16, .16, h), m['trim'], T(x, y, z0 + h / 2), bevel=.012)
    # windows on the platform side (glowing through curtains) and a door
    for wx in (x0 + 1.5, x0 + 4.0, x1 - 1.5):
        rbox((1.1, .06, 1.35), m['glow'], T(wx, y0 - .01, z0 + 1.65), bevel=0, name='stwin')
        for dx in (-.33, .33): rbox((.36, .03, 1.3), m['curtain'], T(wx + dx, y0 - .045, z0 + 1.65), bevel=0)
        for dx in (-.58, 0, .58): rbox((.06, .09, 1.45), m['trim'], T(wx + dx, y0 - .04, z0 + 1.65), bevel=.006)
        for dz in (-.7, 0, .7): rbox((1.22, .09, .06), m['trim'], T(wx, y0 - .04, z0 + 1.65 + dz), bevel=.006)
        rbox((1.34, .16, .06), m['trim'], T(wx, y0 - .08, z0 + .93), bevel=.01); snow_slab(wx - .67, wx + .67, y0 - .16, y0, z0 + .96, .05)
        world.light('AREA', (wx, y0 - .25, z0 + 1.7), (wx, y0 - 3, z0 + .6), 26, '#FFC27A', 1.0, 'stwin_light')
    dx = x0 + 6.6
    rbox((1.05, .08, 2.1), m['green'], T(dx, y0 - .02, z0 + 1.05), bevel=.01)
    for dz in (.55, 1.5): rbox((.78, .03, .7), mat('doorpanel', '#1B2C25', .5, coat=.2), T(dx, y0 - .065, z0 + dz), bevel=.01)
    uvsphere(.035, mat('knob', '#B48C45', .25, metal=1.0), T(dx + .4, y0 - .09, z0 + 1.02), u=10, v=6)
    for sx in (-.6, .6): rbox((.1, .1, 2.25), m['trim'], T(dx + sx, y0 - .03, z0 + 1.12), bevel=.008)
    rbox((1.3, .1, .1), m['trim'], T(dx, y0 - .03, z0 + 2.22), bevel=.008)
    # roof: two pitches + thick snow
    hw = HOUSE_D / 2 + .45; rise = 1.35; ln = math.hypot(hw, rise); ang = math.degrees(math.atan2(rise, hw))
    for sd in (-1, 1):
        Mr = T(xc, yc + sd * hw / 2, z0 + h + rise / 2) @ Rx(-sd * ang)
        rbox((x1 - x0 + .9, ln, .07), m['roof'], Mr, bevel=.01)
        rbox((x1 - x0 + 1.0, ln + .08, .22), m['snow2'], Mr @ T(0, 0, .14), bevel=.09, seg=4, name='roofsnow')
    for x in (x0 - .02, x1 + .02):
        mesh([(x, y0 - .02, z0 + h), (x, y1 + .02, z0 + h), (x, yc, z0 + h + rise - .05)], [(0, 1, 2)], m['wall'], name='gable')
    rbox((.6, .6, 1.5), mat('chimney', '#4A3A32', .9, kind='stone', sc=3.0), T(x1 - 1.6, yc + .5, z0 + h + rise + .2), bevel=.02)
    rbox((.72, .72, .16), m['snow2'], T(x1 - 1.6, yc + .5, z0 + h + rise + 1.02), bevel=.06, seg=3)
    OBJ['door'] = Vector((dx, y0, z0))


def dressing():
    """benches, luggage, a clock stopped at three - the platform has been waiting a long time"""
    r = random.Random(11); z = PLAT_Z; yb = PLAT_Y1 - .45
    try:
        props.place('bench', T(HOUSE_X0 + 2.75, yb, z) @ Rz(180)); props.place('bench', T(HOUSE_X1 - 2.9, yb, z) @ Rz(180))
        gc = props.real('vintage_grandfather_clock_01', T(HOUSE_X0 + 5.35, yb + .12, z) @ Rz(180))
        for o in gc:
            # hands to three o'clock: hour hand a quarter turn, minute hand straight up
            if 'HourHand' in o.name: o.matrix_world = o.matrix_world @ Matrix.Rotation(math.radians(-90), 4, 'Y')
        OBJ['clock'] = gc
        for i, (x, y, rz) in enumerate(((CAN_X0 + .55, CAN_Y0 + .5, 12), (CAN_X0 + .62, CAN_Y0 + .52, -6), (CAN_X1 - .7, CAN_Y0 + .9, 80), (HOUSE_X1 - 1.2, yb, 170))):
            pre = 'vintage_suitcase_0%d' % (1 + i % 2); sz = props.part_size('vintage_suitcase', pre)
            if i == 1: props.place_part('vintage_suitcase', pre, T(x, y, z + .255) @ Rz(rz) @ Rx(90) @ T(0, 0, -sz.y / 2) if False else T(x, y, z + sz.z) @ Rz(rz + 90) @ Rx(-90) @ T(0, -sz.y * 0, 0))
            else: props.place_part('vintage_suitcase', pre, T(x, y, z) @ Rz(rz))
        props.place('hand_truck', T(CAN_X1 - 1.5, CAN_Y0 + 1.2, z) @ Rz(200))
        props.place_part('wooden_barrels_01', 'wooden_barrels_01_barrel01', T(HOUSE_X0 + .55, yb + .05, z)); props.place_part('wooden_barrels_01', 'wooden_barrels_01_barrel02', T(HOUSE_X0 + 1.3, yb, z) @ Rz(40))
        props.place('wooden_crate_02', T(HOUSE_X1 - .55, yb - .1, z) @ Rz(95))
        for x, y in ((-6.5, PLAT_Y1 - .5), (17.5, PLAT_Y1 - .5), (24.5, PLAT_Y1 - .5), (-13.5, PLAT_Y1 - .5)):
            props.place('bench', T(x, y, z + .05) @ Rz(180)); snow_slab(x - .55, x + .55, y - .2, y + .15, z + .5, .06)
    except Exception as e: print('dressing', e)


def lamps():
    """lantern posts along the open platform and down the path into the trees"""
    z = PLAT_Z
    for x in (-30.0, -23.5, -17.0, -10.5, -4.6, 18.2, 24.6, 31.0):
        post_lantern(x, PLAT_Y0 + 3.6, z, 3.05, side=-1, group='plat', power=34.0, yaw=90)
    Lm = post_lantern(PATH_X + 1.25, PLAT_Y0 + 3.9, z, 3.05, side=-1, group='mother', power=40.0, yaw=0)     # the one she waits under
    OBJ['mother_lamp'] = Lm
    y = PLAT_Y1 + 3.2; k = 0
    while y < PLAT_Y1 + 46:
        sd = 1 if k % 2 else -1; x = path_x(y) + sd * 1.15
        post_lantern(x, y, hgt(x, y) - .05, 2.1, side=-sd, group='path', power=16.0)
        y += 3.4 + k * .12; k += 1


def path():
    """a trodden way through the snow, off into the firs"""
    m = mats(); pts = []
    y = PLAT_Y1 + 1.7
    while y < PLAT_Y1 + 50:
        pts.append((path_x(y), y)); y += 1.0
    V = []; F = []
    for i, (x, y) in enumerate(pts):
        V.append((x - .75, y, hgt(x, y) - .035)); V.append((x + .75, y, hgt(x, y) - .035))
    for i in range(len(pts) - 1): F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    mesh(V, F, mat('trodden', '#AEB6C4', .9, kind='soil', sc=6.0), smooth=True, name='path', angle=180)


def sky(strength=.22, moon=.55, rot=200.0):
    w = bpy.data.worlds.new('night'); bpy.context.scene.world = w; nt = w.node_tree; N = nt.nodes; L = nt.links
    bg = N['Background']
    hdr = os.path.join(props.PROPS, 'moonnight', 'env.hdr')
    if os.path.exists(hdr):
        env = N.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdr, check_existing=True)
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(rot))
        L.new(tc.outputs['Generated'], mp.inputs['Vector']); L.new(mp.outputs['Vector'], env.inputs['Vector'])
        hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.15; L.new(env.outputs['Color'], hs.inputs['Color'])
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; ids = {s.identifier: s for s in mx.inputs}
        ids['Factor_Float'].default_value = 1.0; ids['B_Color'].default_value = (.55, .72, 1.0, 1); L.new(hs.outputs['Color'], ids['A_Color'])
        L.new(next(o for o in mx.outputs if o.identifier == 'Result_Color'), bg.inputs['Color'])
    else: bg.inputs['Color'].default_value = (.01, .016, .035, 1)
    bg.inputs['Strength'].default_value = strength
    Lm = world.light('SUN', (40, -60, 70), (0, 0, 0), moon, '#9FBFFF', .02, 'moon'); Lm.data.angle = math.radians(1.2)
    OBJ['moon'] = Lm; OBJ['world_bg'] = bg
    return w


class Snow:
    """falling flakes: little camera-facing hexagons in a box around the action; positions are a pure function of time"""
    def __init__(s, lo, hi, n=5000, fall=.85, wind=(.35, .12), size=(.004, .0105), seed=3, name='snowfall', emit=.25):
        r = np.random.default_rng(seed)
        s.lo = np.array(lo, float); s.hi = np.array(hi, float); s.n = n
        s.p0 = s.lo + r.random((n, 3)) * (s.hi - s.lo)
        s.v = np.array([wind[0], wind[1], -fall]) * (.7 + .6 * r.random((n, 1)))
        s.sz = size[0] + (size[1] - size[0]) * r.random(n) ** 2.2
        s.ph = r.random((n, 2)) * 6.28; s.fq = .6 + 1.2 * r.random((n, 2)); s.amp = .05 + .12 * r.random((n, 1))
        K = 10; ang = np.arange(K) * 2 * math.pi / K; s.cs = np.cos(ang); s.sn = np.sin(ang)                # round flakes
        me = bpy.data.meshes.new(name); me.from_pydata(np.zeros((n * K, 3)).tolist(), [], [tuple(range(K * i, K * i + K)) for i in range(n)])
        m = bpy.data.materials.new('flake'); bs = m.node_tree.nodes['Principled BSDF']
        bs.inputs['Base Color'].default_value = (.95, .97, 1, 1); bs.inputs['Roughness'].default_value = .6
        bs.inputs['Emission Color'].default_value = (.75, .85, 1, 1); bs.inputs['Emission Strength'].default_value = emit
        me.materials.append(m); s.obj = bpy.data.objects.new(name, me); lib.COL.objects.link(s.obj); s.obj.visible_shadow = False

    def update(s, t, cam):
        ext = s.hi - s.lo
        sway = np.stack([np.sin(t * s.fq[:, 0] + s.ph[:, 0]), np.cos(t * s.fq[:, 1] + s.ph[:, 1]), np.zeros(s.n)], 1) * s.amp
        p = s.lo + np.mod(s.p0 + s.v * t + sway - s.lo, ext)
        Mc = cam.matrix_world; rx = np.array(Mc.col[0][:3]); ry = np.array(Mc.col[1][:3])
        dist = np.linalg.norm(p - np.array(Mc.translation)[None, :], axis=1)
        sz = s.sz * np.clip((dist - .8) / 1.2, 0, 1) * np.clip(dist / 3.2, .55, 1.0)      # nothing lands on the lens; near flakes stay small
        co = p[:, None, :] + (s.cs[None, :, None] * rx[None, None, :] + s.sn[None, :, None] * ry[None, None, :]) * sz[:, None, None]
        s.obj.data.vertices.foreach_set('co', co.reshape(-1, 3).astype(np.float32).ravel()); s.obj.data.update()


def flicker(t, groups=None, level=None, out=None):
    """candle life in every lantern; `out` = dict group -> function(seed) -> 0..1 for lanterns dying one by one"""
    for Lg in OBJ.get('lanterns', []):
        if groups and Lg['grp'] not in groups: continue
        sd = Lg['seed']; k = 1 + .07 * math.sin(t * 7.3 + sd * 1.7) + .05 * math.sin(t * 13.1 + sd * 2.9) + .04 * math.sin(t * 3.1 + sd)
        if level is not None: k *= level
        if out and Lg['grp'] in out: k *= out[Lg['grp']](Lg)
        Lg.data.energy = Lg['base'] * max(0.0, k); Lg['k'] = max(0.0, k)


def build(trees=330, hero_shell=True, keepout=()):
    ground(); track(); platform(); canopy(); house(); dressing(); lamps(); path()
    forest(trees, keepout=keepout)
    return OBJ


# ---------------------------------------------------------------- the place where the 11:40 really ended
def wreck(seed=9):
    """three carriages off the rails in the snow, dark, half buried; cold light, red and blue strobes far off"""
    m = mats(); cm = car.mats(); r = random.Random(seed)
    ground(ext=90.0, step=1.5); track(-90.0, -24.0)
    for k in ('paint', 'band', 'roof', 'under', 'velvet2', 'floor'): snowify(cm[k], .7)
    roots = []
    for i, (xo, Mw) in enumerate(((-car.L / 2, T(-9.5, -.6, -.55) @ Rz(-9) @ Rx(-33)),
                                   (-car.L / 2, T(11.5, 1.6, -.25) @ Rz(24) @ Rx(-86)),
                                   (-car.L / 2, T(-29.5, -.2, -.1) @ Rz(3) @ Rx(-5)))):
        n0 = len(car.OBJ.get('glass', []))
        root = car.build_dummy(xo, seed=20 + i, lit=False, own_root=True)
        for g in car.OBJ.get('glass', [])[n0:]:
            if r.random() < .7: g.hide_render = True                            # smashed windows
        root.matrix_world = Mw @ T(0, 0, car.RAIL_DROP) @ T(0, 0, -car.RAIL_DROP); roots.append(root)
    OBJ['wreck_roots'] = roots
    # drifts against the hulls, bent rail, luggage and seat cushions thrown out over the snow
    for x, y, sx, sy, sz in ((-9, 2.2, 9, 2.4, .9), (-3, .8, 5, 3, .7), (10, 4.5, 8, 3, 1.0), (4, -3.5, 7, 4, .8), (-17, 3.0, 6, 2.5, .6)):
        o = uvsphere(1.0, m['snow'], T(x, y, GROUND - .25), sc=(sx / 2, sy / 2, sz), u=28, v=12, name='drift')
    rl = rbox((14, .07, .15), m['steel'], T(-17, .9, RAIL_Z + .1) @ Rz(11) @ Ry(-6), bevel=.012)
    try:
        for i, (x, y, rz, tip) in enumerate(((1.25, 2.3, 30, 0), (-1.6, 4.6, 110, 1), (2.6, 4.9, -40, 1), (-2.8, 2.2, 75, 0), (.9, 5.7, 10, 1))):
            pre = 'vintage_suitcase_0%d' % (1 + i % 2); sz = props.part_size('vintage_suitcase', pre)
            Mp = T(x, y, GROUND - .06) @ Rz(rz) @ (Rx(-82) @ T(0, -sz.y * 0, 0) if tip else Rx(-8))
            props.place_part('vintage_suitcase', pre, Mp)
    except Exception as e: print('wreck props', e)
    for i in range(7):
        x = r.uniform(-4, 4); y = r.uniform(1.4, 6.2)
        rbox((.5, .48, .13), cm['velvet'], T(x, y, GROUND + .02) @ Rz(r.uniform(0, 360)) @ Rx(r.uniform(-25, 25)), bevel=.05, seg=3, name='cushion')
    for i in range(46):                                                           # glass in the snow
        x = r.uniform(-3.5, 3.5); y = r.uniform(1.2, 6.0); a = r.uniform(.02, .07)
        mesh([(0, 0, 0), (a, a * .3, 0), (a * .4, a, 0)], [(0, 1, 2)], m['ice'], T(x, y, GROUND + .012) @ Rz(r.uniform(0, 360)) @ Rx(r.uniform(-12, 12)), name='shard')
    forest(170, seed=12, keepout=((-44, 36, -6, 14),))
    # emergency lights, far back along the line
    red = world.light('AREA', (-34, 9, 3.0), (0, 3, 0), 9000, '#FF2A1E', 2.0, 'em_red'); blue = world.light('AREA', (-36, 6, 3.2), (0, 3, 0), 9000, '#2A5BFF', 2.0, 'em_blue')
    work = world.light('SPOT', (16, 14, 6.5), (0, 2.5, -1), 5200, '#DCE8FF', .3, 'worklight'); work.data.spot_size = math.radians(48); work.data.spot_blend = .5
    OBJ['em'] = (red, blue); OBJ['work'] = work
    for x, y, c in ((-34, 9, '#FF2A1E'), (-36, 6, '#2A5BFF')):
        uvsphere(.16, mat('em' + c, c, .3, emit=40.0, emitc=c), T(x, y, GROUND + 2.9), u=12, v=8, name='beacon')
    return roots


def strobe(t):
    red, blue = OBJ['em']; ph = (t * 2.2) % 1.0
    red.data.energy = 9000 * (1.0 if ph < .25 else .04); blue.data.energy = 9000 * (1.0 if .5 <= ph < .75 else .04)
