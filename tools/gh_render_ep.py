# GitHub runner for an episode folder: python3 tools/gh_render_ep.py PROJECT JOB
# jobs.json: {"spp": N, "pct": 100, "mode": "pieces"|"stills", "jobs": [[[sid, f0, f1], ...], ...]}
import json, os, subprocess, sys, time
P = sys.argv[1]; J = int(sys.argv[2]); cfg = json.load(open(P + '/jobs.json'))
if J >= len(cfg['jobs']): print('no work for job', J); sys.exit(0)
chunks = cfg['jobs'][J]; SPP = str(cfg.get('spp', 20)); PCT = str(cfg.get('pct', 100)); mode = cfg.get('mode', 'pieces')
out = os.path.join(os.environ['GITHUB_WORKSPACE'], 'gh_out'); os.makedirs(out, exist_ok=True)
status = []
for sid, f0, f1 in chunks:
    fr = '/tmp/frames/S%s' % sid; os.makedirs(fr, exist_ok=True); t0 = time.time()
    lp = out + '/log_%s_%05d.txt' % (sid, f0)
    with open(lp, 'w') as log:
        r = subprocess.run(['python3', P + '/render.py', sid, str(f0), str(f1), PCT, SPP, fr], stdout=log, stderr=subprocess.STDOUT)
    lines = [l for l in open(lp, errors='ignore').read().splitlines() if 'EGL' not in l and 'Fra:' not in l]
    open(lp, 'w').write('\n'.join(lines[-80:]) + '\n')
    have = [fr + '/f%05d.png' % k for k in range(f0, f1) if os.path.exists(fr + '/f%05d.png' % k)]
    st = dict(shot=sid, f0=f0, f1=f1, need=f1 - f0, have=len(have), rc=r.returncode, sec=round(time.time() - t0))
    if mode == 'stills':
        for f in have: subprocess.run(['cp', f, out + '/still_%s_%s' % (sid, os.path.basename(f))])
        st['encoded'] = len(have)
    elif len(have) == f1 - f0:
        mp4 = out + '/piece_%s_%05d_%05d.mp4' % (sid, f0, f1)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-start_number', str(f0), '-i', fr + '/f%05d.png',
                        '-frames:v', str(f1 - f0), '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', mp4], check=True)
        st['encoded'] = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                                                     'stream=nb_read_frames', '-of', 'csv=p=0', mp4]).strip())
        subprocess.run(['cp', have[len(have) // 2], out + '/still_%s_%05d.png' % (sid, f0 + len(have) // 2)])
        for f in have: os.remove(f)
    status.append(st); json.dump(status, open(out + '/status_%02d.json' % J, 'w'), indent=1); print(st, flush=True)
sys.exit(1 if [s for s in status if s.get('encoded') != s['need']] else 0)
