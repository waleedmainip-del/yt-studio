"""Episode timeline: narration word times with dramatic gaps inserted (seconds, final video clock)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
GAPS = [(3.25, .25), (22.68, .9), (48.2, .7), (53.38, 1.0), (59.9, .8)]   # (narration time, inserted seconds)
TAIL = 1.6


def T(t):
    """narration clock -> final clock"""
    return t + sum(g for a, g in GAPS if t >= a)


def words():
    w = json.load(open(os.path.join(HERE, 'audio', 'words.json')))
    return [dict(t=x['t'], s=T(x['s']), e=T(x['e'])) for x in w]


def at(*seq, n=0):
    """final start time of the n-th occurrence of a word sequence"""
    ws = words(); seq = [q.lower() for q in seq]; k = 0
    for i in range(len(ws) - len(seq) + 1):
        if all(ws[i + j]['t'].strip('.,"\':?!').lower() == q for j, q in enumerate(seq)):
            if k == n: return ws[i]['s']
            k += 1
    raise KeyError(seq)


def end(*seq, n=0):
    ws = words(); seq = [q.lower() for q in seq]; k = 0
    for i in range(len(ws) - len(seq) + 1):
        if all(ws[i + j]['t'].strip('.,"\':?!').lower() == q for j, q in enumerate(seq)):
            if k == n: return ws[i + len(seq) - 1]['e']
            k += 1
    raise KeyError(seq)


DUR = None


def duration():
    ws = words(); return round(ws[-1]['e'] + TAIL, 2)
