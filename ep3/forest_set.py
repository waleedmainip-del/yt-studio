"""A clearing deep in the Hollow Pines woods: scanned ground and rocks, pines, a dead trunk, a campfire that can shrink and die,
and (later) a ring of long thin footprints around it, toes pointing out."""
import math, os, random, bpy, numpy as np
from mathutils import Vector, Matrix
import lib
from lib import mat, rbox, cyl, mesh, shape2d, T, Rz, Rx, Ry, S, hexc
import cabin, pbr, world
OBJ = {}
FIRE = Vector((0.0, 0.0, 0.0))
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ph')


def gltf(name):
    import addon_utils
    try: addon_utils.enable('io_scene_gltf2', default_set=True)
    except Exception: pass
    d = os.path.join(PH, name); f = [x for x in os.listdir(d) if x.endswith('.gltf')][0]
    before = set(bpy.data.objects.keys())
    bpy.ops.import_scene.gltf(filepath=os.path.join(d, f))
    new = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before]
    return [o for o in new if o.type == 'MESH']


def fire_mat():
    m = bpy.data.materials.new('flame'); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED': N.remove(n)
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.name = 'map'
    L.new(tc.outputs['Object'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = (3.0, 3.0, 1.6)
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6; nz.inputs['Distortion'].default_value = 1.2
    L.new(mp.outputs['Vector'], nz.inputs['Vector'])
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs['Vector'])
    # fade with height inside the flame object (0 at base -> 1 at tip)
    hr = N.new('ShaderNodeMapRange'); hr.inputs['From Min'].default_value = 0; hr.inputs['From Max'].default_value = 1.0
    hr.inputs['To Min'].default_value = 1.0; hr.inputs['To Max'].default_value = 0.0
    L.new(sep.outputs['Z'], hr.inputs['Value'])
    mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; L.new(nz.outputs['Fac'], mul.inputs[0]); L.new(hr.outputs['Result'], mul.inputs[1])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .22; cr.color_ramp.elements[0].color = (0, 0, 0, 1)
    cr.color_ramp.elements[1].position = .62; cr.color_ramp.elements[1].color = (1, .78, .4, 1)
    e = cr.color_ramp.elements.new(.4); e.color = (1, .28, .04, 1)
    L.new(mul.outputs[0], cr.inputs['Fac'])
    em = N.new('ShaderNodeEmission'); em.name = 'em'; em.inputs['Strength'].default_value = 4.0; L.new(cr.outputs['Color'], em.inputs['Color'])
    tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
    L.new(cr.outputs['Alpha'] if 'Alpha' in cr.outputs else cr.outputs['Color'], mx.inputs['Fac'])
    gm = N.new('ShaderNodeMath'); gm.operation = 'GREATER_THAN'; gm.inputs[1].default_value = .42; L.new(mul.outputs[0], gm.inputs[0])
    L.new(gm.outputs[0], mx.inputs['Fac']); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs['Surface'])
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    return m


