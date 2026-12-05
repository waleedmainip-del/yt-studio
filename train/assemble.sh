#!/bin/bash
# assemble.sh : main run + re-rendered shots -> pieces_final (one piece per chunk, contiguous)
T=/home/claude/train; MAIN=$T/out_47556014004; FIX=$T/out_47560717073; S13=$T/out_47565232472; P=$T/pieces_final
rm -rf $P; mkdir -p $P
cp $MAIN/piece_*.mp4 $P/
for s in S02 S03 S04 S05 S08 S11 S14; do rm -f $P/piece_${s}_*.mp4; cp $FIX/piece_${s}_*.mp4 $P/; done
if [ "$(ls $S13/piece_S13_*.mp4 2>/dev/null | wc -l)" = "4" ]; then rm -f $P/piece_S13_*.mp4; cp $S13/piece_S13_*.mp4 $P/; echo 'S13: soft-pulse version'; else echo 'S13: NOT READY - using the first render for now'; fi
S11=$T/out_47569274714
if [ "$(ls $S11/piece_S11_*.mp4 2>/dev/null | wc -l)" = "6" ]; then rm -f $P/piece_S11_*.mp4; cp $S11/piece_S11_*.mp4 $P/; echo 'S11: steady-background version'; else echo 'S11: NOT READY - using the earlier render for now'; fi
python3 - <<'PY'
import glob, re, os
ps = sorted(glob.glob('/home/claude/train/pieces_final/piece_*.mp4'), key=lambda p: int(re.findall(r'_(\d{5})_\d{5}\.mp4$', p)[0]))
last = 0; gaps = []
for p in ps:
    a, b = map(int, re.findall(r'_(\d{5})_(\d{5})\.mp4$', p)[0])
    if a != last: gaps.append((last, a))
    last = b
print('pieces', len(ps), 'end frame', last, 'gaps', gaps)
PY
