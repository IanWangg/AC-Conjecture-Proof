#!/bin/bash
# Round 38 `stable`: three-colour normal forms at a fixed pair of weights (research/round-38-stable.md, section 3.2).
# Usage (in a directory holding IDEAL.sing written by `round38_stable_tv3.py ideal IDEAL.sing` and the state sums
# b3c4_tw1_sums.txt, b3c4_tw2_sums.txt, sums_{c4,r137,r107}_tw2.txt written by `round38_stable_tv3.py sums`;
# for the weak rule export TV3RULE=weak for both steps):
#   bash round38_stable_tv3sweep.sh IDEAL.sing W1 W2 TAG
# J = I_BE + (w1 - W1, w2 - W2) contains I_BE, so normal forms modulo J are T-invariants.
X=$(dirname "$0")/round38_stable_tv3.py
IDEAL=$1; W1=$2; W2=$3; TAG=$4
sed "s/^ideal I = \(.*\);$/ideal I0 = \1;\nideal I = I0, w1-($W1), w2-($W2);/" $IDEAL | sed "s/$IDEAL.std/spec_$TAG.std/" > spec_$TAG.sing
timeout 120 Singular -q spec_$TAG.sing > spec_$TAG.out 2>&1
echo "== ($W1,$W2) $TAG: $(tr '\n' ' ' < spec_$TAG.out)"
[ -s spec_$TAG.std ] || exit 0
for f in b3c4_tw1 b3c4_tw2; do python3 -B $X reduce ${f}_sums.txt nf_${TAG}_$f.txt --std spec_$TAG.std; done
for c in c4 r137 r107; do python3 -B $X reduce sums_${c}_tw2.txt nf_${TAG}_$c.txt --std spec_$TAG.std; done
python3 - $TAG <<'PY'
import sys
tag = sys.argv[1]
def nfs(f): return [l.split(None, 2)[2].strip() for l in open(f) if len(l.split(None, 2)) == 3]
b1 = nfs('nf_%s_b3c4_tw1.txt' % tag); b2 = nfs('nf_%s_b3c4_tw2.txt' % tag)
print('  B3 tw1: %d classes, %d distinct NF; B3 tw2: %d classes, %d distinct NF' % (len(b1), len(set(b1)), len(b2), len(set(b2))))
for c in ('c4', 'r137', 'r107'):
    v = nfs('nf_%s_%s.txt' % (tag, c))
    print('  %s tw2: %d classes, %d distinct, %d equal to a B3 tw2 NF' % (c, len(v), len(set(v)), sum(1 for x in v if x in set(b2))))
PY
