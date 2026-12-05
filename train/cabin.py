"""Forest cabin set: interior (main room, hallway), porch, exterior, forest, road. Floor level Z0."""
import bpy, math, random, os
from mathutils import Vector, Matrix
import lib
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
Z0 = 0.5
X0, X1, Y0, Y1 = -3.2, 3.2, 0.0, 7.0        # outer footprint
WT = .22                                      # wall thickness
H_IN = 2.65                                   # interior height
DOOR = dict(x=.6, w=.92, h=2.05)              # front door (centre x)
PEEP_Z = Z0 + 1.58
WIN_F = dict(x=-1.8, w=1.1, z0=Z0 + .95, z1=Z0 + 1.95)    # front window
WIN_L = dict(y=2.2, w=1.0, z0=Z0 + .95, z1=Z0 + 1.95)     # left wall window
HALL = dict(x0=.15, x1=1.25, y=4.6)          # hallway opening in partition wall
TABLE = Vector((-1.75, 2.25, Z0))
rnd = random.Random(7)
MATS = {}
OBJ = {}


def M_(**k):
    for n, v in k.items(): MATS[n] = v


# ------------------------------------------------------------------ materials
def glass_mat(name, tint='#DDE6EE', rain=True):
    """glass that lets shadow rays through (lamp/moon/lightning reach the room) + animated rain droplets"""
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial')
    gl = N.new('ShaderNodeBsdfGlass'); gl.inputs['Roughness'].default_value = .04; gl.inputs['IOR'].default_value = 1.45
    gl.inputs['Color'].default_value = hexc(tint)
    tr = N.new('ShaderNodeBsdfTransparent')
    lp = N.new('ShaderNodeLightPath')
    mx = N.new('ShaderNodeMixShader')
    mx2 = N.new('ShaderNodeMixShader'); mx2.inputs['Fac'].default_value = .55   # partial see-through glass
    L.new(gl.outputs[0], mx2.inputs[1]); L.new(tr.outputs[0], mx2.inputs[2])
    L.new(lp.outputs['Is Shadow Ray'], mx.inputs['Fac']); L.new(mx2.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs['Surface'])
    if rain:
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.name = 'rainmap'
        mp.inputs['Scale'].default_value = (1, 1, .45)
        L.new(tc.outputs['Object'], mp.inputs['Vector'])
        vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 34; vo.feature = 'F1'
        L.new(mp.outputs[0], vo.inputs['Vector'])
        rp = N.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .0; rp.color_ramp.elements[1].position = .22
        rp.color_ramp.elements[0].color = (1, 1, 1, 1); rp.color_ramp.elements[1].color = (0, 0, 0, 1)
        L.new(vo.outputs['Distance'], rp.inputs['Fac'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .004
        L.new(rp.outputs['Color'], bp.inputs['Height']); L.new(bp.outputs['Normal'], gl.inputs['Normal'])
    return m


def emit_tex(name, path, strength=1.0):
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N): N.remove(n)
    out = N.new('ShaderNodeOutputMaterial'); em = N.new('ShaderNodeEmission'); tx = N.new('ShaderNodeTexImage')
    tx.image = bpy.data.images.load(path, check_existing=True); tx.extension = 'CLIP'
    em.inputs['Strength'].default_value = strength; em.name = 'em'
    gl = N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .08; gl.inputs['Color'].default_value = (.04, .04, .04, 1)
    ad = N.new('ShaderNodeAddShader')
    L.new(tx.outputs['Color'], em.inputs['Color']); L.new(em.outputs[0], ad.inputs[0]); L.new(gl.outputs[0], ad.inputs[1]); L.new(ad.outputs[0], out.inputs['Surface'])
    return m


def tex_mat(name, path, rough=.6, alpha=False):
    m = bpy.data.materials.new(name); nt = m.node_tree; N = nt.nodes; L = nt.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tx = N.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(path, check_existing=True)
    L.new(tx.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    if alpha: L.new(tx.outputs['Alpha'], b.inputs['Alpha'])
    return m


def uv_plane(w, h, m, M, name='uvplane'):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1])
    o = bpy.data.objects.new(name, me); lib.COL.objects.link(o); me.materials.append(m); o.matrix_world = M
    return o


def materials():
    M_(logs=mat('logs', '#5B3E28', .78, kind='planks', width=.24, direction='Z'),
       logs_end=mat('logs_end', '#6A4A30', .8, kind='wood', sc=2),
       pine_wall=mat('pine_wall', '#A2744A', .62, kind='planks', width=.14, direction='X'),
       pine_wall_y=mat('pine_wall_y', '#A2744A', .62, kind='planks', width=.14, direction='Y'),
       floor=mat('floor', '#5E3F27', .42, kind='planks', width=.17, direction='X', coat=.15),
       ceiling=mat('ceiling', '#8C6440', .7, kind='planks', width=.12, direction='X'),
       beam=mat('beam', '#4A3020', .75, kind='wood', sc=1.5),
       trim=mat('trim', '#3C2718', .6, kind='wood', sc=3),
       door=mat('doorwood', '#4E3220', .55, kind='planks', width=.15, direction='Z'),
       iron=mat('iron', '#1E1E20', .45, metal=.8),
       brass=mat('brass', '#B08A3C', .3, metal=1.0),
       stone=mat('stone', '#6F675E', .85, kind='stone', sc=1.4),
       roof=mat('roof', '#2E2C2A', .65, kind='shingle'),
       deck=mat('deck', '#4D3A2A', .35, kind='planks', width=.14, direction='X', coat=.3),
       mud=mat('mud', '#2F261E', .5, kind='soil', sc=1.0),
       grass=mat('grass', '#2A3720', .8, kind='grass', h2='#1F2A18', sc=1.0),
       road=mat('road', '#2E2822', .22, kind='soil', sc=1.6, coat=.25),
       fabric_red=mat('rug', '#7A2E22', .9, kind='plaid', h2='#2B1B14', h3='#C9A86A', freq=4.0),
       cushion=mat('cushion', '#5C4A3A', .9, kind='fabric'),
       shade=mat('lampshade', '#E8D2A8', .8, sss=.6, sssr=(1, .8, .5), ssss=.05, emit=0.0),
       ceramic=mat('ceramic', '#D9D2C4', .25, coat=.4),
       ceramic_dk=mat('ceramic_dk', '#3B4A55', .3, coat=.4),
       paper=mat('paper', '#E8E2D2', .8),
       book_a=mat('book_a', '#5B1F1C', .7), book_b=mat('book_b', '#203A4A', .7), book_c=mat('book_c', '#4B5A2A', .7), book_d=mat('book_d', '#8A6A2E', .7),
       black_plastic=mat('blackplastic', '#0E0F11', .35),
       alu=mat('alu', '#8E9196', .3, metal=.9),
       jacket=mat('jacket', '#2E3B2E', .85, kind='fabric', sc=.8),
       curtain=mat('curtain', '#6B5B45', .9, kind='fabric', sc=.6, sss=.15),
       glass=glass_mat('glass'),
       glass_dry=glass_mat('glass_dry', rain=False),
       wet_dark=mat('wetprint', '#1A140F', .08, coat=.6, spec=.7))


