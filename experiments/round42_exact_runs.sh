#!/bin/bash
# Round 42, track exact: reproduction of every computation of research/round-42-exact.md.
# usage: WD=workdir bash experiments/round42_exact_runs.sh STEP
# WD must contain seeds/ (results/round30_bridgelemma_seeds.tar.gz and results/round36_torus_seeds.tar.gz unpacked, as for
# experiments/round39_undirected_run.sh), and directories runs/, sep/, q2/, q3/.  Round 39 inputs for step p2val (md5 sums in
# results/round39_undirected_runs.txt): V22SIG/V22CLS = sig_v22_b24_L28_u.txt / cls_v22_b24_L28_u.txt, V26SIG/V26CLS = sig_v20b_b26_L26_u.txt /
# cls_v20b_b26_L26_u.txt.  Heavy steps follow the compute rules (nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time).
# Steps:
#   build    open40 (round40_exact_open.cpp, the closure BFS), open42 (round42_exact_open.cpp: + --famfromsig, --hubtail), sepsearch, sepbatch,
#            lowindex, open37d (as in experiments/round37_exact_sep_pipeline.sh / round37_exact_infstab_pipeline.sh)
#   p1       phase 1: the BFS of V20b bwl 27 L 27 (Round 41's command, stdout line-buffered, no family test); writes the signature
#            runs/sig_v20b_b27_L27_u.txt and class dump runs/cls_v20b_b27_L27_u.txt (Round 41 md5: d84f9bb7..., 8b35f186...)
#   p2val    phase 2 on the Round 39 V22 bwl 24 and V20b bwl 26 signatures (compare with results/round39_undirected_runs.txt)
#   p2       phase 2 (family test + INFSTAB output) on the bwl 27 signature
#   sep      FAMOPEN cases -> separation certificate (round37 pipeline with the batched search), both checkers
#   infstab  INFSTAB block -> decision (round37_exact_infstab_pipeline.sh)
#   hub      HUBOPEN lines of phase 1 -> round36_fthree_hubcheck.py; the rest -> sepbatch MAT lines
#   hubtail  Lemma-S partners with R outside D of every signature node >= NMIN (bwl 26 validation; bwl 27 nodes >= 1,400,000)
#   outbound room left in Round 41's lost 4096-byte stdout buffer for event lines of the nodes the rerun did not reach
#   drcert   full Dehn-reduced partner sets of all distinct P3 pairs of the bwl 27 signature (4 chunks), then --mincap
#   ladder   two-column balanced ladders: least caps (C++) and the independent Python check
#   c7test   one-layer enumeration vs balls on C(7) \ P3 lines (heuristic test of Question 2)
#   census   piece data of the classes of the closures (--pieceinfo): brick walls possible iff 2 P4 >= |W|
#   lean     lake env lean ACResearch/Round42/ExactLadder.lean
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
cd "${WD:-.}"
H="nice -n 10 bash -c"
REF='1,3,0,-1;-1,0,1,1;-1,0,0,-1'
SIG=${SIG:-runs/sig_v20b_b27_L27_u.txt}; CLS=${CLS:-runs/cls_v20b_b27_L27_u.txt}
GR="P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43"
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -o open40 $E/round40_exact_open.cpp
  g++ -O2 -march=native -std=c++17 -o open42 $E/round42_exact_open.cpp
  gcc -O2 -o sepsearch $E/round36_coord_sepsearch.c
  gcc -O2 -o sepbatch $E/round42_exact_sepbatch.c
  g++ -O2 -o lowindex $E/round33_bridge4_lowindex.cpp
  g++ -O2 -march=native -std=c++17 -o open37d $E/round37_exact_open.cpp ;;
p1)
  $H "ulimit -v 3000000; timeout 5400 stdbuf -oL ./open40 --exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --sig $SIG --maxnodes 3000000 --dumpclasses $CLS --symbfs --symconnect --descend seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds > runs/run_v20b_b27_L27_p1.txt 2> runs/run_v20b_b27_L27_p1.err"
  md5sum $SIG $CLS ;;
