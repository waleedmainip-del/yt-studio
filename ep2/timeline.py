"""Final clock = the narration exactly as generated (no pitch, no speed change, no inserted gaps)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
GAPS = []
TAIL = 1.6


def T(t): return t


def words():
    return json.load(open(os.path.join(HERE, 'audio', 'words.json')))


def _find(seq, n):
    ws = words(); seq = [q.lower() for q in seq]; k = 0
    for i in range(len(ws) - len(seq) + 1):
        if all(ws[i + j]['t'].strip('.,"\':?!').lower() == q for j, q in enumerate(seq)):
            if k == n: return ws[i], ws[i + len(seq) - 1]
            k += 1
    raise KeyError(seq)


def at(*seq, n=0): return _find(seq, n)[0]['s']
def end(*seq, n=0): return _find(seq, n)[1]['e']
def duration(): return round(words()[-1]['e'] + TAIL, 2)
