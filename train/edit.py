"""Assemble the final video: concat rendered pieces, end card, grade, captions (ASS), moving watermark, mix."""
import json, glob, os, subprocess, math, re, sys
H = os.path.dirname(os.path.abspath(__file__))
FPS = 30
sys.path.insert(0, H)
import timeline as TL
EP = json.load(open(os.path.join(H, 'episode.json')))
END = TL.duration()
CUT_BLACK = END


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return '%d:%02d:%05.2f' % (h, m, s)


def final_words():
    return json.load(open(os.path.join(H, 'audio', 'words.json')))


RED = set(EP.get('red', []))


def chunks(ws):
    """2-3 word caption phrases, breaking after punctuation"""
    out = []; cur = []
    for w in ws:
        if cur and len(' '.join(clean(x['t']) for x in cur + [w])) > 17:      # never wider than the screen
            out.append(cur); cur = []
        cur.append(w)
        t = w['t'].rstrip('"')
        if len(cur) >= 3 or t.endswith(('.', ',', '?', '!', '...', '…')) or (len(cur) >= 2 and len(t) > 7):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def clean(t):
    t = t.strip('"').replace('...', '').replace('…', '')
    t = re.sub(r'[",]+$', '', t).strip('"')
    if t.endswith('.') and not t.endswith('AM.'): t = t[:-1]
    return t.upper()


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
Style: Cap,Montserrat ExtraBold,88,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,1,0,1,6,3,5,60,60,0,1
Style: Wm,Poppins,34,&HB4FFFFFF,&H000000FF,&HB4000000,&H00000000,-1,0,0,0,100,100,1,0,1,1.2,0,5,0,0,0,1
Style: End,Anton,150,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,4,0,1,0,0,5,0,0,0,1
Style: End2,Montserrat,46,&H00D4FFFF,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,2,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    ws = [w for w in final_words() if w['s'] < CUT_BLACK]
    cy = int(Hh * .70)
    for ch in chunks(ws):
        c0 = ch[0]['s'] - .04
        nxt_i = ws.index(ch[-1]) + 1
        c1 = min((ws[nxt_i]['s'] - .05) if nxt_i < len(ws) else ch[-1]['e'] + .6, ch[-1]['e'] + .5, CUT_BLACK - .02)
        for k, w in enumerate(ch):
            s0 = c0 if k == 0 else w['s'] - .02
            s1 = (ch[k + 1]['s'] - .02) if k + 1 < len(ch) else c1
            if s1 - s0 < .04: continue
            parts = []
            for m, ww in enumerate(ch):
                t = clean(ww['t'])
                if m == k:
                    col = '&H003B3BFF&' if ww['t'] in RED else '&H0000D4FF&'
                    parts.append('{\\c%s\\fscx108\\fscy108}%s{\\c&H00FFFFFF&\\fscx100\\fscy100}' % (col, t))
                else: parts.append(t)
            pop = '\\fscx86\\fscy86\\t(0,110,\\fscx100\\fscy100)' if k == 0 else ''
            ev.append(f"Dialogue: 2,{ts(s0)},{ts(s1)},Cap,,0,0,0,,{{\\pos({W // 2},{cy}){pop}}}" + ' '.join(parts))
    # moving watermark (keeps moving the whole time)
    pts = [(250, 300), (820, 520), (300, 980), (800, 1350), (260, 1640), (820, 1180), (240, 700), (830, 260), (250, 300)]
    seg = END / (len(pts) - 1)
    for k in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        ev.append(f"Dialogue: 1,{ts(k * seg)},{ts((k + 1) * seg)},Wm,,0,0,0,,{{\\move({x0},{y0},{x1},{y1})}}@inblxworld")
    # series title over the last shot
    t0 = EP['title_t']
    ev.append(f"Dialogue: 3,{ts(t0)},{ts(END)},End,,0,0,0,,{{\\pos({W // 2},{int(Hh * .2)})\\fad(400,0)\\fscx90\\fscy90\\t(0,1500,\\fscx100\\fscy100)}}{EP['title'][0]}")
    ev.append(f"Dialogue: 3,{ts(t0 + .5)},{ts(END)},End2,,0,0,0,,{{\\pos({W // 2},{int(Hh * .2) + 120})\\fad(400,0)}}{EP['title'][1]}")
    open(path, 'w').write(hdr + '\n'.join(ev) + '\n')