p2val)
  $H "ulimit -v 3000000; ./open42 --exacttorus --ref '$REF' --wl 21 --bwl 24 --L 28 --famtest 32 100000 --famtestmax 20000 --famshow 100000 --infstab runs/inf_v22_p2.txt --symbfs --symconnect --famfromsig $V22SIG $V22CLS > runs/v22_p2.txt 2> runs/v22_p2.err"
  $H "ulimit -v 3000000; ./open42 --exacttorus --ref '$REF' --wl 21 --bwl 26 --L 26 --famtest 30 100000 --famtestmax 20000 --famshow 100000 --infstab runs/inf_v20b26_p2.txt --symbfs --symconnect --famfromsig $V26SIG $V26CLS > runs/v20b26_p2.txt 2> runs/v20b26_p2.err"
  grep '^# family test (' runs/v22_p2.txt runs/v20b26_p2.txt ;;
p2)
  $H "ulimit -v 3000000; ./open42 --exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --famtest 31 100000 --famtestmax 20000 --famshow 100000 --infstab runs/inf_v20b_b27_L27_p2.txt --symbfs --symconnect --famfromsig $SIG $CLS > runs/run_v20b_b27_L27_p2.txt 2> runs/run_v20b_b27_L27_p2.err"
  grep '^#' runs/run_v20b_b27_L27_p2.txt ;;
sep)
  PREV=""; for f in round37_exact_f3b21 round37_exact_f3b22 round37_exact_v20b25 round38_coverage_f3b21u round38_coverage_long230 round38_coverage_sampleB round38_coverage_scan30 round39_undirected_f3b21x round39_undirected_v20b25u round39_undirected_v20b26u round39_undirected_v22b24u round40_exact_v20a_b22_L32 round40_exact_v20c_b22_L28 round40_exact_v20c_b22_L30 round40_exact_u18a_b22_L28 round40_exact_v20c_b23_L28; do
    [ -f $ROOT/certificates/${f}_sep.txt ] && PREV="$PREV $ROOT/certificates/${f}_sep.txt"; done
  TAG=v20b27
  python3 $E/round37_exact_sep.py cases $TAG runs/run_v20b_b27_L27_p2.txt > sep/$TAG.cases
  python3 $E/round37_exact_sep.py reuse sep/$TAG.cases --prev $PREV > sep/$TAG.reuse; tail -1 sep/$TAG.reuse
  awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/$TAG.reuse > sep/$TAG.new
  $H "ulimit -v 3000000; timeout 3000 ./sepbatch $GR < sep/$TAG.new > sep/$TAG.sepout 2> sep/$TAG.seperr"
  # equality with the unbatched search on samples: head -20 / shuf -n 150 of sep/$TAG.new through ./sepsearch $GR and ./sepbatch $GR, diff
  grep NOTFOUND sep/$TAG.sepout | awk '{print $1}' > sep/$TAG.nf
  grep -F -w -f sep/$TAG.nf sep/$TAG.reuse | awk '$1=="NEW"' > sep/$TAG.nosep1
  awk '{print $3}' sep/$TAG.nosep1 | sort -u > sep/${TAG}_nosep_cls.txt
  $H "ulimit -v 3000000; timeout 900 ./lowindex 8 < sep/${TAG}_nosep_cls.txt > sep/${TAG}_nosep.lis"
  python3 $E/round37_exact_sep.py perm sep/$TAG.nosep1 sep/${TAG}_nosep.lis > sep/$TAG.perm
  python3 $E/round37_exact_sep.py assemble sep/$TAG.reuse sep/$TAG.sepout sep/$TAG.perm > sep/$TAG.cert
  # certificates/round42_exact_v20b27_sep.txt = 2 header lines + sep/$TAG.cert (+ the hub lines of step hub)
  (cd $ROOT && python3 experiments/round36_coord_sepcheck.py certificates/round42_exact_v20b27_sep.txt)
  python3 $E/round42_exact_sepcheck2.py $ROOT/certificates/round42_exact_v20b27_sep.txt ;;
infstab)
  WD=. bash $E/round37_exact_infstab_pipeline.sh v20b_b27_L27_p2 ;;
hub)
  grep '^HUBOPEN' runs/run_v20b_b27_L27_p1.txt > runs/v20b27.hubopen
  python3 $E/round36_fthree_hubcheck.py runs/v20b27.hubopen | tee runs/v20b27.hubcheck | tail -1
  grep 'NOT COVERED' runs/v20b27.hubcheck | awk '{print "hub27_" NR, "X", $(NF-2), $(NF-1), $NF}' > sep/hub27.new
  if [ -s sep/hub27.new ]; then $H "ulimit -v 3000000; timeout 900 ./sepbatch $GR < sep/hub27.new > sep/hub27.sepout"; cat sep/hub27.sepout; fi ;;
