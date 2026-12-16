#!/bin/bash
# Round 51, track exact: reproduction of research/round-51-exact.md.  Usage: round51_exact_runs.sh STEP
#   (bead | onelayer | controls | tally | closures [FILE:L] | mincap | dr2 | lean)
# Heavy steps run under nice -n 10 and ulimit -v 3000000, one at a time; timings are from this round (shared 4-vCPU machine).
# WD = a scratch directory holding bin/ (as in experiments/round50_exact_runs.sh: R48 dr3 and dr2only = round49_exact_noc3.py build of
# round48_exact_dr3, R49 tile = round49_exact_tile.cpp, R42 open42g guarded by round48_en_guard.py, built as in
# experiments/round49_exact_runs.sh step 'build') and split/ (R49's round49_exact_split.py output).
set -e
E=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$E"); R=$REPO/results
WD=${WD:?set WD to a scratch directory}
H="nice -n 10 bash -c"
mkdir -p $WD/ring $WD/pipe $WD/mc $WD/dr2
case "$1" in
bead)          # 21 s: singular T_3 tilings + per-bead checks on Round 50's 52 OPEN-SINGULAR candidates of V20b bwl 27 (45 dead, 7 open)
  grep "^OPEN-SINGULAR " $R/round50_exact_ring455.txt | awk '{print "SURV W", $4, "u", $6, "v", $8}' > $WD/ring/sing52.txt
  $H "ulimit -v 3000000; python3 $E/round51_exact_bead.py test $WD/ring/sing52.txt > $WD/ring/bead52.out" ;;
onelayer)      # Lemma 1L' / S0 program (aligned fold escape) on the candidates Round 50 left at level C, OPEN or with bead tilings:
               # V20b bwl 27 (102, 7 min), lambda3 = 5 bwl 25 (129, 2 min) / bwl 26 (165, 6 min), others (18, 1 min).
               # OL_FOLD=loose reproduces the runs with Round 50's escape.
  for x in ring455:round50_exact_ring455.txt b25:round50_exact_b25lam5.txt.gz b26:round50_exact_b26lam5.txt.gz oth:round50_exact_others.txt; do
    f=${x%%:*}; src=${x#*:}
    python3 $E/round51_exact_select.py $R/$src > $WD/ring/sel_$f.txt
    $H "ulimit -v 3000000; python3 $E/round51_exact_onelayer.py test $WD/ring/sel_$f.txt > $WD/ring/olf_$f.out"
    $H "ulimit -v 3000000; python3 $E/round51_exact_bead.py test $WD/ring/sel_$f.txt > $WD/ring/bead_$f.out"
  done ;;
controls)      # 15 s: Round 46's genuine sigma = 2 partners: 16 / 16 open, each through a full-budget choice that satisfies Lemma 1L'
  python3 $E/round51_exact_onelayer.py controls > $WD/ring/controls.out ;;
tally)         # per-candidate levels and per-pair verdicts (results/round51_exact_*.txt)
  python3 $E/round51_exact_tally.py $R/round50_exact_ring455.txt $WD/ring/olf_ring455.out $WD/ring/bead_ring455.out > $R/round51_exact_v20b27.txt
  for f in b25:b25lam5.txt.gz b26:b26lam5.txt.gz oth:others.txt; do
    python3 $E/round51_exact_tally.py $R/round50_exact_${f#*:} $WD/ring/olf_${f%%:*}.out $WD/ring/bead_${f%%:*}.out > $R/round51_exact_${f%%:*}.txt
  done ;;
closures)      # weak C3 (dr3 --full certify3, 4 resumable chunks) -> T_3 (tile test, 4 chunks) -> tally -> Lemma 1L' program on the T_3
               # survivors; F3 lambda3 = 5 reuses Round 49's C3 output; V20b bwl 25 / 26 lambda3 = 2: C3 7 + 8 min, T_3 < 1 min each
  cd $WD; b=${2%%:*}; L=${2##*:}
  for K in 0 1 2 3; do $H "ulimit -v 3000000; timeout 85m bin/dr3 --full certify3 split/$b.txt $L $K 4 > pipe/c3_${b}_$K.out"; done
  cat pipe/c3_${b}_[0-3].out > pipe/c3_$b.out; grep " CAND3" pipe/c3_$b.out > pipe/cand_$b.txt || true
  for K in 0 1 2 3; do $H "ulimit -v 3000000; timeout 85m bin/tile test pipe/cand_$b.txt 3 $K 4 > pipe/t3_${b}_$K.out"; done
  cat pipe/t3_${b}_[0-3].out > pipe/t3_$b.out
  python3 $E/round49_exact_tally.py pipe/cand_$b.txt pipe/t3_$b.out > pipe/tally_$b.txt
  grep "^KEEP" pipe/t3_$b.out | awk '{print "SURV W", $3, "u", $5, "v", $7}' | sort -u > ring/surv_$b.txt
  $H "ulimit -v 3000000; python3 $E/round51_exact_onelayer.py test ring/surv_$b.txt > ring/olf_$b.out"
  # per-pair verdicts (after the mincap step for the MULTI flags): V20b bwl 25 / 26 lambda3 = 2: 1L' program 2 + 3 min
  python3 $E/round51_exact_pipetally.py pipe/c3_$b.out pipe/tally_$b.txt ring/olf_$b.out mc/multi_$b.out > pipe/pt_$b.txt ;;
mincap)        # every DR2^full word <= L other than u (field 'WORD[shape]' of the certify3 lines) joined by open42g --mincap (< 1 s),
               # then the independent check of every join with R36's round36_peak_frozen.connect (round51_exact_joincheck.py, < 1 s)
  cd $WD
  for b in f3_b21_s3_lam5 v20b_b25_s3_lam2 v20b_b26_s3_lam2 e562_b34_s3_lam7 e562_b34_s3_lam4 e562_b34_s3_lam1; do
    case $b in e562_b34_s3_lam4|e562_b34_s3_lam1) src="dr2/dr2_${b}_[0-3].out";; *) src=pipe/c3_$b.out;; esac
    grep -h "^CERT3" $src | python3 -c '
import sys
seen = set()
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]; L = f[f.index("L") + 1]
    for t in f:
        if "[" in t and (W, u, t) not in seen: seen.add((W, u, t)); print(W, u, t.split("[")[0], L, 3000000)' > mc/multi_$b.in
    $H "ulimit -v 3000000; bin/open42g --mincap mc/multi_$b.in > mc/multi_$b.out"
  done
  python3 $E/round51_exact_joincheck.py mc/multi_*.out > mc/joincheck.out ;;
dr2)           # joins first (DR2^full only) on E562 bwl 34 lambda3 = 4, 1 in 4 resumable chunks each (8-12 min per chunk; this round:
               # lambda3 = 4: 8-12 min per chunk; lambda3 = 1: about 2 min per chunk)
  cd $WD
  for b in e562_b34_s3_lam4 e562_b34_s3_lam1; do for K in 0 1 2 3; do
    $H "ulimit -v 3000000; timeout 85m bin/dr2only --full --noc3 --maxsig 4 certify3 split/$b.txt 34 $K 4 > dr2/dr2_${b}_$K.out"
  done; done ;;
lean)          # 6 s: 29 theorems, no sorry, axioms propext / Classical.choice / Quot.sound
  export PATH=$HOME/.elan/bin:$PATH; cd $REPO/lean; nice -n 5 lake env lean ACResearch/Round51/ExactBead.lean ;;
*) echo "unknown step $1"; exit 1 ;;
esac
