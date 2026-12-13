#!/bin/bash
# Round 26 nilpotent: |F| = 4 (trivial involution) fusion-rule quotients, all 16 t-sign patterns,
# chart w(0) = 1 with w(1), w(2), w(3) free, exactly over Q.
# usage (from the repository root): experiments/round26_nilpotent_f4charts.sh <workdir> [wvals] [tag]
#   wvals: chart, default 1,x,x,x (w(0) = 1); also x,1,x,x (w(1) = 1) and x,x,x,1 (w(3) = 1).
#   The chart w(2) = 1 of sign pattern e is the image of the chart w(1) = 1 of e with t(1), t(2) swapped,
#   because both rules are invariant under the colour swap 1 <-> 2.
# then: python3 -B experiments/round26_nilpotent_f4summ.py <workdir> <out.json> [tag]
W=$1; WV=${2:-1,x,x,x}; TAG=${3:-c0}; mkdir -p $W
for r in so3_6 fibfib; do
  for s in ++++ +++- ++-+ ++-- +-++ +-+- +--+ +--- -+++ -++- -+-+ -+-- --++ --+- ---+ ----; do
    t=$(echo $s | tr '+-' 'pm')
    comp=$W/${r}_${t}_${TAG}_q.sing
    [ -f $comp ] || python3 -B experiments/round26_nilpotent_gen.py --wvals $WV --rule $r -- triv4 $s $comp > /dev/null
    [ -s $W/${r}_${t}_${TAG}.txt ] || experiments/round26_nilpotent_slimgb.sh $comp $W/${r}_${t}_${TAG}.txt 600 slimgb > $W/${r}_${t}_${TAG}.slim.out 2>&1
    [ -f $W/dec_${r}_${t}_${TAG}.json ] || timeout 900 python3 -B experiments/round26_nilpotent_decomp.py $comp $W/${r}_${t}_${TAG}.txt --skipchar --alltests --timeout 800 --json $W/dec_${r}_${t}_${TAG}.json > $W/dec_${r}_${t}_${TAG}.log 2>&1
    echo "$r $s $TAG done $(date +%T)"
  done
done
