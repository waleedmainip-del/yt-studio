"""mh_catalog.py PACKS_JSON OUT: download MakeHuman CC0 asset packs, write index.json + thumbnail contact sheets"""
import sys, os, json, zipfile, urllib.request, io, re
from PIL import Image, ImageDraw
packs = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
index = {}
for pk in packs:
    url = 'https://files.makehumancommunity.org/asset_packs/%s/%s_cc0.zip' % (pk, pk)
    z = '/tmp/%s.zip' % pk
    import subprocess
    ok = False
    for host in ('files', 'files2'):
        u = 'https://%s.makehumancommunity.org/asset_packs/%s/%s_cc0.zip' % (host, pk, pk)
        r = subprocess.run(['curl', '-sSL', '--fail', '--retry', '2', '-o', z, u])
        if r.returncode == 0 and os.path.exists(z) and zipfile.is_zipfile(z): ok = True; break
        print('retry', pk, host, r.returncode)
    if not ok: print('ERR', pk); continue
    zf = zipfile.ZipFile(z); names = zf.namelist()
    print(pk, os.path.getsize(z) >> 20, 'MB', len(names), 'files')
    assets = {}
    for n in names:
        if n.endswith(('.mhclo', '.proxy', '.mhskel', '.mhmat')) and not n.endswith('.mhmat'):
            d = os.path.dirname(n); kind = d.split('/')[-2] if '/' in d else ''
            assets.setdefault(d, dict(kind=kind, main=os.path.basename(n), files=[], size=0, lic=''))
    for n in names:
        d = os.path.dirname(n)
        if d in assets:
            assets[d]['files'].append(os.path.basename(n)); assets[d]['size'] += zf.getinfo(n).file_size
    thumbs = []
    for d, a in sorted(assets.items()):
        try:
            txt = zf.read(d + '/' + a['main']).decode('utf8', 'ignore')
            m = re.search(r'license\s+(.+)', txt); a['lic'] = m.group(1).strip() if m else ''
        except Exception: pass
        th = next((f for f in a['files'] if f.endswith('.thumb')), None)
        im = None
        if th:
            try: im = Image.open(io.BytesIO(zf.read(d + '/' + th))).convert('RGB').resize((160, 160))
            except Exception: im = None
        thumbs.append((os.path.basename(d), a['kind'], im))
        index[pk + '/' + d] = dict(kind=a['kind'], name=os.path.basename(d), size=a['size'], lic=a['lic'], n=len(a['files']))
    cols = 8; rows = (len(thumbs) + cols - 1) // cols
    if thumbs:
        W = Image.new('RGB', (cols * 164, rows * 190), (30, 30, 30)); dr = ImageDraw.Draw(W)
        for i, (nm, kind, im) in enumerate(thumbs):
            x, y = (i % cols) * 164, (i // cols) * 190
            if im: W.paste(im, (x + 2, y + 2))
            dr.text((x + 3, y + 164), nm[:24], fill=(255, 255, 120)); dr.text((x + 3, y + 176), kind[:22], fill=(160, 200, 255))
        W.save(os.path.join(out, 'sheet_%s.jpg' % pk), quality=80)
json.dump(index, open(os.path.join(out, 'index.json'), 'w'), indent=0)
print('assets', len(index))
