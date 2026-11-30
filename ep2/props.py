"""CC0 Poly Haven props (glTF, real-world metres): import once into a hidden collection, place as instances.
Most furniture faces -Y after import (glTF +Z forward)."""
import os, math, bpy
from mathutils import Vector, Matrix
import lib
from lib import T, Rz, S

HERE = os.path.dirname(os.path.abspath(__file__))
PROPS = os.path.join(HERE, 'props')
_cache = {}


def load(name):
    if name in _cache: return _cache[name]
    import addon_utils
    try: addon_utils.enable('io_scene_gltf2', default_set=True)
    except Exception: pass
    d = os.path.join(PROPS, name); f = [x for x in os.listdir(d) if x.endswith('.gltf')][0]
    before = set(bpy.data.objects.keys())
    bpy.ops.import_scene.gltf(filepath=os.path.join(d, f))
    new = [bpy.data.objects[k] for k in bpy.data.objects.keys() if k not in before]
    meshes = [o for o in new if o.type == 'MESH']
    col = bpy.data.collections.new('prop_' + name)
    for o in meshes:
        mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o)
    for o in new:
        if o.type != 'MESH': bpy.data.objects.remove(o, do_unlink=True)
    pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    _cache[name] = (col, mn, mx, meshes)
    return _cache[name]


def size(name):
    _, mn, mx, _ = load(name); return mx - mn


def place(name, M=Matrix(), scale=1.0, fit_h=None, fit_w=None, anchor='base', label=None):
    """place an instance; M positions the prop's base centre (anchor='base') or its back centre (anchor='back', for wall items: back at y=0)"""
    col, mn, mx, _ = load(name)
    s = scale
    if fit_h: s = fit_h / max(1e-6, mx.z - mn.z)
    if fit_w: s = fit_w / max(1e-6, mx.x - mn.x)
    cx, cy = (mn.x + mx.x) / 2, (mn.y + mx.y) / 2
    if anchor == 'back': off = T(-cx, -mx.y, -(mn.z + mx.z) / 2)
    elif anchor == 'center': off = T(-cx, -cy, -(mn.z + mx.z) / 2)
    else: off = T(-cx, -cy, -mn.z)
    e = bpy.data.objects.new(label or ('i_' + name), None)
    e.instance_type = 'COLLECTION'; e.instance_collection = col
    e.matrix_world = M @ S(s, s, s) @ off
    lib.COL.objects.link(e)
    return e


def real(name, M=Matrix(), scale=1.0, anchor='base'):
    """a real (non-instanced) copy, for props that must animate per-part or be hidden per shot"""
    col, mn, mx, meshes = load(name)
    cx, cy = (mn.x + mx.x) / 2, (mn.y + mx.y) / 2
    off = T(-cx, -cy, -mn.z) if anchor == 'base' else T(-cx, -cy, -(mn.z + mx.z) / 2)
    out = []
    for o in meshes:
        c = o.copy(); lib.COL.objects.link(c); c.matrix_world = M @ S(scale, scale, scale) @ off @ o.matrix_world; out.append(c)
    return out


def drop_z(x, y, z_from=3.0, ignore=()):
    """height of the first surface below (x, y, z_from)"""
    dg = bpy.context.evaluated_depsgraph_get(); sc = bpy.context.scene
    o = Vector((x, y, z_from))
    for _ in range(8):
        hit, loc, n, i, ob, M = sc.ray_cast(dg, o, Vector((0, 0, -1)))
        if not hit: return None
        if ob is None or ob.name not in ignore: return loc.z
        o = loc - Vector((0, 0, .001))
    return None


def load_part(name, prefix):
    """a sub-collection of the meshes whose names start with prefix (modular kits, variant sets)"""
    key = (name, prefix)
    if key in _cache: return _cache[key]
    col0, _, _, meshes = load(name)
    sel = [o for o in meshes if o.name.startswith(prefix)]
    if not sel: raise KeyError('%s: no part %s' % (name, prefix))
    col = bpy.data.collections.new('prop_%s_%s' % (name, prefix))
    for o in sel: col.objects.link(o)
    pts = [o.matrix_world @ Vector(c) for o in sel for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    _cache[key] = (col, mn, mx, sel)
    return _cache[key]


def place_part(name, prefix, M=Matrix(), scale=1.0, anchor='base', label=None):
    col, mn, mx, _ = load_part(name, prefix)
    cx, cy = (mn.x + mx.x) / 2, (mn.y + mx.y) / 2
    if anchor == 'back': off = T(-cx, -mx.y, -(mn.z + mx.z) / 2)
    elif anchor == 'center': off = T(-cx, -cy, -(mn.z + mx.z) / 2)
    else: off = T(-cx, -cy, -mn.z)
    e = bpy.data.objects.new(label or ('i_%s_%s' % (name, prefix)), None)
    e.instance_type = 'COLLECTION'; e.instance_collection = col
    e.matrix_world = M @ S(scale, scale, scale) @ off
    lib.COL.objects.link(e)
    return e


def part_size(name, prefix):
    _, mn, mx, _ = load_part(name, prefix); return mx - mn
