#!/bin/bash
# Round 40, track en: exact open closures of E(n) (research/round-40-en.md, section 2), directed (Round 37 bounds, regression) and
# undirected (--symbfs --symconnect --descend) with the 120-letter spawn cap raised (--mcap).  Bounded computations, not finiteness.
# Seeds as in experiments/round37_census_ebridge.sh: r25orb (experiments/round25_c4_orbit.cpp) closure of E(n) modulo Aut(F2) in the
# canonical frame, cap min(base+14, 56), seeds = orbits with canonical length <= base+12 (experiments/round34_e562_ckptseeds.py).
# Closure flags = Round 37 census flags (wl = bwl = 2n+20, L = 2n+22, famtest L+4) + Round 39 run flags (--maxnodes, --infstab, --hubshow).
# usage (in a work directory WD with the binaries r25orb and open40 = g++ -O2 -march=native -std=c++17 experiments/round40_en_open.cpp):
#   WD=. bash experiments/round40_en_run.sh EXPDIR n mode [extra flags]      mode = dir | und
cd "${WD:-.}"; mkdir -p runs
EXP=$1; n=$2; mode=$3; shift 3
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
base=$((2*n+17)); cap=$((base+14)); [ $cap -gt 56 ] && cap=56
R=$(python3 -c "print('x'*$n+'y'+'X'*($n-1)+'y')")
if [ ! -s runs/en${n}_s12.seeds ]; then
  ./r25orb --source $R,xyXYYYXYYYXyxyyy --cap $cap --store $((cap+2)) --prodcap 58 --ref "$REFC" --stop-infinite --save runs/en${n}_s.ckpt > runs/en${n}_r25.txt 2>&1
  python3 -B $EXP/round34_e562_ckptseeds.py runs/en${n}_s.ckpt $base $((base+12)) runs/en${n}_s12.seeds
fi
WL=${WLX:-$((2*n+20))}; L=${LX:-$((2*n+22))}
EXTRA=""; [ "$mode" = und ] && EXTRA="--symbfs --symconnect --descend --mcap ${MCAP:-2000}"
tag=en${n}_${mode}${TAGX}
./open40 --exacttorus --ref "$REFC" --wl $WL --bwl $WL --L $L --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 \
  --show 30 --hubshow 100000 --sig runs/sig_$tag.txt --famtest $((L+4)) 100000 --famtestmax 20000 --famshow 100000 --maxnodes 3000000 \
  --infstab runs/inf_$tag.txt --dumpclasses runs/cls_$tag.txt $EXTRA "$@" runs/en${n}_s12.seeds > runs/run_$tag.txt 2> runs/run_$tag.err
echo "EXIT $?" >> runs/run_$tag.txt
