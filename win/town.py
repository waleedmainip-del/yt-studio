"""Hollow Pines main street at night: houses on both sides, a general store, street lamps, wet asphalt, pines behind.
Street runs along +X at y=0. North houses face -Y (towards street)."""
import math, random, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, mesh, cyl, T, Rz, Rx, S, hexc
import world, pbr, cabin
from world import light
OBJ = {}
ROAD_W = 7.0
WIN_LIGHTS = []          # (time_off, [emission nodes], [lights]) per house


def em_mat(name, col, strength):
    m = bpy.data.materials.new(name); nt = m.node_tree
    bs = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value = hexc('#000000'); bs.inputs['Emission Color'].default_value = hexc(col)
    bs.inputs['Emission Strength'].default_value = strength; bs.inputs['Roughness'].default_value = .9
    return m


def text_tex(name, txt, fg, bg, w=512, h=256, size=120):
    from PIL import Image, ImageDraw, ImageFont
    import os
    im = Image.new('RGB', (w, h), bg); d = ImageDraw.Draw(im)
    f = None
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): f = ImageFont.truetype(p, size); break
    f = f or ImageFont.load_default()
    bb = d.textbbox((0, 0), txt, font=f); d.text(((w - bb[2]) / 2 - bb[0], (h - bb[3]) / 2 - bb[1]), txt, fill=fg, font=f)
    d.rectangle([6, 6, w - 7, h - 7], outline=fg, width=8)
    p = '/tmp/%s.png' % name; im.save(p); return p


