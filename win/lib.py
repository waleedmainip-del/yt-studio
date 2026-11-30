import bpy, bmesh, math, random
from mathutils import Matrix, Vector, Euler, Quaternion, noise

R = math.radians
COL = None


def init():
    global COL
    COL = bpy.context.scene.collection


# ---------------------------------------------------------------- colour
def lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple(lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)


def shade(h, f):
    h = h.lstrip('#')
    v = [min(255, max(0, int(int(h[i:i + 2], 16) * f))) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(v)


def mixhex(a, b, t):
    a = a.lstrip('#'); b = b.lstrip('#')
    v = [int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4)]
    return '#%02X%02X%02X' % tuple(v)


# ---------------------------------------------------------------- materials
_mats = {}


class NT:
    def __init__(s, m):
        s.m = m; s.nt = m.node_tree; s.N = s.nt.nodes; s.L = s.nt.links
        s.b = next(n for n in s.N if n.type == 'BSDF_PRINCIPLED')
        s.tc = s.N.new('ShaderNodeTexCoord')

    def co(s, kind='Object'):
        return s.tc.outputs[kind]

    def mapping(s, scale=(1, 1, 1), rot=(0, 0, 0), vec=None):
        mp = s.N.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = scale; mp.inputs['Rotation'].default_value = rot
        s.L.new(vec or s.co(), mp.inputs['Vector']); return mp.outputs['Vector']

    def noise(s, scale, detail=3, rough=.5, vec=None, dist=0.0):
        n = s.N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale
        n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough
        n.inputs['Distortion'].default_value = dist
        s.L.new(vec or s.co(), n.inputs['Vector']); return n.outputs['Fac']

    def voronoi(s, scale, feature='F1', out='Distance', vec=None, rand=1.0):
        v = s.N.new('ShaderNodeTexVoronoi'); v.feature = feature; v.inputs['Scale'].default_value = scale
        v.inputs['Randomness'].default_value = rand
        s.L.new(vec or s.co(), v.inputs['Vector']); return v.outputs[out]

    def wave(s, scale, direction='X', profile='SIN', dist=0.0, detail=0.0, vec=None, kind='BANDS'):
        w = s.N.new('ShaderNodeTexWave'); w.wave_type = kind
        if kind == 'BANDS': w.bands_direction = direction
        else: w.rings_direction = direction
        w.wave_profile = profile
        w.inputs['Scale'].default_value = scale; w.inputs['Distortion'].default_value = dist
        w.inputs['Detail'].default_value = detail
        s.L.new(vec or s.co(), w.inputs['Vector']); return w.outputs['Fac']

    def ramp(s, src, stops):
        r = s.N.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
        while len(el) < len(stops): el.new(0.5)
        for e, (p, c) in zip(el, stops):
            e.position = p; e.color = hexc(c) if isinstance(c, str) else c
        s.L.new(src, r.inputs['Fac']); return r.outputs['Color']

    def math(s, op, a, b=None, clamp=False):
        n = s.N.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: s.L.new(x, n.inputs[i])
        return n.outputs[0]

    def mixc(s, fac, a, b, blend='MIX'):
        n = s.N.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = blend
        ids = {s_.identifier: s_ for s_ in n.inputs}
        for key, x in (('Factor_Float', fac), ('A_Color', a), ('B_Color', b)):
            sock = ids[key]
            if isinstance(x, (int, float)): sock.default_value = x
            elif isinstance(x, (tuple, list)): sock.default_value = x
            elif isinstance(x, str): sock.default_value = hexc(x)
            else: s.L.new(x, sock)
        return next(o for o in n.outputs if o.identifier == 'Result_Color')

    def attr(s, name='Col'):
        a = s.N.new('ShaderNodeAttribute'); a.attribute_name = name; return a.outputs['Color']

    def sep(s, vec=None):
        n = s.N.new('ShaderNodeSeparateXYZ'); s.L.new(vec or s.co(), n.inputs[0]); return n.outputs

    def bump(s, src, strength, dist=.02, normal=None):
        bp = s.N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = strength
        bp.inputs['Distance'].default_value = dist
        s.L.new(src, bp.inputs['Height'])
        if normal is not None: s.L.new(normal, bp.inputs['Normal'])
        return bp.outputs['Normal']

    def color(s, src): s.L.new(src, s.b.inputs['Base Color'])

    def normal(s, src): s.L.new(src, s.b.inputs['Normal'])

    def rough(s, src): s.L.new(src, s.b.inputs['Roughness'])