def build():
    cabin.materials(); OBJ.clear()
    ground = pbr.pbr('fground', 'forest_ground', size=2.4, sat=.85, val=.55, wet=0.0, rough_mul=1.15)
    mud = pbr.pbr('fmud', 'mud', size=1.4, val=.55, wet=.6)
    rbox((140, 140, .1), ground, T(0, 0, -.05), bevel=0)
    # pines around the clearing (radius > 7.5)
    variants = []
    for i in range(4):
        objs = cabin.pine_variant(i); c = bpy.data.collections.new('fpine_%d' % i)
        for ob in objs: lib.COL.objects.unlink(ob); c.objects.link(ob)
        variants.append(c)
    r2 = random.Random(31)
    for k in range(700):
        a = r2.uniform(0, 2 * math.pi); rr = 7.5 + r2.expovariate(1 / 14.0)
        if rr > 70: continue
        x, y = math.cos(a) * rr, math.sin(a) * rr
        ob = bpy.data.objects.new('fpine', None); ob.instance_type = 'COLLECTION'; ob.instance_collection = variants[k % 4]
        s = r2.uniform(.85, 1.3); ob.matrix_world = T(x, y, -.1) @ Rz(r2.uniform(0, 360)) @ S(s, s, s * r2.uniform(.9, 1.15)); lib.COL.objects.link(ob)
    # boulders + a dead trunk at the clearing edge
    try:
        rocks = gltf('rocks')
        for k, ob in enumerate(rocks):
            a = 2.4 + k * 1.05; rr = 7.0 + (k % 3) * .8; s = .45 + .15 * (k % 2)
            ob.matrix_world = T(math.cos(a) * rr, math.sin(a) * rr, -.15) @ Rz(k * 47) @ S(s, s, s)
        trunk = gltf('dead_tree')
        for ob in trunk: ob.matrix_world = T(-3.2, 4.6, 0) @ Rz(65) @ ob.matrix_world
        OBJ['trunk'] = trunk
    except Exception as e:
        print('gltf import failed', e)
    # sitting log
    bark = pbr.pbr('bark_s', 'bark', size=.8, val=.7)
    cyl(.17, 1.8, bark, T(-.2, 1.75, .17) @ Ry(90) @ Rx(0), seg=16)
    # campfire: charred logs, embers, flames
    char = char_mat(); OBJ['char'] = char
    r3 = random.Random(12)
    for k in range(7):
        a = k / 7 * 2 * math.pi + r3.uniform(-.2, .2); rad = r3.uniform(.032, .05)
        cyl(rad, r3.uniform(.5, .7), char, T(math.cos(a) * .15, math.sin(a) * .15, .08) @ Rz(math.degrees(a)) @ Ry(72 + r3.uniform(-6, 6)) @ Rx(r3.uniform(0, 360)), seg=12)
    ash = mat('ash', '#3A3632', .95, kind='soil', sc=14)
    cyl(.34, .012, ash, T(0, 0, .004), seg=32)
    emb = mat('embers', '#050302', .95, emit=1.0, emitc='#FF6A12', kind='soil', sc=9); OBJ['embers'] = emb
    for k in range(34):
        a = r3.uniform(0, 2 * math.pi); rr = .2 * math.sqrt(r3.random()); sz = r3.uniform(.01, .022)
        lib.uvsphere(sz, emb, T(math.cos(a) * rr, math.sin(a) * rr, .01) @ Rz(r3.uniform(0, 180)), sc=(1, r3.uniform(.6, 1.3), .7), u=6, v=4, name='ember')
    OBJ['fire'] = FirePlanes()
    OBJ['fire_light'] = world.light('POINT', (0, 0, .6), (0, 0, 0), 220, '#FF8A3A', .3, 'fire')
    OBJ['fire_light2'] = world.light('POINT', (.1, -.1, .4), (0, 0, 0), 60, '#FF6A20', .15, 'fire_lo')
    OBJ['sparks'] = None
    dress_camp()


