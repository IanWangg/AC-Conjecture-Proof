#!/bin/bash
# Round 44, track exact: reproduction of research/round-44-exact.md (outputs and md5 sums in results/round44_exact_runs.txt).
# usage: WD=workdir bash experiments/round44_exact_runs.sh STEP [args]
# The working directory needs seeds/ (e562_A_c30.seeds, e562_B_c29.seeds from results/round36_torus_seeds.tar.gz;
# md5 0e3218b5..., ebc2a94c...); runs/, q1/, q2/, q3/ are created.  SIGS = directory holding the earlier closures' signatures
# (Round 39's undirected39/runs and Round 43's exact43/runs; md5 sums in results/round44_exact_runs.txt).
# Steps:
#   build    compile round43_exact_open.cpp (BFS with checkpoints, --capcls), round42_exact_open.cpp (phase 2, --pieceinfo,
#            --mincap, --ballwords) and round44_exact_pk.cpp (piece data P_1..P_7)
#   census   Question 2 (§2.1): component lines (W s) of the six closures, piece data of their classes, census table
#   r38      Question 2 (§2.2): Round 38's non-exact F3 lines (results/round38_coverage_scan30.txt) by piece structure, the
#            C(7) lines among them against DR_1 (balls + round44_exact_shell.py compare), joining caps vs max(|s|,|t|) + 2m
#   nonc7    Question 2 (§2.2): the 300 sampled non-C(7) lines (results/round44_exact_samples.txt): balls at cap L and L+2m+4
#   c2       Question 2 (§2.2): the 8 C(2) lines: balls at cap L and L+2m+4, joining caps of the new partners (--mincap)
#   twolayer Question 1 (§1.4-1.5): two-column ladders + one relator move; --mincap check of the findings
#   doublecap Question 1 (§1.5): double caps on two-column ladders
#   capvertex Question 1 (§1.5): double caps built from their inner vertex (targeted); two-column closures, --mincap + pycheck
#   ge       Question 1 (§1.4): balls of 300 random C(7) \ P3 lines with 2P2 >= n of V20b bwl 27 (cap 27 vs 27 + 2m + 4)
#   seg1     first segment of the E562 bwl 34 L 34 closure (BFS only; checkpoint after 2400 s; 90-minute limit)
#   segR K   resume segment K+1 from runs/ckK.bin (checkpoint after 2400 s, end checkpoint when the queue is exhausted)
#   capseg K CAPFILE  resume from the end checkpoint runs/ckK.bin with --capcls CAPFILE (re-explore listed classes at a higher cap)
#   sigcheck SIG     every end state of SIG in D (|D| = 12, E562's REF); classes of E562 bwl 32 L 32 contained in SIG
#   p2 SIG CLS TAG   phase 2 (family test + INFSTAB output) on a final signature (open42 --famfromsig)
#   dr SIG TAG       DR certification of the P3 pairs of SIG (round42_exact_drcert.py, 4 chunks) + --mincap for |DR| >= 2
#   caps TAG L       Theorem 3' caps: P3 classes whose DR certificate needs a cap above L -> q3/caps_TAG.txt (for capseg)
#   c7dr1 SIG TAG    (not run: Conjecture C7-DR is false) CONDITIONAL on Conjecture C7-DR: |DR_1| of the C(7) \ P3 pairs of SIG + --mincap for |DR_1| >= 2 (after dr)
#   lean     compile lean/ACResearch/Round44/ExactShell.lean
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
cd "${WD:-.}"
mkdir -p runs q1 q2 q3
H="nice -n 10 bash -c"
SIGS=${SIGS:-/tmp/claude-0/s/481689775154/scratchpad}
REF='-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1'
BFS="--exacttorus --ref '$REF' --wl 22 --bwl 34 --L 34 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 8000000 --symbfs --symconnect --descend --mcap 100000"
SEEDS="seeds/e562_A_c30.seeds seeds/e562_B_c29.seeds"
OLDE562=$SIGS/undirected39/runs/sig_e562_b32_L32_u.txt       # md5 080a304e98446ca93b15ff39c868fd4d (Round 39/41)
seg() {  # seg N [options]
  N=$1; shift
  $H "ulimit -v 3000000; timeout 5400 stdbuf -oL ./open43 $BFS --sig runs/sig_e562_b34_L34_s$N.txt --dumpclasses runs/cls_e562_b34_L34_s$N.txt $* $SEEDS > runs/seg$N.txt 2> runs/seg$N.err" || true
}
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -o open43 $E/round43_exact_open.cpp
  g++ -O2 -march=native -std=c++17 -o open42 $E/round42_exact_open.cpp
  g++ -O2 -o pk $E/round44_exact_pk.cpp ;;