def concat(pieces_dir, out):
    ps = sorted(glob.glob(os.path.join(pieces_dir, 'piece_*.mp4')), key=lambda p: int(re.findall(r'_(\d{5})_\d{5}\.mp4$', p)[0]))
    # verify continuity
    last = 0; missing = []
    for p in ps:
        a, b = map(int, re.findall(r'_(\d{5})_(\d{5})\.mp4$', p)[0])
        if a != last: missing.append((last, a))
        last = b
    if missing or last < int(round(CUT_BLACK * FPS)): print('MISSING', missing, last); sys.exit(1)
    # black tail
    tail = os.path.join(pieces_dir, 'tail.mp4'); nt = int(round((END - CUT_BLACK) * FPS))
    if nt > 0: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=black:s=1080x1920:r=30', '-frames:v', str(int(round((END - CUT_BLACK) * FPS))),
                    '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', tail], check=True)
    lst = os.path.join(pieces_dir, 'list.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in ps + ([tail] if nt > 0 else [])))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)


def hits():
    """punch-in zoom + flash on the scare words (episode.json 'hits': list of [word, flash])"""
    ws = final_words(); out = []
    for word, flash in EP.get('hits', []):
        t = next((w['s'] for w in ws if w['t'] == word), None)
        if t is not None: out.append((t, flash))
    return out


def finish(video, audio, out, subs):
    H_ = hits()
    z = '1' + ''.join('+0.055*exp(-pow((t-%.3f)/0.22,2))*gte(t,%.3f)+0.055*exp(-pow((t-%.3f)/0.45,2))*lt(t,%.3f)' % (t, t, t, t) for t, _ in H_)
    zoom = (f"scale=w='trunc(1080*({z})/2)*2':h='trunc(1920*({z})/2)*2':eval=frame:flags=bicubic,crop=1080:1920,")
    flash = ''.join("drawbox=x=0:y=0:w=iw:h=ih:color=white@0.55:t=fill:enable='between(t,%.3f,%.3f)',drawbox=x=0:y=0:w=iw:h=ih:color=white@0.22:t=fill:enable='between(t,%.3f,%.3f)'," % (t, t + .05, t + .05, t + .12)
                    for t, f in H_ if f)
    # per-shot trims (episode.json 'grades': [[first_frame, end_frame, gamma, contrast], ...])
    trims = ''.join("eq=gamma=%.3f:contrast=%.3f:enable='between(t,%.4f,%.4f)'," % (g, c, f0 / FPS - .001, (f1 - 1) / FPS + .001) for f0, f1, g, c in EP.get('grades', []))
    vf = (zoom + flash + trims +
          "curves=all='0/0 0.04/0.07 0.15/0.21 0.5/0.55 1/1',"
          "colorbalance=rs=-.04:gs=.0:bs=.07:rm=.0:gm=.0:bm=.02:rh=.05:gh=.02:bh=-.04,"
          "eq=contrast=1.07:saturation=0.98:gamma=0.98,"
          "vignette=angle=%s," % EP.get('vignette', 'PI/4.2') +
          "noise=c0s=3:c0f=t+u,"
          f"ass={subs}:fontsdir=/usr/share/fonts")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-vf', vf,
                    '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-maxrate', '18M', '-bufsize', '36M', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)


if __name__ == '__main__':
    pieces = sys.argv[1]; out = sys.argv[2]
    ass(os.path.join(H, 'captions.ass'))
    concat(pieces, os.path.join(pieces, 'video_raw.mp4'))
    finish(os.path.join(pieces, 'video_raw.mp4'), os.path.join(H, 'audio', 'final_mix.wav'), out, os.path.join(H, 'captions.ass'))
    print('done', out)
