"""Minimal MakeHuman loader: base mesh + macro targets + proxies (clothes/hair/eyes...) + simple skinning.
Reads only the CC0 data files; no add-on needed."""
import bpy, numpy as np, gzip, json, os, math
from mathutils import Matrix, Vector

DATA = '/home/claude/vid/mh/mpfb2/src/mpfb/data'
ASSETS = '/home/claude/vid/mh/assets'


def to_b(a):
    a = np.asarray(a, dtype=np.float64); o = np.empty_like(a)
    o[..., 0] = a[..., 0] * .1; o[..., 1] = -a[..., 2] * .1; o[..., 2] = a[..., 1] * .1
    return o


class _Base: pass
_base = None


def base():
    global _base
    if _base is not None: return _base
    b = _Base(); V = []; UV = []; faces = []; g = None; joints = {}
    for line in open(DATA + '/3dobjs/base.obj'):
        if line.startswith('v '): V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('vt '): UV.append([float(x) for x in line.split()[1:3]])
        elif line.startswith('g '): g = line.split()[1]
        elif line.startswith('f '):
            vs = []; ts = []
            for tok in line.split()[1:]:
                p = tok.split('/'); vs.append(int(p[0]) - 1); ts.append(int(p[1]) - 1 if len(p) > 1 and p[1] else 0)
            if g.startswith('joint-'): joints.setdefault(g, set()).update(vs)
            else: faces.append((vs, ts, g))
    b.V = np.array(V); b.UV = np.array(UV); b.faces = faces
    b.joints = {k: np.array(sorted(v)) for k, v in joints.items()}
    rig = json.load(open(DATA + '/rigs/standard/rig.game_engine.json'))
    order = []; done = set()
    def visit(n):
        if n in done: return
        p = rig[n]['parent']
        if p: visit(p)
        done.add(n); order.append(n)
    for n in rig: visit(n)
    b.bones = order; b.bidx = {n: i for i, n in enumerate(order)}
    b.parent = [b.bidx.get(rig[n]['parent'], -1) for n in order]
    b.headj = [rig[n]['head'].get('cube_name') for n in order]
    b.tailj = [rig[n]['tail'].get('cube_name') for n in order]
    w = json.load(open(DATA + '/rigs/standard/weights.game_engine.json'))['weights']
    W = np.zeros((len(V), len(order)), dtype=np.float32)
    for n, lst in w.items():
        if n in b.bidx and lst:
            a = np.array(lst); W[a[:, 0].astype(int), b.bidx[n]] = a[:, 1]
    s = W.sum(1, keepdims=True); s[s == 0] = 1; b.W = W / s
    _base = b
    return b


_tcache = {}


def target(rel):
    if rel in _tcache: return _tcache[rel]
    p = DATA + '/targets/' + rel + '.target.gz'
    if not os.path.exists(p): _tcache[rel] = None; return None
    idx = []; off = []
    for line in gzip.open(p, 'rt'):
        t = line.split()
        if len(t) == 4 and not line.startswith('#'):
            idx.append(int(t[0])); off.append((float(t[1]), float(t[2]), float(t[3])))
    _tcache[rel] = (np.array(idx, dtype=np.int64), np.array(off, dtype=np.float64).reshape(-1, 3)) if idx else None; return _tcache[rel]


def _parts(v, names, brk):
    """piecewise weights: names list, brk breakpoints same length"""
    out = {}
    for i in range(len(names) - 1):
        lo, hi = brk[i], brk[i + 1]
        if (lo <= v <= hi):
            t = (v - lo) / (hi - lo); out[names[i]] = out.get(names[i], 0) + (1 - t); out[names[i + 1]] = out.get(names[i + 1], 0) + t
            break
    return {k: x for k, x in out.items() if x > 1e-4}