census)
  export LC_ALL=C
  for t in f3_b21:undirected39/runs/f3x.sig v20b_b25:undirected39/runs/sig_v20b_b25_L26_u.txt v20b_b26:undirected39/runs/sig_v20b_b26_L26_u.txt \
           v22_b24:undirected39/runs/sig_v22_b24_L28_u.txt e562_b32:undirected39/runs/sig_e562_b32_L32_u.txt v20b_b27:exact43/runs/sig_v20b_b27_L27_s3.txt; do
    tag=${t%%:*}; f=$SIGS/${t#*:}
    awk '$1=="C"{print $3, $4}' $f > q2/lines_$tag.txt; awk '{print $1}' q2/lines_$tag.txt | sort -u > q2/cls_$tag.txt
    ./pk < q2/cls_$tag.txt > q2/pk_$tag.txt
    python3 $E/round44_exact_shell.py census q2/pk_$tag.txt q2/lines_$tag.txt $tag
  done ;;
r38)
  python3 $E/round44_exact_shell.py r38 $ROOT/results/round38_coverage_scan30.txt q2/pk_f3_b21.txt > q2/r38class.txt; cat q2/r38class.txt
  awk '$1=="R38C7"{print $2, $3, $4, 400000, 26}' q2/r38class.txt > q2/r38c7.in
  $H "ulimit -v 3000000; ./open42 --ballwords q2/r38c7.in > q2/r38c7.ball"
  python3 $E/round44_exact_shell.py compare q2/r38c7.ball
  # joining caps of all 251 components: balls at cap max(26,|s|) and max(30,|s|), shortest new partner, --mincap, excess vs 2m
  python3 $E/round44_exact_shell.py r38balls $ROOT/results/round38_coverage_scan30.txt > q2/r38all_small.in 2> q2/r38all_big.in
  for k in small big; do $H "ulimit -v 2000000; timeout 900 ./open42 --ballwords q2/r38all_$k.in > q2/r38all_$k.ball"; done
  python3 $E/round44_exact_shell.py shortestnew q2/r38all_small.ball q2/r38all_big.ball > q2/r38all_mincap.in
  $H "ulimit -v 2500000; timeout 600 ./open42 --mincap q2/r38all_mincap.in > q2/r38all_mincap.out"
  python3 $E/round44_exact_shell.py excess q2/r38all_mincap.out q2/pk_f3_b21.txt ;;
