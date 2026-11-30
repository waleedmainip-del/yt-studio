"""Strand hair grown over a MakeHuman hair proxy (breaks up the helmet look). Rigid with the head bone.
Usage: st = add_strands(char, ...) right after the Char is built (rest pose); Char.apply() keeps it attached."""
import math, numpy as np, bpy
from mathutils import Matrix, Vector

_hm = {}


def hair_material(melanin=.85, redness=.35, gray=0.0, rough=.32):
    key = (round(melanin, 3), round(redness, 3), round(gray, 3), rough)
    if key in _hm: return _hm[key]
    m = bpy.data.materials.new('strands'); nt = m.node_tree; N = nt.nodes; L = nt.links
    for n in list(N):
        if n.type == 'BSDF_PRINCIPLED': N.remove(n)
    out = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    h = N.new('ShaderNodeBsdfHairPrincipled')
    try: h.model = 'CHIANG'
    except Exception: pass
    h.parametrization = 'MELANIN'
    h.inputs['Melanin'].default_value = melanin * (1 - gray)
    h.inputs['Melanin Redness'].default_value = redness
    h.inputs['Roughness'].default_value = rough
    for k, v in (('Radial Roughness', .45), ('Coat', .12), ('Random Color', .12), ('Random Roughness', .2)):
        if k in h.inputs: h.inputs[k].default_value = v
    L.new(h.outputs[0], out.inputs['Surface'])
    _hm[key] = m; return m


def _image_alpha(img):
    w, hgt = img.size
    px = np.empty(w * hgt * 4, np.float32); img.pixels.foreach_get(px)
    return px.reshape(hgt, w, 4)[:, :, 3], w, hgt


class Strands:
    def __init__(s, c, n=26000, length=(.018, .04), lift=.004, droop=.35, radius=.00011, melanin=.85, redness=.35, gray=0.0,
                 seed=1, npts=5, frizz=.0025, name=None, rough=.32, density_alpha=.45):
        rng = np.random.default_rng(seed)
        h = c.h
        po = [(p, o) for p, o in zip(h.proxies, h.objs[1:]) if p['kind'] == 'hair']
        if not po: s.obj = None; return
        p, o = po[0]; me = o.data
        V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3)
        me.calc_loop_triangles()
        tri = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', tri); tri = tri.reshape(-1, 3)
        tl = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('loops', tl); tl = tl.reshape(-1, 3)
        uv = np.zeros(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
        A, B, C = V[tri[:, 0]], V[tri[:, 1]], V[tri[:, 2]]
        cr = np.cross(B - A, C - A); area = np.linalg.norm(cr, axis=1) * .5
        # alpha mask from the hair texture (strands only where the card is opaque)
        img = None
        mat = o.active_material
        if mat and mat.node_tree:
            for nd in mat.node_tree.nodes:
                if nd.type == 'TEX_IMAGE' and nd.image: img = nd.image; break
        alpha = _image_alpha(img) if img is not None else None
        k = n * 3
        f = rng.choice(len(tri), size=k, p=area / area.sum())
        r1 = np.sqrt(rng.random(k)); r2 = rng.random(k)
        wa, wb, wc = 1 - r1, r1 * (1 - r2), r1 * r2
        P = A[f] * wa[:, None] + B[f] * wb[:, None] + C[f] * wc[:, None]
        UV = uv[tl[f, 0]] * wa[:, None] + uv[tl[f, 1]] * wb[:, None] + uv[tl[f, 2]] * wc[:, None]
        if alpha is not None:
            al, w, hh = alpha
            x = np.clip((UV[:, 0] % 1) * (w - 1), 0, w - 1).astype(int); y = np.clip((UV[:, 1] % 1) * (hh - 1), 0, hh - 1).astype(int)
            keep = al[y, x] > density_alpha
            P, f = P[keep], f[keep]
        P, f = P[:n], f[:n]; n = len(P)
        Nf = cr[f] / (np.linalg.norm(cr[f], axis=1, keepdims=True) + 1e-9)
        shift = h.shift
        hc = h.bone_pos('head') + shift + np.array([0, .01, .085])          # head centre (mesh coords)
        Nf *= np.sign(((P - hc) * Nf).sum(1))[:, None]                       # outward
        crown = hc + np.array([0, .035, .075])
        d0 = P - crown; d = d0 - Nf * (d0 * Nf).sum(1)[:, None]
        g = np.array([0, 0, -1.0]); gp = g - Nf * (Nf @ g)[:, None]
        def nrm(v): return v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-9)
        D = nrm(nrm(d) * (1 - droop) + nrm(gp) * droop)
        ang = rng.normal(0, .22, n)                                          # per-strand deviation around the normal
        D = nrm(D * np.cos(ang)[:, None] + np.cross(Nf, D) * np.sin(ang)[:, None])
        Lh = rng.uniform(*length, n)
        u = np.linspace(0, 1, npts)
        pts = (P - Nf * .0025)[:, None, :] + D[:, None, :] * (Lh[:, None] * u)[:, :, None] \
            + Nf[:, None, :] * (lift * np.sin(np.pi * np.clip(u * .85, 0, 1)))[None, :, None] \
            + rng.normal(0, frizz, (n, npts, 3)) * (u ** 1.5)[None, :, None]
        cv = bpy.data.hair_curves.new(name or (o.name + '_strands'))
        cv.add_curves([npts] * n)
        cv.position_data.foreach_set('vector', pts.astype(np.float32).ravel())
        rad = cv.attributes.get('radius') or cv.attributes.new('radius', 'FLOAT', 'POINT')
        rr = (radius * (1 - .75 * u))[None, :].repeat(n, 0)
        rad.data.foreach_set('value', rr.astype(np.float32).ravel())
        cv.materials.append(hair_material(melanin, redness, gray, rough))
        ob = bpy.data.objects.new(cv.name, cv); bpy.context.scene.collection.objects.link(ob)
        ob.matrix_world = o.matrix_world.copy()
        s.obj = ob; s.c = c; s.shift = shift
        sc = bpy.context.scene
        try: sc.cycles_curves.shape = 'RIBBONS'; sc.cycles_curves.subdivisions = 2
        except Exception: pass

    def update(s):
        if s.obj is None: return
        h = s.c.h; G = h.G[h.b.bidx['head']]
        Gm = Matrix(G.tolist())
        T = Matrix.Translation(Vector(s.shift)); Ti = Matrix.Translation(-Vector(s.shift))
        s.obj.matrix_world = s.c.M @ T @ Gm @ Ti


def attach(c, **kw):
    st = Strands(c, **kw)
    if not hasattr(c, 'strands'): c.strands = []
    c.strands.append(st)
    return st