def macro_targets(gender, age, muscle, weight, height, prop, race):
    G = {k: v for k, v in (('female', 1 - gender), ('male', gender)) if v > 1e-4}
    A = _parts(age, ['baby', 'child', 'young', 'old'], [0, .1875, .5, 1.0])
    M = _parts(muscle, ['minmuscle', 'averagemuscle', 'maxmuscle'], [0, .5, 1])
    Wt = _parts(weight, ['minweight', 'averageweight', 'maxweight'], [0, .5, 1])
    H = {'minheight': max(0, 1 - height / .5)} if height < .5 else {'maxheight': (height - .5) / .5}
    Pp = {'uncommonproportions': max(0, 1 - prop / .5)} if prop < .5 else {'idealproportions': (prop - .5) / .5}
    out = []
    for g, gw in G.items():
        for a, aw in A.items():
            for rn, rw in zip(('african', 'asian', 'caucasian'), race):
                if rw > 1e-4: out.append(('macrodetails/%s-%s-%s' % (rn, g, a), rw * gw * aw))
            for m, mw in M.items():
                for w, ww in Wt.items():
                    out.append(('macrodetails/universal-%s-%s-%s-%s' % (g, a, m, w), gw * aw * mw * ww))
                    for h, hw in H.items():
                        if hw > 1e-4: out.append(('macrodetails/height/%s-%s-%s-%s-%s' % (g, a, m, w, h), gw * aw * mw * ww * hw))
                    for p_, pw in Pp.items():
                        if pw > 1e-4: out.append(('macrodetails/proportions/%s-%s-%s-%s-%s' % (g, a, m, w, p_), gw * aw * mw * ww * pw))
    return out


_pcache = {}


def parse_mhclo(path):
    if path in _pcache: return _pcache[path]
    d = dict(scale={}, delete=set(), dir=os.path.dirname(path)); vi = []; wt = []; of = []
    mode = None
    for line in open(path, errors='ignore'):
        t = line.split()
        if not t or t[0].startswith('#'): continue
        if t[0] == 'verts': mode = 'verts'; continue
        if t[0] == 'delete_verts': mode = 'del'; continue
        if t[0] in ('obj_file', 'material', 'name'): d[t[0]] = t[1]; continue
        if t[0] in ('x_scale', 'y_scale', 'z_scale'): d['scale'][t[0][0]] = (int(t[1]), int(t[2]), float(t[3])); continue
        if mode == 'verts' and not t[0].lstrip('-').replace('.', '').isdigit():
            continue
        if mode == 'verts':
            try:
                if len(t) == 1: v = int(t[0]); vi.append((v, v, v)); wt.append((1., 0., 0.)); of.append((0., 0., 0.))
                elif len(t) >= 9:
                    vi.append((int(t[0]), int(t[1]), int(t[2]))); wt.append((float(t[3]), float(t[4]), float(t[5]))); of.append((float(t[6]), float(t[7]), float(t[8])))
                else: mode = None
            except ValueError: mode = None
        elif mode == 'del':
            try:
                i = 0
                while i < len(t):
                    if i + 2 < len(t) and t[i + 1] == '-': d['delete'].update(range(int(t[i]), int(t[i + 2]) + 1)); i += 3
                    else: d['delete'].add(int(t[i])); i += 1
            except ValueError: mode = None
    d['vi'] = np.array(vi); d['wt'] = np.array(wt); d['of'] = np.array(of)
    # obj
    V = []; UV = []; F = []; FT = []
    for line in open(os.path.join(d['dir'], d['obj_file']), errors='ignore'):
        if line.startswith('v '): V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('vt '): UV.append([float(x) for x in line.split()[1:3]])
        elif line.startswith('f '):
            vs = []; ts = []
            for tok in line.split()[1:]:
                p = tok.split('/'); vs.append(int(p[0]) - 1); ts.append(int(p[1]) - 1 if len(p) > 1 and p[1] else 0)
            F.append(vs); FT.append(ts)
    d['UV'] = np.array(UV) if UV else np.zeros((1, 2)); d['F'] = F; d['FT'] = FT; d['nv'] = len(V)
    mm = {}
    mp = os.path.join(d['dir'], d.get('material', ''))
    if os.path.isfile(mp):
        for line in open(mp, errors='ignore'):
            t = line.split()
            if len(t) >= 2 and t[0] in ('diffuseTexture', 'normalmapTexture', 'transparent', 'diffuseColor'): mm[t[0]] = t[1:] if t[0] == 'diffuseColor' else t[1]
    d['mat'] = mm
    _pcache[path] = d; return d


def rot_between(a, b):
    a = Vector(a).normalized(); b = Vector(b).normalized()
    return np.array(a.rotation_difference(b).to_matrix())