# ------------------------------------------------------------------ helpers
def wall_x(y0, y1, x0, x1, z0, z1, openings, m, name='wall'):
    """wall slab spanning x in [x0,x1], thickness y0..y1, with rectangular openings [(ox0, ox1, oz0, oz1)]"""
    cuts = sorted({x0, x1} | {o[0] for o in openings} | {o[1] for o in openings})
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2; op = [o for o in openings if o[0] <= mid <= o[1]]
        segs = [(z0, z1)]
        if op:
            o = op[0]; segs = [(z0, o[2]), (o[3], z1)]
        for za, zb in segs:
            if zb - za > 1e-3 and b - a > 1e-3:
                rbox((b - a, y1 - y0, zb - za), m, T((a + b) / 2, (y0 + y1) / 2, (za + zb) / 2), bevel=0, name=name)


def wall_y(x0, x1, y0, y1, z0, z1, openings, m, name='wall'):
    cuts = sorted({y0, y1} | {o[0] for o in openings} | {o[1] for o in openings})
    for a, b in zip(cuts, cuts[1:]):
        mid = (a + b) / 2; op = [o for o in openings if o[0] <= mid <= o[1]]
        segs = [(z0, z1)]
        if op:
            o = op[0]; segs = [(z0, o[2]), (o[3], z1)]
        for za, zb in segs:
            if zb - za > 1e-3 and b - a > 1e-3:
                rbox((x1 - x0, b - a, zb - za), m, T((x0 + x1) / 2, (a + b) / 2, (za + zb) / 2), bevel=0, name=name)


def frame_x(cx, y, w, z0, z1, depth, m, sides=True):
    """window/door casing on a wall facing ±Y (centre cx, plane y)"""
    t = .08
    rbox((w + 2 * t, depth, t), m, T(cx, y, z1 + t / 2), bevel=.01)
    if z0 > Z0 + .01: rbox((w + 2 * t + .06, depth + .04, t), m, T(cx, y, z0 - t / 2), bevel=.01)
    for sd in (-1, 1):
        rbox((t, depth, z1 - z0 + (t if z0 > Z0 + .01 else 0)), m, T(cx + sd * (w / 2 + t / 2), y, (z0 + z1) / 2), bevel=.01)


