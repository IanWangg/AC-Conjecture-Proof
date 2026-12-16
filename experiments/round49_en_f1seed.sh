#!/bin/bash
# Round 49, track en (research/round-49-en.md §1.4): seed the exact f1 slice into Cl^K(n, 0).
# Seeds = Round 46's Cl^K(n, 0) seed lines (BASE, e.g. $E46/sl$n/runs/en${n}_s12.seeds) + one line "W_E,w 1,0,0,1" (frozen w,
# partner W_E, frame I) for every slice word w (experiments/round49_en_f1slice.cpp) that is not already a W_E-frozen seed word.
# Runs the 256-bit engine (BIN, built by experiments/round48_en_wide.py) with the Cl^K flags through round48_en_rerun.sh and
# compares with the stored Cl^K(n, 0) run (STORED = directory with run_en${n}_und.txt, cls_en${n}_und.txt, sig_en${n}_und.txt).
# usage: SC=<scratch> BIN=<wide open40> bash round49_en_f1seed.sh n SLICE BASE STORED
set -e
n=$1; SL=$2; BASE=$3; ST=$4; SC=${SC:?set SC}; BIN=${BIN:?set BIN}; EXP=/home/user/ac-conjecture-proof/experiments
WL=$((2*n+20)); L=$((2*n+22)); D=$SC/f1seed/n$n; mkdir -p $D
python3 - $n $SL $BASE $D/en${n}_s12.seeds <<'PY'
import sys
from collections import Counter
n, SL, BASE, OUT = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
WE = 'xyXYYYXYYYXyxyyy'
base = [l.rstrip('\n') for l in open(BASE) if l.strip()]
sl = [l.split()[0] for l in open(SL) if l.strip()]
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def cyc_key(w):   # rotation and inversion class
    ws = [w, ''.join(INV[c] for c in reversed(w))]
    return min(v[i:] + v[:i] for v in ws for i in range(len(v)))
have = set(cyc_key(l.split()[0].split(',')[1]) for l in base if l.startswith(WE + ','))
new = [w for w in sl if cyc_key(w) not in have]
inball = len(sl) - len(new)
open(OUT, 'w').write('\n'.join(base + ['%s,%s 1,0,0,1' % (WE, w) for w in new]) + '\n')
print(f'n={n}: base seed lines {len(base)} (W_E-frozen words {len(have)}); exact f1 slice {len(sl)}: {inball} already W_E-frozen seeds (the cap-L ball B1(n)), {len(new)} added, by length {sorted(Counter(len(w) for w in new).items())}')
PY
echo "f1s$n $n und - $WL $L $D/en${n}_s12.seeds none $([ $n -ge 20 ] && echo --twl $((2*n+1)))" > $D/list.txt
SC=$D BIN=$BIN bash $EXP/round48_en_rerun.sh $D/list.txt | grep -v BATCHDONE
R=$D/rerun/f1s$n/runs
echo "# stored Cl^K($n,0) vs the f1-slice-seeded closure:"
python3 $EXP/round48_en_cmp.py --pair $ST/run_en${n}_und.txt $R/run_en${n}_und.txt $ST/cls_en${n}_und.txt $R/cls_en${n}_und.txt
grep -hE "^# seeds|torus re-entry nodes created" $ST/run_en${n}_und.txt $R/run_en${n}_und.txt | cut -c1-220
python3 - $ST/sig_en${n}_und.txt $R/sig_en${n}_und.txt <<'PY'
import sys
from collections import Counter
def nodes(f):
    out = set()
    for line in open(f, errors='replace'):
        p = line.split()
        if p and p[0] == 'N': out.add((p[6], p[7]))
    return out
a = nodes(sys.argv[1]); b = nodes(sys.argv[2])
print(f'node sets (W, s): Cl^K {len(a)}, seeded {len(b)}, common {len(a & b)}; only in Cl^K {len(a - b)} with W {Counter(w for w, s in a - b).most_common(3)}; only in the seeded run {len(b - a)}, W lengths {sorted(Counter(len(w) for w, s in b - a).items())}')
PY