def mat(name, base='#808080', rough=.6, metal=0.0, spec=.5, sss=0.0, emit=0.0, emitc=None,
        trans=0.0, ior=1.45, alpha=1.0, sheen=0.0, coat=0.0, kind=None, **kw):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name)
    t = NT(m); b = t.b
    b.inputs['Base Color'].default_value = hexc(base)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec
    b.inputs['IOR'].default_value = ior
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss
        b.inputs['Subsurface Radius'].default_value = kw.get('sssr', (1.0, .45, .3))
        b.inputs['Subsurface Scale'].default_value = kw.get('ssss', .02)
    if emit:
        b.inputs['Emission Color'].default_value = hexc(emitc or base); b.inputs['Emission Strength'].default_value = emit
    if trans: b.inputs['Transmission Weight'].default_value = trans
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    if sheen: b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Sheen Roughness'].default_value = .5
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .1
    if kind: KINDS[kind](t, base, **kw)
    _mats[name] = m
    return m


# pattern kinds -------------------------------------------------------------
def k_fabric(t, h, sc=1.0, var=.06, bumps=.18, **kw):
    t.color(t.ramp(t.noise(3 * sc, 3), [(.3, shade(h, 1 - var)), (.7, shade(h, 1 + var))]))
    t.normal(t.bump(t.noise(160 * sc, 2), bumps, .004))


def k_denim(t, h, **kw):
    tw = t.wave(260, 'DIAGONAL', 'SIN')
    n = t.noise(4, 3)
    c = t.ramp(n, [(.3, shade(h, .88)), (.7, shade(h, 1.08))])
    c2 = t.mixc(t.math('MULTIPLY', tw, .18), c, '#DDE6F0')
    t.color(c2); t.normal(t.bump(tw, .22, .003))


def k_stripes(t, h, h2='#FFFFFF', freq=22.0, direction='Z', **kw):
    w = t.wave(freq, direction, 'SIN')
    c = t.ramp(w, [(.48, h), (.52, h2)])
    t.color(t.mixc(t.math('MULTIPLY', t.noise(3, 2), .08), c, '#000000'))
    t.normal(t.bump(t.noise(180, 2), .15, .003))


def k_plaid(t, h, h2='#1E2A44', h3='#E9D9B4', freq=9.0, **kw):
    a = t.wave(freq, 'X', 'SIN'); b = t.wave(freq, 'Z', 'SIN')
    ca = t.ramp(a, [(.55, '#000000'), (.6, '#FFFFFF')]); cb = t.ramp(b, [(.55, '#000000'), (.6, '#FFFFFF')])
    fa = t.math('MULTIPLY', ca, .6); fb = t.math('MULTIPLY', cb, .6)
    c = t.mixc(fa, h, h2); c = t.mixc(fb, c, h2)
    thin = t.ramp(t.wave(freq * 3, 'X', 'SIN'), [(.9, '#000000'), (.93, '#FFFFFF')])
    c = t.mixc(t.math('MULTIPLY', thin, .5), c, h3)
    t.color(c); t.normal(t.bump(t.noise(170, 2), .2, .003))