nonc7)
  # the sampled lines are in results/round44_exact_samples.txt (NONC7 v20b_b27 / f3_b21); balls at cap L and min(60, L+2m+4)
  for t in v20b_b27:27 f3_b21:26; do tag=${t%%:*}; L=${t##*:}
    awk -v T=$tag '$1=="NONC7" && $2==T {print $3, $4}' $ROOT/results/round44_exact_samples.txt > q2/nonc7_$tag.txt
    python3 $E/round44_exact_shell.py ballin q2/nonc7_$tag.txt $L 0 > q2/nc_${tag}_small.in
    python3 $E/round44_exact_shell.py ballin q2/nonc7_$tag.txt $L 60 > q2/nc_${tag}_big.in
    for k in small big; do $H "ulimit -v 2000000; timeout 1200 ./open42 --ballwords q2/nc_${tag}_$k.in > q2/nc_${tag}_$k.ball"; done
    python3 $E/round44_exact_shell.py nccmp q2/nc_${tag}_small.ball q2/nc_${tag}_big.ball q2/pk_$tag.txt
  done ;;
c2)
  for t in f3_b21:26:50 v20b_b27:27:64; do tag=${t%%:*}; L=$(echo $t | cut -d: -f2); B=$(echo $t | cut -d: -f3)
    awk 'NR==FNR{for(i=3;i<NF;i+=2) d[$i]=$(i+1); if (d["P2"]>=d["n"] && d["pp"]==0) c[$2]=1; next} ($1 in c)' q2/pk_$tag.txt q2/lines_$tag.txt > q2/c2_$tag.lines
  done
  ( python3 $E/round44_exact_shell.py ballin q2/c2_f3_b21.lines 26 0; python3 $E/round44_exact_shell.py ballin q2/c2_v20b_b27.lines 27 0 ) > q2/c2_small.in
  ( python3 $E/round44_exact_shell.py ballin q2/c2_f3_b21.lines 26 64; python3 $E/round44_exact_shell.py ballin q2/c2_v20b_b27.lines 27 64 ) > q2/c2_big.in
  for k in small big; do $H "ulimit -v 2000000; timeout 1500 ./open42 --ballwords q2/c2_$k.in > q2/c2_$k.ball"; done
  python3 $E/round44_exact_shell.py nccmp q2/c2_small.ball q2/c2_big.ball q2/pk_f3_b21.txt
  python3 $E/round44_exact_shell.py newpairs q2/c2_small.ball q2/c2_big.ball 50 > q2/c2_mincap.in
  $H "ulimit -v 3000000; timeout 900 ./open42 --mincap q2/c2_mincap.in" ;;
twolayer)
  # class lists: results/round44_exact_samples.txt (SELCLS = run 1, SELCLS2 = run 2)
  awk '$1=="SELCLS"{print $2, $3}' $ROOT/results/round44_exact_samples.txt > q1/selcls.txt
  awk '$1=="SELCLS2"{print $2, $3}' $ROOT/results/round44_exact_samples.txt > q1/selcls2.txt
  $H "ulimit -v 2000000; timeout 2400 python3 $E/round44_exact_shell.py twolayer 44 300 q1/selcls.txt > q1/twolayer.txt" || true
  # run 2 as executed stopped in class 210 of 250 (ValueError in randint, fixed since: such splits are skipped, which leaves the
  # random sequence of classes 1-209 unchanged); classes 208-250 were then run separately as run 2b with the same seed
  $H "ulimit -v 2000000; timeout 2400 python3 $E/round44_exact_shell.py twolayer 46 200 q1/selcls2.txt > q1/twolayer2.txt" || true
  awk 'NR>207' q1/selcls2.txt > q1/selcls2_tail.txt
  $H "ulimit -v 2000000; timeout 900 python3 $E/round44_exact_shell.py twolayer 46 200 q1/selcls2_tail.txt > q1/twolayer2b.txt" || true
  awk '$1=="TWOLAYER" && $4 ~ /2P2>=n/ {print $3, $14, $18, 60, 3000000}' q1/twolayer.txt > q1/tl_mincap_all.in
  ./open42 --mincap q1/tl_mincap_all.in > q1/tl_mincap_all.out
  # runs 2 and 2b: all findings
  cat q1/twolayer2.txt q1/twolayer2b.txt | awk '$1=="TWOLAYER" {print $3, $14, $18, 60, 3000000}' > q1/tl2_mincap.in
  ./open42 --mincap q1/tl2_mincap.in > q1/tl2_mincap.out
  # second check of the joining caps (independent Python ball computation)
  python3 $E/round44_exact_shell.py pycheck q1/tl_mincap_all.out > q1/tl_pycheck_all.out; tail -1 q1/tl_pycheck_all.out
  python3 $E/round44_exact_shell.py pycheck q1/tl2_mincap.out > q1/tl2_pycheck.out; tail -1 q1/tl2_pycheck.out ;;