def axis_rot(axis, deg):
    return np.array(Matrix.Rotation(math.radians(deg), 3, Vector(axis).normalized()))


AX = dict(rx=(1, 0, 0), ry=(0, 1, 0), rz=(0, 0, 1))


class Human:
    def __init__(s, gender=1.0, age=.5, muscle=.5, weight=.5, height=.5, prop=.6, race=(0, 0, 1), extra=(), expr=()):
        b = base(); s.b = b
        V = b.V.copy()
        rn = ('african', 'asian', 'caucasian')[int(np.argmax(race))]
        tl = macro_targets(gender, age, muscle, weight, height, prop, race) + list(extra) + [('expression/units/%s/%s' % (rn, n), w) for n, w in expr]
        for rel, w in tl:
            t = target(rel)
            if t is None: continue
            V[t[0]] += t[1] * w
        s.Vm = V; s.V = to_b(V); s.Vm0 = V.copy(); s.race_name = rn
        s.head = np.array([s.V[b.joints[j]].mean(0) if j in b.joints else np.zeros(3) for j in b.headj])
        s.tail = np.array([s.V[b.joints[j]].mean(0) if j in b.joints else np.zeros(3) for j in b.tailj])
        s.proxies = []; s.delete = set(); s.G = None
        s.pose({})

    def joint(s, name): return s.V[s.b.joints[name]].mean(0)

    def add(s, path, kind='clothes', **opt):
        d = parse_mhclo(path); Vm = s.Vm
        sc = []
        for ax, i in (('x', 0), ('y', 1), ('z', 2)):
            if ax in d['scale']:
                a, b_, den = d['scale'][ax]; sc.append(abs(Vm[a, i] - Vm[b_, i]) / den)
            else: sc.append(1.0)
        P = (Vm[d['vi']] * d['wt'][:, :, None]).sum(1) + d['of'] * np.array(sc)
        Wp = (s.b.W[d['vi']] * d['wt'][:, :, None].astype(np.float32)).sum(1)
        Wp = np.clip(Wp, 0, None); Wp /= np.maximum(Wp.sum(1, keepdims=True), 1e-8)
        n = min(len(P), d['nv'])
        s.proxies.append(dict(d=d, V=to_b(P), W=Wp, kind=kind, opt=opt, sc=np.array(sc)))
        if kind == 'clothes': s.delete |= d['delete']
        return s

    def auto_mask(s, out=.032, inn=.016, skip=('glasses', 'hat', 'fedora', 'cloche')):
        """hide body faces that lie just under a garment (or poke through it) so skin never shows through cloth.
        Only faces whose every vertex is covered go, so necklines, cuffs and hems keep their skin."""
        from mathutils.bvhtree import BVHTree
        b = s.b; faces = [tuple(vs) for vs, ts, g in b.faces if g == 'body']
        V = s.V.astype(np.float64); N = np.zeros_like(V)
        for vs in faces:
            q = V[list(vs)]
            n = np.cross(q[2] - q[0], q[3] - q[1]) if len(vs) == 4 else np.cross(q[1] - q[0], q[2] - q[0])
            N[list(vs)] += n
        used = sorted({v for vs in faces for v in vs})
        N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
        cen = V[used].mean(0)
        if ((V[used] - cen) * N[used]).sum() < 0: N = -N
        trees = []
        for pr in s.proxies:
            d = pr['d']; nm = (d.get('name', '') + ' ' + os.path.basename(d['dir'])).lower()
            if pr['kind'] != 'clothes' or any(k in nm for k in skip): continue
            trees.append(BVHTree.FromPolygons(pr['V'][:d['nv']].tolist(), [list(f) for f in d['F']]))
        if not trees: return s
        cov = set()
        for v in used:
            o = Vector(V[v]); n = Vector(N[v])
            for tr in trees:
                if tr.ray_cast(o - n * .0005, n, out)[0] is not None or tr.ray_cast(o + n * .0005, -n, inn)[0] is not None: cov.add(v); break
        s.hide = {vs for vs in faces if all(v in cov for v in vs)}
        # hair under a hat: whatever the hat covers is not there (no tufts through the crown)
        hats = [pr for pr in s.proxies if pr['kind'] == 'clothes' and pr['opt'].get('tint') == 'hat']
        if hats:
            ht = [BVHTree.FromPolygons(hp['V'][:hp['d']['nv']].tolist(), [list(f) for f in hp['d']['F']]) for hp in hats]
            hc = Vector(np.mean([hp['V'][:hp['d']['nv']].mean(0) for hp in hats], axis=0)) - Vector((0, 0, .06))
            for pr in s.proxies:
                if pr['kind'] != 'hair': continue
                d = pr['d']; Pv = pr['V'][:d['nv']]; cv = set()
                for i in range(len(Pv)):
                    o = Vector(Pv[i].tolist()); dv = o - hc
                    if dv.length < 1e-6: continue
                    dv.normalize()
                    if any(tr.ray_cast(o, dv, .09)[0] is not None or tr.ray_cast(o, -dv, .035)[0] is not None for tr in ht): cv.add(i)
                pr['hide_faces'] = {k for k, f in enumerate(d['F']) if any(v in cv for v in f)}
        # a top worn over a bottom: drop the faces of the bottom that sit under the top (waistbands never poke through hems)
        tops = [pr for pr in s.proxies if pr['kind'] == 'clothes' and pr['opt'].get('tint') == 'top']
        for pr in s.proxies:
            if pr['kind'] != 'clothes' or pr['opt'].get('tint') != 'bottom' or not tops: continue
            d = pr['d']; Pv = pr['V'][:d['nv']].astype(np.float64); Nn = np.zeros_like(Pv)
            for f in d['F']:
                q = Pv[list(f)]
                n = np.cross(q[2] - q[0], q[3] - q[1]) if len(f) == 4 else np.cross(q[1] - q[0], q[2] - q[0])
                Nn[list(f)] += n
            Nn /= np.maximum(np.linalg.norm(Nn, axis=1, keepdims=True), 1e-12)
            if ((Pv - Pv.mean(0)) * Nn).sum() < 0: Nn = -Nn
            # the waistband sits inside the top: pull everything above the top's hem in by 2 cm
            hem = min(float(tp['V'][:tp['d']['nv']][np.abs(tp['V'][:tp['d']['nv']][:, 0]) < .2][:, 2].min()) for tp in tops)
            up = Pv[:, 2] > hem - .012
            if up.any():
                Pv[up] -= Nn[up] * .02
                Vn = np.array(pr['V'], dtype=np.float64, copy=True); Vn[:d['nv']] = Pv; pr['V'] = Vn.astype(pr['V'].dtype)
            tt = [BVHTree.FromPolygons(tp['V'][:tp['d']['nv']].tolist(), [list(f) for f in tp['d']['F']]) for tp in tops]
            cv = set()
            for i in range(len(Pv)):
                o = Vector(Pv[i]); n = Vector(Nn[i])
                if any(tr.ray_cast(o - n * .0005, n, .05)[0] is not None or tr.ray_cast(o + n * .0005, -n, .02)[0] is not None for tr in tt): cv.add(i)
            pr['hide_faces'] = {k for k, f in enumerate(d['F']) if all(v in cv for v in f)}
        return s

    # ---- posing: dict bone -> list of ops; ops: ('aim',(x,y,z)) ('rx'|'ry'|'rz',deg) ('axis',(x,y,z),deg) ('curl',deg)
    def pose(s, spec):
        b = s.b; nb = len(b.bones); G = np.zeros((nb, 4, 4)); G[:] = np.eye(4)
        for i, n in enumerate(b.bones):
            p = b.parent[i]; Gp = G[p] if p >= 0 else np.eye(4)
            ops = spec.get(n, [])
            if not ops: G[i] = Gp; continue
            hp = Gp[:3, :3] @ s.head[i] + Gp[:3, 3]
            Rw = np.eye(3)
            for op in ops:
                d_cur = Rw @ (Gp[:3, :3] @ (s.tail[i] - s.head[i]))
                if op[0] == 'aim': Rw = rot_between(d_cur, op[1]) @ Rw
                elif op[0] in AX: Rw = axis_rot(AX[op[0]], op[1]) @ Rw
                elif op[0] == 'axis': Rw = axis_rot(op[1], op[2]) @ Rw
                elif op[0] == 'curl':
                    side = n[-1]; h = b.bidx['hand_' + side]
                    I = s.head[b.bidx['index_01_' + side]] - s.head[h]; Pk = s.head[b.bidx['pinky_01_' + side]] - s.head[h]
                    nrm = np.cross(I, Pk); nrm /= np.linalg.norm(nrm)
                    if nrm[2] > 0: nrm = -nrm
                    nw = Gp[:3, :3] @ nrm
                    ax = np.cross(d_cur, nw)
                    if np.linalg.norm(ax) > 1e-6: Rw = axis_rot(ax, op[1]) @ Rw
                elif op[0] == 'twist':
                    Rw = axis_rot(d_cur, op[1]) @ Rw
            M = np.eye(4); M[:3, :3] = Rw; M[:3, 3] = hp - Rw @ hp
            for op in ops:
                if op[0] == 'move': M[:3, 3] += np.asarray(op[1], float)
            G[i] = M @ Gp
        s.G = G
        return s

    def skin(s, V, W):
        out = np.zeros_like(V)
        for i in range(len(s.b.bones)):
            w = W[:, i]
            nz = w > 1e-6
            if not nz.any(): continue
            out[nz] += w[nz, None] * (V[nz] @ s.G[i][:3, :3].T + s.G[i][:3, 3])
        return out

    def set_expr(s, ex):
        """ex: dict unit-name -> weight (applied on top of the expression-free base)"""
        V = s.Vm0.copy()
        for n, w in ex.items():
            if abs(w) < 1e-4: continue
            t = target('expression/units/%s/%s' % (s.race_name, n))
            if t is not None: V[t[0]] += t[1] * w
        s.Vm = V; s.Vcur = to_b(V)
        for p in s.proxies:
            if p['kind'] in ('brows', 'lashes', 'teeth'):
                d = p['d']; P = (V[d['vi']] * d['wt'][:, :, None]).sum(1) + d['of'] * p['sc']
                p['Vcur'] = to_b(P)

    def update(s):
        """re-skin current expression + pose into the meshes made by build()"""
        V = getattr(s, 'Vcur', s.V)
        Vp = s.skin(V, s.b.W)
        if getattr(s, 'post', None) is not None: Vp = s.post(s, Vp)
        co = (Vp[s.used] + s.shift).astype(np.float32).ravel()
        s.body_obj.data.vertices.foreach_set('co', co); s.body_obj.data.update()
        for p, o in zip(s.proxies, s.objs[1:]):
            pv = s.skin(p.get('Vcur', p['V']), p['W'])
            if getattr(s, 'post', None) is not None: pv = s.post(s, pv, p['W'])
            pv = pv[:p['d']['nv']]
            o.data.vertices.foreach_set('co', (pv + s.shift).astype(np.float32).ravel()); o.data.update()

    def zmin_posed(s):
        z = s.skin(s.V, s.b.W)[:13380, 2].min()
        for p in s.proxies:
            if p['kind'] == 'clothes': z = min(z, s.skin(p['V'], p['W'])[:, 2].min())
        return float(z)

    def to_char(s, M, pw):
        t = np.array(M.inverted() @ Vector(pw)); t[2] += s.zmin_posed(); return t

    def to_world(s, M, pc):
        p = np.array(pc, float).copy(); p[2] -= s.zmin_posed(); return M @ Vector(p)

    def bone_pos(s, name, tail=False):
        i = s.b.bidx[name]; p = s.tail[i] if tail else s.head[i]
        return s.G[i][:3, :3] @ p + s.G[i][:3, 3]

    def build(s, name, M=Matrix(), skin_tex=None, tints=None, subsurf=1, ground=True, shift=None, skin_rough=None):
        """returns list of objects. tints: dict kind/name -> dict(h,s,v,mul)"""
        b = s.b; tints = tints or {}
        Vp = s.skin(s.V, b.W)
        prox = [(p, s.skin(p['V'], p['W'])) for p in s.proxies]
        zmin = min([Vp[:13380, 2].min()] + [pv[:, 2].min() for p, pv in prox if p['kind'] == 'clothes'])
        shift = np.array([0, 0, -zmin if ground else 0]) if shift is None else np.asarray(shift, float); s.shift = shift
        objs = []
        # body
        hide = getattr(s, 'hide', ())
        keep = [(vs, ts) for vs, ts, g in b.faces if g == 'body' and not any(v in s.delete for v in vs) and tuple(vs) not in hide]
        used = sorted({v for vs, ts in keep for v in vs}); remap = {v: i for i, v in enumerate(used)}; s.used = np.array(used)
        me = bpy.data.meshes.new(name + '_body')
        me.from_pydata((Vp[used] + shift).tolist(), [], [[remap[v] for v in vs] for vs, ts in keep]); me.update()
        uvl = me.uv_layers.new(name='UVMap')
        uv = np.array([b.UV[t] for vs, ts in keep for t in ts], dtype=np.float32)
        uvl.data.foreach_set('uv', uv.ravel())
        me.shade_smooth()
        o = bpy.data.objects.new(name + '_body', me); bpy.context.scene.collection.objects.link(o)
        me.materials.append(skin_material(skin_tex, tints.get('skin'), skin_rough))
        if subsurf:
            md = o.modifiers.new('ss', 'SUBSURF'); md.levels = 0; md.render_levels = subsurf
        o.matrix_world = M; objs.append(o); s.body_obj = o
        for p, pv in prox:
            d = p['d']; n = min(len(pv), d['nv'])
            me = bpy.data.meshes.new(name + '_' + d.get('name', 'px'))
            hf = p.get('hide_faces') or ()
            Fk = [f for k, f in enumerate(d['F']) if k not in hf]; FTk = [f for k, f in enumerate(d['FT']) if k not in hf]
            me.from_pydata((pv[:d['nv']] + shift).tolist(), [], Fk); me.update()
            uvl = me.uv_layers.new(name='UVMap')
            uv = np.array([d['UV'][t] for ts in FTk for t in ts], dtype=np.float32)
            uvl.data.foreach_set('uv', uv.ravel())
            me.shade_smooth()
            o = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(o)
            me.materials.append(proxy_material(p, tints.get(p['opt'].get('tint', p['kind']))))
            if subsurf and p['kind'] == 'clothes':
                md = o.modifiers.new('ss', 'SUBSURF'); md.levels = 0; md.render_levels = subsurf
            o.matrix_world = M; objs.append(o)
        s.objs = objs
        return objs