def set_fire(t, size=1.0):
    """animate flame sprites, flicker the light; size 0 = dead"""
    OBJ['fire'].update(t, size)
    fl = .82 + .12 * math.sin(t * 9.3) + .06 * math.sin(t * 23.7 + 1) + .05 * math.sin(t * 41.0)
    OBJ['fire_light'].data.energy = 220 * size ** 1.3 * fl
    OBJ['fire_light2'].data.energy = 60 * size * fl + 4 * (size < .05)
    OBJ['embers'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.1 * max(.06, size) * fl
    if OBJ.get('char'): OBJ['char'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.0 * max(.12, size) * fl


class FireSprites:
    """camera-facing flame quads with a soft radial falloff; deterministic in time (same on every render job)"""
    def __init__(s, n=220, seed=3):
        r = np.random.default_rng(seed); s.n = n
        s.ph = r.random(n); s.per = r.uniform(.45, .9, n); s.ang = r.uniform(0, 2 * np.pi, n); s.rad = r.uniform(0, .17, n) ** 1.2
        s.sz = r.uniform(.07, .16, n); s.sp = r.uniform(.5, 1.0, n); s.wob = r.uniform(0, 6.28, n)
        verts = np.zeros((n * 4, 3)); faces = [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)]
        me = bpy.data.meshes.new('fire'); me.from_pydata(verts.tolist(), [], faces)
        uv = me.uv_layers.new(name='UVMap')
        for i in range(n):
            for j, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[4 * i + j].uv = c
        s.col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        m = bpy.data.materials.new('firesprite'); nt = m.node_tree; N = nt.nodes; L = nt.links
        for x in list(N):
            if x.type == 'BSDF_PRINCIPLED': N.remove(x)
        out = next(x for x in N if x.type == 'OUTPUT_MATERIAL')
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping')
        mp.inputs['Location'].default_value = (-1, -1, 0); mp.inputs['Scale'].default_value = (2, 2, 1)
        L.new(tc.outputs['UV'], mp.inputs['Vector'])
        gr = N.new('ShaderNodeTexGradient'); gr.gradient_type = 'QUADRATIC_SPHERE'; L.new(mp.outputs['Vector'], gr.inputs['Vector'])
        at = N.new('ShaderNodeVertexColor'); at.layer_name = 'Col'
        a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY'; L.new(gr.outputs['Fac'], a.inputs[0]); L.new(at.outputs['Alpha'], a.inputs[1])
        em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 7.0; L.new(at.outputs['Color'], em.inputs['Color'])
        tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
        L.new(a.outputs[0], mx.inputs['Fac']); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs['Surface'])
        me.materials.append(m)
        s.obj = bpy.data.objects.new('fire', me); lib.COL.objects.link(s.obj)
        s.obj.visible_shadow = False; s.obj.visible_diffuse = False

    def update(s, t, size, cam):
        u = ((t / s.per) + s.ph) % 1.0                      # life 0..1
        h = u * .62 * s.sp * (.35 + .65 * size)
        x = np.cos(s.ang) * s.rad * (1 - .7 * u) * (.4 + .6 * size ** .5) + .03 * np.sin(t * 5 + s.wob) * u
        y = np.sin(s.ang) * s.rad * (1 - .7 * u) * (.4 + .6 * size ** .5) + .03 * np.cos(t * 4 + s.wob) * u
        P = np.stack([x, y, .06 + h], 1)
        sz = s.sz * (1 - .55 * u) * (.3 + .7 * size)
        c = np.asarray(cam, float); to = c[None, :] - P; to /= np.linalg.norm(to, axis=1, keepdims=True)
        side = np.cross(to, [0, 0, 1.0]); side /= np.maximum(np.linalg.norm(side, axis=1, keepdims=True), 1e-6)
        up = np.cross(side, to)
        hw = side * (sz * .6)[:, None]; hh = up * (sz * 1.1)[:, None]
        co = np.stack([P - hw - hh, P + hw - hh, P + hw + hh, P - hw + hh], 1).reshape(-1, 3)
        s.obj.data.vertices.foreach_set('co', co.astype(np.float32).ravel()); s.obj.data.update()
        heat = np.clip(1.0 - u * 1.25, 0, 1)
        rgb = np.stack([np.ones(s.n), .25 + .6 * heat, .05 + .35 * heat ** 3], 1)
        alpha = np.sin(np.pi * np.clip(u, 0, 1)) ** .8 * (.9 if size > .03 else 0.0) * np.clip(size * 3, 0, 1)
        col = np.concatenate([rgb, alpha[:, None]], 1).repeat(4, 0)
        s.col.data.foreach_set('color', col.astype(np.float32).ravel())