def k_floral(t, h, h2='#F2A7B8', h3='#FFF3D6', sc=28.0, **kw):
    d1 = t.voronoi(sc, 'F1', 'Distance')
    d2 = t.voronoi(sc * 1.3, 'F1', 'Distance', vec=t.mapping((1, 1, 1), (0.4, 0.2, 0.9)))
    m1 = t.ramp(d1, [(.18, '#FFFFFF'), (.24, '#000000')])
    m2 = t.ramp(d2, [(.12, '#FFFFFF'), (.17, '#000000')])
    c = t.mixc(m1, h, h2); c = t.mixc(m2, c, h3)
    t.color(c); t.normal(t.bump(t.noise(170, 2), .15, .003))


def k_knit(t, h, sc=1.0, **kw):
    rib = t.wave(130 * sc, 'X', 'SIN')
    t.color(t.ramp(t.noise(4, 2), [(.3, shade(h, .93)), (.7, shade(h, 1.05))]))
    t.normal(t.bump(t.math('ADD', rib, t.math('MULTIPLY', t.noise(220, 2), .4)), .35, .004))


def k_wood(t, h, sc=1.0, direction='X', **kw):
    w = t.wave(3 * sc, direction, 'SIN', dist=7, detail=3)
    t.color(t.ramp(w, [(.2, shade(h, .78)), (.8, shade(h, 1.12))]))
    t.normal(t.bump(t.noise(45 * sc, 3), .15, .01))


def k_planks(t, h, width=.22, direction='X', **kw):
    bands = t.wave(0.6283 / width, direction, 'SAW')
    grain = t.wave(9.0, 'Z' if direction == 'X' else 'X', 'SIN', dist=2.2, detail=2)
    c = t.ramp(grain, [(.25, shade(h, .86)), (.75, shade(h, 1.1))])
    gap = t.ramp(bands, [(.0, '#FFFFFF'), (.04, '#000000'), (.96, '#000000'), (1.0, '#FFFFFF')])
    c = t.mixc(t.math('MULTIPLY', gap, .55), c, '#1A0E08')
    t.color(c)
    t.normal(t.bump(t.math('ADD', t.math('MULTIPLY', gap, -1.0), t.math('MULTIPLY', t.noise(40, 3), .2)), .5, .01))


def k_soil(t, h, sc=1.0, **kw):
    n = t.noise(5 * sc, 5, .6)
    t.color(t.ramp(n, [(.3, shade(h, .7)), (.5, h), (.72, shade(h, 1.25))]))
    t.normal(t.bump(t.math('ADD', t.noise(30 * sc, 4), t.math('MULTIPLY', t.voronoi(40 * sc, 'F1'), .6)), .8, .02))


def k_grass(t, h, h2=None, sc=1.0, **kw):
    big = t.noise(.25 * sc, 4)
    c = t.ramp(big, [(.3, h2 or shade(h, .78)), (.55, h), (.75, shade(h, 1.15))])
    t.color(t.mixc(t.math('MULTIPLY', t.noise(6 * sc, 3), .25), c, shade(h, .7)))
    t.normal(t.bump(t.noise(140 * sc, 2), .45, .01))


def k_stone(t, h, sc=1.0, mortar='#6E655B', **kw):
    cell = t.voronoi(4 * sc, 'F1', 'Color')
    edge = t.voronoi(4 * sc, 'DISTANCE_TO_EDGE', 'Distance')
    c = t.mixc(.35, h, cell, 'MULTIPLY')
    c = t.mixc(t.math('MULTIPLY', t.noise(6, 3), .3), c, shade(h, .8))
    em = t.ramp(edge, [(.0, '#FFFFFF'), (.06, '#000000')])
    t.color(t.mixc(em, c, mortar))
    t.normal(t.bump(t.math('ADD', t.math('MULTIPLY', em, -1), t.math('MULTIPLY', t.noise(25, 3), .3)), .7, .03))


def k_plaster(t, h, **kw):
    t.color(t.ramp(t.noise(1.5, 4), [(.3, shade(h, .9)), (.7, shade(h, 1.04))]))
    t.normal(t.bump(t.noise(25, 3), .12, .01))


