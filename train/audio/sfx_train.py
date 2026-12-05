"""'The Last Train' sound design (final clock = the narration exactly as generated). No music: only air, steel, snow and breath."""
import sys, json, subprocess, math, numpy as np
sys.path.insert(0, '/home/claude/horror/audio'); sys.path.insert(0, '/home/claude/train')
import sfx as X
import timeline as TL
from sfx import SR, t_, lp_fast, hp_fast, bp_fast, pink, norm, reverb_ir, conv, place, db, wind_bed, heartbeat, creak, drone, boom, stinger, riser, elec_flicker, tinnitus
DUR = TL.duration(); N = int(SR * DUR); X.N = N
rng = np.random.default_rng(11); X.rng = rng
STOP = 14.6


def speed(t): return 9.0 if t < STOP - 5.6 else max(0.0, 1.6 * (STOP - t))


def clack(seed=0, k=1.0):
    """a wheel over a rail joint: dull thump + a little steel"""
    r = np.random.default_rng(seed); n = int(.22 * SR); tt = t_(n)
    x = np.sin(2 * np.pi * (95 + 40 * np.exp(-tt / .02)) * tt) * np.exp(-tt / .045) + .5 * np.sin(2 * np.pi * 178 * tt) * np.exp(-tt / .03)
    x += bp_fast(r.standard_normal(n), 700, 3200) * np.exp(-tt / .012) * .35
    return norm(x) * k


def burst(dur, lo, hi, seed=0, shape=1.5):
    n = int(dur * SR); x = bp_fast(np.random.default_rng(seed).standard_normal(n), lo, hi); tt = t_(n)
    return norm(x) * np.sin(np.pi * tt / dur) ** shape


def squeal(dur, f0=2900, f1=1750, seed=2):
    n = int(dur * SR); tt = t_(n); f = f0 + (f1 - f0) * (tt / dur) ** .7
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * np.sin(2 * np.pi * 31 * tt)) + .5 * np.sin(2 * np.pi * np.cumsum(f * 1.503) / SR)
    x += bp_fast(np.random.default_rng(seed).standard_normal(n), 1500, 5000) * .25
    return norm(x) * np.sin(np.pi * np.minimum(1, tt / dur)) ** .8


