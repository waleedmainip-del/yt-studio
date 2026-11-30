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
    shelf = mat('gondola', '#C9C6BE', .45, metal=.3)
    goods = [mat('sg%d' % i, c, .6, kind='fabric', sc=4) for i, c in enumerate(('#6E2A22', '#8A7A4A', '#2E4560', '#9A948A', '#34502A', '#4E3048', '#7A4A24', '#24403E'))]
    for gx in (-2.6, -.7):
        rbox((.08, 3.6, 1.75), shelf, M @ T(gx, .2, .875), bevel=0)                    # spine
        rbox((.9, 3.6, .12), shelf, M @ T(gx, .2, .06), bevel=0)
        for lvl in range(4):
            z = .35 + lvl * .42
            rbox((.9, 3.6, .03), shelf, M @ T(gx, .2, z), bevel=0)
            for sd in (-1, 1):
                y = -1.5
                while y < 1.9:
                    bw = rr.uniform(.1, .22); bh = rr.uniform(.14, .3)
                    rbox((rr.uniform(.18, .3), bw, bh), goods[rr.randrange(8)], M @ T(gx + sd * .24, y + bw / 2, z + .02 + bh / 2), bevel=.006)
                    y += bw + .02
        rbox((.9, .06, 1.9), em('endcap_%d' % int(gx * 10), '#E0D8C8', .0), M @ T(gx, 2.03, .95), bevel=0)
    # front counter (Eli stands between it and the window, facing into the store)
    wood = mat('counter_top', '#3A2A1E', .35, kind='wood', sc=2)
    rbox((2.4, .7, 1.0), mat('counter_body', '#2C3A34', .6), M @ T(-1.65, -2.35, .5), bevel=.02)
    rbox((2.5, .78, .05), wood, M @ T(-1.65, -2.35, 1.02), bevel=.01)
    rbox((.35, .3, .25), mat('register', '#1A1A1C', .4), M @ T(-.9, -2.4, 1.17), bevel=.02)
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