# ------------------------------------------------------------------ structure
def structure():
    m = MATS
    zt = Z0 + H_IN
    # foundation & floor
    rbox((X1 - X0 + .1, Y1 - Y0 + .1, Z0), m['stone'], T(0, (Y0 + Y1) / 2, Z0 / 2 - .01), bevel=.03)
    rbox((X1 - X0 - 2 * WT, Y1 - Y0 - 2 * WT, .04), m['floor'], T(0, (Y0 + Y1) / 2, Z0 - .02), bevel=0, name='floor')
    # exterior walls: outer log skin + inner pine skin
    door_o = (DOOR['x'] - DOOR['w'] / 2, DOOR['x'] + DOOR['w'] / 2, Z0, Z0 + DOOR['h'])
    winf_o = (WIN_F['x'] - WIN_F['w'] / 2, WIN_F['x'] + WIN_F['w'] / 2, WIN_F['z0'], WIN_F['z1'])
    winl_o = (WIN_L['y'] - WIN_L['w'] / 2, WIN_L['y'] + WIN_L['w'] / 2, WIN_L['z0'], WIN_L['z1'])
    wall_x(Y0, Y0 + .14, X0, X1, Z0 - .05, zt + .3, [door_o, winf_o], m['logs'], 'front_out')
    wall_x(Y0 + .14, Y0 + WT, X0 + WT, X1 - WT, Z0, zt, [door_o, winf_o], m['pine_wall'], 'front_in')
    bwin = ((HALL['x0'] + HALL['x1']) / 2 - .3, (HALL['x0'] + HALL['x1']) / 2 + .3, Z0 + 1.15, Z0 + 1.95)
    wall_x(Y1 - .14, Y1, X0, X1, Z0 - .05, zt + .3, [bwin], m['logs'], 'back_out')
    wall_x(Y1 - WT, Y1 - .14, X0 + WT, X1 - WT, Z0, zt, [bwin], m['pine_wall'], 'back_in')
    wall_y(X0, X0 + .14, Y0, Y1, Z0 - .05, zt + .3, [winl_o], m['logs'], 'left_out')
    wall_y(X0 + .14, X0 + WT, Y0 + WT, Y1 - WT, Z0, zt, [winl_o], m['pine_wall_y'], 'left_in')
    wall_y(X1 - .14, X1, Y0, Y1, Z0 - .05, zt + .3, [], m['logs'], 'right_out')
    wall_y(X1 - WT, X1 - .14, Y0 + WT, Y1 - WT, Z0, zt, [], m['pine_wall_y'], 'right_in')
    # corner log ends (notched-log look)
    for cx, cy in ((X0, Y0), (X1, Y0), (X0, Y1), (X1, Y1)):
        for k in range(int((zt + .3 - Z0) / .24)):
            cyl(.13, .45, m['logs_end'], T(cx, cy, Z0 + .12 + k * .24) @ (Ry(90) if k % 2 else Rx(90)), seg=12)
    # partition wall with hallway opening + hallway side walls
    hy = HALL['y']
    wall_x(hy, hy + .12, X0 + WT, X1 - WT, Z0, zt, [(HALL['x0'], HALL['x1'], Z0, Z0 + 2.15)], m['pine_wall'], 'partition')
    wall_y(HALL['x0'] - .12, HALL['x0'], hy + .12, Y1 - WT, Z0, zt, [(5.3, 6.1, Z0, Z0 + 2.05)], m['pine_wall_y'], 'hall_l')
    wall_y(HALL['x1'], HALL['x1'] + .12, hy + .12, Y1 - WT, Z0, zt, [(5.75, 6.57, Z0, Z0 + 2.05)], m['pine_wall_y'], 'hall_r')
    frame_x((HALL['x0'] + HALL['x1']) / 2, hy - .005, HALL['x1'] - HALL['x0'], Z0, Z0 + 2.15, .16, m['trim'])
    # bedroom door on the right hallway wall, ajar into the dark bedroom
    pv = Vector((HALL['x1'] + .06, 5.77, Z0))
    OBJ['bed_door'] = rbox((.045, .8, 2.02), m['door'], T(pv) @ Rz(28) @ T(.0, .4, 1.01), bevel=.008, name='bed_door')
    sphere(.028, m['brass'], T(pv) @ Rz(28) @ T(-.04, .72, 1.0))
    # bathroom door on the left hallway wall (closed)
    rbox((.045, .8, 2.0), m['door'], T(HALL['x0'] - .06, 5.7, Z0 + 1.0), bevel=.008, name='side_door')
    sphere(.028, m['brass'], T(HALL['x0'] - .0, 6.02, Z0 + 1.0))
    # small window at the end of the hallway (moonlight backlight)
    bx = (HALL['x0'] + HALL['x1']) / 2
    OBJ['glass_b'] = rbox((.6, .012, .8), m['glass'], T(bx, Y1 - .07, Z0 + 1.55), bevel=0, name='glass_b')
    for y_ in (Y1 - .005, Y1 - WT - .005):
        frame_x(bx, y_, .6, Z0 + 1.15, Z0 + 1.95, .06, m['trim'])
    # bedroom interior hint: dark floor + bed edge (only visible through the gap)
    rbox((1.2, 2.0, .45), mat('bedsheet', '#2A2E33', .9, kind='fabric'), T(2.3, 6.0, Z0 + .225), bevel=.05)
    # ceiling + beams
    rbox((X1 - X0 - 2 * WT, Y1 - Y0 - 2 * WT, .05), m['ceiling'], T(0, (Y0 + Y1) / 2, zt + .025), bevel=0, name='ceiling')
    for y in (1.1, 2.4, 3.7, 5.6):
        rbox((X1 - X0 - 2 * WT, .16, .2), m['beam'], T(0, y, zt - .1), bevel=.015)
    # baseboards
    for (a, b, y) in ((X0 + WT, X1 - WT, Y0 + WT + .01), (X0 + WT, HALL['x0'], hy - .01), (HALL['x1'], X1 - WT, hy - .01)):
        rbox((b - a, .02, .1), m['trim'], T((a + b) / 2, y, Z0 + .05), bevel=.003)
    # roof (gable, ridge along Y) + gable triangles
    rh = 2.1; ov = .55; zr = zt + .3
    L_ = math.hypot((X1 - X0) / 2 + ov, rh); a = math.degrees(math.atan2(rh, (X1 - X0) / 2 + ov))
    for sd in (-1, 1):
        rbox((L_, Y1 - Y0 + 2 * ov + 2.2, .16), m['roof'], T(sd * ((X1 - X0) / 4 + ov / 2 - .1), (Y0 + Y1) / 2 - 1.1, zr + rh / 2 - .15) @ Ry(sd * a), bevel=.02, name='roof')
    for yy in (Y0 + .07, Y1 - .07):
        shape2d([(X0, 0), (X1, 0), (0, rh)], .14, m['logs'], T(0, yy, zr))
    # chimney pipe
    cyl(.11, 3.0, m['iron'], T(-2.4, 5.2, zr + 1.0), seg=16)
    cyl(.16, .12, m['iron'], T(-2.4, 5.2, zr + 2.5), seg=16)


