#!/bin/bash
# Round 57 en (research/round-57-en.md §2.2): copy of the scratch script sh/c98cand.sh (candidates of a Cl(9, 8) segment).
# Round 57 en: candidates of a (partial) Cl(9, 8) segment signature: classes not in Cl(9, 6) (and not in earlier parts),
# torus partners from the <= 48 orbit list (Round 54's t48), SL(2)-blind search (irrcount any, primes 7..103).
# usage: c98cand.sh SEG
E=/tmp/claude-0/s/481689775154/scratchpad/en57; R=/home/user/ac-conjecture-proof; cd $E || exit 1
SEG=$1; SIG=clo/runs/sig_en9_undd8_seg$SEG.txt; SIG6=/tmp/claude-0/s/481689775154/scratchpad/en52/capr/rerun/c6_n9/runs/sig_en9_undd6.txt
T=n9c8p$SEG
python3 $R/experiments/round52_en_famcand.py $SIG fam/t48.txt fam/$T.all
python3 - "$SIG6" "$SIG" "fam/$T.all.cand" "fam/$T" $SEG <<'PY'
import sys, glob, os
sig6, sig, cand, out, seg = sys.argv[1:6]
old = set(l.split()[2] for l in open(sig6) if l.startswith('C '))
prev = set()
for f in sorted(glob.glob('fam/n9c8p*.newcls')):
    if f != out + '.newcls': prev |= set(l.split()[0] for l in open(f))
cls = {}
for l in open(sig):
    if l.startswith('C '):
        f = l.split()
        if f[2] not in cls: cls[f[2]] = f[3]
new = [W for W in cls if W not in old and W not in prev]
with open(out + '.newcls', 'w') as fo:
    for W in new: fo.write(W + ' ' + cls[W] + '\n')
newset = set(new); n = np = 0
with open(out + '.cand', 'w') as fo:
    for l in open(cand):
        f = l.split()
        if f[0] in newset: fo.write(l); n += 1; np += len(f) - 2
print(f'classes in signature {len(cls)}; in Cl(9,6) {sum(1 for W in cls if W in old)}; in earlier parts {sum(1 for W in cls if W in prev and W not in old)}; new {len(new)}; new classes with candidates {n}; candidate pairs {np}')
PY
bin/irrcount any 7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103 < fam/$T.newcls > fam/$T.irr
echo "SL(2)-blind new classes (NONE for every prime 7..103): $(grep -c NONE fam/$T.irr)"; grep NONE fam/$T.irr | head