def img_mat(name, path, emit=0.0, rough=.5):
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path, check_existing=True)
    L.new(t.outputs['Color'], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = rough
    if emit:
        L.new(t.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = emit
        t.name = 'tx'; bs.name = 'bs'
    return m


def house(x, side, color, idx, t_off, room=False, w=8.0, d=7.0, h=3.0, porch=True, inner=False):
    """side=+1: north (y>0, faces -Y). returns dict of useful points (world)"""
    y0 = side * (ROAD_W / 2 + 5.5)              # front wall line
    yc = y0 + side * d / 2
    M = T(x, yc, 0) @ Rz(0 if side > 0 else 180)
    def W(p): return M @ Vector(p)
    siding = pbr.pbr('siding_%d' % idx, 'siding', size=1.4, hue=color[0], sat=color[1], val=color[2], wet=.3)
    roofm = pbr.pbr('roof_t', 'shingles', size=1.3, val=.7, wet=.5)
    trim = mat('trim_w', '#D9D4C8', .5)
    dark = mat('house_dark', '#0B0B0C', .9)
    glass = cabin.MATS.get('glass') or mat('tglass', '#202830', .05, coat=1.0)
    # walls (front wall with openings is built from slabs; other walls simple boxes)
    fy = -d / 2
    wins = [(-2.6, 1.0, 1.0, 1.4), (2.6, 1.0, 1.0, 1.4)]            # (cx, z0, w, h) local
    door = (0.0, 0.0, 1.0, 2.1)
    xs = sorted({-w / 2, w / 2} | {c - ww / 2 for c, z, ww, hh in wins + [door]} | {c + ww / 2 for c, z, ww, hh in wins + [door]})
    for a, b in zip(xs, xs[1:]):
        mid = (a + b) / 2; op = [o for o in wins + [door] if abs(mid - o[0]) < o[2] / 2]
        segs = [(0, h)]
        for c, z, ww, hh in op: segs = [(0, z), (z + hh, h)]
        for z0, z1 in segs:
            if z1 - z0 > .01: rbox((b - a, .2, z1 - z0), siding, M @ T(mid, fy, (z0 + z1) / 2), bevel=0)
    rbox((.2, d, h), siding, M @ T(-w / 2 + .1, 0, h / 2), bevel=0); rbox((.2, d, h), siding, M @ T(w / 2 - .1, 0, h / 2), bevel=0)
    rbox((w, .2, h), siding, M @ T(0, d / 2 - .1, h / 2), bevel=0)
    if not inner: rbox((w, d, .15), dark, M @ T(0, 0, .07), bevel=0)
    # gable roof
    rh = 2.1; ov = .45
    v = [(-w / 2 - ov, -d / 2 - ov, h - .1), (w / 2 + ov, -d / 2 - ov, h - .1), (w / 2 + ov, 0, h + rh), (-w / 2 - ov, 0, h + rh),
         (-w / 2 - ov, d / 2 + ov, h - .1), (w / 2 + ov, d / 2 + ov, h - .1)]
    mesh(v, [(0, 1, 2, 3), (3, 2, 5, 4)], roofm, M, solid=.12)
    mesh([(-w / 2, -d / 2, h), (w / 2, -d / 2, h), (0, -d / 2, h + rh - .1)], [(0, 1, 2)], siding, M, solid=.2)
    mesh([(-w / 2, d / 2, h), (w / 2, d / 2, h), (0, d / 2, h + rh - .1)], [(0, 1, 2)], siding, M, solid=.2)
    # windows: frame, glass, lit curtain behind
    ems = []
    for c, z, ww, hh in wins:
        for dx, dz, sx, sz in ((0, -hh / 2, ww + .16, .08), (0, hh / 2, ww + .16, .08), (-ww / 2, 0, .08, hh), (ww / 2, 0, .08, hh), (0, 0, .05, hh)):
            rbox((sx, .1, sz), trim, M @ T(c + dx, fy - .08, z + hh / 2 + dz), bevel=.01)
        rbox((ww, .01, hh), glass, M @ T(c, fy - .02, z + hh / 2), bevel=0)
        if not (room and c > 0) and not inner:
            cm = em_mat('curtain_%d_%d' % (idx, int(c * 10)), '#FFB46A' if (idx + int(c)) % 3 else '#FFD9A0', 7.0 if t_off is not None else 0.0)
            rbox((ww, .02, hh), cm, M @ T(c, fy + .35, z + hh / 2), bevel=0); ems.append(cm)
    # door + porch light
    rbox((1.0, .08, 2.1), pbr.pbr('door_t', 'floor_wood', size=.9, val=.45), M @ T(0, fy + .02, 1.05), bevel=.01)
    rbox((1.2, .12, .1), trim, M @ T(0, fy - .05, 2.15), bevel=.01)
    lp = W((.8, fy - .2, 2.2)); lts = []
    if porch:
        rbox((.12, .12, .18), em_mat('porchbulb_%d' % idx, '#FFC27A', 6 if t_off is not None else 0), Matrix.Translation(lp), bevel=.02)
        L = light('POINT', lp, lp + Vector((0, 0, -1)), 70 if t_off is not None else 0, '#FFB46A', .08, 'porch_%d' % idx); lts.append(L)
    # steps
    rbox((1.6, .9, .18), pbr.pbr('conc', 'concrete', size=1.2, val=.7, wet=.6), M @ T(0, fy - .45, .09), bevel=.01)
    if t_off is not None: WIN_LIGHTS.append((t_off, ems, lts))
    return dict(M=M, door=W((0, fy - .1, 0)), win_r=W((2.6, fy, 1.0)), front=y0, glass=glass)


def street_lamp(x, y):
    pole = mat('pole', '#1B1D1F', .45, metal=.6)
    cyl(.07, 4.6, pole, T(x, y, 2.3), seg=12)
    arm = T(x, y, 4.55); cyl(.04, .9, pole, arm @ T(0, -math.copysign(.45, y) * -1, 0) @ Rx(90), seg=8)
    hp = Vector((x, y - math.copysign(.85, y), 4.45))
    rbox((.45, .3, .14), pole, Matrix.Translation(hp + Vector((0, 0, .1))), bevel=.03)
    gm = em_mat('lampglow', '#FFC98A', 25)
    rbox((.36, .22, .03), gm, Matrix.Translation(hp), bevel=.01)
    L = light('SPOT', hp - Vector((0, 0, .05)), hp - Vector((0, 0, 2)), 900, '#FFC08A', .25, 'street')
    L['glow'] = gm.name; L['x'] = x
    return L


def shop(x):
    """general store on the south side (faces +Y towards street) with an interior and a hanging OPEN/CLOSED sign"""
    y0 = -(ROAD_W / 2 + 5.0); d = 7.0; w = 9.0; h = 3.6
    M = T(x, y0 - d / 2, 0) @ Rz(180)
    def W(p): return M @ Vector(p)
    brick = pbr.pbr('shop_wall', 'plaster', size=1.6, hue=.47, sat=1.4, val=.75, wet=.3)
    trim = mat('shop_trim', '#2A3B33', .5)
    fy = -d / 2
    rbox((1.2, .25, h), brick, M @ T(-w / 2 + .6, fy, h / 2), bevel=0); rbox((1.2, .25, h), brick, M @ T(w / 2 - .6, fy, h / 2), bevel=0)
    rbox((w, .25, 1.0), brick, M @ T(0, fy, h - .5), bevel=0); rbox((w - 2.4, .25, .6), brick, M @ T(0, fy, .3), bevel=0)
    rbox((.25, d, h), brick, M @ T(-w / 2, 0, h / 2), bevel=0); rbox((.25, d, h), brick, M @ T(w / 2, 0, h / 2), bevel=0)
    rbox((w, .25, h), brick, M @ T(0, d / 2, h / 2), bevel=0)
    rbox((w, d, .1), pbr.pbr('shopfloor', 'floor_wood', size=1.2, val=.6), M @ T(0, 0, .05), bevel=0)
    rbox((w, d, .1), mat('shopceil', '#3A342C', .8), M @ T(0, 0, h), bevel=0)
    rbox((w - 2.4, .02, h - 1.6), cabin.MATS.get('glass_dry') or mat('sg', '#202830', .05), M @ T(0, fy - .02, .6 + (h - 1.6) / 2), bevel=0)
    for dx in (-(w - 2.4) / 2, 0, (w - 2.4) / 2):
        rbox((.12, .14, h - 1.6), trim, M @ T(dx, fy - .04, .6 + (h - 1.6) / 2), bevel=.01)
    # sign board over the window
    sb = text_tex('store_sign', 'GENERAL STORE', (230, 214, 170), (24, 40, 33), 1024, 160, 96)
    rbox((w - 1.5, .1, .7), img_mat('storesign', sb, .15), M @ T(0, fy - .16, h - .5) @ Rz(180), bevel=.02)
    # shelves with goods
    rr = random.Random(3); shelf = mat('shelf', '#4A3826', .7)
    goods = [mat('g%d' % i, c, .5) for i, c in enumerate(('#B23A2E', '#D9C27A', '#3E6E9A', '#E8E2D0', '#4E7A3A', '#8A4A7A'))]
    for sx in (-2.8, 0, 2.8):
        for lvl in range(4):
            z = .35 + lvl * .5
            rbox((2.2, .45, .04), shelf, M @ T(sx, d / 2 - .5, z), bevel=0)
            for k in range(9):
                bw = rr.uniform(.12, .2); bh = rr.uniform(.15, .32)
                rbox((bw, .2, bh), goods[rr.randrange(6)], M @ T(sx - 1.0 + k * .24, d / 2 - .5, z + .02 + bh / 2), bevel=.01)
    rbox((2.6, .7, 1.0), shelf, M @ T(2.4, .6, .5), bevel=.02)      # counter
    # hanging OPEN / CLOSED sign (two sided card), rotates about Z
    po = text_tex('sign_open', 'OPEN', (255, 80, 60), (20, 18, 16), 512, 256, 150)
    pc = text_tex('sign_closed', 'CLOSED', (235, 230, 220), (110, 20, 18), 512, 256, 120)
    sp = W((-1.2, fy + .22, 2.0))
    card = rbox((.5, .02, .25), mat('signedge', '#222222', .5), Matrix.Translation(sp), bevel=0)
    fa = mesh([(-.24, -.012, -.12), (.24, -.012, -.12), (.24, -.012, .12), (-.24, -.012, .12)], [(0, 1, 2, 3)], img_mat('sign_o', po, 2.0), Matrix(), name='sign_a')
    fb = mesh([(.24, .012, -.12), (-.24, .012, -.12), (-.24, .012, .12), (.24, .012, .12)], [(0, 1, 2, 3)], img_mat('sign_c', pc, .6), Matrix(), name='sign_b')
    for o in (fa, fb):
        uv = o.data.uv_layers.new(name='UVMap')
        for i, l in enumerate(o.data.loops): uv.data[i].uv = [(0, 0), (1, 0), (1, 1), (0, 1)][i]
    OBJ['sign'] = (card, fa, fb, sp)
    il = light('AREA', W((0, .5, h - .25)), W((0, .5, 0)), 220, '#FFE2B8', 4.0, 'shop_in')
    il2 = light('AREA', W((0, -1.5, h - .3)), W((0, -2.5, 1)), 120, '#FFE2B8', 2.5, 'shop_in2')
    OBJ['shop_lights'] = [il, il2]; OBJ['shop_M'] = M
    OBJ['shop_window'] = W((0, fy, 1.5))
    return M


def set_sign(rot_deg):
    card, fa, fb, sp = OBJ['sign']
    Mm = Matrix.Translation(sp) @ Rz(180 + rot_deg)
    for o in (card, fa, fb): o.matrix_world = Mm


def room_box(Mh, cx, mat_wall):
    """small lit room behind the right front window of a house (local coords of house)"""
    rbox((3.4, .1, 3.0), mat_wall, Mh @ T(cx, -3.5 + 3.0, 1.5), bevel=0)
    rbox((.1, 3.0, 3.0), mat_wall, Mh @ T(cx - 1.7, -3.5 + 1.5, 1.5), bevel=0)
    rbox((.1, 3.0, 3.0), mat_wall, Mh @ T(cx + 1.7, -3.5 + 1.5, 1.5), bevel=0)
    rbox((3.4, 3.0, .1), pbr.pbr('roomfloor', 'floor_wood', size=1.2, val=.6), Mh @ T(cx, -2.0, .12), bevel=0)


T_OFF = 8.0          # when the windows of the town go dark (final clock)
MARA = 4             # index of Mara's house (north side, x=14)
LAMP_OFF = None      # dict lamp-name -> time it goes out


def build():
    cabin.materials(); OBJ.clear(); WIN_LIGHTS.clear()
    asphalt = pbr.pbr('asphalt', 'asphalt', size=3.0, val=.55, wet=1.0)
    walk = pbr.pbr('walk', 'concrete', size=2.0, val=.6, wet=.7)
    lawn = pbr.pbr('lawn', 'forest_ground', size=2.2, sat=.85, val=.7, wet=.5)
    rbox((200, ROAD_W, .1), asphalt, T(0, 0, -.05), bevel=0)
    for sd in (1, -1):
        rbox((200, 2.2, .16), walk, T(0, sd * (ROAD_W / 2 + 1.1), -.02), bevel=0)
        rbox((200, 1.4 if sd > 0 else 1.0, .05), lawn, T(0, sd * (ROAD_W / 2 + 2.2 + (.7 if sd > 0 else .5)), 0), bevel=0)
        rbox((200, 60, .1), lawn, T(0, sd * (ROAD_W / 2 + 34), -.05), bevel=0)
        rbox((200, .18, .2), mat('curb', '#5C5A56', .6), T(0, sd * ROAD_W / 2, .02), bevel=.02)
    # houses: (x, side, (hue, sat, val), time lights go off)
    palette = [(.55, .4, 1.1), (.5, .3, 1.35), (.42, .7, .9), (.6, .6, .8), (.5, .2, 1.5), (.3, .5, .9)]
    H = []
    xs_n = [-34, -22, -10, 2, 14, 26, 38, 50]
    for i, x in enumerate(xs_n):
        H.append(house(x, 1, palette[i % 6], i, None if i == MARA else T_OFF + .09 * i, room=(x == 2), inner=(i == MARA), porch=(i != MARA)))
    xs_s = [-30, -6, 6, 18, 30, 42]
    for i, x in enumerate(xs_s):
        H.append(house(x, -1, palette[(i + 3) % 6], 20 + i, T_OFF + .05 + .1 * i))
    OBJ['houses'] = H
    shop(-18)
    room_box(H[3]['M'], 2.6, pbr.pbr('roomwall', 'plaster', size=1.5, hue=.45, sat=.9, val=.9))
    OBJ['room_light'] = light('AREA', H[3]['M'] @ Vector((2.6, -2.0, 2.8)), H[3]['M'] @ Vector((2.6, -2.0, 0)), 45, '#FFC48A', 1.5, 'room_in')
    OBJ['lamps'] = [street_lamp(x, sd * (ROAD_W / 2 + .5)) for x in range(-40, 60, 16) for sd in (1, -1)]
    OBJ['last_lamp'] = street_lamp(H[MARA]['M'].translation.x + 2.6, -(ROAD_W / 2 + .5)); OBJ['lamps'].append(OBJ['last_lamp'])
    # pines behind the houses
    variants = []
    for i in range(4):
        objs = cabin.pine_variant(i); c = bpy.data.collections.new('tpine_%d' % i)
        for o in objs: lib.COL.objects.unlink(o); c.objects.link(o)
        variants.append(c)
    r2 = random.Random(11)
    for k in range(420):
        x = r2.uniform(-60, 80); sd = 1 if k % 2 else -1; y = sd * r2.uniform(20, 60)
        o = bpy.data.objects.new('tpine', None); o.instance_type = 'COLLECTION'; o.instance_collection = variants[k % 4]
        s = r2.uniform(.9, 1.4); o.matrix_world = T(x, y, -.1) @ Rz(r2.uniform(0, 360)) @ S(s, s, s); lib.COL.objects.link(o)
    dress_street()
    pbr.swap_all(night_wet=True)


def wire(a, b, sag=.6, r=.007, m=None, n=24):
    cu = bpy.data.curves.new('wire', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2
    sp = cu.splines.new('POLY'); sp.points.add(n)
    a = Vector(a); b = Vector(b)
    for i in range(n + 1):
        u = i / n; p = a.lerp(b, u); p.z -= sag * 4 * u * (1 - u); sp.points[i].co = (p.x, p.y, p.z, 1)
    o = bpy.data.objects.new('wire', cu); lib.COL.objects.link(o)
    cu.materials.append(m or mat('wire', '#0A0A0A', .5)); return o


def dress_street():
    """real props along the street: covered cars at the curb, bins and bags, a hydrant, power poles + sagging wires, mailboxes, a manhole"""
    import props
    P = lambda name, x, y, rz=0.0, **kw: props.place(name, T(x, y, 0) @ Rz(rz), **kw)
    hw = ROAD_W / 2
    # parked, tarp-covered cars
    for x, sd, rz in ((-27.0, 1, 90), (-2.5, 1, 92), (31.0, -1, -88), (-8.0, -1, 268), (24.5, 1, 88)):
        P('car', x, sd * (hw - 1.15), rz)
    # bins + bags at the kerb in front of most houses
    import random; r = random.Random(5)
    for k, h in enumerate(OBJ['houses']):
        x = h['M'].translation.x; sd = 1 if h['M'].translation.y > 0 else -1
        if k == MARA: continue
        if r.random() < .75:
            props.place_part('trash', 'metal_trash_can_rust' if r.random() < .5 else 'metal_trash_can', T(x + 3.2, sd * (hw + .55), .14) @ Rz(r.uniform(0, 360)))
            if r.random() < .7: P('trashbag', x + 3.85, sd * (hw + .5), r.uniform(0, 360), scale=r.uniform(.85, 1.1))
        # mailbox on a post at the lawn edge
        post = mat('mb_post', '#3A2E24', .8, kind='wood', sc=3); box = mat('mb_box', '#1E2224', .45, metal=.6)
        mx_, my_ = x - 1.4, sd * (hw + 2.35)
        rbox((.08, .08, 1.0), post, T(mx_, my_, .5), bevel=.005)
        rbox((.2, .48, .22), box, T(mx_, my_, 1.1), bevel=.04)
    props.place('hydrant', T(12.9, -(hw + .45), .14) @ Rz(90), scale=.55)
    props.place('street_rat', T(13.35, -(hw + .7), .14) @ Rz(140), scale=1.4)
    props.place('cardboard_box_01', T(-14.0, hw + .6, .14) @ Rz(20))
    props.place('old_tyre', T(-13.4, hw + .9, .14) @ Rz(70) @ lib.Rx(80))
    props.place('water_manhole_cover', T(21.0, .9, .0))
    props.place('water_manhole_cover', T(-4.0, -.6, .0))
    props.place('bench', T(24.0, -(hw + 1.7), .14) @ Rz(0))
    # power poles on the south side with wires
    tops = []
    for x in range(-46, 70, 22):
        e = props.place_part('modular_electricity_poles', 'preset_01_', T(x, -(hw + 2.4), .14) @ Rz(0))
        tops.append(Vector((x, -(hw + 2.4), 5.55)))
    for a, b in zip(tops, tops[1:]):
        for dy, dz in ((-.45, 0), (.45, 0), (0, -.55)):
            wire(a + Vector((0, dy, dz)), b + Vector((0, dy, dz)), sag=.55)


class Lights:
    """same interface as world.Lights for the town set"""
    def __init__(s, mode='night'):
        s.mode = mode; s.L = {}
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; s.world = w
        s.bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
        s.bg.inputs['Color'].default_value = (.014, .02, .036, 1); s.bg.inputs['Strength'].default_value = 1.0
        s.L['moon'] = light('SUN', Vector((-.5, .7, .55)) * 50, (0, 0, 0), .7, '#8FA8E8', 1.5, 'moon')
        if mode == 'dawn':
            s.bg.inputs['Color'].default_value = (.5, .56, .64, 1); s.bg.inputs['Strength'].default_value = 1.3
            s.L['moon'].data.energy = 1.6; s.L['moon'].data.color = (.85, .88, .95)
            for t_off, ems, lts in WIN_LIGHTS:
                for m in ems: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0
                for L in lts: L.data.energy = 0
            for L in OBJ.get('lamps', []): L['base'] = 0.0
        s.L['bolt'] = light('AREA', (-20, -30, 30), (0, 0, 0), 0.0, '#CFE0FF', 20.0, 'lightning')
        s.lightning = []; s.t_out = None

    def strike(s, t0, power=1.0): s.lightning.append((t0, power))

    bolt_env = world.Lights.bolt_env

    def update(s, t, porch_flicker=True, lamp=1.0, screen=1.0):
        for L in OBJ.get('lamps', []):
            off = (LAMP_OFF or {}).get(L.name)
            on = 1.0 if off is None or t < off else max(0.0, 1 - (t - off) / .05)
            if s.mode == 'dawn': on = 0.0
            L.data.energy = 900 * on
            m = bpy.data.materials.get(L['glow'])
            if m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 25 * on
        if s.mode == 'dawn': return
        b = s.bolt_env(t)
        s.L['bolt'].data.energy = 6e5 * b
        s.bg.inputs['Strength'].default_value = 1.0 + 50 * b
        for t_off, ems, lts in WIN_LIGHTS:
            on = 1.0 if t < t_off else max(0.0, 1 - (t - t_off) / .08)
            for m in ems: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 7.0 * on
            for L in lts: L.data.energy = L['base'] * on
