# GitHub runner: QC stills + collision report for a list of (shot, "t1,t2,..")
import json, os, subprocess, sys
J=int(sys.argv[1]); _SJ=json.load(open('ouii/stills.json')); EXTRA=_SJ.get('env',{})
os.makedirs(os.path.join(os.environ['GITHUB_WORKSPACE'],'gh_out'),exist_ok=True)
if J>=len(_SJ['jobs']): sys.exit(0)
items=_SJ['jobs'][J]
RF='/home/claude/ouii'; out=os.path.join(os.environ['GITHUB_WORKSPACE'],'gh_out'); os.makedirs(out,exist_ok=True); os.makedirs(RF+'/stills',exist_ok=True)
pct=EXTRA.get('QPCT',os.environ.get('QPCT','40'))
for shot,ts in items:
    for mode in (('still','collide') if EXTRA.get('COLLIDE','1')=='1' else ('still',)):
        lp=out+'/log_%s_%s.txt'%(shot,mode)
        with open(lp,'w') as log:
            subprocess.run(['xvfb-run','-a','blender','-b','-P',RF+'/film_ou.py','--',str(shot),pct,str(EXTRA.get('QS','3')),mode,ts],stdout=log,stderr=subprocess.STDOUT,env=dict(os.environ,FPS='30',**EXTRA))
        L=open(lp,errors='ignore').read().splitlines(); open(lp,'w').write('\n'.join([l for l in L if 'Error' in l or 'error' in l or 'Traceback' in l or 'line ' in l or 'COLLIDE' in l or 'STILL' in l or 'Exception' in l][-40:])+'\n')
for f in os.listdir(RF+'/stills'):
    os.replace(RF+'/stills/'+f, out+'/'+f)
