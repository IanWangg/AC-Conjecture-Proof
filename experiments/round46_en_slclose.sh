#!/bin/bash
# Round 46, track en (research/round-46-en.md, section 4.3): closure seeded with Cl+ seeds (R40 seeds + B1 + B0 at cap L) + the exact f0 slice words outside B0 (f0/slice_n$n_C$L.txt)
SC=${SC:?set SC to the work directory}
n=$1; L=$((2*n+22))
mkdir -p $SC/sl$n/runs && cd $SC/sl$n && ln -sf ../open40 open40
python3 - $n $L << 'PY'
import sys
n, L = int(sys.argv[1]), int(sys.argv[2])
Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
base = [l.rstrip('\n') for l in open('../tb/runs/en%d_s12.seeds' % n) if l.strip()]
extra = open('../f0/slice_n%d_C%d.txt' % (n, L)).read().split()
open('runs/en%d_s12.seeds' % n, 'w').write('\n'.join(base + ['%s,%s 1,0,0,1' % (Rn, w) for w in extra]) + '\n')
print('n=%d: base seed lines %d, extra f0 slice words %d' % (n, len(base), len(extra)))
PY
s=$(date +%s)
WD=$SC/sl$n nice -n 10 bash -c "ulimit -v 3000000; bash ${EXP:-/home/user/ac-conjecture-proof/experiments}/round40_en_run.sh ${EXP:-/home/user/ac-conjecture-proof/experiments} $n und"
echo "n=$n closure $(( $(date +%s) - s ))s"
grep -E "^# seeds|^# nodes|T\(2,P\) end states|family test \(cap|torus-key coinc|^EXIT|HUBSEP" runs/run_en${n}_und.txt | cut -c1-400
python3 - $n << 'PY'
import sys
from collections import Counter
n = int(sys.argv[1])
A = set(l.split()[0] for l in open('../tb/runs/cls_en%d_und.txt' % n))
K = set(l.split()[0] for l in open('runs/cls_en%d_und.txt' % n))
print('n=%d: Cl+ %d classes, slice closure %d; Cl+ minus slice closure %s; slice closure minus Cl+ %d, by WL-2n %s'
      % (n, len(A), len(K), sorted(A - K), len(K - A), sorted(Counter(len(w) - 2 * n for w in K - A).items())))
PY