def k_tiles(t, h, **kw):
    rows = t.wave(4.2, 'Z', 'SAW')
    cols = t.wave(5.0, 'X', 'SIN')
    var = t.noise(2.0, 3)
    c = t.ramp(var, [(.3, shade(h, .82)), (.7, shade(h, 1.12))])
    t.color(c)
    t.normal(t.bump(t.math('ADD', rows, t.math('MULTIPLY', cols, .3)), .6, .03))


def k_shingle(t, h, **kw):
    rows = t.wave(5.5, 'Z', 'SAW')
    var = t.voronoi(9, 'F1', 'Color', vec=t.mapping((1, 1, 3)))
    c = t.mixc(.3, h, var, 'MULTIPLY')
    t.color(t.mixc(t.math('MULTIPLY', t.noise(2, 3), .3), c, shade(h, .75)))
    t.normal(t.bump(t.math('ADD', rows, t.math('MULTIPLY', t.noise(30, 2), .2)), .6, .03))


def k_leaf(t, h, **kw):
    c = t.attr('Col')
    t.color(t.mixc(t.math('MULTIPLY', t.noise(8, 3), .25), c, shade(h, .8)))
    t.normal(t.bump(t.noise(60, 3), .25, .005))


def k_canopy(t, h, **kw):
    c = t.attr('Col')
    t.color(t.mixc(t.math('MULTIPLY', t.noise(3, 4), .35), c, shade(h, .7)))
    t.normal(t.bump(t.math('ADD', t.voronoi(22, 'F1'), t.math('MULTIPLY', t.noise(40, 2), .5)), .9, .05))


def k_vcol(t, h, bumpsc=0.0, bumpst=.2, **kw):
    t.color(t.attr('Col'))
    if bumpsc: t.normal(t.bump(t.noise(bumpsc, 3), bumpst, .01))


def k_seeds(t, h, **kw):
    c = t.attr('Col')
    cell = t.voronoi(55, 'F1', 'Distance')
    edge = t.ramp(cell, [(.0, '#FFFFFF'), (.6, '#000000')])
    t.color(t.mixc(t.math('MULTIPLY', edge, .35), c, '#120802'))
    t.normal(t.bump(t.math('MULTIPLY', cell, -1), .9, .02))


def k_skin(t, h, **kw):
    t.color(t.ramp(t.noise(9, 2), [(.35, shade(h, .985)), (.65, shade(h, 1.015))]))
    t.normal(t.bump(t.noise(300, 2), .05, .002))


def k_mountain(t, h, **kw):
    z = t.sep()[2]
    zf = t.math('DIVIDE', t.math('ADD', z, t.math('MULTIPLY', t.noise(.08, 4), 14)), 70.0)
    c = t.ramp(zf, [(.15, '#5D7A6A'), (.45, '#7B8A94'), (.68, '#9AA6B2'), (.76, '#EEF2F6')])
    t.color(c)
    t.normal(t.bump(t.noise(.15, 6), .6, 1.0))


def k_hills(t, h, **kw):
    big = t.noise(.03, 4)
    c = t.ramp(big, [(.35, '#6E9A4E'), (.55, '#86AE57'), (.7, '#A4BC63')])
    fields = t.wave(.18, 'X', 'SIN', dist=2, vec=t.mapping((1, 1, 1), (0, 0, .5)))
    f = t.ramp(fields, [(.48, '#000000'), (.5, '#FFFFFF'), (.7, '#FFFFFF'), (.72, '#000000')])
    mask = t.ramp(t.noise(.02, 2), [(.5, '#000000'), (.56, '#FFFFFF')])
    c = t.mixc(t.math('MULTIPLY', t.math('MULTIPLY', f, mask), .5), c, '#C9B865')
    t.color(c)
    t.normal(t.bump(t.noise(1.5, 3), .2, .1))