ge)
  # §1.4: 300 random C(7) \ P3 lines of V20b bwl 27 with 2P2 >= n (the GE lines of results/round44_exact_samples.txt; regenerated
  # here from the census files of step census): balls at cap 27 and min(60, 27 + 2m + 4), comparison (a partner <= 27 found only at the bigger cap
  # would be a NONEXACT line; there is none)
  awk '{for(i=3;i<NF;i+=2) d[$i]=$(i+1); if (2*d["P3"]>=d["n"] && d["P6"]<d["n"] && d["pp"]==0 && 2*d["P2"]>=d["n"]) print $2}' q2/pk_v20b_b27.txt > q2/ge_cls_v20b_b27.txt
  awk 'NR==FNR{p[$1]=1; next} ($1 in p)' q2/ge_cls_v20b_b27.txt q2/lines_v20b_b27.txt | sort -u > q2/ge_pairs_v20b_b27.txt
  shuf -n 300 --random-source=<(yes 49) q2/ge_pairs_v20b_b27.txt > q2/ge_sample.txt
  python3 $E/round44_exact_shell.py ballin q2/ge_sample.txt 27 0 > q2/ge_small.in
  python3 $E/round44_exact_shell.py ballin q2/ge_sample.txt 27 60 > q2/ge_big.in
  for k in small big; do $H "ulimit -v 2000000; timeout 1200 ./open42 --ballwords q2/ge_$k.in > q2/ge_$k.ball"; done
  python3 $E/round44_exact_shell.py nccmp q2/ge_small.ball q2/ge_big.ball q2/pk_v20b_b27.txt > q2/ge_cmp.txt; grep '^#' q2/ge_cmp.txt
  # second check: Python recomputation of the balls (all 300 cap-27 balls; only 1 bigger ball is small enough and below the
  # cap where the forward moves suffice, so the bigger balls rest on open42 alone)
  for k in small big; do python3 $E/round44_exact_shell.py ballpy q2/ge_$k.ball 3000 > q2/ge_${k}_ballpy.txt; tail -1 q2/ge_${k}_ballpy.txt; done ;;
capvertex)
  # §1.5: double caps built from their inner vertex x (targeted search, necessary word conditions at x, y, z; two-column closures):
  # the 196 distinct classes with 2P2 < n (SEL_LT) and the 123 distinct classes with 2P2 >= n of SELCLS and SELCLS2
  awk '$1=="SEL_LT"{print $2}' $ROOT/results/round44_exact_samples.txt | sort -u > q1/cv_lt.txt
  awk '($1=="SELCLS" || $1=="SELCLS2") && $3 ~ /ge/ {print $2}' $ROOT/results/round44_exact_samples.txt | sort -u > q1/cv_ge.txt
  for k in lt ge; do $H "ulimit -v 2000000; timeout 900 python3 $E/round44_exact_shell.py capvertex q1/cv_$k.txt > q1/capvertex_$k.txt"; tail -1 q1/capvertex_$k.txt; done
  awk '$1=="CAPCLOSED"{print $3, $14, $16, 60, 3000000}' q1/capvertex_ge.txt > q1/capclosed_mincap.in
  ./open42 --mincap q1/capclosed_mincap.in > q1/capclosed_mincap.out
  python3 $E/round44_exact_shell.py pycheck q1/capclosed_mincap.out > q1/capclosed_pycheck.out; tail -1 q1/capclosed_pycheck.out
  # larger samples (CV_E562LT / CV_V20BLT of results/round44_exact_samples.txt: 2,000 random classes with 2P2 < n each)
  awk '$1=="CV_E562LT"{print $2}' $ROOT/results/round44_exact_samples.txt > q1/cv_e562lt_2000.txt
  awk '$1=="CV_V20BLT"{print $2}' $ROOT/results/round44_exact_samples.txt > q1/cv_v20blt_2000.txt
  for k in e562lt_2000 v20blt_2000; do $H "ulimit -v 2000000; timeout 900 python3 $E/round44_exact_shell.py capvertex q1/cv_$k.txt > q1/capvertex_$k.txt"; tail -1 q1/capvertex_$k.txt; done
  awk '$1=="CAPCLOSED"{print $3, $14, $16, 60, 3000000}' q1/capvertex_v20blt_2000.txt > q1/capclosed_lt_mincap.in
  ./open42 --mincap q1/capclosed_lt_mincap.in > q1/capclosed_lt_mincap.out
  python3 $E/round44_exact_shell.py pycheck q1/capclosed_lt_mincap.out > q1/capclosed_lt_pycheck.out; tail -1 q1/capclosed_lt_pycheck.out
  # independent re-check from the definitions (C(7), not P3, 2P2 < n, u strongly reduced, v Dehn-reduced)
  python3 -I $E/round44_exact_indep.py q1/capvertex_v20blt_2000.txt > q1/capclosed_lt_indep.out; tail -1 q1/capclosed_lt_indep.out ;;