hubtail)
  # Lemma-S partners with R outside D for every node >= NMIN of a signature (validation: all nodes of Round 39's bwl 26 closure)
  $H "ulimit -v 3000000; timeout 5400 ./open42 --ref '$REF' --hubtail $V26SIG 0" > runs/hubtail_b26_all.txt
  $H "ulimit -v 3000000; timeout 5400 ./open42 --ref '$REF' --hubtail $SIG 1400000" > runs/hubtail_b27_1400k.txt
  tail -n 3 runs/hubtail_b26_all.txt runs/hubtail_b27_1400k.txt ;;
outbound)
  # what Round 41's lost 4096-byte stdout buffer leaves for event lines of the nodes the rerun did not reach (indirect bound)
  python3 $E/round42_exact_outbound.py $SIG 2342500 $(( $(wc -c < runs/run_v20b_b27_L27_p1.txt) - $(head -n 2 runs/run_v20b_b27_L27_p1.txt | wc -c) )) ;;
drcert)
  # P3 classes (not proper powers) of the signature, distinct (W, s) of their component lines, 4 random chunks
  awk '{print $1}' $CLS > q3/cls27.txt; ./open42 --pieceinfo q3/cls27.txt > q3/pi_v20b27.txt
  awk '$1=="PIECE" && $14==0 && $18==1 {print $2}' q3/pi_v20b27.txt > q3/p3cls_v20b27.txt   # pp 0, p3 1
  awk 'NR==FNR{p[$1]=1; next} $1=="C" && ($3 in p) {print $3, $4}' q3/p3cls_v20b27.txt $SIG | sort -u > q3/p3pairs_v20b27.txt
  shuf --random-source=<(yes 42) q3/p3pairs_v20b27.txt > q3/p3pairs_v20b27.shuf
  split -n l/4 -d -a 2 q3/p3pairs_v20b27.shuf q3/drchunk_
  for c in 00 01 02 03; do
    $H "ulimit -v 3000000; timeout 3000 python3 $E/round42_exact_drcert.py q3/drchunk_$c q3/drchunk_$c.mc > q3/drchunk_$c.out 2> q3/drchunk_$c.err"; tail -1 q3/drchunk_$c.out; done
  cat q3/drchunk_0?.mc > q3/dr27.mc
  if [ -s q3/dr27.mc ]; then $H "ulimit -v 3000000; ./open42 --mincap q3/dr27.mc > q3/dr27_mincap.out"; python3 $E/round41_exact_dr.py mincheck q3/dr27_mincap.out | tail -1; fi ;;
ladder)
  python3 $E/round42_exact_ladder2.py 2 1500 18 26 q3/l2b.in q3/l2b.data
  $H "ulimit -v 3000000; ./open42 --mincap q3/l2b.in > q3/l2b_all.out"
  python3 $E/round41_exact_dr.py mincheck q3/l2b_all.out | tail -1 ;;
c7test)
  # V26SIG: Round 39 V20b bwl 26 signature; B27SAMPLE: Round 41's 30,000-line sample of the bwl 27 signature (shuf seed 27)
  python3 $E/round42_exact_c7test.py pick $V26SIG 60 7 26 > q2/c7_b26.in
  python3 $E/round42_exact_c7test.py pick $B27SAMPLE 300 11 27 > q2/c7_b27.in
  $H "ulimit -v 3000000; ./open42 --ballwords q2/c7_b26.in > q2/c7_b26.balls; ./open42 --ballwords q2/c7_b27.in > q2/c7_b27.balls"
  python3 $E/round42_exact_c7test.py compare q2/c7_b26.balls 26 > q2/c7_b26.out; tail -1 q2/c7_b26.out
  python3 $E/round42_exact_c7test.py compare q2/c7_b27.balls 27 > q2/c7_b27.out; tail -1 q2/c7_b27.out ;;
census)
  # class lists: first field of each class dump (bwl 27: $CLS; Round 39 dumps for the other closures, F3: classes of f3x.sig)
  for t in "$@"; do :; done
  awk '{print $1}' $CLS > q3/cls27.txt; ./open42 --pieceinfo q3/cls27.txt > q3/pi_v20b27.txt
  awk '$1=="PIECE" && $14==0 && $18==1 {n++; if (2*$12 >= $4) b++} END {print "P3 classes (not proper powers)", n, "with 2 P4 >= |W|", b}' q3/pi_v20b27.txt ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $ROOT/lean; nice -n 5 lake env lean ACResearch/Round42/ExactLadder.lean ;;
*) echo "unknown step $1"; exit 1 ;;
esac
