# Ouii sample: join shot segments, burn yellow one-word captions + the moving channel watermark (WM env, default @inblxworld), mix narration + SFX
import json, subprocess, os, numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
R='/home/claude/ouii'
WMTXT=os.environ.get('WM','@inblxworld')
_SJ=json.load(open(R+'/audio/seq.json')); SEQ=[(k,t) for k,t in _SJ['seq']]; END=_SJ['end']; W=json.load(open(R+'/audio/words.json')); TOT=END
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
ass=["[Script Info]","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: C,Inter,100,&H0000D7FF,&H0000D7FF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,8,3,2,70,70,470,1",
"Style: WM,Inter,42,&H70FFFFFF,&H70FFFFFF,&HB4000000,&HFF000000,1,0,0,0,100,100,1,0,1,2,0,5,0,0,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
KT=[t for _,t in SEQ]+[TOT]
ST=[max(0,w['t0']-.02) for w in W]; EV=[]
for i,w in enumerate(W):
    a_,b_=w['t0'],w['t1']; end=min(b_+.12,a_+.75)
    cut=min([k for k in KT if k>a_+.05] or [TOT]); end=min(end,cut-.03)          # a word never hangs over into the next shot
    if i+1<len(W): end=min(end,ST[i+1])                                          # one word at a time: never two on screen together
    end=max(end,min(ST[i]+.05,ST[i+1] if i+1<len(W) else TOT)); EV.append((ST[i],min(TOT,end),w['w']))
for i in range(len(EV)-1): assert EV[i][1]<=EV[i+1][0]+1e-9,EV[i]
for (a_,e_,txt) in EV: ass.append(f"Dialogue: 0,{ts(a_)},{ts(e_)},C,,0,0,0,,{txt}")
# moving watermark: the channel handle drifts around the upper two thirds of the frame (never over the captions), bouncing off the edges
def wm_path(T,x=230.0,y=330.0,vx=88.0,vy=61.0,X0=190,X1=890,Y0=250,Y1=1170):
    t=0.0; out=[]
    while t<T-1e-6:
        tx=((X1-x)/vx if vx>0 else (X0-x)/vx); ty=((Y1-y)/vy if vy>0 else (Y0-y)/vy); dt=min(tx,ty,T-t)
        nx=x+vx*dt; ny=y+vy*dt; out.append((t,t+dt,x,y,nx,ny)); t+=dt; x,y=nx,ny
        if abs(dt-tx)<1e-6: vx=-vx
        if abs(dt-ty)<1e-6: vy=-vy
    return out
for (a0,a1,x0,y0,x1,y1) in wm_path(TOT):
    ass.append(f"Dialogue: 1,{ts(a0)},{ts(a1)},WM,,0,0,0,,{{\\an5\\move({x0:.0f},{y0:.0f},{x1:.0f},{y1:.0f})}}{WMTXT}")
open(R+'/subs.ass','w').write('\n'.join(ass))
sr,nv=wavfile.read(R+'/audio/narr.wav'); nv=nv.astype(np.float32)/32768
sr2,s=wavfile.read(R+'/sfx/sfx.wav'); s=s.astype(np.float32)/32768
if sr!=sr2: s=resample_poly(s,sr//300,sr2//300)
L=int(TOT*sr); nn=np.zeros(L); nn[:min(L,len(nv))]=nv[:L]; ss=np.zeros(L); ss[:min(L,len(s))]=s[:L]
win=int(.05*sr); env=np.sqrt(np.convolve(nn**2,np.ones(win)/win,'same')); env=np.convolve(env,np.ones(int(.25*sr))/int(.25*sr),'same')
duck=1-.5*np.clip(env/(env.max()*.3),0,1)
mix=nn+ss*duck*1.5; t=np.arange(L)/sr; mix*=np.clip((TOT-t)/0.5,0,1)
pk=np.abs(mix).max(); mix=mix/max(1,pk/.89); wavfile.write(R+'/mix.wav',sr,(mix*32767).astype(np.int16))
SD=os.environ.get('SEGS','segs'); n=len(SEQ); segs=[f'{R}/{SD}/seg_{k:02d}.mp4' for k in range(1,n+1)]; have=[p for p in segs if os.path.exists(p)]; print('segments',len(have),'/',len(segs))
if len(have)==len(segs) and os.environ.get('ENCODE'):
    open(f'{R}/{SD}/list.txt','w').write(''.join(f"file '{p}'\n" for p in segs))
    raw=R+'/raw.mkv'; out=os.environ.get('OUT',R+'/Ouii_Loaded_Fries_Sample_v1.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{R}/{SD}/list.txt','-i',R+'/mix.wav','-vf',f"ass={R}/subs.ass:fontsdir=/usr/share/fonts/opentype/inter",'-r','30','-c:v','libx264','-crf',os.environ.get('CRF','18'),'-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le','-shortest',raw],check=True)
    m=subprocess.run(['ffmpeg','-hide_banner','-i',raw,'-af','loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-c:v','copy','-af',f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
    os.remove(raw); print('encoded',out,round(os.path.getsize(out)/1e6,1),'MB')
