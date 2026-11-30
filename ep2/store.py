"""Inside the General Store at night: two aisle gondolas, fluorescent fixtures (the back one flickers), a front counter."""
import math, random, bpy
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, T, Rz, Rx
import town, world
OBJ = {}


def L(p): return OBJ['M'] @ Vector(p)


def em(name, col, s):
    return town.em_mat(name, col, s)


def build():
    M = town.OBJ['shop_M']; OBJ['M'] = M
    rr = random.Random(9)
    import props
    # clear the town model's placeholder shelves/boxes inside the store
    inv = M.inverted()
    for o in list(bpy.data.objects):
        if o.type != 'MESH' or not o.active_material: continue
        n = o.active_material.name
        if (n.startswith('g') and n[1:].isdigit()) or n.startswith('shelf'):
            p = inv @ o.matrix_world.translation
            if abs(p.x) < 4.6 and abs(p.y) < 3.6: bpy.data.objects.remove(o, do_unlink=True)
    # two aisles of real steel shelving, stocked with real products
    units = []
    for gx in (-2.6, -.7):
        for sd in (-1, 1):
            for k in range(6):
                y = -1.3 + .6 * k
                e = props.place('steel_frame_shelves_02', M @ T(gx + sd * .255, y, .1) @ Rz(90 if sd > 0 else -90))
                units.append((gx + sd * .255, y, sd))
    # back wall: wide shelving
    for bx in (-2.6, .2, 3.0):
        props.place('steel_frame_shelves_03', M @ T(bx, 3.0, .1) @ Rz(180)); units.append((bx, 3.0, 'back'))
    bpy.context.view_layer.update()
    lv = []
    w0 = M @ Vector((-2.6 - .255, -1.3, 0)); zt = 2.5
    while True:
        z = props.drop_z(w0.x, w0.y, zt)
        if z is None or z < .2: break
        lv.append(z); zt = z - .06
    OBJ['levels'] = lv
    PARTS = [('long_life_food', 'long_life_food_beans', .095), ('long_life_food', 'long_life_food_tomatoes', .115), ('long_life_food', 'long_life_food_milk', .105),
             ('multi_cleaner_bottle', None, .1), ('all_purpose_cleaner', None, .17), ('bleach_bottle', None, .1), ('plastic_bottle_gallon', None, .18),
             ('wine_bottles_01', 'wine_bottles_01_bordeaux', .08), ('wine_bottles_01', 'wine_bottles_01_alsace', .08), ('can_rusted', None, .125)]
    def stock(cx, cy, facing, width, depth_rows=2):
        """fill every level of one shelving unit; facing = unit vector the products face (towards the aisle)"""
        fx, fy = facing; px, py = -fy, fx
        for zi, z in enumerate(lv if facing != (0, -1) else lv_b):
            if rr.random() < .08: continue
            name, part, step = PARTS[rr.randrange(len(PARTS))]
            n = int((width - .04) / step)
            for r_ in range(depth_rows):
                for i in range(n):
                    if rr.random() < .06: continue
                    off = -width / 2 + step / 2 + .02 + i * step
                    x = cx + px * off + fx * (.12 - .13 * r_); y = cy + py * off + fy * (.12 - .13 * r_)
                    Mw = M @ T(x, y, z + .002) @ Rz(math.degrees(math.atan2(fy, fx)) + 90 + rr.uniform(-6, 6))
                    if part: props.place_part(name, part, Mw)
                    else: props.place(name, Mw)
    lv_b = []
    wb = M @ Vector((.2, 2.95, 0)); zt = 2.6
    while True:
        z = props.drop_z(wb.x, wb.y, zt)
        if z is None or z < .2: break
        lv_b.append(z); zt = z - .06
    for cx, cy, sd in units:
        if sd == 'back': stock(cx, cy, (0, -1), 2.2)
        else: stock(cx, cy, (sd, 0), .56)
    # odds and ends
    props.place('wetfloorsign_01', M @ T(-1.65, 1.6, .1) @ Rz(25))
    props.place('korean_fire_extinguisher_01', M @ T(-4.25, -3.1, .1) @ Rz(80))
    for k, (bx, by) in enumerate(((3.6, 2.2), (3.6, 1.7), (3.9, 2.0))):
        props.place('cardboard_box_01', M @ T(bx, by, .1 + (.34 if k == 2 else 0)) @ Rz(rr.uniform(-15, 15)))
    props.place('plastic_crate_02', M @ T(3.1, 1.5, .1) @ Rz(10))
    props.place('metal_jerrycan', M @ T(3.2, 2.4, .1) @ Rz(-30))
    # front counter (Eli stands between it and the window, facing into the store)
    wood = mat('counter_top', '#3A2A1E', .35, kind='wood', sc=2)
    rbox((2.4, .7, 1.0), mat('counter_body', '#2C3A34', .6), M @ T(-1.65, -2.35, .5), bevel=.02)
    rbox((2.5, .78, .05), wood, M @ T(-1.65, -2.35, 1.02), bevel=.01)
    props.place('cashregister_01', M @ T(-.95, -2.4, 1.045) @ Rz(180), scale=.75)
    for k in range(7):
        props.place('cigarette_pack', M @ T(-2.55 + k * .075, -2.55, 1.045) @ Rz(180 + rr.uniform(-4, 4)))
    props.place('tea_set_01', M @ T(-2.2, -2.2, 1.045) @ Rz(30), scale=.0001) if False else None
    # fluorescent fixtures: (local x, y, flicker?)
    OBJ['fixtures'] = []
    for k, (fx, fy, fl) in enumerate(((-1.65, -1.9, False), (-1.65, .2, False), (-1.65, 2.55, True), (1.6, -.6, False), (1.6, 2.0, False))):
        m = em('tube_%d' % k, '#EAF2FF', 6.0)
        rbox((.22, 1.3, .06), mat('fixture', '#D8D8D8', .5), M @ T(fx, fy, 3.5), bevel=.01)
        rbox((.16, 1.2, .02), m, M @ T(fx, fy, 3.465), bevel=0)
        lt = world.light('AREA', L((fx, fy, 3.42)), L((fx, fy, 0)), 75, '#E6EEFF', 1.0, 'tube_%d' % k)
        lt.data.shape = 'RECTANGLE'; lt.data.size = .3; lt.data.size_y = 1.3
        OBJ['fixtures'].append(dict(m=m, L=lt, flick=fl, base=75))
    for o in town.OBJ.get('shop_lights', []): o.data.energy = 0; o['base'] = 0.0


