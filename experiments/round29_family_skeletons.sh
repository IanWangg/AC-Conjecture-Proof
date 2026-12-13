#!/bin/bash
# Round 29, track `family`: torus skeletons (all torus types T(P',Q'), P'+Q' <= Lt, all partner words of cyclic
# length <= Lt, exhaustive; Round 26 engine) of F_c = (x^4 y X y, y^{c+1} x Y^c x) for several c.
# usage: bash experiments/round29_family_skeletons.sh SKEL_BINARY LT c1 c2 ... > results/round29_family_skeletons.txt
# SKEL_BINARY: g++ -O2 -march=native -std=c++17 -o r26skel experiments/round26_families_skeleton.cpp
SKEL=$1; LT=$2; shift 2
for c in "$@"; do
  r2=$(printf 'y%.0s' $(seq 1 $((c+1))))x$(printf 'Y%.0s' $(seq 1 $c))x
  echo "=== c=$c  F_c = (xxxxyXy, $r2)  Lt=$LT"
  "$SKEL" --source "xxxxyXy,$r2" --Lt "$LT" --ref d6 --nocache --maxfam 100 2>&1 | grep -v "words per type"
done
