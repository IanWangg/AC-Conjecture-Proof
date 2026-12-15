#!/bin/bash
# Round 43, track exact: reproduction of research/round-43-exact.md (results in results/round43_exact_runs.txt).
# usage: WD=workdir bash experiments/round43_exact_runs.sh STEP
# The working directory needs seeds/ (v20b_f0_c28.seeds, v20b_f1_c28.seeds, v22_f0_c28.seeds, v22_f1_c28.seeds from
# results/round30_bridgelemma_seeds.tar.gz and results/round36_torus_seeds.tar.gz), runs/, test/ (with a link test/seeds -> ../seeds),
# sep/, q2/, q3/.  Inputs of earlier rounds: R41SIG/R41CLS/R41ERR = Round 41's bwl 27 signature, class dump and stderr
# (md5 d84f9bb7..., 8b35f186...; results/round41_exact_runs.txt Part 5), R42P1ERR = Round 42's p1 stderr, R42P3CLS / R42P3PAIRS =
# Round 42's lists of the P3 classes and distinct P3 pairs of bwl 27 (round42_exact_runs.sh drcert: q3/p3cls_v20b27.txt, q3/p3pairs_v20b27.txt).
# Segments 1-3 were run with a binary of an earlier revision of round43_exact_open.cpp, which aborted (std::bad_alloc, exit 134) after
# writing the signature and the class dump, in the '# signature:' count line; the final source computes that line without string sets
# (same files, exit 0: results/round43_exact_runs.txt Part 3).
# Steps:
#   build    compile the BFS with checkpoints (round43_exact_open.cpp), Round 42's open42 and the separation tools
#   test     V22 bwl 24 L 28: one pass = Round 39's md5; checkpoint/resume at node 10000; three segments (time checkpoint, end
#            checkpoint, --capcls); --capcls (after the BFS) = --capclsinline (during the BFS) on 3,000 classes at cap 32
#   seg1     V20b bwl 27 L 27 (Round 41's command, line-buffered, no family test), checkpoint after 3600 s
#   seg2     resume, run to the end of the BFS queue, end checkpoint, post-BFS output (= Round 41's signature and class dump)
#   seg3     resume from the end checkpoint with --capcls q1caps.txt (cap 28 for the 2 non-exact P3 classes of Round 42 §1.6)
#   determ   progress lines of seg1 + seg2 against Round 41's and Round 42's
#   p2       phase 2 (family test + INFSTAB output) on the seg3 signature
#   sep      separation of the FAMOPEN cases not in Round 42's certificate
#   drnew    DR certification (round42_exact_drcert.py + --mincap) of the P3 pairs of the seg3 signature not in Round 42's list
#   sigcheck independent check of the end states of the seg3 signature (round41_exact_sigcheck.py)
#   brick    synthetic brick walls through --mincap (Question 3)
#   c7       C(7) \ P3 lines whose Dehn reduction has a 3-site: one-layer enumeration vs large balls (Question 2)
#   lean     lake env lean ACResearch/Round43/ExactBrick.lean and ExactC7.lean
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
cd "${WD:-.}"
H="nice -n 10 bash -c"
REF='1,3,0,-1;-1,0,1,1;-1,0,0,-1'
GR="P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43"
BFS="--exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 3000000 --symbfs --symconnect --descend"
SEEDS="seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds"
seg() {  # seg N [options]: one segment, 90-minute limit, line-buffered stdout
  N=$1; shift
  $H "ulimit -v 3000000; timeout 5400 stdbuf -oL ./open43 $BFS --sig runs/sig_v20b_b27_L27_s$N.txt --dumpclasses runs/cls_v20b_b27_L27_s$N.txt $* $SEEDS > runs/seg$N.txt 2> runs/seg$N.err" || true
}
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -o open43 $E/round43_exact_open.cpp
  g++ -O2 -march=native -std=c++17 -o open42 $E/round42_exact_open.cpp
  gcc -O2 -o sepsearch $E/round36_coord_sepsearch.c
  gcc -O2 -o sepbatch $E/round42_exact_sepbatch.c
  g++ -O2 -o lowindex $E/round33_bridge4_lowindex.cpp ;;
