"""A regional night-train carriage: lacquered wood, deep green velvet, brass, warm lamps.
Car space: x along the car (the train travels +x), +y = the platform side, z up, interior floor at z = 0.
Seating section x in [0, L]; vestibule A (the doors Lina runs to) x in [-VEST, 0]; vestibule B x in [L, L + VEST]."""
import math, random, os, numpy as np, bpy
from mathutils import Vector, Matrix
import lib, world, pbr, props
from lib import *

OBJ = {}
W = 2.84; HW = W / 2
HS = 2.02; HC = 2.36
BAY = 1.84; NB = 7; L = BAY * NB
ROW0 = 2.02; ROWP = .98; NROW = 11          # back plane of row k (rows face -x, toward the end bench)
BACK_TOP = 1.03
VEST = 1.75
SEAT_H = .45
WIN_W = 1.28; WIN_Z0 = .98; WIN_Z1 = 1.86
DOOR_W = 1.30; DOOR_H = 2.0
RAIL_DROP = 1.25            # rail top is this far below the interior floor
HERE = os.path.dirname(os.path.abspath(__file__))


def glass_mat(name='carglass', refl=.1, tint=(.9, .95, 1.0)):
    """thin night glass: mostly clear, with a mirror-like reflection that strengthens at grazing angles"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; Lk = nt.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED': N.remove(n)
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs['Color'].default_value = tint + (1,)
    gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .015
    fr = N.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value = .35
    mp = N.new('ShaderNodeMapRange'); mp.inputs['To Min'].default_value = refl; mp.inputs['To Max'].default_value = .9
    Lk.new(fr.outputs['Fresnel'], mp.inputs['Value'])
    mx = N.new('ShaderNodeMixShader'); Lk.new(mp.outputs['Result'], mx.inputs['Fac']); Lk.new(tr.outputs[0], mx.inputs[1]); Lk.new(gl.outputs[0], mx.inputs[2])
    Lk.new(mx.outputs[0], out.inputs['Surface'])
    return m


def mats():
    if 'M' in OBJ: return OBJ['M']
    M = dict(
        wood=pbr.pbr('carwood', 'floor_wood', size=.8, sat=.78, val=.5, rough_mul=.55, coat=.35),
        wood2=pbr.pbr('carwood2', 'floor_wood', size=.6, sat=.7, val=.28, rough_mul=.5, coat=.35),
        cream=mat('carcream', '#CDBF9E', .55),
        ceil=mat('carceil', '#D9CDB0', .45),
        velvet=pbr.pbr('velvet', 'seat_velvet', size=.45, hue=.95, sat=.85, val=.42, rough_mul=1.0),
        velvet2=pbr.pbr('velvet2', 'seat_velvet', size=.45, hue=.95, sat=.8, val=.3, rough_mul=1.0),
        linen=mat('carlinen', '#E4DCC8', .8, kind='fabric', sc=3.0),
        brass=mat('brass', '#B48C45', .26, metal=1.0),
        dark=mat('carmetal', '#1B1C1F', .42, metal=.85),
        rubber=mat('carrubber', '#0E0E10', .7),
        floor=pbr.pbr('carfloor', 'train_floor', size=1.1, val=.85, rough_mul=.62),
        runner=mat('carrunner', '#1D3A30', .92, kind='fabric', sc=5.0),
        sil=mat('carsil', '#120F0D', .9),
        card=mat('carcard', '#FFD9A8', .6, emit=2.6, emitc='#FFB868'),
        glass=glass_mat(),
        lamp=mat('carlamp', '#FFE6BE', .3, emit=9.0, emitc='#FFC27A'),
        sconce=mat('carsconce', '#FFE6BE', .3, emit=5.0, emitc='#FFB868'),
        paint=pbr.pbr('carpaint', 'painted_metal', size=2.2, val=.55, rough_mul=.6, coat=.25),
        band=mat('carband', '#D5C9A8', .42, coat=.2),
        roof=mat('carroof', '#26282B', .6),
        under=mat('carunder', '#121214', .7),
        steel=mat('carsteel', '#5A5E63', .35, metal=1.0),
        leather=pbr.pbr('bagleather', 'leather', size=.5, val=.7),
        leather2=pbr.pbr('bagleather2', 'leather', size=.5, hue=.52, sat=.5, val=.35),
        canvas=mat('bagcanvas', '#4A5A48', .85, kind='fabric', sc=4.0),
        canvas2=mat('bagcanvas2', '#7A6A52', .85, kind='fabric', sc=4.0),
    )
    OBJ['M'] = M; return M


# ---------------------------------------------------------------- seats
def bench(Mw, aisle=1):
    """double bench with a low buttoned back; local: sitter faces +x, back plane at x = 0, y centred; aisle = +1/-1 = which local y side the aisle is on"""
    m = mats(); wdt = 1.04
    rbox((.50, wdt, .3), m['dark'], Mw @ T(.29, 0, .15), bevel=.01)
    rbox((.50, wdt - .02, .15), m['velvet'], Mw @ T(.31, 0, SEAT_H - .075), bevel=.05, seg=4)
    rbox((.05, wdt + .02, BACK_TOP - .28), m['wood'], Mw @ T(.012, 0, (BACK_TOP + .28) / 2 - .02), bevel=.01)          # wooden back shell
    for sy in (-1, 1):
        rbox((.12, wdt / 2 - .012, .50), m['velvet'], Mw @ T(.085, sy * wdt / 4, SEAT_H + .29) @ Ry(-6), bevel=.045, seg=4)
        rbox((.035, .30, .15), m['linen'], Mw @ T(.118, sy * wdt / 4, SEAT_H + .46) @ Ry(-6), bevel=.012)            # antimacassar
        for bz in (.2, .36):
            for by in (-.13, .13):
                uvsphere(.011, m['velvet2'], Mw @ T(.146 - (bz - .3) * .1, sy * wdt / 4 + by, SEAT_H + bz), u=8, v=5, name='button')
    o = cyl(.013, wdt + .06, m['brass'], Mw @ T(.012, 0, BACK_TOP + .012) @ Rx(90), seg=10)                              # brass rail along the top
    # aisle-side end panel + armrest + brass grab handle
    ya = aisle * (wdt / 2 + .02)
    rbox((.58, .035, .74), m['wood'], Mw @ T(.27, ya, .37), bevel=.012)
    rbox((.40, .06, .045), m['wood2'], Mw @ T(.34, ya, .70), bevel=.015)
    o = torus(.06, .011, m['brass'], seg=20, rseg=8, arc=math.pi); o.matrix_world = Mw @ T(.012, ya, BACK_TOP + .0) @ Rx(90)
    rbox((.36, .05, .04), m['wood2'], Mw @ T(.34, -aisle * (wdt / 2 - .0), .68), bevel=.012)                               # window-side armrest


def bag(Mw, size, m, strap=True):
    rbox(size, m, Mw @ T(0, 0, size[2] / 2), bevel=min(size) * .3, seg=4)
    if strap:
        o = torus(size[0] * .16, .008, mats()['dark'], seg=16, rseg=6, arc=math.pi); o.matrix_world = Mw @ T(0, 0, size[2] - .005) @ Rx(90)


def roof_arc(y, top=HC, side=HS, p=1.0):
    u = max(-1.0, min(1.0, y / HW)); return side + (top - side) * math.cos(u * math.pi / 2) ** p


def arc_mesh(x0, x1, m, off=0.0, half=HW, top=HC, side=HS, n=18, name='ceil', flip=False):
    V = []; F = []
    for i in range(n + 1):
        y = -half + 2 * half * i / n; z = side + (top - side) * math.cos((y / half) * math.pi / 2) + off
        V.append((x0, y, z)); V.append((x1, y, z))
    for i in range(n):
        a = 2 * i; F.append((a, a + 1, a + 3, a + 2) if not flip else (a, a + 2, a + 3, a + 1))
    return mesh(V, F, m, smooth=True, name=name, angle=80)


# ---------------------------------------------------------------- the car
def led_texture(text='03:00', sub='NEXT STOP  - - -'):
    """amber dot-matrix display"""
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(HERE, 'tex', 'led_%s.png' % ''.join(ch for ch in (text + sub) if ch.isalnum()))
    if os.path.exists(p): return p
    Wp, Hp = 1024, 160
    im = Image.new('RGB', (Wp, Hp), (4, 3, 2)); d = ImageDraw.Draw(im)
    f = None
    for fp in ('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'):
        if os.path.exists(fp): f = ImageFont.truetype(fp, 96); f2 = ImageFont.truetype(fp, 64); break
    if f is None: f = f2 = ImageFont.load_default()
    d.text((36, 26), text, fill=(255, 150, 20), font=f)
    d.text((400, 48), sub, fill=(255, 150, 20), font=f2)
    a = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:Hp, 0:Wp]
    dots = (((xx % 8) < 6) & ((yy % 8) < 6)).astype(np.float32)          # dot matrix
    a = a * dots[..., None]
    os.makedirs(os.path.dirname(p), exist_ok=True); Image.fromarray(a.astype(np.uint8)).save(p)
    return p


def led_mat(path, strength=4.0):
    m = bpy.data.materials.new('led'); nt = m.node_tree; N = nt.nodes; Lk = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path, check_existing=True); t.extension = 'CLIP'
    bs.inputs['Base Color'].default_value = (0, 0, 0, 1); bs.inputs['Roughness'].default_value = .35
    Lk.new(t.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = strength
    return m


def plane_uv(w, h, m, Mw, name='plane'):
    """a quad in local XZ (facing -y) with 0..1 UVs"""
    o = mesh([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [(0, 1, 2, 3)], m, Mw, name=name)
    uv = o.data.uv_layers.new(name='UVMap')
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    return o


def side_wall(sd, x0, x1, windows, m):
    """inner lining + outer skin of one side between x0..x1 with window openings [(cx, w)]"""
    yi = sd * (HW + .012); yo = sd * (HW + .085)
    Lw = x1 - x0; xc = (x0 + x1) / 2
    rbox((Lw, .024, WIN_Z0), m['wood'], T(xc, yi, WIN_Z0 / 2), bevel=0)
    rbox((Lw, .03, .03), m['brass'], T(xc, sd * (HW - .003), WIN_Z0 + .0), bevel=.008)
    rbox((Lw, .024, HS - WIN_Z1 + .02), m['cream'], T(xc, yi, (WIN_Z1 + HS) / 2 + .01), bevel=0)
    rbox((Lw, .03, RAIL_DROP - .3 + WIN_Z0), m['paint'], T(xc, yo, (WIN_Z0 - (RAIL_DROP - .3)) / 2), bevel=0)
    rbox((Lw, .03, HS - WIN_Z1 + .04), m['band'], T(xc, yo, (WIN_Z1 + HS) / 2 + .02), bevel=0)
    rbox((Lw, .012, .035), m['brass'], T(xc, sd * (HW + .103), WIN_Z0 - .06), bevel=0)             # gold coach line
    edges = [x0] + [e for cx, w in windows for e in (cx - w / 2, cx + w / 2)] + [x1]
    for a, b in zip(edges[0::2], edges[1::2]):
        if b - a < .005: continue
        rbox((b - a, .024, WIN_Z1 - WIN_Z0), m['cream'], T((a + b) / 2, yi, (WIN_Z0 + WIN_Z1) / 2), bevel=0)
        rbox((b - a, .03, WIN_Z1 - WIN_Z0), m['band'], T((a + b) / 2, yo, (WIN_Z0 + WIN_Z1) / 2), bevel=0)
    for cx, w in windows:
        zc = (WIN_Z0 + WIN_Z1) / 2; hh = WIN_Z1 - WIN_Z0
        g = plane_uv(w, hh, m['glass'], T(cx, sd * (HW + .05), zc), name='winglass'); g['win'] = True
        OBJ.setdefault('glass', []).append(g)
        for dz, sz in ((-hh / 2, (w + .06, .11, .035)), (hh / 2, (w + .06, .11, .035))):
            rbox(sz, m['wood2'], T(cx, sd * (HW + .045), zc + dz), bevel=.008)
        for dx in (-w / 2, w / 2):
            rbox((.035, .11, hh), m['wood2'], T(cx + dx, sd * (HW + .045), zc), bevel=.008)


def door_leaf(m, name, k=1):
    """one sliding door leaf (local: x along the car, centred; z from 0)"""
    w = DOOR_W / 2; root = bpy.data.objects.new(name, None); lib.COL.objects.link(root)
    parts = []
    z0, z1 = 1.0, 1.82; ww = .36
    parts.append(rbox((w, .04, z0), m['paint'], T(0, 0, z0 / 2), bevel=.004))
    parts.append(rbox((w, .04, DOOR_H - z1), m['paint'], T(0, 0, (z1 + DOOR_H) / 2), bevel=.004))
    for dx in (-1, 1): parts.append(rbox(((w - ww) / 2, .04, z1 - z0), m['paint'], T(dx * (ww / 2 + (w - ww) / 4), 0, (z0 + z1) / 2), bevel=.004))
    g = plane_uv(ww, z1 - z0, m['glass'], T(0, 0, (z0 + z1) / 2), name='doorglass'); parts.append(g)
    parts.append(rbox((ww + .03, .05, .025), m['rubber'], T(0, 0, z0), bevel=0)); parts.append(rbox((ww + .03, .05, .025), m['rubber'], T(0, 0, z1), bevel=0))
    for sy in (-1, 1): parts.append(rbox((.02, .03, .3), m['brass'], T(-k * (w / 2 - .07), sy * .04, 1.05), bevel=.006))
    for p in parts: p.parent = root
    return root, g


def vestibule(x0, sign, m, light=True):
    """entrance area between x0 and x0 + sign * VEST: side doors on both sides, end wall with a closed gangway door"""
    xa, xb = sorted((x0, x0 + sign * VEST)); xc = (xa + xb) / 2
    rbox((VEST, W + .2, .04), m['floor'], T(xc, 0, -.02), bevel=0)
    rbox((VEST, W + .24, .1), m['under'], T(xc, 0, -.09), bevel=0)
    doors = {}
    for sd in (1, -1):
        # wall stubs either side of the door opening
        for a, b in ((xa, xc - DOOR_W / 2), (xc + DOOR_W / 2, xb)):
            rbox((b - a, .024, HS), m['wood'], T((a + b) / 2, sd * (HW + .012), HS / 2), bevel=0)
            rbox((b - a, .03, HS + RAIL_DROP - .3), m['paint'], T((a + b) / 2, sd * (HW + .085), (HS - (RAIL_DROP - .3)) / 2), bevel=0)
        rbox((DOOR_W, .1, HS - DOOR_H), m['band'], T(xc, sd * (HW + .05), (DOOR_H + HS) / 2), bevel=0)
        rbox((DOOR_W + .1, .12, .03), m['steel'], T(xc, sd * (HW + .05), .0), bevel=0)                     # threshold
        rbox((DOOR_W, .34, .03), m['steel'], T(xc, sd * (HW + .22), -.17), bevel=.004)                      # step
        leaves = []
        for k in (-1, 1):
            root, g = door_leaf(m, 'door', k)
            root['closed'] = (xc + k * DOOR_W / 4, sd * (HW + .05)); root['k'] = k
            root.matrix_world = T(xc + k * DOOR_W / 4, sd * (HW + .05), 0)
            leaves.append(root); OBJ.setdefault('doorglass', []).append(g)
        doors[sd] = leaves
        # vertical grab pole by each door
        cyl(.016, HS - .05, m['brass'], T(xc + DOOR_W / 2 + .12, sd * (HW - .12), HS / 2), seg=12)
        cyl(.016, HS - .05, m['brass'], T(xc - DOOR_W / 2 - .12, sd * (HW - .12), HS / 2), seg=12)
    # end wall + gangway door (closed, small dark window)
    xe = x0 + sign * VEST
    for sy in (-1, 1): rbox((.05, HW - .4, HS + .2), m['wood'], T(xe, sy * (HW + .4) / 2, (HS + .2) / 2), bevel=0)
    rbox((.05, .8, .25), m['wood'], T(xe, 0, HS + .02), bevel=0)
    rbox((.04, .8, 1.95), m['wood2'], T(xe - sign * .0, 0, .975), bevel=.006)
    plane_uv(.34, .6, m['glass'], T(xe - sign * .03, 0, 1.5) @ Rz(90), name='endglass')
    arc_mesh(xa, xb, m['ceil'], name='vceil', flip=True)
    o = uvsphere(.1, m['lamp'], T(xc, 0, HC - .04), sc=(1, 1, .4), u=20, v=10, name='vlamp')
    if light:
        Lg = world.light('AREA', (xc, 0, HC - .12), (xc, 0, 0), 26, '#FFD2A0', .5, 'vest_light'); Lg['base'] = 26.0; OBJ.setdefault('lights', []).append(Lg)
    OBJ.setdefault('lampobjs', []).append(o)
    return doors


def build(shell=True, luggage=True, led=('03:00', 'NEXT STOP  - - -'), seed=3):
    """build the car at the origin; every object is parented to OBJ['root'] so the whole car can travel"""
    before = set(bpy.data.objects)
    m = mats(); r = random.Random(seed)
    # floor
    rbox((L, W + .2, .04), m['floor'], T(L / 2, 0, -.02), bevel=0)
    rbox((L, .56, .006), m['runner'], T(L / 2, 0, .003), bevel=0)
    for sy in (-1, 1): rbox((L, .025, .008), m['brass'], T(L / 2, sy * .29, .004), bevel=0)
    rbox((L, W + .24, .1), m['under'], T(L / 2, 0, -.09), bevel=0)
    # the end bench (Lina's) faces down the car; every other row faces it
    for sd in (1, -1):
        bench(T(.05, sd * .84, 0), aisle=-sd)
        rbox((.26, .32, .028), m['wood'], T(1.08, sd * (HW - .16), .71), bevel=.01)                      # window table of the first bay
        rbox((.03, .03, .22), m['brass'], T(1.08, sd * (HW - .06), .6) @ Rx(sd * 35), bevel=.004)
        for k in range(NROW):
            bench(T(ROW0 + k * ROWP, sd * .84, 0) @ Rz(180), aisle=sd)
    # side walls with windows + sconces on every pillar
    wins = [(k * BAY + BAY / 2, WIN_W) for k in range(NB)]
    for sd in (1, -1):
        side_wall(sd, 0, L, wins, m)
        for k in range(NB + 1):
            x = min(max(k * BAY, .14), L - .14)
            rbox((.05, .05, .1), m['brass'], T(x, sd * (HW - .03), 1.5), bevel=.01)
            uvsphere(.05, m['sconce'], T(x, sd * (HW - .08), 1.6), sc=(1, 1, 1.25), u=40, v=20, name='sconce')
    # ceiling, dome lamps, luggage racks
    arc_mesh(0, L, m['ceil'], name='ceil', flip=True)
    for k in range(NB):
        x = k * BAY + BAY / 2
        o = uvsphere(.115, m['lamp'], T(x, 0, HC - .035), sc=(1, 1, .4), u=48, v=20, name='lamp'); OBJ.setdefault('lampobjs', []).append(o)
        t_ = torus(.125, .012, m['brass'], seg=24, rseg=8); t_.matrix_world = T(x, 0, HC - .03)
        Lg = world.light('AREA', (x, 0, HC - .13), (x, 0, 0), 30, '#FFD2A0', .55, 'car_light'); Lg['base'] = 30.0; OBJ.setdefault('lights', []).append(Lg)
    for sd in (1, -1):
        for j, yy in enumerate((HW - .05, HW - .15, HW - .25, HW - .34)):
            o = cyl(.008 if j < 3 else .012, L - .1, m['brass'], T(L / 2, sd * yy, 1.90) @ Ry(90), seg=8)
        for k in range(NB + 1):
            x = min(max(k * BAY, .05), L - .05)
            rbox((.02, .36, .02), m['brass'], T(x, sd * (HW - .19), 1.895), bevel=.004)
            rbox((.02, .02, .14), m['brass'], T(x, sd * (HW - .34), 1.96), bevel=.004)
        if luggage:
            x = .5
            while x < L - .6:
                kind = r.random(); ln = r.uniform(.36, .58)
                if kind < .8:
                    bag(T(x + ln / 2, sd * (HW - .19), 1.905) @ Rz(r.uniform(-6, 6)), (ln, r.uniform(.24, .3), r.uniform(.13, .19)),
                        m[r.choice(('leather', 'leather2', 'canvas', 'canvas2'))], strap=r.random() < .6)
                x += ln + r.uniform(.25, 1.1)
    # end partitions: x = L closed door with LED display above; x = 0 open archway to vestibule A
    for xe, opened in ((L, False), (0.0, True)):
        for sy in (-1, 1): rbox((.05, HW - .42, HS + .2), m['wood'], T(xe, sy * (HW + .42) / 2, (HS + .2) / 2), bevel=0)
        rbox((.05, .84, .3), m['wood'], T(xe, 0, HS + .05), bevel=0)
        if not opened:
            rbox((.04, .84, 1.96), m['wood2'], T(xe + .0, 0, .98), bevel=.006)
            plane_uv(.4, .7, m['glass'], T(xe - .03, 0, 1.45) @ Rz(90), name='endglass')
            rbox((.02, .04, .22), m['brass'], T(xe - .03, .3, 1.05), bevel=.006)
    if led:
        rbox((.07, 1.0, .19), m['dark'], T(L - .06, 0, HS + .04), bevel=.012)
        o = plane_uv(.94, .145, led_mat(led_texture(*led)), T(L - .097, 0, HS + .04) @ Rz(-90), name='led'); OBJ['led'] = o
    # vestibules with their doors
    OBJ['doors_a'] = vestibule(0.0, -1, m)
    OBJ['doors_b'] = vestibule(L, 1, m)
    if shell: _shell(m)
    root = bpy.data.objects.new('car_root', None); lib.COL.objects.link(root)
    for o in set(bpy.data.objects) - before:
        if o.parent is None and o is not root: o.parent = root
    OBJ['root'] = root
    return root


def _shell(m, xoff=0.0):
    x0, x1 = xoff - VEST - .06, xoff + L + VEST + .06; Lt = x1 - x0; xc = (x0 + x1) / 2
    # roof: outer arc with eaves, end caps, underframe, bogies, gangway bellows
    arc_mesh(x0, x1, m['roof'], off=.09, half=HW + .16, top=HC, side=HS - .02, name='roof')
    for xe in (x0, x1):
        V = [(xe, -HW - .1, -.3), (xe, HW + .1, -.3)] + [(xe, -HW - .1 + (2 * HW + .2) * i / 16, roof_arc(-HW + 2 * HW * i / 16) + .08) for i in range(16, -1, -1)]
        o = mesh(V, [tuple(range(len(V)))], m['paint'], name='endcap')
        rbox((.3, 1.0, 2.0), m['under'], T(xe + (.14 if xe > xc else -.14), 0, 1.0), bevel=.03)
    rbox((Lt - .3, 2.5, .5), m['under'], T(xc, 0, -.5), bevel=.03)
    for bx in (x0 + 2.4, x1 - 2.4):
        rbox((2.6, 2.3, .34), m['under'], T(bx, 0, -.83), bevel=.03)
        for wx in (-.85, .85):
            for sy in (-1, 1):
                cyl(.42, .13, m['steel'], T(bx + wx, sy * .75, -RAIL_DROP + .42) @ Rx(90), seg=28, bevel=.01)
    for sd in (1, -1):
        rbox((Lt, .05, .26), m['under'], T(xc, sd * (HW + .08), -.42), bevel=0)


def set_doors(doors, u, sd=1):
    """slide the two leaves of one doorway open (u = 0 closed .. 1 open)"""
    for lf in doors[sd]:
        cx, cy = lf['closed']
        lf.matrix_basis = T(cx + lf['k'] * (DOOR_W / 2 - .03) * u, cy, 0)


def lamps(level=1.0, sconce=None):
    """dim / flicker every interior light together"""
    for Lg in OBJ.get('lights', []): Lg.data.energy = Lg['base'] * level
    for key, base in (('carlamp', 9.0), ('carsconce', 5.0)):
        mt = bpy.data.materials.get(key)
        if mt: mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = base * (level if sconce is None or key == 'carlamp' else sconce)


# seat anchors (car space): where a sitter's hips go, and which way they face
def seat(row, sd, slot):
    """row 'end' = the bench that faces down the car, or 0..NROW-1 (rows facing it); sd = +1 platform side / -1 far side; slot 'w' window / 'a' aisle -> (x, y, yaw_deg)"""
    y = sd * (1.10 if slot == 'w' else .58)
    if row == 'end': return .05 + .30, y, 90
    return ROW0 + row * ROWP - .30, y, -90


def spill(xoff, root=None, power=140.0):
    """window light pooling on whatever is beside the car (both sides)"""
    out = []
    for sd in (1, -1):
        Lg = world.light('AREA', (xoff + L / 2, sd * (HW + .25), 1.75), (xoff + L / 2, sd * (HW + 2.6), -.6), power, '#FFC888', 1.0, 'spill')
        Lg.data.shape = 'RECTANGLE'; Lg.data.size = L + 2.0; Lg.data.size_y = .7; Lg['base'] = power
        if root is not None: Lg.parent = root
        out.append(Lg)
    OBJ.setdefault('spill', []).extend(out)
    return out


def build_dummy(xoff, seed=0, lit=True, people=.6, own_root=False):
    """a carriage that is only ever seen from outside: the shell, real windows, and a warm glow with seat backs and heads in silhouette"""
    before = set(bpy.data.objects); m = mats(); r = random.Random(seed)
    rbox((L, W + .2, .04), m['floor'], T(xoff + L / 2, 0, -.02), bevel=0)
    wins = [(xoff + k * BAY + BAY / 2, WIN_W) for k in range(NB)]
    for sd in (1, -1): side_wall(sd, xoff, xoff + L, wins, m)
    arc_mesh(xoff, xoff + L, m['ceil'], name='ceil', flip=True)
    if lit:
        mesh([(xoff, 0, .1), (xoff + L, 0, .1), (xoff + L, 0, 2.2), (xoff, 0, 2.2)], [(0, 1, 2, 3)], m['card'], name='glowcard')
        for k in range(NB): uvsphere(.115, m['lamp'], T(xoff + k * BAY + BAY / 2, 0, HC - .035), sc=(1, 1, .4), u=14, v=8, name='lamp')
    for k in range(NROW + 2):
        x = xoff + .6 + k * ROWP
        for sd in (1, -1):
            rbox((.1, 1.04, BACK_TOP), m['velvet2'], T(x, sd * .84, BACK_TOP / 2), bevel=.02)
            for yy in (.58, 1.1):
                if lit and r.random() < people:
                    hx = x - .28 + r.uniform(-.03, .03)
                    uvsphere(.1, m['sil'], T(hx, sd * yy, 1.27 + r.uniform(-.04, .04)), sc=(1, .85, 1.15), u=12, v=8, name='head')
                    rbox((.2, .42, .5), m['sil'], T(hx, sd * yy, .9), bevel=.08, seg=3)
    for xe in (xoff, xoff + L):
        for sy in (-1, 1): rbox((.05, HW - .42, HS + .2), m['wood'], T(xe, sy * (HW + .42) / 2, (HS + .2) / 2), bevel=0)
    vestibule(xoff, -1, m, light=False); vestibule(xoff + L, 1, m, light=False)
    _shell(m, xoff)
    root = None if own_root else OBJ.get('root')
    if root is None:
        root = bpy.data.objects.new('car_root', None); lib.COL.objects.link(root)
        if not own_root: OBJ['root'] = root
    for o in set(bpy.data.objects) - before:
        if o.parent is None and o is not root: o.parent = root
    if lit: spill(xoff, root)
    return root


def silhouettes(xoff=0.0, people=.75, seed=4, skip_end=True):
    """dark heads and shoulders in the rows of the hero carriage, for shots that only see it from the platform"""
    m = mats(); r = random.Random(seed); out = []
    for k in range(NROW):
        for sd in (1, -1):
            for yy in (.58, 1.1):
                if r.random() < people:
                    hx = xoff + ROW0 + k * ROWP - .3
                    out.append(uvsphere(.1, m['sil'], T(hx, sd * yy, 1.27 + r.uniform(-.04, .04)), sc=(1, .85, 1.15), u=12, v=8, name='head'))
                    out.append(rbox((.2, .42, .5), m['sil'], T(hx, sd * yy, .9), bevel=.08, seg=3))
    root = OBJ.get('root')
    for o in out:
        if root is not None: o.parent = root
    return out


def passing_lights(n=12, spacing=4.2, y=None, z=2.35, power=420.0, color='#FFB25E'):
    """station lanterns sliding past the windows as the train comes in (interior shots only)"""
    y = y if y is not None else HW + 2.6; out = []
    orb = mat('passorb', '#FFE2B0', .3, emit=55.0, emitc=color)
    for k in range(n):
        o = uvsphere(.13, orb, T(0, y, z), u=12, v=8, name='passorb')
        Lg = world.light('POINT', (0, y - .25, z), (0, 0, 0), power, color, .08, 'pass'); Lg['base'] = power
        out.append((o, Lg, k * spacing))
    OBJ['passing'] = (out, spacing * n, y, z)
    return out


def slide_lights(dist, x_lead=4.0):
    """dist = how far the train still has to roll; lanterns come from ahead (+x) and slide back past the windows"""
    out, span, y, z = OBJ['passing']
    for o, Lg, off in out:
        x = x_lead + off - (span - dist) % span
        if x < -span / 2: x += span
        o.matrix_world = T(x, y, z); Lg.matrix_world = T(x, y - .25, z)


PITCH = L + 2 * VEST + .62


def train(before=1, after=2, hero=True, luggage=True):
    """the hero carriage at the origin with look-alike carriages coupled on either side; everything hangs off OBJ['root']"""
    if hero:
        build(shell=True, luggage=luggage); spill(0.0, OBJ['root'], 110.0)
    for k in range(1, before + 1): build_dummy(-k * PITCH, seed=k)
    for k in range(1, after + 1): build_dummy(k * PITCH, seed=10 + k)
    return OBJ['root']


def move(dx):
    """slide the whole train along the rails"""
    OBJ['root'].matrix_world = T(dx, 0, 0)
