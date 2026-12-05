"""mh_fetch.py SEL_JSON PART OUT: extract chosen asset folders from MakeHuman CC0 packs into OUT/<kind>/<asset>/"""
import sys, os, json, zipfile, subprocess
sel = json.load(open(sys.argv[1]))[sys.argv[2]]; out = sys.argv[3]
for pk, names in sel.items():
    z = '/tmp/%s.zip' % pk; ok = False
    for host in ('files', 'files2'):
        u = 'https://%s.makehumancommunity.org/asset_packs/%s/%s_cc0.zip' % (host, pk, pk)
        r = subprocess.run(['curl', '-sSL', '--fail', '--retry', '2', '-o', z, u])
        if r.returncode == 0 and zipfile.is_zipfile(z): ok = True; break
    if not ok: print('ERR', pk); continue
    zf = zipfile.ZipFile(z)
    for n in zf.namelist():
        parts = n.split('/')
        if len(parts) < 3 or n.endswith('/'): continue
        kind, asset = parts[-3], parts[-2]
        if asset in names:
            d = os.path.join(out, kind, asset); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, parts[-1]), 'wb').write(zf.read(n))
    print(pk, 'ok')
for root, ds, fs in os.walk(out):
    for f in fs:
        if f.endswith('.thumb'): os.remove(os.path.join(root, f))
