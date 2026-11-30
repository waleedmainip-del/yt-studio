# usage: deploy.py <rev> <shots: "all" | "1-15,27,30"> [--push]
import sys,json,re,os,shutil,subprocess
rev=int(sys.argv[1]); spec=sys.argv[2]; push='--push' in sys.argv
SRC='/home/claude/kw'; REPO='/home/claude/yt-studio'; DST=REPO+'/kw'
t=open(SRC+'/shots_kw.py').read(); SEQ=eval(re.search(r'^SEQ=(\[.*\])$',t,re.M).group(1)); END=float(re.search(r'^END=(.*)$',t,re.M).group(1))
N=len(SEQ)
def fr(i): return int(round(SEQ[i][1]*30)), int(round((SEQ[i+1][1] if i+1<N else END)*30))
shots=[]
if spec=='all': shots=list(range(1,N+1))
else:
    for p in spec.split(','):
        if '-' in p: a,b=p.split('-'); shots+=list(range(int(a),int(b)+1))
        else: shots.append(int(p))
HEAVY={}
pieces=[]
for s in shots:
    f0,f1=fr(s-1); w=HEAVY.get(SEQ[s-1][0],1.0); n=max(1,round((f1-f0)*w/float(os.environ.get('KZDIV','70')))); step=(f1-f0)/n
    for k in range(n):
        a=f0+round(k*step); b=f0+round((k+1)*step) if k<n-1 else f1
        pieces.append((w*(b-a)+25,[str(s),a,b]))
pieces.sort(key=lambda x:-x[0]); jobs=[[] for _ in range(20)]; load=[0]*20
for w,p in pieces:
    j=load.index(min(load)); jobs[j].append(p); load[j]+=w
jobs=[sorted(j,key=lambda p:(int(p[0]),p[1])) for j in jobs]
os.makedirs(DST+'/audio',exist_ok=True)
for f in os.listdir(SRC):
    if f.endswith('.py') and f not in ('deploy.py','gen_seq.py','gen_seq_lv.py','film_ipk.py','shots_ipk.py','shots_ipk2.py','shots_ipk3.py','assemble2.py','assemble3.py','collect_ipk.py','collect_kvl.py','qc_sheet.py','qc_cuts.py','sheet.py','sheet2.py','narr3.py','assemble_kc.py'): shutil.copy(SRC+'/'+f,DST+'/'+f)
shutil.copy(SRC+'/audio/words.json',DST+'/audio/words.json')
json.dump(dict(jobs=jobs,rev=rev),open(DST+'/jobs.json','w'))
print('shots',len(shots),'pieces',len(pieces),'frames',sum(p[2]-p[1] for _,p in pieces),'load',[round(x) for x in load])
if push:
    y=REPO+'/.github/workflows/render-kw.yml'; s=open(y).read(); s=re.sub(r'group: kw-render-r\d+','group: kw-render-r%d'%rev,s); open(y,'w').write(s)
    def g(*a): return subprocess.run(['git','-C',REPO]+list(a),capture_output=True,text=True)
    g('checkout','-q','kw-film'); g('add','-A'); r=g('commit','-qm','karachi winter render rev %d (%s)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01PMtkaEhR4C6N6uECgW5gLb'%(rev,spec)); print(r.stdout[-200:],r.stderr[-200:])
    r=g('push','-q','origin','kw-film'); print('push',r.returncode,r.stderr[-300:])