doublecap)
  awk '$1=="SEL_LT"{print $2, $3}' $ROOT/results/round44_exact_samples.txt > q1/sel_lt.txt
  $H "ulimit -v 2000000; timeout 2400 python3 $E/round44_exact_shell.py doublecap 48 60 q1/sel_lt.txt > q1/doublecap.txt" ;;
seg1) seg 1 --ckptfile runs/ck1.bin --ckpttime 2400 --ckptend ;;
segR) K=$2; seg $((K+1)) --resume runs/ck$K.bin --ckptfile runs/ck$((K+1)).bin --ckpttime 2400 --ckptend ;;
capseg) K=$2; seg $((K+1)) --resume runs/ck$K.bin --capcls $3 ;;
sigcheck)
  python3 $E/round44_exact_sigcheck.py $2 $OLDE562 "$REF" ;;
p2)
  SIG=$2; CLS=$3; TAG=$4
  $H "ulimit -v 3000000; ./open42 --exacttorus --ref '$REF' --wl 22 --bwl 34 --L 34 --famtest 38 100000 --famtestmax 20000 --famshow 100000 --infstab runs/inf_$TAG.txt --symbfs --symconnect --famfromsig $SIG $CLS > runs/p2_$TAG.txt 2> runs/p2_$TAG.err"
  grep '^#' runs/p2_$TAG.txt ;;
dr)
  SIG=$2; TAG=$3; export LC_ALL=C
  awk '$1=="C"{print $3}' $SIG | sort -u > q3/cls_$TAG.txt; ./pk < q3/cls_$TAG.txt > q3/pk_$TAG.txt
  awk '{for(i=3;i<NF;i+=2) d[$i]=$(i+1); if (2*d["P3"]<d["n"] && d["pp"]==0) print $2}' q3/pk_$TAG.txt > q3/p3cls_$TAG.txt
  awk 'NR==FNR{p[$1]=1; next} $1=="C" && ($3 in p) {print $3, $4}' q3/p3cls_$TAG.txt $SIG | sort -u > q3/p3pairs_$TAG.txt
  wc -l < q3/p3pairs_$TAG.txt
  split -n l/4 -d q3/p3pairs_$TAG.txt q3/p3pairs_${TAG}_part
  for p in q3/p3pairs_${TAG}_part0?; do
    $H "ulimit -v 3000000; timeout 5000 python3 $E/round42_exact_drcert.py $p $p.mc > $p.out" || true; tail -1 $p.out
  done
  cat q3/p3pairs_${TAG}_part0?.mc > q3/dr_$TAG.mc
  if [ -s q3/dr_$TAG.mc ]; then $H "ulimit -v 3000000; ./open42 --mincap q3/dr_$TAG.mc > q3/dr_${TAG}_mincap.out"; fi
  # second check of the joining caps (Python, round41_exact_dr.py mincheck): 400 random MINCAP lines + every line with K > 34
  ( grep '^MINCAP' q3/dr_${TAG}_mincap.out | shuf -n 400 --random-source=<(yes 50); grep '^MINCAP' q3/dr_${TAG}_mincap.out | awk '{for(i=1;i<NF;i++) if ($i=="mincap") k=$(i+1); if (k+0 > 34) print}' ) | sort -u > q3/dr_mincheck.in
  $H "ulimit -v 2000000; timeout 1800 python3 $E/round41_exact_dr.py mincheck q3/dr_mincheck.in > q3/dr_mincheck.out"; tail -1 q3/dr_mincheck.out ;;
