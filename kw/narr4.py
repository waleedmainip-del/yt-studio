# usage: narr.py <audio_dir>  (hook_raw.mp3 hook_words.json story_raw.mp3 story_words.json)
# Josh spec: loudnorm -16 LUFS / -1.5 dBTP mono 44.1k; silences >0.32 s (-38 dB) shortened to 0.22 s; pitch x1.30, pace x1.12.
import subprocess,json,numpy as np,wave,sys,os
os.chdir(sys.argv[1]); SR=44100
def rd(f): w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def wr(f,x): o=wave.open(f,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); o.close()
def proc(name):
    subprocess.run(['ffmpeg','-v','error','-y','-i',name+'_raw.mp3','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ac','1','-ar',str(SR),name+'_ln.wav'],check=True)
    x=rd(name+'_ln.wav'); hop=int(.01*SR); n=len(x)//hop
    rms=np.sqrt(np.array([np.mean(x[i*hop:(i+1)*hop]**2) for i in range(n)])+1e-12); quiet=20*np.log10(rms)<-38
    # trim lead/tail, then shorten internal silences
    loud=np.where(~quiet)[0]; a,b=loud[0],loud[-1]+1
    keep=[]; cuts=[]  # cuts: (orig_time_start, removed_seconds)
    i=a
    while i<b:
        if quiet[i]:
            j=i
            while j<b and quiet[j]: j+=1
            L=(j-i)*.01
            if L>.32:
                keep.append((i*hop,i*hop+int(.11*SR))); keep.append((j*hop-int(.11*SR),j*hop)); cuts.append(((i*hop)/SR+.11,L-.22))
            else: keep.append((i*hop,j*hop))
            i=j
        else:
            j=i
            while j<b and not quiet[j]: j+=1
            keep.append((i*hop,j*hop)); i=j
    y=np.concatenate([x[s:e] for s,e in keep]); wr(name+'_tight.wav',y); lead=a*hop/SR
    def tmap(t):
        r=t-lead
        for c0,rem in cuts:
            if t>c0+rem: r-=rem
            elif t>c0: r-=(t-c0)
        return max(0,r)
    subprocess.run(['ffmpeg','-v','error','-y','-i',name+'_tight.wav','-af',os.environ.get('AF','asetrate=44100*1.30,aresample=44100,atempo=0.861538'),name+'_p.wav'],check=True)
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',name+'_p.wav']))
    W=json.load(open(name+'_words.json')); W=W['words'] if isinstance(W,dict) else W
    out=[]; inb=False
    for w in W:
        if w.get('type','word')!='word': continue
        t=w['text']
        if inb or t.startswith('['):
            inb=']' not in t; rest=t.split(']',1)[1].strip() if ']' in t else ''
            if rest: out.append(dict(w,text=rest))
            continue
        out.append(w)
    return tmap,dur,out
ta,da,wa=proc('all')
import shutil; shutil.copy('all_p.wav','narration.wav')
out=[]
for w in wa:
    s_=round(ta(w['start'])/float(os.environ.get('PACE','1.12')),3); e=round(ta(w['end'])/float(os.environ.get('PACE','1.12')),3); out.append(dict(w=w['text'],s=s_,e=max(e,s_+.02),t0=s_,t1=max(e,s_+.02)))
json.dump(out,open('words.json','w')); print('dur',round(da,2),'words',len(out))
