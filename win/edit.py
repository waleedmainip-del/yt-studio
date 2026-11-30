"""Assemble the final video: concat rendered pieces, end card, grade, captions (ASS), moving watermark, mix."""
import json, glob, os, subprocess, math, re, sys
H = os.path.dirname(os.path.abspath(__file__))
FPS = 30
END = 50.0
CUT_BLACK = 48.10


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return '%d:%02d:%05.2f' % (h, m, s)


def final_words():
    ws = json.load(open(os.path.join(H, 'audio', 'words.json')))
    out = []
    for w in ws:
        s, e = w['s'], w['e']
        add = 0.0
        if s >= 38.27: add += 1.0
        if s >= 45.015: add += .8
        out.append(dict(t=w['t'], s=s + add, e=e + add))
    return out


RED = {'knocked.', 'Lightning', 'inside', 'creaked.', 'out.', 'Which', 'one?', 'turn', 'around."'}


def ass(path):
    W, Hh = 1080, 1920
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {Hh}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Montserrat,104,&H0000D4FF,&H000000FF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,7,4,5,40,40,0,1
Style: Wm,Poppins,40,&H99FFFFFF,&H000000FF,&H99000000,&H00000000,-1,0,0,0,100,100,1,0,1,1.4,0,5,0,0,0,1
Style: End,Anton,150,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,5,0,0,0,1
Style: End2,Montserrat,52,&H00D4FFFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,2,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    ws = final_words()
    cy = int(Hh * .72)
    for i, w in enumerate(ws):
        txt = w['t'].strip('"').replace('...', '').replace('…', '')
        txt = re.sub(r'[",]+$', '', txt).strip('"')
        if txt.endswith('.') and not txt.endswith('AM.'): txt = txt[:-1]
        nxt = ws[i + 1]['s'] if i + 1 < len(ws) else w['e'] + .5
        s = w['s'] - .03; e = min(nxt - .02, w['e'] + .35)
        if e - s < .12: e = s + .12
        if s >= CUT_BLACK: continue
        e = min(e, CUT_BLACK - .02)
        col = '&H003B3BFF&' if w['t'] in RED else '&H0000D4FF&'
        txt = txt.upper()
        ev.append(f"Dialogue: 2,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\pos({W // 2},{cy})\\c{col}\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}}{txt}")
    # moving watermark (keeps moving the whole time)
    pts = [(250, 300), (820, 520), (300, 980), (800, 1350), (260, 1640), (820, 1180), (240, 700), (830, 260), (250, 300)]
    seg = END / (len(pts) - 1)
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        ev.append(f"Dialogue: 1,{ts(k * seg)},{ts((k + 1) * seg)},Wm,,0,0,0,,{{\\move({x0},{y0},{x1},{y1})}}@inblxworld")
    # end card
    ev.append(f"Dialogue: 3,{ts(CUT_BLACK + .25)},{ts(END)},End,,0,0,0,,{{\\pos({W // 2},{Hh // 2 - 60})\\fad(250,0)\\fscx90\\fscy90\\t(0,1400,\\fscx100\\fscy100)}}WHICH ONE?")
    ev.append(f"Dialogue: 3,{ts(CUT_BLACK + .9)},{ts(END)},End2,,0,0,0,,{{\\pos({W // 2},{Hh // 2 + 90})\\fad(300,0)}}OUTSIDE or INSIDE?  Comment below")
    open(path, 'w').write(hdr + '\n'.join(ev) + '\n')


def concat(pieces_dir, out):
    ps = sorted(glob.glob(os.path.join(pieces_dir, 'piece_*.mp4')), key=lambda p: int(re.findall(r'piece_\d+_(\d+)_', p)[0]))
    # verify continuity
    last = 0; missing = []
    for p in ps:
        a, b = map(int, re.findall(r'piece_\d+_(\d+)_(\d+)', p)[0])
        if a != last: missing.append((last, a))
        last = b
    if missing or last != int(round(CUT_BLACK * FPS)): print('MISSING', missing, last); sys.exit(1)
    # black tail
    tail = os.path.join(pieces_dir, 'tail.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=black:s=1080x1920:r=30', '-frames:v', str(int(round((END - CUT_BLACK) * FPS))),
                    '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', tail], check=True)
    lst = os.path.join(pieces_dir, 'list.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in ps + [tail]))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)


def finish(video, audio, out, subs):
    vf = ("curves=all='0/0 0.04/0.08 0.15/0.23 0.5/0.56 1/1',"
          "eq=contrast=1.04:saturation=0.94:gamma=0.98,"
          "vignette=angle=PI/4.6,"
          "noise=c0s=5:c0f=t+u,"
          f"ass={subs}:fontsdir=/usr/share/fonts")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-vf', vf,
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)


if __name__ == '__main__':
    pieces = sys.argv[1]; out = sys.argv[2]
    ass(os.path.join(H, 'captions.ass'))
    concat(pieces, os.path.join(pieces, 'video_raw.mp4'))
    finish(os.path.join(pieces, 'video_raw.mp4'), os.path.join(H, 'audio', 'final_mix.wav'), out, os.path.join(H, 'captions.ass'))
    print('done', out)