# ---------------------------------------------------------------- materials
_mc = {}


def _img(path, noncolor=False):
    im = bpy.data.images.load(path, check_existing=True)
    if noncolor: im.colorspace_settings.name = 'Non-Color'
    return im


def _tint_nodes(nt, col_out, tint):
    if not tint: return col_out
    N = nt.nodes; L = nt.links
    hs = N.new('ShaderNodeHueSaturation')
    hs.inputs['Hue'].default_value = .5 + tint.get('h', 0); hs.inputs['Saturation'].default_value = tint.get('s', 1); hs.inputs['Value'].default_value = tint.get('v', 1)
    L.new(col_out, hs.inputs['Color']); out = hs.outputs['Color']
    if 'mix' in tint:
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'
        ids = {s_.identifier: s_ for s_ in mx.inputs}
        ids['Factor_Float'].default_value = tint.get('mixf', .7); ids['B_Color'].default_value = tuple(tint['mix']) + (1,)
        L.new(out, ids['A_Color']); out = next(o for o in mx.outputs if o.identifier == 'Result_Color')
    if 'mul' in tint:
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        ids = {s_.identifier: s_ for s_ in mx.inputs}
        ids['Factor_Float'].default_value = tint.get('mulf', 1.0); ids['B_Color'].default_value = tuple(tint['mul']) + (1,)
        L.new(out, ids['A_Color']); out = next(o for o in mx.outputs if o.identifier == 'Result_Color')
    return out


