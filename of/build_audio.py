# Ouii sample: one continuous Craig take -> channel pitch/pace -> narr.wav + words.json + seq.json (no inserted gaps)
import json, subprocess, numpy as np
from scipy.io import wavfile
A='/home/claude/ouii/audio/'
PITCH=1.30; PACE=1.12; LEAD=0.20; TAIL=0.95; SR=48000
# 1) loudness: -16 LUFS / -1.5 dBTP, mono 48k (two-pass loudnorm, linear)
m=subprocess.run(['ffmpeg','-hide_banner','-i',A+'nar_raw.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
ln="loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true"%(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])
# 2) pitch x1.30 by resampling, net tempo x1.12 (same recipe as the Lahori / Karachi videos)
af=ln+",aresample=48000,asetrate=48000*%.2f,aresample=48000,atempo=%.6f,afade=t=in:d=0.02"%(PITCH,PACE/PITCH)
subprocess.run(['ffmpeg','-v','error','-y','-i',A+'nar_raw.wav','-af',af,'-ac','1','-ar','48000',A+'nar_p.wav'],check=True)
sr,y=wavfile.read(A+'nar_p.wav'); y=y.astype(np.float32)/32768
out=np.concatenate([np.zeros(int(LEAD*SR),np.float32),y,np.zeros(int(TAIL*SR),np.float32)])
pk=float(np.abs(out).max())
if pk>0.84: out*=0.84/pk
wavfile.write(A+'narr.wav',SR,(np.clip(out,-1,1)*32767).astype(np.int16))
END=round(len(out)/SR,3)
def T(raw): return round(LEAD+raw/PACE,3)
# 3) words (drop the [direction] tags)
d=json.load(open(A+'nar_words.json')); ws=d['words'] if isinstance(d,dict) else d
words=[]; inside=False
for w in ws:
    t=w['text']
    if w.get('type','word')!='word': continue
    if t.startswith('['): inside=True
    if inside:
        if t.endswith(']'): inside=False
        continue
    words.append([t,w['start'],w['end']])
SCRIPT="It is said that a Lahori's hunger can never be satisfied UNTIL one day Ouii launched in Lahore WITH THEIR LOADED FRIES Every Lahori rushed towards the branch to try it out It was all filled up to their throats For the first time in history Lahoris were full From that day on everyone switched their diets to just loaded fries For the first time Lahoris ate once a day and all they needed was one box of loaded fries from Ouii Even HAMZA no longer has to eat teenday anymore".split()
assert len(words)==len(SCRIPT),(len(words),len(SCRIPT),[w[0] for w in words])
# 4) shots: (key, raw start second)  -- cuts sit in the natural pauses of the take
CUTS=[('H_wide',0.0),('H_close',1.96),('B_reveal',3.86),('B_fries',6.62),('R_wide',8.56),('R_low',10.2),('T_throat',11.70),('F_full',14.2),
      ('D_table',17.82),('D_bowls',20.04),('O_once',22.3),('O_box',25.2),('Z_hamza',28.8)]
seq=[[k,(0.0 if i==0 else T(r))] for i,(k,r) in enumerate(CUTS)]
W=[]
for (t,a,b),s in zip(words,SCRIPT):
    key=[k for k,r in CUTS if r<=a+.02][-1]
    W.append(dict(w=s.upper().strip('.,!?'),t0=T(a),t1=T(b),key=key))
# keep captions contiguous: a word stays on screen until the next one starts (max 0.45 s hold)
for i in range(len(W)-1): W[i]['t1']=round(min(W[i+1]['t0'],W[i]['t1']+.45),3)
W[-1]['t1']=round(min(END-.25,W[-1]['t1']+.5),3)
json.dump(W,open(A+'words.json','w'),indent=0); json.dump(dict(seq=seq,end=END),open(A+'seq.json','w'))
print('END',END,'frames',int(round(END*30)),'peak',round(pk,3))
for i,(k,t) in enumerate(seq):
    t1=seq[i+1][1] if i+1<len(seq) else END; print('%2d %-9s %6.3f -> %6.3f  (%.2fs, %d fr)  %s'%(i+1,k,t,t1,t1-t,round(t1*30)-round(t*30),' '.join(w['w'] for w in W if w['key']==k)))