test)
  V22="--exacttorus --ref '$REF' --wl 21 --bwl 24 --L 28 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 3000000 --symbfs --symconnect --descend"
  V22S="seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds"
  t() { T=$1; shift; (cd test && $H "ulimit -v 3000000; ../open43 $V22 --sig sig_$T.txt --dumpclasses cls_$T.txt $* $V22S > out_$T.txt 2> err_$T.txt"); }
  t full                                                    # = Round 39: sig 85ec7cf5..., cls 749f14ee...
  t seg1 --ckptfile ckA.bin --ckptnode 10000; t seg2 --resume ckA.bin
  t sA --ckptfile ckA.bin --ckpttime 5; t sB --resume ckA.bin --ckptfile ckB.bin --ckptend; t sC --resume ckB.bin --capcls $ROOT/results/round43_exact_v22_sel32.txt
  t capx --capcls $ROOT/results/round43_exact_v22_sel32.txt; t capi --capclsinline $ROOT/results/round43_exact_v22_sel32.txt
  (cd test && md5sum sig_full.txt sig_seg2.txt sig_sB.txt cls_full.txt cls_seg2.txt cls_sB.txt sig_capx.txt sig_sC.txt cls_capx.txt cls_sC.txt)
  python3 $E/round38_coverage_sigcompare.py test/sig_capx.txt test/sig_capi.txt ;;
seg1) seg 1 --ckptfile runs/ck1.bin --ckpttime 3600 ;;
seg2) seg 2 --resume runs/ck1.bin --ckptfile runs/ck2.bin --ckptend --ckpttime 4800 ;;   # signature / class dump = Round 41's (md5 above)
seg3)
  printf 'xxxyXYYXYXXyXyxYYxyyxYxxyyy 28\nxxxxxyxYXyyyXXXXXYYXYXyxyXy 28\n' > q1caps.txt
  seg 3 --resume runs/ck2.bin --capcls q1caps.txt ;;
determ)
  cat runs/seg1.err runs/seg2.err | grep '^# node ' | awk '{print $3, $5}' | tr -d , > runs/s12.prog
  grep '^# node ' $R41ERR | awk '{print $3, $5}' | tr -d , > runs/r41.prog
  grep '^# node ' $R42P1ERR | awk '{print $3, $5}' | tr -d , > runs/r42.prog
  join runs/s12.prog runs/r41.prog | awk '$2!=$3{d++} END{print "vs Round 41: common", NR, "different", d+0}'
  join runs/s12.prog runs/r42.prog | awk '$2!=$3{d++} END{print "vs Round 42: common", NR, "different", d+0}'
  md5sum runs/sig_v20b_b27_L27_s2.txt runs/cls_v20b_b27_L27_s2.txt $R41SIG $R41CLS ;;
p2)
  $H "ulimit -v 3000000; ./open42 --exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --famtest 31 100000 --famtestmax 20000 --famshow 100000 --infstab runs/inf_v20b_b27_L27_s3p2.txt --symbfs --symconnect --famfromsig runs/sig_v20b_b27_L27_s3.txt runs/cls_v20b_b27_L27_s3.txt > runs/run_v20b_b27_L27_s3p2.txt 2> runs/run_v20b_b27_L27_s3p2.err"
  grep '^#' runs/run_v20b_b27_L27_s3p2.txt ;;
sep)
  TAG=v20b27s3
  python3 $E/round37_exact_sep.py cases $TAG runs/run_v20b_b27_L27_s3p2.txt > sep/$TAG.cases
  python3 $E/round37_exact_sep.py reuse sep/$TAG.cases --prev $ROOT/certificates/round42_exact_v20b27_sep.txt > sep/$TAG.reuse; tail -1 sep/$TAG.reuse
  awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/$TAG.reuse > sep/$TAG.new
  if [ -s sep/$TAG.new ]; then $H "ulimit -v 3000000; timeout 3000 ./sepbatch $GR < sep/$TAG.new > sep/$TAG.sepout 2> sep/$TAG.seperr"; else : > sep/$TAG.sepout; fi
  python3 $E/round37_exact_sep.py assemble sep/$TAG.reuse sep/$TAG.sepout /dev/null > sep/$TAG.cert ;;