def front_door(open_deg=0.0):
    m = MATS
    before = set(bpy.data.objects.keys())
    w, h = DOOR['w'], DOOR['h']; x0 = DOOR['x'] - w / 2
    hinge = Vector((x0 + .01, Y0 + WT / 2, Z0))
    M = T(hinge) @ Rz(-open_deg) @ T(w / 2 - .01, 0, h / 2)
    o = rbox((w - .02, .05, h - .01), m['door'], M, bevel=.006, name='front_door')
    # raised panels (both sides)
    for sdy in (-1, 1):
        for (pz, ph) in ((-.5, .75), (.42, .72)):
            for px in (-.2, .2):
                rbox((.3, .012, ph), m['door'], M @ T(px, sdy * .028, pz), bevel=.006)
    # peephole (brass ring + dark lens) both sides
    pz = PEEP_Z - Z0 - h / 2
    for sdy in (-1, 1):
        cyl(.016, .012, m['brass'], M @ T(0, sdy * .03, pz) @ Rx(90), seg=20)
        cyl(.008, .014, mat('peeplens', '#05070A', .05, spec=1.0), M @ T(0, sdy * .031, pz) @ Rx(90), seg=16)
    # knob + deadbolt (inside & outside)
    for sdy in (-1, 1):
        sphere(.032, m['brass'], M @ T(w / 2 - .1, sdy * .06, -.08))
        cyl(.012, .04, m['brass'], M @ T(w / 2 - .1, sdy * .04, -.08) @ Rx(90), seg=10)
        cyl(.022, .02, m['brass'], M @ T(w / 2 - .1, sdy * .035, .12) @ Rx(90), seg=16)
    rbox((.04, .015, .012), m['brass'], M @ T(w / 2 - .1, -.05, .12), bevel=.002)
    OBJ['door_M'] = M
    OBJ['door_parts'] = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before]
    frame_x(DOOR['x'], Y0 + WT + .005, w, Z0, Z0 + h + .01, .04, m['trim'])
    frame_x(DOOR['x'], Y0 - .005, w, Z0, Z0 + h + .01, .04, m['trim'])
    rbox((w + .1, WT + .04, .03), m['trim'], T(DOOR['x'], Y0 + WT / 2, Z0 + .01), bevel=.005)   # threshold
    return o


def windows():
    m = MATS
    f = WIN_F; cx = f['x']
    OBJ['glass_f'] = rbox((f['w'], .012, f['z1'] - f['z0']), m['glass'], T(cx, Y0 + .07, (f['z0'] + f['z1']) / 2), bevel=0, name='glass_f')
    for y in (Y0 + .005, Y0 + WT + .005):
        frame_x(cx, y, f['w'], f['z0'], f['z1'], .06, m['trim'])
    rbox((.04, .05, f['z1'] - f['z0']), m['trim'], T(cx, Y0 + .07, (f['z0'] + f['z1']) / 2), bevel=.005)
    rbox((f['w'], .05, .04), m['trim'], T(cx, Y0 + .07, (f['z0'] + f['z1']) / 2), bevel=.005)
    l = WIN_L
    OBJ['glass_l'] = rbox((.012, l['w'], l['z1'] - l['z0']), m['glass'], T(X0 + .07, l['y'], (l['z0'] + l['z1']) / 2), bevel=0, name='glass_l')
    for x in (X0 + .005, X0 + WT + .005):
        t = .08
        rbox((.06, l['w'] + 2 * t, t), m['trim'], T(x, l['y'], l['z1'] + t / 2), bevel=.01)
        rbox((.1, l['w'] + 2 * t + .06, t), m['trim'], T(x, l['y'], l['z0'] - t / 2), bevel=.01)
        for sd in (-1, 1): rbox((.06, t, l['z1'] - l['z0'] + t), m['trim'], T(x, l['y'] + sd * (l['w'] / 2 + t / 2), (l['z0'] + l['z1']) / 2), bevel=.01)
    rbox((.05, .04, l['z1'] - l['z0']), m['trim'], T(X0 + .07, l['y'], (l['z0'] + l['z1']) / 2), bevel=.005)
    rbox((.05, l['w'], .04), m['trim'], T(X0 + .07, l['y'], (l['z0'] + l['z1']) / 2), bevel=.005)
    # curtains (gathered) on the left window + rod
    cyl(.012, l['w'] + .7, m['iron'], T(X0 + WT + .09, l['y'], l['z1'] + .16) @ Rx(90), seg=10)
    for sd in (-1, 1):
        for k in range(5):
            cyl(.045, 1.35, m['curtain'], T(X0 + WT + .09, l['y'] + sd * (l['w'] / 2 + .08 + k * .055), l['z1'] + .14 - .67) , seg=10)