def siren(dur):
    n = int(dur * SR); tt = t_(n); f = 760 + 150 * np.sin(2 * np.pi * .36 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    x = conv(lp_fast(x, 1500, 2), reverb_ir(2.4, 1800, 5))
    return norm(x)


def door(dur=.75, seed=0, close=False):
    n = int((dur + .5) * SR); x = np.zeros(n)
    air = burst(.28, 2500, 9000, seed, 1.0); x[:len(air)] += air * .6
    sl = burst(dur, 250, 1400, seed + 1, .7); i = int(.1 * SR); x[i:i + len(sl)] += sl * .5
    tt = t_(int(.3 * SR)); th = np.sin(2 * np.pi * (70 + 60 * np.exp(-tt / .02)) * tt) * np.exp(-tt / .06)
    j = int((dur + .08) * SR); x[j:j + len(th)] += th * (1.0 if close else .5)
    return norm(x)


def build():
    amb = np.zeros((2, N)); fx = np.zeros((2, N)); tt = t_(N)
    sp = np.array([speed(t) for t in np.arange(0, DUR, .01)]); spN = np.interp(tt, np.arange(len(sp)) * .01, sp) / 9.0
    inside = ((tt < 11.68) | ((tt >= 33.68) & (tt < 35.04))).astype(float); inside = lp_fast(inside, 8, 1)
    out_st = (((tt >= 11.68) & (tt < 22.32)) | ((tt >= 28.92) & (tt < 33.68)) | (tt >= 35.04)).astype(float); out_st = lp_fast(out_st, 6, 1)
    wreck = ((tt >= 22.32) & (tt < 28.92)).astype(float); wreck = lp_fast(wreck, 10, 1)
    # --- the carriage: rumble that fades as the train slows, wheels over the joints
    rum = lp_fast(pink(N), 170, 2); rum = norm(rum + .15 * np.sin(2 * np.pi * 58 * tt))
    for ch, sh in ((0, 0), (1, 733)): amb[ch] += np.roll(rum, sh) * db(-19) * (spN ** .8) * (tt < 14.7) * (.55 + .45 * (tt < 11.68))
    dist = 0.0; t = 0.0; nxt = 2.0; k = 0
    while t < STOP - .1:
        v = speed(t); dist += v * .005; t += .005
        if dist >= nxt:
            nxt += 6.2; k += 1; g = db(-15 if t < 11.68 else -20)
            for j, dt in enumerate((0.0, .095 * 9 / max(v, 2.5))): place(fx, clack(k * 7 + j, 1.0 - .25 * j), t + dt, g, .25 * (-1) ** k)
    place(fx, squeal(2.9), 11.55, db(-27)); place(fx, burst(1.5, 1800, 9000, 3, .5) * np.exp(-t_(int(1.5 * SR)) / .5), STOP - .05, db(-22))    # brakes, then the air let go
    place(fx, elec_flicker(.5), 1.95, db(-27))
    # --- outside: wind in the firs
    wind = wind_bed(N)
    for ch, sh in ((0, 0), (1, 911)):
        amb[ch] += np.roll(wind, sh) * (db(-27) * out_st + db(-21) * wreck)
    # --- hook
    place(fx, boom(2.4, 70, 28), 0.0, db(-18)); place(fx, boom(1.6, 80, 34), 3.0, db(-19)); place(fx, stinger(1.5), TL.at('staring') - .05, db(-19))
    # --- doors
    place(fx, door(.72, 1), 14.86, db(-19), .3); place(fx, door(1.0, 4, close=True), 21.02, db(-17), .2)
    # --- the mother: nothing but air - then the pull back to life
    air = norm(bp_fast(pink(N), 500, 1600)); sw = np.interp(tt, [15.0, 17.3, 19.5, 21.6, 22.3, 22.32], [0, .5, 1, 1, .3, 0], left=0, right=0)
    for ch, sh in ((0, 0), (1, 1500)): amb[ch] += np.roll(air, sh) * sw * db(-31)
    place(fx, riser(.9), 21.42, db(-21))
    place(fx, boom(2.6, 90, 30), TL.at('lina', 'woke'), db(-11)); place(fx, burst(.5, 1200, 6000, 9, .6), TL.at('lina', 'woke') + .4, db(-22))     # the gasp
    rg = tinnitus(int(2.4 * SR)) * np.exp(-t_(int(2.4 * SR)) / .8); place(fx, rg, TL.at('lina', 'woke') + .02, db(-30))
    # --- the wreck: far sirens, a heartbeat that holds on, radios
    sr_ = siren(6.6) * np.interp(t_(int(6.6 * SR)), [0, 1.2, 5.6, 6.6], [0, 1, 1, 0]); place(amb, sr_, 22.4, db(-29), -.5)
    beats, beat = heartbeat(lambda t: 104 - 26 * min(1, max(0, (t - 22.4) / 4.4)), 22.45, 27.0)
    for t in beats: place(fx, beat(1.0), t, db(-17), 0); place(fx, beat(.6), t + .24, db(-20), 0)
    for t, sd in ((24.75, 21), (26.75, 22)): place(fx, burst(.22, 500, 2600, sd, .4), t, db(-27), .5)
    place(fx, np.sin(2 * np.pi * 1700 * t_(int(.03 * SR))) * np.exp(-t_(int(.03 * SR)) / .005), 24.18, db(-22))
    place(fx, boom(2.2, 60, 28), TL.at('forty-three'), db(-14))
    # --- the lanterns go out
    for i, t in enumerate(np.linspace(29.05, 30.35, 9)): place(fx, burst(.11, 300, 2200, 40 + i, 1.0), float(t), db(-25), -.6 + .15 * i)
    place(fx, boom(1.8, 55, 26), TL.at('only', 'one') + .9, db(-17))
    # --- the name board creaking, then the carriage lamps dying toward you
    for t, sd in ((31.05, 3), (32.35, 5), (33.2, 8)): place(fx, creak(.7, sd), t, db(-25), .2)
    place(fx, elec_flicker(1.3), 33.7, db(-27))
    for i, t in enumerate(np.linspace(33.85, 34.78, 7)):
        th = t_(int(.25 * SR)); place(fx, np.sin(2 * np.pi * (60 + 50 * np.exp(-th / .02)) * th) * np.exp(-th / .05), float(t), db(-24 + i * 1.4))
    # --- tail
    place(fx, stinger(2.0), TL.end('next', 'rule') - .25, db(-16))
    _, bt = heartbeat(lambda t: 60, 0, 1); place(fx, bt(1.0), DUR - .9, db(-12)); place(fx, bt(.6), DUR - .63, db(-15))
    dr = drone(N, tt)
    g = np.interp(tt, [0, 3, 5.4, 11.6, 14.9, 22.2, 22.4, 27.1, 28.9, 30.6, 33.7, 35.0, 37.3, DUR - .05, DUR], [-24, -27, -36, -34, -40, -40, -24, -22, -26, -25, -22, -20, -19, -80, -80])
    amb[0] += dr * 10 ** (g / 20); amb[1] += np.roll(dr, 240) * 10 ** (g / 20)
    return amb, fx


if __name__ == '__main__':
    import os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    amb, fx = build()
    narr = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', 'narration.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(np.float64)
    nb = np.zeros(N); nb[:min(N, len(narr))] = narr[:N]
    env = lp_fast(np.abs(nb), 6, 1); env = np.clip(env / (env.max() * .25), 0, 1); e2 = np.clip(lp_fast(env, 4, 1), 0, 1)
    mix = amb * (1 - .78 * e2) + fx * (1 - .7 * e2) + np.stack([nb, nb])
    hop = SR // 10; m = N // hop
    sp = np.sqrt((nb[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9; rest = mix.mean(0) - nb
    ot = np.sqrt((rest[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9
    snr = 20 * np.log10(sp / ot); act = 20 * np.log10(sp) > -35
    bad = [(round(i / 10, 1), round(float(snr[i]), 1)) for i in range(m) if act[i] and snr[i] < 4]
    print('speech windows', int(act.sum()), 'below +4 dB SNR:', len(bad)); print(bad[:30])
    raw = (mix.T.astype(np.float32)).tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'mix_raw.wav'], input=raw, check=True)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=14:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    mm = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = 'loudnorm=I=-14:TP=-1.2:LRA=14:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true' % (
        mm['input_i'], mm['input_tp'], mm['input_lra'], mm['input_thresh'], mm['target_offset'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_raw.wav', '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', 'final_mix.wav'], check=True)
    print('ok', DUR, mm['input_i'], mm['input_tp'])
