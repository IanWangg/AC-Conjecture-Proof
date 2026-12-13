#!/bin/bash
# Round 29, track `family`: independent second check of the exact T(2,.) partner lists of the two source families
# of F_c, with Round 27's C++ engine r27gbar (--exactlift), at height H = H0 + 3 >= H0 = 5c+2 (Round 28 Cor. 3.2).
# Input: the .fam files written by experiments/round29_family_gsol_batch.py (WORKDIR/F<c>.fam).
# usage: bash experiments/round29_family_gbar_check.sh R27GBAR_BINARY WORKDIR c1 c2 ... > results/round29_family_gbar_check.txt
# R27GBAR_BINARY: g++ -O2 -march=native -std=c++17 -o r27gbar experiments/round27_twisted_gbar.cpp
G=$1; WD=$2; shift 2
for c in "$@"; do
  H=$((5*c+5))
  echo "=== c=$c H=$H"
  # keep only the two source families f0, f1
  grep -E "^FAMILY F${c}_f[01]_" "$WD/F$c.fam" > "$WD/F${c}_src.fam"
  "$G" --families "$WD/F${c}_src.fam" --H "$H" --ref d6 --exactlift 2>&1 | grep -E "EXACTLIFT|EXACTSUMMARY|^  summary"
done
