#!/bin/bash
# (copy of the scratch driver; E and EXP are absolute paths of the scratch directory and of experiments/, adjust before use)
# binaries (in $E/bin): g++ -O2 -o pslsep experiments/round53_en_pslsep.cpp; g++ -O2 -o permsep experiments/round52_en_permsep.cpp;
#   g++ -O2 -o candrefl experiments/round52_en_candrefl.cpp  (and g++ -O2 -o sl3sep experiments/round54_en_sl3sep.cpp for section 3)
# Round 54 en: family-test pipeline for one slice: pipe.sh TAG SIG   (input fam/TAG.cand from round52_en_famcand.py)
# stages: PSL p<=37, S5-S7, PSL 41..73, S8, PSL 79..139; then hidden reflections of the survivors (candrefl)
E=/tmp/claude-0/s/481689775154/scratchpad/en54
EXP=/home/user/ac-conjecture-proof/experiments
cd $E
T=$1; SIG=$2
extract() {
python3 - "$1" "$2" <<'PY'
import sys
from collections import defaultdict
by=defaultdict(list); sW={}; W=None
for l in open(sys.argv[1]):
    f=l.split()
    if not f or l.startswith('#'): continue
    if not l.startswith(' '): W,s=f[0],f[1]; sW[W]=s; continue
    if f[1]=='OPEN': by[W].append(f[0])
with open(sys.argv[2],'w') as fo:
    for W,ts in by.items(): fo.write(W+' '+sW[W]+' '+' '.join(ts)+'\n')
print(sys.argv[2], 'classes', len(by), 'pairs', sum(len(v) for v in by.values()), flush=True)
PY
}
echo "start $(date)"
bin/pslsep 3,5,7,11,13,17,19,23,29,31,37 < fam/$T.cand > fam/$T.s0.psl; echo "PSL 3-37 done $(date)"
extract fam/$T.s0.psl fam/$T.s1.in
bin/permsep 5,6,7 < fam/$T.s1.in > fam/$T.s1.perm; echo "S5-S7 done $(date)"
extract fam/$T.s1.perm fam/$T.s2.in
bin/pslsep 41,43,47,53,59,61,67,71,73 < fam/$T.s2.in > fam/$T.s2.psl; echo "PSL 41-73 done $(date)"
extract fam/$T.s2.psl fam/$T.s3.in
bin/permsep 8 < fam/$T.s3.in > fam/$T.s3.perm; echo "S8 done $(date)"
extract fam/$T.s3.perm fam/$T.s4.in
bin/pslsep 79,83,89,97,101,103,107,109,113,127,131,137,139 < fam/$T.s4.in > fam/$T.s4.psl; echo "PSL 79-139 done $(date)"
extract fam/$T.s4.psl fam/$T.final.in
python3 $EXP/round53_en_mkrefl.py fam/$T.s4.psl $SIG > fam/$T.final.refl.in
bin/candrefl < fam/$T.final.refl.in > fam/$T.final.refl.out 2>/dev/null
python3 $EXP/round53_en_mkrefl.py fam/$T.s0.psl $SIG > fam/$T.s0.refl.in
bin/candrefl < fam/$T.s0.refl.in > fam/$T.s0.refl.out 2>/dev/null
echo "DONE $(date)"
