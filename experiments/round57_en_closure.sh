#!/bin/bash
# Round 57 en (research/round-57-en.md §2): one resumable segment of the raised-cap closure Cl(n, c) with the guarded engine
# patched for checkpoints (experiments/round57_en_ckpt.py).  Flags exactly as experiments/round40_en_run.sh in mode "und"
# (Round 52's raised-cap runs: wl = bwl = 2n + 20 + c, L = 2n + 22 + c, family test at L + 4, --symbfs --symconnect --descend
# --mcap 2000, seeds en{n}_s12.seeds of Round 48), plus --ckpt / --stopafter / --resume.
# usage: round57_en_closure.sh BIN n c SEG STOPSEC [RESUMEFILE]
#   BIN      the checkpointing engine (g++ -O2 -march=native -std=c++17 of round57_en_ckpt.py's output)
#   SEG      segment number (outputs runs/{run,err,sig,cls,inf}_en{n}_undd{c}_seg{SEG}.*), checkpoint runs/ck_en{n}_undd{c}.bin
#   STOPSEC  seconds after which the segment writes its checkpoint and stops (0: run to the end)
#   env STOPMEM=MB: also checkpoint and stop once the address space exceeds MB megabytes; a file runs/ck_en{n}_undd{c}.bin.stop
#   stops the segment the same way (both checked every 256 nodes)
# Work directory: $WD (default: the en57 scratch closure directory); seeds are copied from the Round 52 scratch.
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/en57/clo}
BIN=$1; n=$2; c=$3; SEG=$4; STOP=$5; RES=$6
mkdir -p $WD/runs; cd $WD || exit 1
[ -s runs/en${n}_s12.seeds ] || cp /tmp/claude-0/s/481689775154/scratchpad/en52/capr/seeds/en${n}_s12.seeds runs/ || exit 1
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
WL=$((2*n+20+c)); L=$((2*n+22+c)); tag=en${n}_undd${c}_seg${SEG}
CK="--ckpt runs/ck_en${n}_undd${c}.bin"; [ "$STOP" != 0 ] && CK="$CK --stopafter $STOP"; [ -n "$RES" ] && CK="$CK --resume $RES"
[ -n "$STOPMEM" ] && CK="$CK --stopmem $STOPMEM"
$BIN --exacttorus --ref "$REFC" --wl $WL --bwl $WL --L $L --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 \
  --show 30 --hubshow 100000 --sig runs/sig_$tag.txt --famtest $((L+4)) 100000 --famtestmax 20000 --famshow 100000 --maxnodes 3000000 \
  --infstab runs/inf_$tag.txt --dumpclasses runs/cls_$tag.txt --symbfs --symconnect --descend --mcap 2000 $CK \
  runs/en${n}_s12.seeds > runs/run_$tag.txt 2> runs/run_$tag.err
rc=$?; echo "EXIT $rc" >> runs/run_$tag.txt; exit $rc