KINDS = dict(fabric=k_fabric, denim=k_denim, stripes=k_stripes, plaid=k_plaid, floral=k_floral, knit=k_knit,
             wood=k_wood, planks=k_planks, soil=k_soil, grass=k_grass, stone=k_stone, plaster=k_plaster,
             tiles=k_tiles, shingle=k_shingle, leaf=k_leaf, canopy=k_canopy, vcol=k_vcol, seeds=k_seeds,
             skin=k_skin, mountain=k_mountain, hills=k_hills)


# ---------------------------------------------------------------- meshes
def _obj(me, m, name='o', smooth=False, angle=40):
    if smooth:
        me.shade_smooth()
        try: me.set_sharp_from_angle(angle=R(angle))
        except Exception: pass
    o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if m is not None: me.materials.append(m)
    return o


def place(o, M):
    o.matrix_world = M; return o


def rbox(size, m, M=Matrix(), bevel=.02, seg=3, name='box'):
    """size = full dims; centered at origin of M"""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = _obj(me, m, name, smooth=bool(bevel), angle=30)
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = min(bevel, min(size) * .49); md.segments = seg
        md.limit_method = 'ANGLE'; md.harden_normals = False
    return place(o, M)


def cyl(r, d, m, M=Matrix(), seg=24, r2=None, caps=True, smooth=True, name='cyl', bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=d)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = _obj(me, m, name, smooth=smooth, angle=50)
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    return place(o, M)


def sphere(r, m, M=Matrix(), sc=(1, 1, 1), sub=3, name='sph', smooth=True):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r, matrix=Matrix.Diagonal((sc[0], sc[1], sc[2], 1)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = _obj(me, m, name, smooth=smooth, angle=89)
    return place(o, M)


def uvsphere(r, m, M=Matrix(), sc=(1, 1, 1), u=24, v=12, name='uvs'):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r, matrix=Matrix.Diagonal((sc[0], sc[1], sc[2], 1)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = _obj(me, m, name, smooth=True, angle=89)
    return place(o, M)


def torus(R_, r, m, M=Matrix(), seg=32, rseg=10, arc=2 * math.pi, name='tor'):
    verts = []; faces = []
    n = seg + (0 if arc >= 2 * math.pi - 1e-6 else 1)
    for i in range(n):
        a = arc * i / seg
        c = Vector((math.cos(a) * R_, math.sin(a) * R_, 0))
        for j in range(rseg):
            b = 2 * math.pi * j / rseg
            d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
            verts.append(c + d * r)
    rng = seg if n == seg else seg
    for i in range(rng):
        i2 = (i + 1) % n
        for j in range(rseg):
            j2 = (j + 1) % rseg
            faces.append((i * rseg + j, i2 * rseg + j, i2 * rseg + j2, i * rseg + j2))
    return mesh(verts, faces, m, M, smooth=True, name=name)


def mesh(verts, faces, m, M=Matrix(), smooth=False, name='mesh', cols=None, solid=0.0, angle=60):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], faces); me.update()
    if cols is not None:
        ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        for i, c in enumerate(cols): ca.data[i].color = c
    o = _obj(me, m, name, smooth=smooth, angle=angle)
    if solid:
        md = o.modifiers.new('sol', 'SOLIDIFY'); md.thickness = solid; md.offset = 0
    return place(o, M)


def shape2d(pts, thick, m, M=Matrix(), name='shape', bevel=0.0):
    """closed polygon in XZ plane (x right, z up, front = -Y), extruded along Y by thick (centered)"""
    pts = list(pts)
    area = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area < 0: pts = pts[::-1]
    n = len(pts); verts = []
    for y in (-thick / 2, thick / 2):
        for (x, z) in pts: verts.append((x, y, z))
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    for i in range(n):
        j = (i + 1) % n; faces.append((i, n + i, n + j, j))
    o = mesh(verts, faces, m, M, name=name)
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL'); md.width = bevel; md.segments = 2; md.limit_method = 'ANGLE'
    return o


