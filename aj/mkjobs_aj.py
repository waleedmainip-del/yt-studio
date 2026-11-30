# split the 42 shots into <=48-frame pieces and pack them into 20 runner jobs (largest first, least-loaded job)
import json,sys,math
S=json.load(open('/home/claude/ajff/audio/seq.json')); SEQ=S['seq']; END=S['end']; FPS=30; NJ=20; MX=48
only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2] else None
P=[]
for i,(k,t) in enumerate(SEQ):
    if only and (i+1) not in only: continue
    t1=SEQ[i+1][1] if i+1<len(SEQ) else END; g0=int(round(t*FPS)); g1=int(round(t1*FPS)); n=max(1,math.ceil((g1-g0)/MX))
    for j in range(n): P.append([str(i+1),g0+(g1-g0)*j//n,g0+(g1-g0)*(j+1)//n])
P.sort(key=lambda p:-(p[2]-p[1]+12)); jobs=[[] for _ in range(NJ)]; load=[0]*NJ
for p in P:
    j=min(range(NJ),key=lambda q:load[q]); jobs[j].append(p); load[j]+=p[2]-p[1]+12      # +12 ~ scene build overhead per piece
json.dump({'fps':FPS,'v':int(sys.argv[1]),'jobs':jobs},open('/home/claude/ajw/aj/jobs.json','w'))
print(len(P),'pieces',sum(p[2]-p[1] for p in P),'frames; job load',min(load),'-',max(load))