def footprints(seed=4):
    """trails of long-toed prints walking out from the fire, every print facing away from it"""
    m = mat('fprint', '#0D0906', .14, coat=1.0, spec=.9)
    r2 = random.Random(seed)
    def ell(cx, cy, rx, ry, n=12):
        return [(cx + rx * math.cos(k / n * 2 * math.pi), cy + ry * math.sin(k / n * 2 * math.pi)) for k in range(n)]
    pads = [ell(0, .05, .042, .06), ell(0, .2, .052, .046)]
    for k, x in enumerate((-.05, -.017, .017, .05)):
        pads.append(ell(x * 1.1, .3 + .025 * (1.5 - abs(k - 1.5)), .013, .04, 8))
    angs = [math.radians(a + r2.uniform(-8, 8)) for a in (-90, -45, 0, 45, 90, 135, 180, 225)]
    for a in angs:
        d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0))
        for j in range(7):
            side = 1 if j % 2 else -1
            p = d * (1.15 + .42 * j + r2.uniform(-.03, .03)) + n * (.11 * side)
            yaw = math.degrees(a) - 90 + r2.uniform(-7, 7) + 6 * side
            for pd in pads:
                shape2d([(x * 1.15, y * 1.15) for x, y in pd], .002, m, T(p.x, p.y, .02) @ Rz(yaw) @ Rx(-90), bevel=0)


def giant_eyes():
    em = mat('geye', '#000000', .9, emit=7.0, emitc='#E8E0A8')
    eyes = []
    base = Vector((5.46, 6.51, 3.2)); yaw = -35.0; px = Vector((math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0))
    for dx in (-.45, .45):
        q = base + px * dx
        eyes.append(lib.uvsphere(.11, em, T(q.x, q.y, q.z) @ Rz(yaw), sc=(1.3, 1, .55), u=16, v=8, name='geye'))
        eyes[-1].visible_diffuse = False; eyes[-1].visible_glossy = False; eyes[-1].visible_shadow = False
    OBJ['eyes'] = (eyes, em)
    return eyes


class Lights:
    """world + moonlight for the clearing (same interface as world.Lights)"""
    def __init__(s, mode='night'):
        s.mode = mode; s.L = {}
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; s.world = w
        s.bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
        s.bg.inputs['Color'].default_value = (.008, .011, .02, 1); s.bg.inputs['Strength'].default_value = 1.0
        s.L['moon'] = world.light('SUN', Vector((-.4, .5, .6)) * 50, (0, 0, 0), .7, '#8FA8E8', 1.5, 'moon')
        s.lightning = []

    def strike(s, t0, power=1.0): pass

    def bolt_env(s, t): return 0.0

    def update(s, t, porch_flicker=True, lamp=1.0, screen=1.0): pass


