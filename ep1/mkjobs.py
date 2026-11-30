import json, re, sys
s=open('/home/claude/horror/shots.py').read()
only = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else None
NJ = int(sys.argv[1]) if len(sys.argv) > 1 else 30
shots=[]
for m in re.finditer(r"@shot\('(\d+)', ([0-9.]+), ([0-9.]+)", s):
    sid,t0,t1=m.group(1),float(m.group(2)),float(m.group(3))
    if only and sid not in only: continue
    shots.append((sid,int(round(t0*30)),int(round(t1*30))))
chunks=[]
for sid,a,b in shots:
    n=b-a; import os; CH=int(os.environ.get('CH','20')); k=max(1,-(-n//CH)); step=-(-n//k)
    for i in range(a,b,step): chunks.append([sid,i,min(b,i+step)])
jobs=[[] for _ in range(NJ)]; load=[0]*NJ
for c in sorted(chunks, key=lambda c: -(c[2]-c[1])):
    j=load.index(min(load)); jobs[j].append(c); load[j]+=c[2]-c[1]+4
jobs=[sorted(j, key=lambda c:(c[0],c[1])) for j in jobs if j]
json.dump(dict(spp=20, jobs=jobs), open('/home/claude/yt-studio/horror/jobs.json','w'), indent=0)
print(len(chunks),'chunks in',len(jobs),'jobs; max load',max(load))