drnew)
  # P3 pairs of the seg3 signature not in Round 42's list (classes not in Round 41's class dump get --pieceinfo first) -> DR + --mincap
  export LC_ALL=C
  awk '{print $1}' runs/cls_v20b_b27_L27_s3.txt | sort -u > q3/cls_s3.txt; awk '{print $1}' $R41CLS | sort -u > q3/cls27.txt
  comm -23 q3/cls_s3.txt q3/cls27.txt > q3/cls_new.txt; ./open42 --pieceinfo q3/cls_new.txt > q3/pi_new.txt
  awk '$1=="PIECE" && $14==0 && $18==1 {print $2}' q3/pi_new.txt > q3/p3cls_new.txt
  sort -u $R42P3CLS q3/p3cls_new.txt > q3/p3cls_s3.txt
  awk 'NR==FNR{p[$1]=1; next} $1=="C" && ($3 in p) {print $3, $4}' q3/p3cls_s3.txt runs/sig_v20b_b27_L27_s3.txt | sort -u > q3/p3pairs_s3.txt
  sort -u $R42P3PAIRS > q3/p3pairs_r42.txt; comm -23 q3/p3pairs_s3.txt q3/p3pairs_r42.txt > q3/p3pairs_new.txt; wc -l < q3/p3pairs_new.txt
  python3 $E/round42_exact_drcert.py q3/p3pairs_new.txt q3/drnew.mc > q3/drnew.out; tail -2 q3/drnew.out
  if [ -s q3/drnew.mc ]; then ./open42 --mincap q3/drnew.mc > q3/drnew_mincap.out; python3 $E/round41_exact_dr.py mincheck q3/drnew_mincap.out | tail -2; fi ;;
sigcheck)
  python3 $E/round41_exact_sigcheck.py runs/sig_v20b_b27_L27_s3.txt $R41SIG | tail -3 ;;
brick)
  # class lists (results/round43_exact_brickcls.txt): P3, not proper powers, 2 P4 - |W| >= 3, from the piece data of the F3, V20b bwl 25/26,
  # V22 and E562 closures (round-42-exact.md §3.3 census)
  for t in le19 2022 tight open; do awk -v T=$t '$1==T {print $2}' $ROOT/results/round43_exact_brickcls.txt > q3/brickcls_$t.txt; done
  python3 $E/round43_exact_brick.py gen q3/brickcls_le19.txt 4 431 3 q3/brick2b.in q3/brick2b.meta
  python3 $E/round43_exact_brick.py gen q3/brickcls_2022.txt 4 4320 3 q3/brick3.in q3/brick3.meta
  python3 $E/round43_exact_brick.py gen q3/brickcls_tight.txt 4 4321 3 q3/brick4.in q3/brick4.meta tight     # no pair
  python3 $E/round43_exact_brick.py gen q3/brickcls_open.txt 4 4322 1 q3/brick5.in q3/brick5.meta           # P2 + P4 > |W|
  for b in brick2b brick3 brick5; do $H "ulimit -v 3000000; ./open42 --mincap q3/$b.in > q3/$b.mc"; done
  python3 $E/round43_exact_brick.py table q3/brick5.mc q3/brick5.meta | tail -1; python3 $E/round43_exact_brick.py mid q3/brick5.mc q3/brick5.meta | tail -1
  cat q3/brick2b.mc q3/brick3.mc > q3/brickall.mc; cat q3/brick2b.meta q3/brick3.meta > q3/brickall.meta
  python3 $E/round43_exact_brick.py table q3/brickall.mc q3/brickall.meta | tail -1
  python3 $E/round43_exact_brick.py mid q3/brickall.mc q3/brickall.meta | tail -1 ;;
c7)
  # (a) 50,000 random component lines; (b) the first 150,000 component lines with the substring prefilter; balls at cap
  # max(27, |s|) + 2m + 4 (budget 400,000) and, for (a), + 6 more (budget 3,000,000)
  python3 $E/round43_exact_c7.py scan $R41SIG 50000 4343 27 4 > q2/site_b27.in 2> q2/site_b27.log
  python3 $E/round43_exact_c7.py scanall $R41SIG 6 27 4 150000 > q2/siteall_b27.in 2> q2/siteall_b27.log
  python3 $E/round43_exact_c7.py prefcheck $R41SIG 6 150000 > q2/prefcheck.out    # the prefilter of scanall is exact on these lines
  awk '{print $1, $2, $3+6, 3000000, $5}' q2/site_b27.in > q2/site_b27_big.in
  for t in site_b27 site_b27_big siteall_b27; do
    $H "ulimit -v 3000000; ./open42 --ballwords q2/$t.in > q2/$t.balls"
    python3 $E/round43_exact_c7.py compare q2/$t.balls 27 > q2/$t.out; tail -1 q2/$t.out; done ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $ROOT/lean && nice -n 5 lake env lean ACResearch/Round43/ExactBrick.lean && nice -n 5 lake env lean ACResearch/Round43/ExactC7.lean ;;
*) echo "unknown step $1"; exit 1 ;;
esac
