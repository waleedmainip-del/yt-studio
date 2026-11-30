# usage: asm_aj.py <ghdir> <Title_Base> [draft]   -> post/out/<Title>_with_music.mp4 and _no_music.mp4 (client video: subtitles, no watermark)
import sys, glob, os, subprocess, json
P='/home/claude/ajff'; post=P+'/post'; G=sys.argv[1]; T=sys.argv[2]; DRAFT=len(sys.argv)>3
SJ=json.load(open(P+'/audio/seq.json')); END=SJ['end']; NF=int(round(END*30)); os.makedirs(post+'/out',exist_ok=True)
pcs=sorted(glob.glob(G+'/piece_*.mp4'),key=lambda f:int(os.path.basename(f).split('_')[2]))
fr=[int(os.path.basename(f).split('_')[2]) for f in pcs]; to=[int(os.path.basename(f).split('_')[3][:-4]) for f in pcs]
gaps=[(a,b) for a,b in zip(to[:-1],fr[1:]) if a!=b]
print('pieces',len(pcs),'gaps',gaps,'last',to[-1] if to else None,'need',NF)
if gaps or not to or to[-1]!=NF or fr[0]!=0: sys.exit('incomplete')
open(post+'/concat.txt','w').write(''.join("file '%s'\n"%f for f in pcs))
R=lambda a: subprocess.run(a,check=True)
R(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',post+'/concat.txt','-c','copy',post+'/film_silent0.mp4'])
n=int(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',post+'/film_silent0.mp4']).strip()); print('frames',n)
assert n==NF,(n,NF)
nar=P+'/audio/dialog.wav'; fade='afade=t=out:st=%.2f:d=0.25'%(END-.25)
R(['ffmpeg','-v','error','-y','-i',nar,'-i',post+'/sfx.wav','-filter_complex','[0:a]aformat=channel_layouts=stereo,apad=whole_dur=%.3f,asplit'%END+'[n][k];[1:a][k]sidechaincompress=threshold=0.015:ratio=8:attack=8:release=320[sd];[n][sd]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,'+fade,'-t','%.3f'%END,post+'/mix_nomusic.wav'])
R(['ffmpeg','-v','error','-y','-i',nar,'-i',post+'/sfx.wav','-i',post+'/music.wav','-filter_complex',
   '[0:a]aformat=channel_layouts=stereo,apad=whole_dur=%.3f,asplit'%END+'=3[n][k][k2];[2:a]volume=0.13[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];[1:a][k2]sidechaincompress=threshold=0.015:ratio=8:attack=8:release=320[sd];[n][sd][md]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,'+fade,
   '-t','%.3f'%END,post+'/mix_music.wav'])
S=dict((k,t) for k,t in SJ['seq']); BT=json.load(open(P+'/audio/timeline.json'))['beats']
fb=[(S['PRIYANKA'],S['ARYAN'])]                                                              # the two flashbacks in sepia
sep="".join(",colorchannelmixer=.31:.6:.15:0:.28:.54:.13:0:.22:.42:.1:0:enable='between(t,%.3f,%.3f)',eq=contrast=1.15:brightness=-0.03:enable='between(t,%.3f,%.3f)',vignette=PI/4:enable='between(t,%.3f,%.3f)'"%(a,b-.001,a,b-.001,a,b-.001) for a,b in fb)
vf="[0:v]null"+sep+",drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:enable='gte(t,%.3f)'"%BT['BLACK'][0]+",ass="+post+"/captions.ass:fontsdir=/usr/share/fonts/opentype/inter[v]"
import subprocess as sp
ps=[]; outs=[]
for tag,mix in (('with_music','mix_music.wav'),('no_music','mix_nomusic.wav')):
    out=post+'/out/%s_%s%s.mp4'%(T,tag,'_draft' if DRAFT else '')
    ps.append(sp.Popen(['ffmpeg','-v','error','-y','-i',post+'/film_silent0.mp4','-i',post+'/'+mix,'-filter_complex',vf,'-map','[v]','-map','1:a',
                       '-c:v','libx264','-crf',os.environ.get('CRF','20' if DRAFT else '19'),'-preset','veryfast' if DRAFT else 'medium','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-t','%.3f'%END,'-movflags','+faststart',out])); outs.append(out)
    if DRAFT: break
for p,o in zip(ps,outs): print(o,p.wait(),round(os.path.getsize(o)/1e6,1),'MB')