class FirePlanes:
    """three crossed vertical planes with an animated procedural flame (noise-distorted, rising)"""
    def __init__(s):
        m = bpy.data.materials.new('flame2'); nt = m.node_tree; N = nt.nodes; L = nt.links
        for x in list(N):
            if x.type == 'BSDF_PRINCIPLED': N.remove(x)
        out = next(x for x in N if x.type == 'OUTPUT_MATERIAL')
        def node(t, **kw):
            n = N.new(t)
            for k, v in kw.items(): setattr(n, k, v)
            return n
        def math_(op, a, b=None, clamp=False):
            n = node('ShaderNodeMath', operation=op, use_clamp=clamp)
            for i, v in enumerate((a, b)):
                if v is None: continue
                if isinstance(v, (int, float)): n.inputs[i].default_value = v
                else: L.new(v, n.inputs[i])
            return n.outputs[0]
        tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['UV'], sep.inputs['Vector'])
        u, v = sep.outputs['X'], sep.outputs['Y']
        cmb = N.new('ShaderNodeCombineXYZ'); L.new(math_('MULTIPLY', u, 2.6), cmb.inputs['X']); L.new(math_('MULTIPLY', v, 1.7), cmb.inputs['Y'])
        tl = node('ShaderNodeValue'); tl.name = 'time'; tl.outputs[0].default_value = 0.0
        L.new(math_('MULTIPLY', tl.outputs[0], 1.0), cmb.inputs['Z'])
        mp = N.new('ShaderNodeMapping'); mp.name = 'map'; L.new(cmb.outputs['Vector'], mp.inputs['Vector'])
        nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.4; nz.inputs['Detail'].default_value = 5; nz.inputs['Roughness'].default_value = .55
        L.new(mp.outputs['Vector'], nz.inputs['Vector'])
        n0 = math_('SUBTRACT', nz.outputs['Fac'], .5)
        ud = math_('ADD', u, math_('MULTIPLY', n0, math_('MULTIPLY', v, .55)))
        dx = math_('ABSOLUTE', math_('SUBTRACT', ud, .5))
        wv = math_('MULTIPLY', math_('POWER', math_('SUBTRACT', 1.0, v, True), .75), .42)
        hx = math_('SUBTRACT', 1.0, math_('DIVIDE', dx, math_('MAXIMUM', wv, .002)), True)
        vf = math_('POWER', math_('SUBTRACT', 1.0, v, True), 1.1)
        mask = math_('ADD', math_('MULTIPLY', hx, vf), math_('MULTIPLY', n0, math_('MULTIPLY', v, .5)), True)
        sz = node('ShaderNodeValue'); sz.name = 'size'; sz.outputs[0].default_value = 1.0
        mask = math_('MULTIPLY', mask, sz.outputs[0], True)
        cr = N.new('ShaderNodeValToRGB'); E = cr.color_ramp.elements
        E[0].position = .12; E[0].color = (0, 0, 0, 0); E[1].position = .85; E[1].color = (1, .92, .7, 1)
        for pos, col in ((.25, (.5, .05, .01, .6)), (.45, (1, .3, .03, .9)), (.65, (1, .62, .18, 1))):
            e = E.new(pos); e.color = col
        L.new(mask, cr.inputs['Fac'])
        em = N.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 3.2; L.new(cr.outputs['Color'], em.inputs['Color'])
        tr = N.new('ShaderNodeBsdfTransparent'); mx = N.new('ShaderNodeMixShader')
        L.new(cr.outputs['Alpha'], mx.inputs['Fac']); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs['Surface'])
        s.m = m; s.objs = []
        for k in range(3):
            o = mesh([(-.32, 0, 0), (.32, 0, 0), (.32, 0, .85), (-.32, 0, .85)], [(0, 1, 2, 3)], m, T(0, 0, .03) @ Rz(k * 60), name='flameplane')
            uv = o.data.uv_layers.new(name='UVMap')
            for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
            o.visible_shadow = False; o.visible_diffuse = False; s.objs.append(o)

    def update(s, t, size):
        nt = s.m.node_tree
        nt.nodes['time'].outputs[0].default_value = 0.0
        nt.nodes['map'].inputs['Location'].default_value = (0, -t * 2.3, t * .25)
        nt.nodes['size'].outputs[0].default_value = min(1.0, .25 + .75 * size) if size > .02 else 0.0
        for k, o in enumerate(s.objs):
            sc = max(.05, size) ** .6
            o.matrix_world = T(0, 0, .03) @ Rz(k * 60 + 10 * math.sin(t * .7 + k)) @ S(sc, sc, max(.05, size) ** .8)
            o.hide_render = size < .02


