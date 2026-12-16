#!/bin/bash
# Round 50, track exact: reproduction of research/round-50-exact.md.  Usage: round50_exact_runs.sh STEP (ring | tilecheck | controls |
# dr2 | mincap | pipe [SPLIT] | others | shape | lean).  Heavy steps run under nice -n 10 and ulimit -v 3000000, one at a time; timings are from this round.
# WD = a scratch directory holding bin/ (R48 dr2only = round49_exact_noc3.py build of round48_exact_dr3, R42 open42g guarded by
# round48_en_guard.py, exactly as in experiments/round49_exact_runs.sh steps 'build') and split/ (R49's round49_exact_split.py output).
set -e
E=$(cd "$(dirname "$0")" && pwd); REPO=$(dirname "$E"); R=$REPO/results
WD=${WD:?set WD to a scratch directory}
H="nice -n 10 bash -c"
mkdir -p $WD/ring $WD/runs $WD/mc
case "$1" in
ring)          # 5 min + 8 min: the ring / arc check, the singular-tiling survey, the per-pair tally
  $H "ulimit -v 3000000; python3 $E/round50_exact_ring.py test $R/round49_exact_s3_lam36_survivors.txt > $WD/ring/ring455.out"
  $H "ulimit -v 3000000; python3 $E/round50_exact_singular.py $R/round49_exact_s3_lam36_survivors.txt > $WD/ring/singular455.out"
  python3 $E/round50_exact_ringtally.py $WD/ring/ring455.out $WD/ring/singular455.out $R/round49_exact_s3_lam36_tally.txt.gz \
    > $R/round50_exact_ring455.txt                       # candidates: A 349, B 4, C 41, OPEN 9, OPEN-SINGULAR 52; pairs A 111, C 20, OPEN 44
  cp $WD/ring/singular455.out $R/round50_exact_singular455.txt ;;
tilecheck)     # 17 min: independent re-enumeration of the non-singular T_3 tilings (455 / 455 identical)
  $H "ulimit -v 3000000; python3 $E/round50_exact_tilecheck.py $R/round49_exact_s3_lam36_survivors.txt > $R/round50_exact_tilecheck455.txt" ;;
controls)      # 15 s: positive controls at sigma = 2 (16 / 16 open, the DP reproduces u in all 16)
  python3 $E/round50_exact_controls.py > $WD/controls.out ;;
dr2)           # DR2^full only (no C3) on the remaining closures; 85 min cap per file
  cd $WD
  for bL in e562_b32_s4:32 v20b_b25_s4:26 v20b_b26_s4:26 e562_b34_s4:34 v20b_b25_s3_lam5:26 v20b_b26_s3_lam5:26 e562_b34_s3_lam7:34 \
            v20b_b25_s3_lam2:26 v20b_b26_s3_lam2:26 e562_b34_s3_lam4:34 e562_b34_s3_lam1:34; do
    b=${bL%%:*}; L=${bL##*:}
    $H "ulimit -v 3000000; timeout 85m bin/dr2only --full --noc3 --maxsig 4 certify3 split/$b.txt $L > runs/dr2_$b.out"
  done ;;
mincap)        # every DR2^full word <= L other than u (field 'WORD[shape]' of MULTI lines), joined by open42g --mincap at cap L
  cd $WD
  grep -h "^CERT3" runs/dr2_*.out | python3 -c '
import sys
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]; L = f[f.index("L") + 1]
    for t in f:
        if "[" in t: print(W, u, t.split("[")[0], L, 3000000)' > mc/dr2_all.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/dr2_all.in > mc/dr2_all.out" ;;
pipe)          # V20b bwl 25 (default) or 26 (pipe v20b_b26_s3_lam5) at lambda3 = 5, L = 26: weak C3 (9 / 6 min) -> T_3 (4 / 5 min)
               # -> ring (4 min) -> singular test (2 min) -> per-pair verdicts.  Comments: bwl 25 numbers; bwl 26 in the report (3.2).
  cd $WD; mkdir -p c3; b=${2:-v20b_b25_s3_lam5}
  $H "ulimit -v 3000000; bin/dr3 --full certify3 split/$b.txt 26 > c3/c3_$b.out"   # 355 CAND3 (71,526 candidates), 5 EXACT1, 21 U3SITE
  grep " CAND3" c3/c3_$b.out > c3/cand_$b.txt
  $H "ulimit -v 3000000; bin/tile test c3/cand_$b.txt 3 > c3/t3_$b.out"           # 70,037 DROP, 1,489 KEEP
  python3 $E/round49_exact_tally.py c3/cand_$b.txt c3/t3_$b.out > c3/tally_$b.txt   # 212 pairs certified, 143 open
  sed -n '/^# kept/,$p' c3/tally_$b.txt | grep "^CERT3" | python3 -c '
import sys
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]
    for t in f:
        if t.startswith("NEW3:"): print("SURV W", W, "u", u, "v", t[5:])' > c3/surv_$b.txt
  $H "ulimit -v 3000000; python3 $E/round50_exact_ring.py test c3/surv_$b.txt > c3/ring_$b.out"   # A 1447, B 2, C 37, OPEN 3
  python3 - c3/ring_$b.out > c3/surv_${b}_dead.txt <<'PY'
import sys, ast, collections
per = {}
for ln in open(sys.argv[1]):
    f = ln.split(); per[(f[2], f[4], f[6])] = f[0]
pairs = collections.defaultdict(list)
for (W, u, v), s in per.items(): pairs[(W, u)].append(s)
for (W, u, v), s in per.items():
    if all(x == 'RING-DEAD' for x in pairs[(W, u)]): print('SURV W', W, 'u', u, 'v', v)
PY
  $H "ulimit -v 3000000; python3 $E/round50_exact_singular.py --singonly c3/surv_${b}_dead.txt > c3/sing_$b.out"   # 44 of 1,433 singular
  python3 $E/round50_exact_pipetally.py c3/c3_$b.out c3/tally_$b.txt c3/ring_$b.out c3/sing_$b.out ;;
others)        # 1 min: ring check + bead test + tiling recheck on R49's 167 unseparated T_3 survivors of V22 bwl 24 and E562 bwl 32
  cd $WD; mkdir -p oth
  python3 $E/round50_exact_othtally.py extract $WD/split > oth/surv.txt                         # 167 candidates (118 V22, 49 E562)
  $H "ulimit -v 3000000; python3 $E/round50_exact_ring.py test oth/surv.txt > oth/ring.out"    # A 148, B 2, C 17, OPEN 0
  $H "ulimit -v 3000000; python3 $E/round50_exact_singular.py --singonly oth/surv.txt > oth/sing.out"   # 1 singular
  $H "ulimit -v 3000000; python3 $E/round50_exact_tilecheck.py oth/surv.txt > oth/tchk.out"     # 167 / 167 OK
  python3 $E/round50_exact_othtally.py tally oth/surv.txt oth/ring.out oth/sing.out ;;          # V22: A 38, B 1, C 7; E562: A 27, C 6, OPEN 1
shape)         # 10 s: the shape of R49's non-exact F3 lines over all 30,751 sigma_max >= 3 lines
  python3 $E/round50_exact_shape.py $WD/split/*.txt
  python3 $E/round50_exact_shape.py --loose $WD/split/*.txt | tail -1 ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $REPO/lean; nice -n 5 lake env lean ACResearch/Round50/ExactRing.lean ;;
*) echo "usage: $0 ring|tilecheck|controls|dr2|mincap|pipe [SPLIT]|others|shape|lean"; exit 1 ;;
esac
