"""Scanned CC0 Poly Haven materials (box-projected, so no UVs needed) + swap onto existing procedural materials."""
import os, bpy
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ph')
_c = {}


def _img(p, nc=False):
    im = bpy.data.images.load(p, check_existing=True)
    if nc: im.colorspace_settings.name = 'Non-Color'
    return im


def pbr(name, asset, size=1.0, hue=.5, sat=1.0, val=1.0, rough_mul=1.0, coat=0.0, normal=1.0, blend=.25, wet=0.0):
    key = (name, asset, size, hue, sat, val, rough_mul, coat, normal, wet)
    if key in _c: return _c[key]
    d = os.path.join(PH, asset)
    if not os.path.isdir(d): d = os.path.join(os.path.dirname(PH), 'props', asset)
    m = bpy.data.materials.new('pbr_' + name); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    def tex(fn, nc):
        t = N.new('ShaderNodeTexImage'); t.image = _img(os.path.join(d, fn), nc); t.projection = 'BOX'; t.projection_blend = blend
        L.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    files = os.listdir(d)
    dif = next(f for f in files if f.startswith('Diffuse')); rf = next((f for f in files if f.startswith('Rough')), None); nf = next((f for f in files if f.startswith('nor_gl')), None)
    td = tex(dif, False)
    hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value = hue; hs.inputs['Saturation'].default_value = sat; hs.inputs['Value'].default_value = val * (1 - .35 * wet)
    L.new(td.outputs['Color'], hs.inputs['Color']); L.new(hs.outputs['Color'], bs.inputs['Base Color'])
    if rf:
        tr = tex(rf, True); mm = N.new('ShaderNodeMath'); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = rough_mul * (1 - .6 * wet); mm.use_clamp = True
        L.new(tr.outputs['Color'], mm.inputs[0]); L.new(mm.outputs[0], bs.inputs['Roughness'])
    if nf:
        tn = tex(nf, True); nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = normal
        L.new(tn.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], bs.inputs['Normal'])
    if coat or wet:
        bs.inputs['Coat Weight'].default_value = max(coat, .5 * wet); bs.inputs['Coat Roughness'].default_value = .08
    _c[key] = m; return m


# procedural material name -> scanned replacement
SWAP = dict(
    logs=dict(asset='log_wall', size=1.1, sat=.95, val=.8),
    pine_wall=dict(asset='log_wall', size=1.0, hue=.49, sat=1.25, val=1.05),
    pine_wall_y=dict(asset='log_wall', size=1.0, hue=.49, sat=1.25, val=1.05),
    doorwood=dict(asset='floor_wood', size=.9, sat=.9, val=.55),
    floor=dict(asset='floor_wood', size=1.4, sat=.9, val=.7, rough_mul=.85, coat=.08),
    ceiling=dict(asset='floor_wood', size=1.2, val=.8),
    deck=dict(asset='floor_wood', size=1.2, val=.6, wet=.8),
    mud=dict(asset='mud', size=1.6, val=.8, wet=.6),
    road=dict(asset='mud', size=1.8, val=.7, wet=.9),
    grass=dict(asset='forest_ground', size=2.2, sat=.9, val=.75, wet=.4),
    roof=dict(asset='shingles', size=1.3, val=.8, wet=.5),
    stone=dict(asset='rock_moss', size=1.0, val=.85),
)


def swap_all(night_wet=True):
    for o in bpy.data.objects:
        if o.type not in ('MESH', 'CURVE'): continue
        for sl in o.material_slots:
            mt = sl.material
            if mt is None: continue
            base = mt.name.split('.')[0]
            if base in SWAP:
                kw = dict(SWAP[base]); asset = kw.pop('asset')
                if not night_wet: kw['wet'] = 0.0
                sl.material = pbr(base, asset, **kw)
