#!/bin/bash
# Round 52, track exact: reproduction of research/round-52-exact.md.  Usage: round52_exact_runs.sh STEP
#   (build | nofold | t4 | e562 | e562tally | u3 | lean)
# Heavy steps run under nice -n 10 and ulimit -v 3000000, one at a time; timings are from this round (shared 4-vCPU machine).
# WD = a scratch directory with split/ (R49's round49_exact_split.py output, as in experiments/round51_exact_runs.sh) and, for
# 'e562', R51's T_3 verdicts of the first 50,760 lambda3 = 7 candidates in pipe/t3_lam7_r51partial.out (R51 scratch
# t3_e562_b34_s3_lam7_0.out) and R51's weak C3 output pipe/c3_lam7.out (c3_e562_b34_s3_lam7.out; the CAND3 lines are
# pipe/cand_e562_b34_s3_lam7.txt).
set -e
E=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$E"); R=$REPO/results
WD=${WD:?set WD to a scratch directory}
H="nice -n 10 bash -c"
mkdir -p $WD/bin $WD/src $WD/ring $WD/pipe $WD/t4
cd $WD
case "$1" in
build)         # bin/tile (R49 T_sigma), bin/dr3 (R48 weak C3), bin/tile4r (rigorous T_4: R49's filter, no pocket tiles, no hanging-disc test)
  g++ -O2 -std=c++17 -o bin/tile $E/round49_exact_tile.cpp
  g++ -O2 -std=c++17 -o bin/dr3 $E/round48_exact_dr3.cpp
  python3 $E/round52_exact_t4patch.py $E/round49_exact_tile.cpp src/tile4r.cpp
  diff $E/round49_exact_tile.cpp src/tile4r.cpp || true          # exactly the two changes and one comment line
  g++ -O2 -std=c++17 -o bin/tile4r src/tile4r.cpp ;;
nofold)        # Lemma NF checks (results/round52_exact_nofold.txt): tree / cherry brute force (8 s), positive controls without escape
               # (15 s; 16 OPEN, 2 NA), the 44 candidates that only R51's loose escape kept (1 min; all NF-DEAD)
  $H "ulimit -v 3000000; python3 $E/round52_exact_nofold.py pocket 13" > ring/pocket13.out
  python3 $E/round52_exact_nofold.py controls > ring/nf_controls.out
  { awk '/^### ol/{f=1} /^## verbose/{f=0} f && /^OL-OPEN/' $R/round51_exact_onelayer.txt
    awk '/^## the Lemma 1L. program with Round 50.s loose escape/{f=1} /^## independent check/{f=0} f && /^OL-OPEN/' $R/round51_exact_closures.txt
  } | awk '{print "SURV W",$3,"u",$5,"v",$7}' | sort -u > ring/escdep.txt
  $H "ulimit -v 3000000; python3 $E/round52_exact_nofold.py test ring/escdep.txt" > ring/nf_escdep.out ;;
t4)            # rigorous T_4 on the seven sigma_max = 4 files (1 s - 5 min each) and the per-pair tallies (results/round52_exact_t4.txt)
  for x in e562_b32:32 v20b_b25:26 v20b_b26:26 f3_b21:26 v22_b24:28 e562_b34:34 v20b_b27:27; do
    b=${x%%:*}; L=${x##*:}
    $H "ulimit -v 3000000; timeout 12m bin/tile4r cand split/${b}_s4.txt $L 4 > t4/cand4r_$b.out"
  done
  T="python3 $E/round52_exact_t4tally.py"
  $T t4/cand4r_v20b_b27.out $R/round49_exact_sigma4_b27.txt "(3)" $R/round49_exact_sigma4_b27.txt > t4/tally_v20b_b27.txt
  for x in e562_b32 v20b_b25 v20b_b26 e562_b34; do $T t4/cand4r_$x.out $R/round50_exact_dr2.txt ${x}_s4 > t4/tally_$x.txt; done
  $T t4/cand4r_v22_b24.out $R/round49_exact_q3.txt v22_b24_s4 > t4/tally_v22_b24.txt
  $T t4/cand4r_f3_b21.out $R/round49_exact_q3b.txt f3_b21_s4+exact1 > t4/tally_f3_b21.txt ;;
e562)          # E562 bwl 34 (L = 34): T_3 on lambda3 = 7 resumed in 60-min segments (round52_exact_t3resume.py rem lists the candidates
               # without a verdict), Lemma 1L' without escape on the survivors, then weak C3 -> T_3 -> Lemma 1L' on lambda3 = 1 and 4.
               # This round: T_3 on lambda3 = 7 at 40-110 candidates / s (2 segments); then lambda3 = 1 (weak C3 5 min, T_3, NF), then NF
               # on the lambda3 = 7 survivors (0.5-1 / s; run in two parts, ring/nf_lam7_part{1,2}.out, concatenated to ring/nf_lam7.out);
               # lambda3 = 4 weak C3 not reached (its DR2 step alone took 40 min in R51).
  t3loop() {   # t3loop TAG CANDFILE [EXTRA_OUT]
    tag=$1; cand=$2
    for i in 1 2 3 4 5 6 7 8; do
      python3 $E/round52_exact_t3resume.py rem $cand pipe/t3_${tag}_seg*.out $3 > pipe/rem_${tag}.txt
      [ -s pipe/rem_${tag}.txt ] || return 0
      $H "ulimit -v 3000000; timeout 60m bin/tile test pipe/rem_${tag}.txt 3 > pipe/t3_${tag}_seg$i.out" || true
    done
  }
  nf() {       # nf TAG [EXTRA_OUT]
    cat pipe/t3_${1}_seg*.out $2 | grep "^KEEP" | awk '{print "SURV W", $3, "u", $5, "v", $7}' | sort -u > ring/surv_$1.txt
    $H "ulimit -v 3000000; timeout 85m python3 $E/round52_exact_nofold.py test ring/surv_$1.txt > ring/nf_$1.out"
  }
  c3() {
    for K in 0 1 2 3; do $H "ulimit -v 3000000; timeout 85m bin/dr3 --full certify3 split/e562_b34_s3_$1.txt 34 $K 4 > pipe/c3_${1}_$K.out"; done
    cat pipe/c3_${1}_[0-3].out > pipe/c3_$1.out; grep " CAND3" pipe/c3_$1.out > pipe/cand_$1.txt || true
  }
  t3loop lam7 pipe/cand_e562_b34_s3_lam7.txt pipe/t3_lam7_r51partial.out; nf lam7 pipe/t3_lam7_r51partial.out
  c3 lam1; t3loop lam1 pipe/cand_lam1.txt; nf lam1
  c3 lam4; t3loop lam4 pipe/cand_lam4.txt; nf lam4 ;;