def dress_camp():
    """a lived-in campsite (real CC0 props), kept off the footprint trails and off the sight-line to the eyes"""
    import props, random
    r = random.Random(17)
    P = lambda name, x, y, z=0.0, rz=0.0, **kw: props.place(name, T(x, y, z) @ Rz(rz), **kw)
    P('stone_fire_pit', 0, 0, -.06, 15, scale=.95)
    P('tree_stump_01', 2.35, 1.15, -.05, 40, scale=.8)
    props.place('wooden_axe', T(2.3, 1.2, .38) @ Rz(30) @ lib.Ry(-28), anchor='center')
    P('dry_branches_medium_01', -1.75, -.95, 0, 30)
    P('dry_branches_medium_01', -1.55, -1.25, .05, 75, scale=.8)
    P('folding_wooden_stool', 1.75, -.5, 0, 75)
    P('modified_thermos', -.95, 1.45, 0, 20)
    P('lantern_01', -1.25, 1.55, 0, -30)
    P('tree_stump_02', -2.7, 2.6, -.08, 10, scale=.75)
    P('dead_tree_trunk_02', -5.6, -2.4, -.1, 25, scale=.9)
    P('boulder_01', 6.4, -1.8, -.15, 60, scale=.7)
    # undergrowth ring (between trails, outside the creatures' circle, never on the 35-65 deg sight-line)
    trail = [-90, -45, 0, 45, 90, 135, 180, 225]
    k = 0
    for a in range(0, 360, 9):
        if any(abs(((a - t + 180) % 360) - 180) < 9 for t in trail): continue
        if 30 <= a <= 70: continue
        rr = r.uniform(5.3, 7.6); x, y = math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr
        kind = r.random()
        if kind < .45: props.place_part('fern_02', 'fern_02_' + 'abcd'[k % 4], T(x, y, -.02) @ Rz(r.uniform(0, 360)), scale=r.uniform(.9, 1.4))
        elif kind < .7: props.place_part('pine_sapling_small', 'pine_sapling_small_' + 'abc'[k % 3], T(x, y, -.02) @ Rz(r.uniform(0, 360)), scale=r.uniform(.9, 1.3))
        elif kind < .85: props.place_part('shrub_02', 'shrub_02_' + 'abcd'[k % 4], T(x, y, -.1) @ Rz(r.uniform(0, 360)), scale=r.uniform(.5, .75))
        else: props.place('pine_roots', T(x, y, -.02) @ Rz(r.uniform(0, 360)))
        k += 1


def char_mat():
    """charred firewood: black, cracked into scales with glowing orange seams"""
    m = bpy.data.materials.new('charlog'); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord')
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.0, .3); L.new(tc.outputs['Object'], mp.inputs['Vector'])
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 34.0; L.new(mp.outputs['Vector'], vo.inputs['Vector'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9.0; nz.inputs['Detail'].default_value = 3.0; L.new(tc.outputs['Object'], nz.inputs['Vector'])
    cr = N.new('ShaderNodeMapRange'); cr.inputs['From Min'].default_value = .018; cr.inputs['From Max'].default_value = 0.0
    L.new(vo.outputs['Distance'], cr.inputs['Value'])
    pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; L.new(nz.outputs['Fac'], pw.inputs[0]); pw.inputs[1].default_value = 4.0
    pm = N.new('ShaderNodeMath'); pm.operation = 'MULTIPLY'; pm.use_clamp = True; L.new(pw.outputs[0], pm.inputs[0]); pm.inputs[1].default_value = 9.0
    gl = N.new('ShaderNodeMath'); gl.operation = 'MULTIPLY'; L.new(cr.outputs['Result'], gl.inputs[0]); L.new(pm.outputs[0], gl.inputs[1])
    ramp = N.new('ShaderNodeValToRGB'); E = ramp.color_ramp.elements
    E[0].position = .25; E[0].color = (0, 0, 0, 1); E[1].position = .75; E[1].color = (1.0, .32, .05, 1)
    L.new(gl.outputs[0], ramp.inputs['Fac'])
    L.new(ramp.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 3.0
    bs.inputs['Base Color'].default_value = (.018, .014, .012, 1); bs.inputs['Roughness'].default_value = .92
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .6; bp.inputs['Distance'].default_value = .004
    L.new(vo.outputs['Distance'], bp.inputs['Height']); L.new(bp.outputs['Normal'], bs.inputs['Normal'])
    return m