PORE_SCALE = 900.0


def skin_material(tex, tint=None, rough=None):
    key = ('skin', tex, json.dumps(tint, sort_keys=True), rough)
    if key in _mc: return _mc[key]
    m = bpy.data.materials.new('skin'); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    t = N.new('ShaderNodeTexImage'); t.image = _img(tex)
    c = _tint_nodes(nt, t.outputs['Color'], tint)
    L.new(c, bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = rough or .46; bs.inputs['Specular IOR Level'].default_value = .4 if not rough else .45
    bs.inputs['Subsurface Weight'].default_value = .18; bs.inputs['Subsurface Radius'].default_value = (1.0, .35, .2); bs.inputs['Subsurface Scale'].default_value = .012
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .12; bp.inputs['Distance'].default_value = .002
    L.new(t.outputs['Color'], bp.inputs['Height'])
    # micro detail: pores (voronoi) + fine noise, and patchy roughness so skin is not plastic
    tc = N.new('ShaderNodeTexCoord')
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = PORE_SCALE; vo.inputs['Randomness'].default_value = .9
    L.new(tc.outputs['UV'], vo.inputs['Vector'])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = PORE_SCALE * 2.6; nz.inputs['Detail'].default_value = 6
    L.new(tc.outputs['UV'], nz.inputs['Vector'])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'FLOAT'; mx.inputs['Factor'].default_value = .45
    L.new(vo.outputs['Distance'], mx.inputs['A']); L.new(nz.outputs['Fac'], mx.inputs['B'])
    bp2 = N.new('ShaderNodeBump'); bp2.inputs['Strength'].default_value = .22; bp2.inputs['Distance'].default_value = .00035
    L.new(mx.outputs['Result'], bp2.inputs['Height']); L.new(bp.outputs['Normal'], bp2.inputs['Normal']); L.new(bp2.outputs['Normal'], bs.inputs['Normal'])
    rn = N.new('ShaderNodeTexNoise'); rn.inputs['Scale'].default_value = 90; rn.inputs['Detail'].default_value = 3; L.new(tc.outputs['UV'], rn.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); r0 = rough or .46
    mr.inputs['To Min'].default_value = r0 - .08; mr.inputs['To Max'].default_value = r0 + .07
    L.new(rn.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], bs.inputs['Roughness'])
    _mc[key] = m; return m