caps)
  # Theorem 3' caps: every P3 class with a pair (u, v), both of length <= L, joined only above L (or not at all up to CMAX) -> CAPFILE
  # "W K" for `capseg K' CAPFILE` (K = the largest joining cap of the class; 999 = not joined: handle by hand).  Iterate with the
  # new signature (sigcheck, p2, dr on the new P3 pairs) until the file stays empty.  E562 bwl 34 L 34: empty at the first step.
  TAG=$2; L=$3
  python3 - q3/dr_${TAG}_mincap.out $L q3/caps_$TAG.txt << 'PY'
import sys
caps = {}; L = int(sys.argv[2])
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0] != 'MINCAP': continue
    W = f[2]; mx = int(f[f.index('max') + 1]); mc = f[f.index('mincap') + 1]
    if mc.startswith('>'): caps[W] = 999; continue
    if int(mc) > L and mx <= L: caps[W] = max(caps.get(W, 0), int(mc))
with open(sys.argv[3], 'w') as o:
    for W in sorted(caps): o.write('%s %d\n' % (W, caps[W]))
print('classes needing a cap above %d: %d' % (L, len(caps)))
PY
  ;;
c7dr1)
  # CONDITIONAL (Conjecture C7-DR): |DR_1| of the C(7) \ P3 pairs of SIG (after `dr`, which writes q3/pk_TAG.txt).
  # NOT RUN in Round 44: Conjecture C7-DR is false (research/round-44-exact.md §1.5); FORCE=1 runs it anyway (informative only).
  if [ "${FORCE:-0}" != 1 ]; then echo "c7dr1: not run (Conjecture C7-DR is false; FORCE=1 to run)"; exit 0; fi
  SIG=$2; TAG=$3; export LC_ALL=C
  awk '{for(i=3;i<NF;i+=2) d[$i]=$(i+1); if (2*d["P3"]>=d["n"] && d["P6"]<d["n"] && d["pp"]==0) print $2, (2*d["P2"]<d["n"] ? "lt" : "ge")}' q3/pk_$TAG.txt > q3/c7cls_$TAG.txt
  awk 'NR==FNR{p[$1]=1; next} $1=="C" && ($3 in p) {print $3, $4}' q3/c7cls_$TAG.txt $SIG | sort -u > q3/c7pairs_$TAG.txt
  $H "ulimit -v 3000000; timeout 5000 python3 $E/round44_exact_shell.py c7dr1 q3/c7pairs_$TAG.txt q3/c7dr1_$TAG.mc > q3/c7dr1_$TAG.out"
  tail -1 q3/c7dr1_$TAG.out
  if [ -s q3/c7dr1_$TAG.mc ]; then $H "ulimit -v 3000000; ./open42 --mincap q3/c7dr1_$TAG.mc > q3/c7dr1_${TAG}_mincap.out"; fi ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $ROOT/lean; nice -n 5 lake env lean ACResearch/Round44/ExactShell.lean ;;
*) echo "unknown step $1"; exit 1 ;;
esac
