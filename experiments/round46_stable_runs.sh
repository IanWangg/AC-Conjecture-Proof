#!/bin/bash
# Round 46 `stable` (research/round-46-stable.md): the job chain.
#   bash round46_stable_runs.sh S PART [args]     S = scratch directory (absolute)
# Heavy parts follow the compute rules: nice -n 10, ulimit -v 3000000, one at a time, each under 90 minutes; the census
# is resumable (one output file per 1-skeleton, ending in an END line; finished skeleta are skipped on restart).
#
#   build                 compile round46_stable_census.cpp to S/bin/census
#   skel                  connected 4-regular multigraphs, V = 1..7 (FQW's order: decreasing D(A))
#   skel2 V               the same in the refined canonical form, richest skeleta first (used for V = 8)
#   census V              all-twisted chi = 1 classes on every skeleton of census/skelV.txt (V = 7: about 6 minutes)
#   cells V F             the same with F cells instead of V + 1 (the F-variants of section 3.1)
#   summary V             totals, (monogon, bigon) profile, acyclic list census/acycV.txt
#   fqwcheck V            per-skeleton comparison with FQW's CSV tables (V <= 6)
#   count V FILE          number of covering pairing assignments per class (+ rainbow spanning trees with --tree)
#   member                Round 45's 1,791 V = 7 sample classes must be in the V = 7 census (independent Python)
#   recheck V N           N random acyclic classes re-derived by the independent Python checker
#   tree V N              Theorem B's steps checked by the independent Python checker on N acyclic classes
#   random                Theorem B on random face pairings with any twisting (V = 3..6)
#   v8member              Round 45's 360 V = 8 samples located on skeleta; found iff their skeleton is finished
#   graphlemma            Lemma 1.4 (Euler circuit replay), Remark 1.5 (formula, bipartite inequality), V <= 7
set -e
S=$1
PART=$2
R=/home/user/ac-conjecture-proof
E=$R/experiments
H="nice -n 10"
FQW=${FQW:-/tmp/claude-0/s/481689775154/scratchpad/public44/dl_fqw/repo}
mkdir -p "$S" "$S/bin" "$S/census" "$S/cells"
cd "$S"
case "$PART" in
build)
  g++ -O2 -march=native -std=c++17 -o bin/census $E/round46_stable_census.cpp
  ;;
skel)
  for v in 1 2 3 4 5 6 7; do $H bash -c "ulimit -v 3000000; ./bin/census skel $v" > census/skel$v.txt; done
  ;;
skel2)
  # V = 8: 1,635 skeleta in about 8 minutes; census/skel8.txt is this list
  V=$3
  $H bash -c "ulimit -v 3000000; ./bin/census skel2 $V" > census/skel2_$V.txt
  ;;
census)
  V=$3
  n=$(wc -l < census/skel$V.txt)
  $H bash -c "ulimit -v 3000000
    for k in \$(seq 1 $n); do
      f=census/v${V}_s\$k.txt
      if [ -f \$f ] && grep -q '^END' \$f; then continue; fi
      ./bin/census enum $V census/skel$V.txt \$k \$f 2>> census/v$V.log
    done"
  ;;
cells)
  V=$3
  F=$4
  n=$(wc -l < census/skel$V.txt)
  $H bash -c "ulimit -v 3000000
    for k in \$(seq 1 $n); do
      f=cells/v${V}_F${F}_s\$k.txt
      if [ -f \$f ] && grep -q '^END' \$f; then continue; fi
      ./bin/census enum $V census/skel$V.txt \$k \$f --cells $F 2>/dev/null
    done"
  cat cells/v${V}_F${F}_s*.txt | grep '^END' | awk -v V=$V -v F=$F '{for(i=2;i<=NF;i++){split($i,a,"="); s[a[1]]+=a[2]}}
    END {print "V="V, "F="F, "classes="s["classes"], "nopc="s["nopc"], "nodes="s["nodes"]}'
  ;;
summary)
  V=$3
  python3 -B $E/round46_stable_censussum.py census $V census/acyc$V.txt > census/summary$V.txt
  ;;
fqwcheck)
  V=$3
  python3 -I -B $E/round46_stable_fqwcount.py $FQW $V census
  ;;
count)
  # e.g. count 7 census/acyc7.txt --tree ; for all chi = 1 classes use a file of lines "0 0 0 x SIGNATURE"
  V=$3
  FILE=$4
  $H bash -c "ulimit -v 3000000; ./bin/census count $V $FILE $5"
  ;;
member)
  zcat $R/results/round45_stable_v7_angles.txt.gz | awk '$1=="8" && $2=="7"' > r45_v7.lt
  $H python3 -I $E/round46_stable_crosscheck.py member r45_v7.lt census/acyc7.txt | tail -1
  ;;
recheck)
  $H python3 -B $E/round46_stable_crosscheck.py recheck census/acyc$3.txt $3 --sample $4 --seed 46 | tail -1
  ;;
tree)
  $H python3 -B $E/round46_stable_crosscheck.py tree census/acyc$3.txt $3 --sample $4 --seed 4646 | tail -1
  ;;
v8member)
  # Round 45's 360 V = 8 sample classes: locate their skeleton in census/skel8.txt (refined canonical form via
  # `census canon 8`) and check that exactly those on finished skeleta occur in the partial census
  zcat $R/results/round45_stable_v7_angles.txt.gz | awk '$1=="9" && $2=="8"' > r45_v8.lt
  for f in census/v8_s*.txt*; do
    k=$(echo $f | sed 's/.*v8_s\([0-9]*\)\.txt.*/\1/')
    if zcat -f $f | grep -q '^END'; then zcat -f $f | awk -v k=$k '$1=="C" && $2=="1" {print k, $4, $5, $6, $7}'; fi
  done > census/acyc8_partial.txt
  last=$(awk '{print $1}' census/acyc8_partial.txt | sort -n | tail -1)
  python3 -I $E/round46_stable_crosscheck.py adj r45_v8.lt > r45_v8_adj.txt
  cut -d' ' -f1-8 r45_v8_adj.txt | ./bin/census canon 8 > r45_v8_canon.txt
  awk 'NR==FNR{idx[$0]=NR; next} {print ($0 in idx) ? idx[$0] : "NONE"}' census/skel8.txt r45_v8_canon.txt > r45_v8_k.txt
  awk '{print $9}' r45_v8_adj.txt | paste r45_v8_k.txt - | awk 'NR==FNR{have[$5]=1; next} {print $1, ($2 in have)}' \
    census/acyc8_partial.txt - | awk -v last=$last '{print ($1 <= last ? "finished-skeleton" : "unfinished-skeleton"),
    ($2 == 1 ? "found" : "missing")}' | sort | uniq -c
  ;;
random)
  for v in 3 4; do $H python3 -B $E/round46_stable_crosscheck.py random $v 100000 --seed 46 | tail -1; done
  for v in 5 6; do $H python3 -B $E/round46_stable_crosscheck.py random $v 300000 --seed 46 | tail -1; done
  ;;
graphlemma)
  for v in 1 2 3 4 5 6 7; do
    $H python3 -B $E/round46_stable_graphlemma.py zu census/skel$v.txt | tail -1
    $H python3 -B $E/round46_stable_graphlemma.py euler census/skel$v.txt | tail -1
  done
  $H python3 -B $E/round46_stable_graphlemma.py bip --trials 20000 --seed 46
  ;;
*)
  echo "unknown part $PART"; exit 1 ;;
esac