def proxy_material(p, tint=None):
    d = p['d']; mm = d['mat']; kind = p['kind']; opt = p['opt']
    tex = opt.get('tex') or (os.path.join(d['dir'], mm['diffuseTexture']) if 'diffuseTexture' in mm else None)
    key = (kind, tex, json.dumps(tint, sort_keys=True), d.get('name'), opt.get('rough'))
    if key in _mc: return _mc[key]
    m = bpy.data.materials.new(kind + '_' + d.get('name', 'px')); nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    if tex and os.path.isfile(tex):
        t = N.new('ShaderNodeTexImage'); t.image = _img(tex)
        c = _tint_nodes(nt, t.outputs['Color'], tint)
        L.new(c, bs.inputs['Base Color'])
        if mm.get('transparent', 'False') == 'True' or kind in ('hair', 'eyes', 'brows', 'lashes') or 'glasses' in d['dir']:
            if kind == 'hair':
                # soften card edges a little less harshly
                mt = N.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; mt.inputs[1].default_value = 1.6; mt.use_clamp = True
                L.new(t.outputs['Alpha'], mt.inputs[0]); L.new(mt.outputs[0], bs.inputs['Alpha'])
            elif 'glasses' in d['dir']:
                # frame only: the tinted lens goes fully clear
                mt = N.new('ShaderNodeMath'); mt.operation = 'GREATER_THAN'; mt.inputs[1].default_value = .97
                L.new(t.outputs['Alpha'], mt.inputs[0]); L.new(mt.outputs[0], bs.inputs['Alpha'])
            else:
                L.new(t.outputs['Alpha'], bs.inputs['Alpha'])
    elif 'diffuseColor' in mm:
        bs.inputs['Base Color'].default_value = tuple(float(x) for x in mm['diffuseColor']) + (1,)
    nm = mm.get('normalmapTexture')
    if nm and os.path.isfile(os.path.join(d['dir'], nm)) and kind == 'clothes':
        tn = N.new('ShaderNodeTexImage'); tn.image = _img(os.path.join(d['dir'], nm), True)
        nmn = N.new('ShaderNodeNormalMap'); nmn.inputs['Strength'].default_value = 1.0
        L.new(tn.outputs['Color'], nmn.inputs['Color']); L.new(nmn.outputs['Normal'], bs.inputs['Normal'])
    R = dict(clothes=.75, hair=.42, eyes=.05, brows=.6, lashes=.6, teeth=.25, tongue=.35).get(kind, .6)
    bs.inputs['Roughness'].default_value = opt.get('rough', R)
    if kind == 'eyes': bs.inputs['Coat Weight'].default_value = 1.0; bs.inputs['Coat Roughness'].default_value = .03; bs.inputs['Specular IOR Level'].default_value = .8
    if kind == 'hair': bs.inputs['Sheen Weight'].default_value = .3; bs.inputs['Specular IOR Level'].default_value = .35
    if kind == 'clothes':
        bs.inputs['Sheen Weight'].default_value = .25; bs.inputs['Sheen Roughness'].default_value = .5
        # folds + weave so fabric is not a smooth shell
        tc = N.new('ShaderNodeTexCoord')
        wv = N.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.bands_direction = 'DIAGONAL'
        wv.inputs['Scale'].default_value = 9; wv.inputs['Distortion'].default_value = 9; wv.inputs['Detail'].default_value = 3; wv.inputs['Detail Scale'].default_value = 1.5
        L.new(tc.outputs['UV'], wv.inputs['Vector'])
        we = N.new('ShaderNodeTexNoise'); we.inputs['Scale'].default_value = 2400; we.inputs['Detail'].default_value = 2; L.new(tc.outputs['UV'], we.inputs['Vector'])
        b1 = N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value = .35; b1.inputs['Distance'].default_value = .006
        L.new(wv.outputs['Fac'], b1.inputs['Height'])
        if bs.inputs['Normal'].is_linked:
            L.new(bs.inputs['Normal'].links[0].from_socket, b1.inputs['Normal'])
        b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .12; b2.inputs['Distance'].default_value = .0005
        L.new(we.outputs['Fac'], b2.inputs['Height']); L.new(b1.outputs['Normal'], b2.inputs['Normal']); L.new(b2.outputs['Normal'], bs.inputs['Normal'])
    if kind == 'hair':
        bs.inputs['Roughness'].default_value = opt.get('rough', .55); bs.inputs['Specular IOR Level'].default_value = .22; bs.inputs['Sheen Weight'].default_value = .12
    _mc[key] = m; return m