def furniture():
    m = MATS
    tx, ty = TABLE.x, TABLE.y
    wood = mat('tablewood', '#5A3A22', .45, kind='wood', sc=2.5, coat=.2)
    # table
    rbox((1.25, .82, .05), wood, T(tx, ty, Z0 + .755), bevel=.012, name='tabletop')
    for sx in (-1, 1):
        for sy in (-1, 1):
            rbox((.07, .07, .73), wood, T(tx + sx * .54, ty + sy * .33, Z0 + .365), bevel=.008)
    rbox((1.1, .04, .1), wood, T(tx, ty - .36, Z0 + .68), bevel=.005); rbox((1.1, .04, .1), wood, T(tx, ty + .36, Z0 + .68), bevel=.005)
    # chairs: one pulled out at the front of the table (Daniel's), one tucked at the back
    OBJ['chair'] = chair(Vector((tx + .05, ty - .72, Z0)), 180 + 6, wood)
    chair(Vector((tx - .1, ty + .62, Z0)), 0 - 4, wood)
    # rug
    rbox((2.4, 1.7, .012), m['fabric_red'], T(tx + .2, ty - .1, Z0 + .006), bevel=.004)
    # lamp on table (back-left corner)
    lp = Vector((tx + .45, ty + .24, Z0 + .78))
    cyl(.07, .03, m['ceramic_dk'], T(lp + Vector((0, 0, .015))), seg=24)
    cyl(.012, .34, m['brass'], T(lp + Vector((0, 0, .2))), seg=10)
    sh = cyl(.17, .2, m['shade'], T(lp + Vector((0, 0, .38))), seg=32, r2=.11, caps=False, smooth=True)
    md = sh.modifiers.new('sol', 'SOLIDIFY'); md.thickness = .006
    OBJ['lamp_pos'] = lp + Vector((0, 0, .34))
    bulb = mat('bulb', '#FFE2B0', .3, emit=6.0, emitc='#FFD49A'); MATS['bulb'] = bulb
    OBJ['bulb'] = sphere(.035, bulb, T(lp + Vector((0, 0, .33))), sub=2)
    # laptop (open, facing the chair)
    lx, ly = tx + .12, ty - .1
    base = T(lx, ly, Z0 + .782) @ Rz(4)
    rbox((.34, .24, .016), m['alu'], base, bevel=.004)
    rbox((.3, .12, .002), m['black_plastic'], base @ T(0, .02, .009), bevel=0)
    scr = base @ T(0, .12, .008) @ Rx(-12)
    rbox((.34, .012, .23), m['alu'], scr @ T(0, .006, .115), bevel=.004)
    OBJ['laptop_mat'] = emit_tex('laptop_screen', os.path.join(HERE, 'tex', 'laptop_screen.png'), 1.4)
    uv_plane(.31, .195, OBJ['laptop_mat'], scr @ T(0, -.001, .118), 'laptop_screen')
    OBJ['laptop_screen_c'] = scr @ Vector((0, -.05, .118))
    # mug + papers + pen
    cyl(.042, .1, m['ceramic'], T(tx - .3, ty - .12, Z0 + .83), seg=24, caps=True)
    torus(.03, .007, m['ceramic'], T(tx - .3 + .05, ty - .12, Z0 + .83) @ Rx(90), seg=16, rseg=6)
    cyl(.036, .004, mat('coffee', '#1A0D06', .1), T(tx - .3, ty - .12, Z0 + .872), seg=20)
    for k in range(3):
        rbox((.21, .297, .002), m['paper'], T(tx + .4 + k * .01, ty + .1 - k * .02, Z0 + .782 + k * .002) @ Rz(8 - k * 9), bevel=0)
    # phone face-down?  -> face up, screen off until it lights
    OBJ['phone_rest'] = T(tx - .12, ty - .24, Z0 + .78) @ Rz(-18)
    # stove
    sx, sy = -2.45, 3.95
    rbox((.6, .6, .05), m['stone'], T(sx, sy, Z0 + .025), bevel=.01)
    rbox((.5, .45, .55), m['iron'], T(sx, sy, Z0 + .38), bevel=.03)
    rbox((.24, .02, .16), mat('ember', '#FF5A1A', .6, emit=3.0, emitc='#FF6A20'), T(sx, sy - .23, Z0 + .34), bevel=.005)
    for k in range(4): rbox((.03, .022, .18), m['iron'], T(sx - .09 + k * .06, sy - .235, Z0 + .34), bevel=0)
    cyl(.07, H_IN - .6, m['iron'], T(sx, sy + .05, Z0 + .6 + (H_IN - .6) / 2), seg=14)
    OBJ['ember_pos'] = Vector((sx, sy - .35, Z0 + .34))
    for k in range(6):   # firewood
        cyl(.06, .42, m['logs_end'], T(sx + .55, sy - .3 + k * .02, Z0 + .07 + (k // 3) * .11) @ Ry(90) @ Rz(k * 25), seg=10)
    # kitchen counter on right wall
    cw = mat('cabinet', '#6B4A30', .55, kind='planks', width=.2, direction='Y')
    top = mat('countertop', '#3A3632', .35, kind='stone', sc=3)
    rbox((.6, 2.8, .86), cw, T(X1 - WT - .3, 2.5, Z0 + .43), bevel=.01)
    rbox((.64, 2.84, .04), top, T(X1 - WT - .32, 2.5, Z0 + .88), bevel=.01)
    for k in range(5):
        rbox((.012, .52, .7), cw, T(X1 - WT - .6, 1.32 + k * .56, Z0 + .42), bevel=.004)
        sphere(.015, m['iron'], T(X1 - WT - .62, 1.5 + k * .56, Z0 + .7))
    rbox((.45, .5, .06), m['alu'], T(X1 - WT - .3, 2.9, Z0 + .875), bevel=.01)
    cyl(.012, .3, m['alu'], T(X1 - WT - .1, 2.9, Z0 + 1.03) @ Ry(-30), seg=8)
    for z in (Z0 + 1.45, Z0 + 1.85):
        rbox((.28, 2.4, .04), cw, T(X1 - WT - .14, 2.5, z), bevel=.006)
    jars = [mat('jar_' + c, c, .15, trans=.0, coat=.6) for c in ('#9A6A2E', '#C9B27A', '#6E2E22', '#D9D2C4')]
    for k in range(9):
        y = 1.45 + k * .25
        cyl(.05, rnd.uniform(.12, .2), jars[k % 4], T(X1 - WT - .14, y, Z0 + 1.47 + .07), seg=16)
        if k % 2: cyl(.045, .1, jars[(k + 1) % 4], T(X1 - WT - .14, y + .05, Z0 + 1.87 + .05), seg=16)
    # kettle on the stove top
    cyl(.09, .16, m['ceramic_dk'], T(sx + .08, sy - .05, Z0 + .73), seg=20, r2=.07)
    # bookshelf against the partition (left of hallway)
    bs = Vector((-1.25, HALL['y'] - .2, Z0))
    for z in (0, .45, .9, 1.35, 1.8):
        rbox((1.1, .3, .03), wood, T(bs + Vector((0, 0, z + .015))), bevel=.004)
    for sd in (-1, 1): rbox((.03, .3, 1.83), wood, T(bs + Vector((sd * .55, 0, .915))), bevel=.004)
    books = [m['book_a'], m['book_b'], m['book_c'], m['book_d']]
    for row in range(4):
        x = -.5
        while x < .46:
            bw = rnd.uniform(.025, .05); bh = rnd.uniform(.25, .38)
            if rnd.random() < .08: x += .08; continue
            rbox((bw, .22, bh), books[rnd.randrange(4)], T(bs + Vector((x + bw / 2, -.02, row * .45 + .03 + bh / 2))) @ Ry(rnd.uniform(-3, 3)), bevel=.003)
            x += bw + .004
    # coat rack by the door with a jacket + boots
    cr = Vector((DOOR['x'] + .85, Y0 + WT + .25, Z0))
    cyl(.02, 1.75, m['beam'], T(cr + Vector((0, 0, .875))), seg=10)
    for k in range(3): rbox((.36, .03, .03), m['beam'], T(cr + Vector((0, 0, .04))) @ Rz(k * 60), bevel=.005)
    rbox((.3, .1, .75), m['jacket'], T(cr + Vector((0, -.06, 1.25))) @ Rz(10), bevel=.06)
    for k, dx in enumerate((-.35, -.18)):
        b = mat('boot', '#2A2018', .4, coat=.3)
        rbox((.1, .28, .09), b, T(cr + Vector((dx, -.05, .045))), bevel=.03)
        rbox((.1, .11, .24), b, T(cr + Vector((dx, .04, .16))), bevel=.03)
    # wall clock (between window and door, inside face of front wall)
    cp = Vector((-.55, Y0 + WT + .03, Z0 + 2.05))
    OBJ['clock_c'] = cp
    cyl(.2, .05, m['trim'], T(cp) @ Rx(90), seg=40)
    face = tex_mat('clockface', os.path.join(HERE, 'tex', 'clock_face.png'), .55)
    uv_plane(.36, .36, face, T(cp + Vector((0, .027, 0))) @ Rz(180), 'clock_face')
    cyl(.185, .006, mat('clockglass', '#FFFFFF', .02, spec=1.0, alpha=.08), T(cp + Vector((0, .045, 0))) @ Rx(90), seg=40)
    # pictures on the left wall
    for (y, z, w_, h_) in ((1.0, Z0 + 1.6, .36, .46), (3.45, Z0 + 1.5, .5, .36)):
        rbox((.03, w_, h_), m['trim'], T(X0 + WT + .015, y, z), bevel=.006)
        rbox((.008, w_ - .06, h_ - .06), mat('photo_%d' % int(y * 10), '#3E4A44' if y < 2 else '#6A5A44', .7, kind='fabric', sc=.3, var=.3), T(X0 + WT + .033, y, z), bevel=0)
    # light switch, doormat
    rbox((.08, .012, .12), m['ceramic'], T(DOOR['x'] + .62, Y0 + WT + .006, Z0 + 1.2), bevel=.004)
    rbox((.8, .5, .015), mat('doormat', '#3A3024', .95, kind='fabric', sc=2, bumps=.8), T(DOOR['x'], Y0 + WT + .4, Z0 + .008), bevel=.004)


def chair(p, yaw, wood):
    M = T(p) @ Rz(yaw)
    rbox((.44, .42, .04), wood, M @ T(0, 0, .45), bevel=.008)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rbox((.04, .04, .45), wood, M @ T(sx * .19, sy * .18, .225), bevel=.005)
    for sx in (-1, 1):
        rbox((.04, .04, .5), wood, M @ T(sx * .19, .19, .7), bevel=.005)
    for z in (.62, .78, .9):
        rbox((.38, .025, .05), wood, M @ T(0, .19, z), bevel=.005)
    rbox((.4, .38, .035), MATS['cushion'], M @ T(0, 0, .49), bevel=.015)
    return M


# ------------------------------------------------------------------ porch / exterior
def porch():
    m = MATS
    zt = Z0 + H_IN
    py0 = Y0 - 2.0
    rbox((X1 - X0 + .2, 2.0, .06), m['deck'], T(0, py0 + 1.0, Z0 - .03), bevel=.005, name='deck')
    for x in (X0 + .05, -1.0, 1.4, X1 - .05):
        rbox((.12, .12, Z0), m['beam'], T(x, py0 + .08, Z0 / 2), bevel=.01)
    # steps (centered on door)
    for k in range(3):
        h = Z0 - (k + 1) * Z0 / 3.0 + .02
        rbox((1.3, .32, .05), m['deck'], T(DOOR['x'], py0 - .16 - k * .3, h), bevel=.005)
        rbox((1.3, .04, h), m['beam'], T(DOOR['x'], py0 - .3 - k * .3, h / 2), bevel=0)
    # posts + roof
    ph = 2.55
    for x in (X0 + .1, -1.0, 1.4 + .25, X1 - .1):
        if abs(x - DOOR['x']) < .7: continue
        rbox((.14, .14, ph), m['beam'], T(x, py0 + .1, Z0 + ph / 2), bevel=.012)
    rbox((X1 - X0 + .3, .16, .18), m['beam'], T(0, py0 + .1, Z0 + ph + .09), bevel=.012)
    a = math.degrees(math.atan2(.45, 2.3))
    rbox((X1 - X0 + .5, 2.5, .1), m['roof'], T(0, py0 + .95, Z0 + ph + .38) @ Rx(a), bevel=.01, name='porch_roof')
    # railing
    for (x0_, x1_) in ((X0 + .1, DOOR['x'] - .65), (DOOR['x'] + .65, X1 - .1)):
        rbox((x1_ - x0_, .07, .06), m['beam'], T((x0_ + x1_) / 2, py0 + .1, Z0 + .92), bevel=.008)
        n = int((x1_ - x0_) / .14)
        for k in range(n + 1):
            rbox((.035, .035, .85), m['beam'], T(x0_ + k * (x1_ - x0_) / n, py0 + .1, Z0 + .45), bevel=.004)
    # porch lantern right of the door
    lx = DOOR['x'] + .78
    lp = Vector((lx, Y0 - .16, Z0 + 1.95))
    rbox((.05, .12, .05), m['iron'], T(lx, Y0 - .06, Z0 + 2.12), bevel=.005)
    rbox((.17, .17, .025), m['iron'], T(lp + Vector((0, 0, .17))), bevel=.005)
    cyl(.1, .07, m['iron'], T(lp + Vector((0, 0, .22))), seg=4, r2=.02, smooth=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rbox((.012, .012, .3), m['iron'], T(lp + Vector((sx * .075, sy * .075, 0))), bevel=0)
    rbox((.15, .15, .28), MATS['glass_dry'], T(lp), bevel=0)
    rbox((.17, .17, .025), m['iron'], T(lp + Vector((0, 0, -.15))), bevel=.005)
    OBJ['porch_bulb'] = sphere(.03, MATS['bulb'], T(lp + Vector((0, 0, -.02))), sub=2)
    OBJ['porch_light_pos'] = lp + Vector((0, 0, -.02))
    # doormat outside, rocking chair, firewood stack
    rbox((.85, .5, .015), mat('doormat', '#3A3024', .95, kind='fabric', sc=2, bumps=.8), T(DOOR['x'], Y0 - .4, Z0 + .008), bevel=.004)
    for k in range(18):
        r_ = rnd.uniform(.06, .09)
        cyl(r_, .45, m['logs_end'], T(X1 - .5 - (k % 6) * .17, Y0 - .3, Z0 + .09 + (k // 6) * .15) @ Rx(90) @ Rz(k * 40), seg=10)
    cr = T(-2.2, Y0 - .9, Z0) @ Rz(25)
    rbox((.5, .45, .05), m['beam'], cr @ T(0, 0, .42), bevel=.01)
    rbox((.5, .05, .55), m['beam'], cr @ T(0, .22, .72) @ Rx(-12), bevel=.01)
    for sx in (-1, 1):
        torus(.5, .02, m['beam'], cr @ T(sx * .22, 0, .48) @ Ry(90) @ Rz(-90), seg=24, rseg=6, arc=math.pi * .45)


def pine_variant(i, s=1.0):
    bark = mat('pinebark', '#2E241C', .9, kind='wood', sc=1.2, direction='Z')
    nd = mat('needles_n', '#1F3324', .85, kind='canopy')
    card = mat('needle_card', '#22382A', .7, kind='vcol', sss=.05)
    r2 = random.Random(100 + i)
    objs = []
    h = r2.uniform(13, 19)
    objs.append(cyl(.22, h * .9, bark, T(0, 0, h * .45), seg=10, r2=.05))
    tiers = 11
    col = hexc(r2.choice(['#1D3022', '#22382A', '#1A2B1F', '#26402C']))
    LV = []; LF = []; LC = []
    for k in range(tiers):
        z = h * .25 + k * (h * .7 / tiers); r = (2.4 - k * .2) * s
        o = cyl(r * .8, 1.3, nd, T(0, 0, z + .65) @ Rz(r2.uniform(0, 60)), seg=12, r2=.05, smooth=True)
        lumpy(o, .25, 1.2, i * 9 + k)
        ca = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        for j, v in enumerate(o.data.vertices):
            f = .35 + .45 * (v.co.z / 1.3 + .5)
            ca.data[j].color = (col[0] * f, col[1] * f, col[2] * f, 1)
        objs.append(o)
        # drooping needle clumps around the tier edge
        nb = int(40 * r / 2.4) + 10
        for q in range(nb):
            a = r2.uniform(0, 2 * math.pi); rr = r * r2.uniform(.55, 1.05)
            base = Vector((math.cos(a) * rr * .35, math.sin(a) * rr * .35, z + .9))
            tip = Vector((math.cos(a) * rr, math.sin(a) * rr, z + .25 + r2.uniform(-.15, .15)))
            dvec = (tip - base); side = Vector((-math.sin(a), math.cos(a), 0)) * r2.uniform(.18, .32)
            i0 = len(LV)
            LV += [base - side * .3, base + side * .3, tip + side, tip - side]
            LF.append((i0, i0 + 1, i0 + 2, i0 + 3))
            g = r2.uniform(.6, 1.1) * (.6 + .5 * k / tiers)
            LC += [(col[0] * g * .7, col[1] * g * .7, col[2] * g * .7, 1)] * 2 + [(col[0] * g * 1.2, col[1] * g * 1.2, col[2] * g * 1.2, 1)] * 2
    objs.append(mesh(LV, LF, card, name='needles', cols=LC))
    return objs


def forest(dawn=False):
    coll = bpy.data.collections.new('pines'); col_objs = []
    variants = []
    for i in range(4):
        objs = pine_variant(i)
        c = bpy.data.collections.new('pine_%d' % i)
        for o in objs:
            lib.COL.objects.unlink(o); c.objects.link(o)
        variants.append(c)
    r2 = random.Random(5)
    placed = 0
    for k in range(900):
        x = r2.uniform(-70, 70); y = r2.uniform(-60, 90)
        # clearing around cabin + road corridor
        d_cab = math.hypot(x / 1.0, (y - 3.5) / 1.15)
        if d_cab < 10.5: continue
        if abs(x - road_x(y)) < (3.2 if y > -12 else 5.2) and y < 2: continue
        o = bpy.data.objects.new('pine', None); o.instance_type = 'COLLECTION'; o.instance_collection = variants[k % 4]
        s = r2.uniform(.8, 1.25)
        o.matrix_world = T(x, y, -.1) @ Rz(r2.uniform(0, 360)) @ S(s, s, s * r2.uniform(.9, 1.15))
        lib.COL.objects.link(o); placed += 1
    # undergrowth: ferns / bushes around the clearing edge (instanced too)
    fern = mat('fern', '#2A3D22', .7, kind='canopy')
    bush_c = bpy.data.collections.new('bush')
    o = sphere(.6, fern, T(0, 0, .25), sc=(1.2, 1, .55), sub=3); lumpy(o, .18, 3.5, 1)
    ca = o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for j, v in enumerate(o.data.vertices): ca.data[j].color = (.06, .1, .05, 1) if v.co.z < .3 else (.1, .16, .07, 1)
    lib.COL.objects.unlink(o); bush_c.objects.link(o)
    for k in range(260):
        a = r2.uniform(0, 2 * math.pi); rr = r2.uniform(8.5, 16)
        x = math.cos(a) * rr; y = 3.5 + math.sin(a) * rr * 1.15
        if abs(x - road_x(y)) < 2.6 and y < 2: continue
        if y < -3.5 and abs(x) < 9: continue
        b = bpy.data.objects.new('bush', None); b.instance_type = 'COLLECTION'; b.instance_collection = bush_c
        s = r2.uniform(.6, 1.6); b.matrix_world = T(x, y, 0) @ Rz(r2.uniform(0, 360)) @ S(s, s, s)
        lib.COL.objects.link(b)
    return placed


def road_x(y):
    return DOOR['x'] + (0 if y > -4 else (y + 4) ** 2 * .012 + math.sin(y * .08) * 1.5 - .0)


def ground():
    m = MATS
    # clearing ground (mud + grass mix) as a big grid with gentle unevenness
    def fz(x, y):
        d = math.hypot(x, (y - 3.5))
        return -.02 + .12 * noise.noise(Vector((x * .15, y * .15, 1))) * min(1, max(0, (d - 6) / 6))
    verts = []; faces = []; n = 80
    for j in range(n + 1):
        for i in range(n + 1):
            x = -80 + 160 * i / n; y = -70 + 170 * j / n
            verts.append((x, y, fz(x, y) if not (X0 - .5 < x < X1 + .5 and Y0 - 2.5 < y < Y1 + .5) else -.02))
    for j in range(n):
        for i in range(n):
            a = j * (n + 1) + i; faces.append((a, a + 1, a + n + 2, a + n + 1))
    g = mesh(verts, faces, m['grass'], name='ground'); g.data.shade_smooth()
    # mud patch in front of the porch + road
    pts = []
    for k in range(70):
        y = 1.0 - k * .9
        pts.append(Vector((road_x(y), y, .0)))
    rw = [1.6 + .2 * math.sin(k * .7) for k in range(70)]
    L = []; R = []
    for k in range(70):
        p = pts[k]; q = pts[min(69, k + 1)] if k < 69 else pts[k] + (pts[k] - pts[k - 1])
        d = (q - p).normalized(); side = Vector((-d.y, d.x, 0))
        L.append(p + side * rw[k] + Vector((0, 0, .008))); R.append(p - side * rw[k] + Vector((0, 0, .008)))
    verts = L + R; nn = len(L)
    faces = [(k, k + 1, nn + k + 1, nn + k) for k in range(nn - 1)]
    o = mesh(verts, faces, m['road'], name='road')
    # puddles on the road (glossy dark water)
    pud = mat('puddle', '#0B0D10', .03, spec=1.0, coat=1.0)
    for k in range(14):
        y = -1.5 - k * 3.1 + rnd.uniform(-.8, .8); x = road_x(y) + rnd.uniform(-.8, .8)
        o = sphere(1, pud, T(x, y, .004) @ Rz(rnd.uniform(0, 180)), sc=(rnd.uniform(.3, .9), rnd.uniform(.25, .6), .002), sub=3)
    # mailbox at the road side
    mb = T(road_x(-9) + 1.9, -9, 0)
    rbox((.08, .08, 1.1), m['beam'], mb @ T(0, 0, .55), bevel=.01)
    rbox((.22, .45, .22), mat('mailbox', '#3A3F3C', .5, metal=.6), mb @ T(0, 0, 1.2), bevel=.06)


# ------------------------------------------------------------------ dawn extras: footprints
def rough_outline(pts, k=4, amp=.0028):
    """densify a print outline and jitter it so edges read as smeared mud, not a cut-out"""
    out = []
    n = len(pts)
    cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n
    for i in range(n):
        a = pts[i]; b = pts[(i + 1) % n]
        for j in range(k):
            u = j / k; x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u
            dx, dy = x - cx, y - cy; L = (dx * dx + dy * dy) ** .5 or 1
            r = rnd.uniform(-amp, amp * .6)
            out.append((x + dx / L * r, y + dy / L * r))
    return out


def footprints():
    """two pairs of wet muddy prints from the threshold into the hallway (sole outline with heel gap + tread)"""
    mud = mat('mudprint', '#30200F', .62, spec=.25)
    mud2 = mat('mudprint2', '#3D2A18', .7, spec=.2)
    sole = [(-.04, .02), (-.045, .06), (-.04, .1), (-.026, .128), (0, .136), (.026, .128), (.04, .1), (.045, .06), (.04, .02), (.032, -.01), (-.032, -.01)]
    heel = [(-.034, -.04), (-.036, -.08), (-.028, -.115), (0, -.125), (.028, -.115), (.036, -.08), (.034, -.04)]
    for track, (dx, rot) in enumerate(((-.2, 4), (.22, -3))):
        y = Y0 + WT + .2; kk = 0
        while y < HALL['y'] + 1.2:
            side = 1 if kk % 2 else -1
            x = DOOR['x'] + dx + side * .09 + (HALL['x0'] + HALL['x1'] - 2 * DOOR['x']) / 2 * min(1, (y - Y0) / (HALL['y'] - Y0)) * .8
            fade = max(.0, 1 - (y - Y0) / 6.0)
            if fade < .12: break
            sc = 1 + .05 * track
            Mf = T(x, y, Z0 + .0012) @ Rz(rot + rnd.uniform(-4, 4)) @ Rx(-90) @ S(sc, 1, sc)
            m_ = mud if fade > .45 else mud2
            shape2d(rough_outline(sole), .001, m_, Mf, bevel=0)
            shape2d(rough_outline(heel), .001, m_, Mf, bevel=0)
            y += .36 + rnd.uniform(-.02, .03); kk += 1


def build(dawn=False, door_open=0.0):
    materials(); structure(); OBJ['front_door'] = front_door(door_open); windows(); furniture(); porch(); ground()
    n = forest(dawn)
    if dawn: footprints()
    return n
