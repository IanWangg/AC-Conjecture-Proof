#!/bin/bash
# Round 39, track undirected: one closure run with the Round 37 flags (experiments/round37_exact_run.sh: exact torus re-entry, --infstab,
# --maxnodes 3000000) plus a large --hubshow and the Round 38/39 undirected options given as extra arguments (e.g. --symbfs --symconnect
# --c16exact --e1prime --descend).  Run in a working directory WD (default .) with seeds/ (results/round30_bridgelemma_seeds.tar.gz and
# results/round36_torus_seeds.tar.gz) and runs/.  OPEN = binary built from experiments/round39_undirected_open.cpp:
#   g++ -O2 -march=native -std=c++17 -o open39 experiments/round39_undirected_open.cpp
# usage: round39_undirected_run.sh OPEN tag class bwl L [extra flags...]
cd "${WD:-.}"
OPEN=$1; tag=$2; cls=$3; BWL=$4; L=$5; shift 5
case $cls in
  v22)  REF="1,3,0,-1;-1,0,1,1;-1,0,0,-1"; WL=21; FILES="seeds/v22_f0_c28.seeds seeds/v22_f1_c28.seeds" ;;
  v20a) REF="1,1,0,-1;-1,0,3,1;-1,0,0,-1"; WL=21; FILES="seeds/v20a_f0_c30.seeds seeds/v20a_f1_c32.seeds" ;;
  v20c) REF="1,1,0,-1;-1,0,3,1;-1,0,0,-1"; WL=21; FILES="seeds/v20c_f0_c28.seeds seeds/v20c_f1_c28.seeds" ;;
  v20b) REF="1,3,0,-1;-1,0,1,1;-1,0,0,-1"; WL=21; FILES="seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds" ;;
  u18a) REF="1,-1,0,-1;-1,0,-3,1"; WL=20; FILES="seeds/u18a_f0_c30.seeds seeds/u18a_f1_c32.seeds" ;;
  f3)   REF="1,-3,0,-1;-1,0,-1,1;-1,0,0,-1"; WL=16; FILES="seeds/f3_A_c28.seeds seeds/f3_B_c30.seeds" ;;
  e562) REF="-2,-1,3,1;-2,-1,3,2;-1,-1,0,1;-1,-1,3,2;-1,0,0,-1;-1,0,3,1;1,0,-3,-1;1,0,0,1;1,1,-3,-2;1,1,0,-1;2,1,-3,-2;2,1,-3,-1"; WL=22; FILES="seeds/e562_A_c30.seeds seeds/e562_B_c29.seeds" ;;
esac
nice -n 10 bash -c "ulimit -v 3000000; timeout ${TO:-5400} $OPEN --exacttorus --ref '$REF' --wl $WL --bwl $BWL --L $L --budget ${BUDGET:-20000} --depth ${DEPTH:-60} --hub --hslack 4 --hbudget 30000 --reenter --twl ${TWL:-40} --show 30 --hubshow 100000 --sig runs/sig_$tag.txt --famtest $((L+${FT:-4})) ${FB:-100000} --famtestmax ${FTM:-20000} --famshow 100000 --maxnodes ${MAXN:-3000000} --infstab runs/inf_$tag.txt --dumpclasses runs/cls_$tag.txt $* $FILES > runs/run_$tag.txt 2> runs/run_$tag.err"
echo "EXIT $?" >> runs/run_$tag.txt