# ---------------------------------------------------------------- asset shortcuts
def A(*p): return os.path.join(ASSETS, *p)


def clothes(n): return A('clothes', n, n + '.mhclo')
def hair(n): return A('hair', n, n + '.mhclo')


def dress(h, outfit=None, shoes=None, hairstyle=None, eye='brown', brow='eyebrow001', lash='eyelashes01', hat=None, outfit_tex=None, wet=False, face=True, extra=()):
    wr = dict(rough=.32) if wet else {}
    if face:
        h.add(A('eyes', 'high-poly', 'high-poly.mhclo'), 'eyes', tex=A('eyes', 'materials', eye + '_eye.png'))
        h.add(A('eyebrows', brow, brow + '.mhclo'), 'brows', tint='brows')
        h.add(A('eyelashes', lash, lash + '.mhclo'), 'lashes')
    h.add(A('teeth', 'teeth_base', 'teeth_base.mhclo'), 'teeth')
    if outfit: h.add(clothes(outfit), 'clothes', tint='outfit', **({'tex': outfit_tex} if outfit_tex else {}), **wr)
    if shoes: h.add(clothes(shoes), 'clothes', tint='shoes', **wr)
    if hairstyle: h.add(hair(hairstyle), 'hair', tint='hair', **(dict(rough=.22) if wet else {}))
    if hat: h.add(clothes(hat), 'clothes', tint='hat')
    for it in extra:
        nm, key = (it, it) if isinstance(it, str) else it
        h.add(clothes(nm), 'clothes', tint=key, **wr)
    return h


def relaxed(side_var=0.0, curl=22):
    """natural standing arms; returns pose spec"""
    sp = {}
    for sd, sg in (('l', 1), ('r', -1)):
        sp['upperarm_' + sd] = [('aim', (sg * (.17 + side_var), .04, -1))]
        sp['lowerarm_' + sd] = [('aim', (sg * .1, -.2, -1))]
        for f in ('index', 'middle', 'ring', 'pinky'):
            for k, c in ((1, curl), (2, curl * 1.1), (3, curl * .6)):
                sp['%s_%02d_%s' % (f, k, sd)] = [('curl', c)]
        sp['thumb_02_' + sd] = [('curl', 8)]
    return sp
