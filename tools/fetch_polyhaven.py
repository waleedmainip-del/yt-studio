"""Fetch CC0 Poly Haven textures / HDRIs / models chosen by keyword roles. Writes into out/ (one folder per asset) + index.json."""
import json, os, sys, urllib.request
req = json.load(open(sys.argv[1])); OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'yt-studio-asset-fetch/1.0'}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))
def dl(u, p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300) as r, open(p, 'wb') as f: f.write(r.read())
index = {}
cat = {t: get('https://api.polyhaven.com/assets?t=' + t) for t in ('textures', 'hdris', 'models')}
json.dump({t: {k: dict(name=v.get('name'), categories=v.get('categories'), tags=v.get('tags'), dl=v.get('download_count')) for k, v in c.items()} for t, c in cat.items()},
          open(os.path.join(OUT, 'catalog.json'), 'w'))
def pick(kind, words, avoid=()):
    best = None
    for k, v in cat[kind].items():
        txt = ' '.join([k, v.get('name', '')] + v.get('categories', []) + v.get('tags', [])).lower()
        if any(a in txt for a in avoid): continue
        sc = sum(2 if w in k else 1 for w in words if w in txt)
        if sc == 0: continue
        key = (sc, v.get('download_count', 0))
        if best is None or key > best[0]: best = (key, k)
    return best[1] if best else None
for role, spec in req.items():
    kind = spec['kind']; aid = spec.get('id') if spec.get('id') in cat[kind] else pick(kind, spec.get('words', []), spec.get('avoid', []))
    if not aid or aid not in cat[kind]: print('MISS', role, aid); continue
    files = get('https://api.polyhaven.com/files/' + aid); got = {}
    try:
        if kind == 'textures':
            for m in spec.get('maps', ['Diffuse', 'nor_gl', 'Rough', 'Displacement']):
                if m in files:
                    fm = files[m][spec.get('res', '2k')]; u = (fm.get('jpg') or fm.get('png'))['url']
                    p = os.path.join(OUT, role, m + os.path.splitext(u)[1]); dl(u, p); got[m] = os.path.relpath(p, OUT)
        elif kind == 'hdris':
            u = files['hdri'][spec.get('res', '2k')]['hdr']['url']; p = os.path.join(OUT, role, 'env.hdr'); dl(u, p); got['hdr'] = os.path.relpath(p, OUT)
        else:
            g = files['gltf'][spec.get('res', '1k')]['gltf']; p = os.path.join(OUT, role, os.path.basename(g['url'])); dl(g['url'], p)
            for rel, inc in g.get('include', {}).items(): dl(inc['url'], os.path.join(OUT, role, rel))
            got['gltf'] = os.path.relpath(p, OUT)
    except Exception as e: print('ERR', role, aid, e)
    index[role] = dict(id=aid, kind=kind, files=got); print('OK', role, aid, list(got))
json.dump(index, open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