def flicker(t, t_on=16.9, dead_after=24.0, seed=3):
    """back-aisle tube: fine until t_on, then sputters, then mostly dead"""
    for f in OBJ['fixtures']:
        v = 1.0
        if f['flick'] and t > t_on:
            x = math.sin(t * 37.0 + seed) * math.sin(t * 13.7) + .6 * math.sin(t * 91.0)
            v = 1.0 if x > .2 else .08
            if t > dead_after: v = .06 if math.sin(t * 5.3) < .92 else .5
        f['L'].data.energy = f['base'] * v
        f['m'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 6.0 * v


def phone_call_tex(path='/tmp/phone_call.png', name='Mom'):
    from PIL import Image, ImageDraw, ImageFont
    import os
    W, H = 540, 1170
    im = Image.new('RGB', (W, H), (18, 20, 26)); d = ImageDraw.Draw(im)
    def F(sz):
        for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
            if os.path.exists(p): return ImageFont.truetype(p, sz)
        return ImageFont.load_default()
    d.text((W // 2, 120), '3:11', fill=(235, 235, 240), font=F(54), anchor='mm')
    d.ellipse([W // 2 - 95, 260, W // 2 + 95, 450], fill=(92, 110, 140)); d.text((W // 2, 355), name[0], fill=(255, 255, 255), font=F(110), anchor='mm')
    d.text((W // 2, 520), name, fill=(255, 255, 255), font=F(64), anchor='mm')
    d.text((W // 2, 585), 'mobile', fill=(160, 165, 175), font=F(30), anchor='mm')
    d.ellipse([90, 930, 210, 1050], fill=(235, 64, 52)); d.ellipse([W - 210, 930, W - 90, 1050], fill=(52, 199, 89))
    d.text((150, 1085), 'Decline', fill=(220, 220, 225), font=F(26), anchor='mm'); d.text((W - 150, 1085), 'Accept', fill=(220, 220, 225), font=F(26), anchor='mm')
    im.save(path); return path
