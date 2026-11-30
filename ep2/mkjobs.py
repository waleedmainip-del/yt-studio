"""python3 mkjobs.py PROJECT_DIR NJOBS [CHUNK] [shot list]  -> PROJECT_DIR/jobs.json (frames on the final clock)"""
import json, re, sys
P = sys.argv[1]; NJ = int(sys.argv[2]); CH = int(sys.argv[3]) if len(sys.argv) > 3 else 14
only = sys.argv[4].split(',') if len(sys.argv) > 4 else None
s = open(P + '/shots.py').read()
shots = []
for m in re.finditer(r"@shot\('(\w+)', ([0-9.]+), ([0-9.]+)", s):
    sid, a, b = m.group(1), float(m.group(2)), float(m.group(3))
    if only and sid not in only: continue
    shots.append((sid, int(round(a * 30)), int(round(b * 30))))
chunks = []
for sid, a, b in shots:
    n = b - a; k = max(1, -(-n // CH)); step = -(-n // k)
    for i in range(a, b, step): chunks.append([sid, i, min(b, i + step)])
jobs = [[] for _ in range(NJ)]; load = [0] * NJ
for c in sorted(chunks, key=lambda c: -(c[2] - c[1])):
    j = load.index(min(load)); jobs[j].append(c); load[j] += c[2] - c[1] + 3
jobs = [sorted(j, key=lambda c: (c[0], c[1])) for j in jobs if j]
json.dump(dict(spp=18, pct=100, mode='pieces', jobs=jobs), open(P + '/jobs.json', 'w'))
print(len(chunks), 'chunks', len(jobs), 'jobs, max frames/job', max(load), 'total frames', sum(c[2] - c[1] for c in chunks))