def tube(path, radii, m, seg=16, name='tube', cap=True, cols=None, smooth=True):
    """path: list of Vectors, radii: list floats (same length). parallel-transport frames"""
    pts = [Vector(p) for p in path]; n = len(pts)
    tans = []
    for i in range(n):
        a = pts[max(0, i - 1)]; b = pts[min(n - 1, i + 1)]; tans.append((b - a).normalized())
    ref = Vector((1, 0, 0)) if abs(tans[0].x) < .9 else Vector((0, 1, 0))
    nrm = (ref - tans[0] * ref.dot(tans[0])).normalized()
    verts = []; faces = []; vc = []
    for i in range(n):
        t = tans[i]
        if i > 0:
            nrm = (nrm - t * nrm.dot(t)).normalized()
        bi = t.cross(nrm)
        for j in range(seg):
            a = 2 * math.pi * j / seg
            verts.append(pts[i] + (nrm * math.cos(a) + bi * math.sin(a)) * radii[i])
            if cols: vc.append(cols[i])
    for i in range(n - 1):
        for j in range(seg):
            j2 = (j + 1) % seg
            faces.append((i * seg + j, i * seg + j2, (i + 1) * seg + j2, (i + 1) * seg + j))
    if cap:
        verts.append(pts[0]); faces += [(len(verts) - 1, (j + 1) % seg, j) for j in range(seg)]
        if cols: vc.append(cols[0])
        verts.append(pts[-1]); c = len(verts) - 1
        faces += [((n - 1) * seg + j, (n - 1) * seg + (j + 1) % seg, c) for j in range(seg)]
        if cols: vc.append(cols[-1])
    return mesh(verts, faces, m, smooth=smooth, name=name, cols=vc if cols else None, angle=80)


def catmull(pts, samples):
    P = [Vector(p) for p in pts]
    P = [P[0] + (P[0] - P[1])] + P + [P[-1] + (P[-1] - P[-2])]
    out = []
    segs = len(P) - 3
    for k in range(samples):
        u = k / (samples - 1) * segs; i = min(int(u), segs - 1); t = u - i
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return out


def lumpy(o, amp, scale, seed=0):
    """displace mesh verts along normals with noise (object data)"""
    me = o.data
    off = Vector((seed * 13.1, seed * 7.7, seed * 3.3))
    for v in me.vertices:
        d = noise.noise(v.co * scale + off)
        v.co += v.normal * d * amp
    me.update()
    return o


def frame_from(z, ref=Vector((0, 0, 1))):
    """rotation matrix whose Z axis = z"""
    z = Vector(z).normalized()
    if abs(z.dot(ref)) > .98: ref = Vector((0, 1, 0))
    x = ref.cross(z).normalized(); y = z.cross(x)
    return Matrix((x, y, z)).transposed()


def align_negz(d, xref):
    """3x3: local -Z -> d, local X close to xref"""
    z = -Vector(d).normalized()
    x = Vector(xref); x = (x - z * x.dot(z))
    if x.length < 1e-4:
        x = Vector((0, 1, 0)); x = (x - z * x.dot(z))
    x.normalize(); y = z.cross(x)
    return Matrix((x, y, z)).transposed()


def T(x, y=None, z=None):
    if y is None: return Matrix.Translation(Vector(x))
    return Matrix.Translation((x, y, z))


def Rx(d): return Matrix.Rotation(R(d), 4, 'X')
def Ry(d): return Matrix.Rotation(R(d), 4, 'Y')
def Rz(d): return Matrix.Rotation(R(d), 4, 'Z')


def Re(e):
    return Euler((R(e[0]), R(e[1]), R(e[2])), 'XYZ').to_matrix().to_4x4()


def S(x, y=None, z=None):
    if y is None: y = z = x
    return Matrix.Diagonal((x, y, z, 1))