e562tally)     # per-pair verdicts (R49 tally of T_3, R51 pipetally; NF-* lines read as OL-*); MULTI flags from R51's mincap runs
               # (WD/mc/multi_e562_b34_s3_lam{1,4}.out = R51 scratch mc/multi_e562_lam{1,4}.out; lambda3 = 7 has no further DR2 word;
               # pipe/c3_lam7.out = R51 scratch pipe/c3_e562_b34_s3_lam7.out)
  for b in lam7 lam1 lam4; do
    [ -s pipe/cand_$b.txt ] || [ $b = lam7 ] || continue
    cand=pipe/cand_$b.txt; extra=""; [ $b = lam7 ] && { cand=pipe/cand_e562_b34_s3_lam7.txt; extra=pipe/t3_lam7_r51partial.out; }
    python3 $E/round52_exact_t3resume.py merge $cand pipe/t3_${b}_seg*.out $extra > pipe/t3_$b.merged   # one verdict per candidate
    python3 $E/round49_exact_tally.py $cand pipe/t3_$b.merged > pipe/tally_$b.txt
    sed 's/^NF-/OL-/' ring/nf_$b.out > ring/ol_$b.out
    python3 $E/round51_exact_pipetally.py pipe/c3_$b.out pipe/tally_$b.txt ring/ol_$b.out mc/multi_e562_b34_s3_$b.out > pipe/pt_$b.txt
  done ;;
u3)            # U3SITE facts (results/round52_exact_u3.txt, < 1 min): 3-site occurrences, u-shell bound tau, flips
  zcat $R/round48_exact_s3_lam36.cert.gz | grep "^CERT3" | grep U3SITE > ring/b27_u3.txt
  python3 $E/round52_exact_u3.py count ring/b27_u3.txt > ring/b27_count.out
  python3 $E/round52_exact_u3.py flip ring/b27_u3.txt 27 > ring/b27_flip.out
  { zcat -f $R/round48_exact_s3_lam36.cert.gz $R/round48_exact_s3_lam0.cert.gz $R/round50_exact_dr2.txt $R/round49_exact_q3.txt \
        $R/round49_exact_q3b.txt $R/round49_exact_sigma4_b27.txt | grep "^CERT3" | grep U3SITE
    zcat -f $R/round50_exact_b25lam5.txt.gz $R/round50_exact_b26lam5.txt.gz $R/round51_exact_closures.txt | grep U3SITE | grep -v "^#"
  } > ring/all_u3_raw.txt
  python3 $E/round52_exact_u3.py count ring/all_u3_raw.txt > ring/all_count.out ;;
lean)          # 5 s: 23 theorems, no sorry, axioms propext / Classical.choice / Quot.sound
  export PATH=$HOME/.elan/bin:$PATH; cd $REPO/lean; nice -n 5 lake env lean ACResearch/Round52/ExactFold.lean ;;
*) echo "unknown step $1"; exit 1 ;;
esac
