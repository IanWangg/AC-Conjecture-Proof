#!/bin/bash
# Round 38, track coverage: validation runs of experiments/round38_coverage_open.cpp (research/round-38-coverage.md §1.2-1.3).
# usage: round38_coverage_validate.sh OPEN BFSCHECK_INPUT SYMBALLS_INPUT   (OPEN = binary built from round38_coverage_open.cpp)
#   1. --bfscheck: the fast forward search returns the same words in the same order as Round 37's frozen_family;
#   2. --symballs: partners of length <= 26 in the undirected ball of cap 26 vs the directed ball of cap 32/33 (Round 37 gap families);
#   3. --symcheck: brute force over all cyclically reduced words of length <= C: the undirected ball is closed under forward moves
#      and contains every word with a forward move into it;
#   4. --capdiff: the length-25 partners of xxxxyXy that the directed search finds only at cap 33.
OPEN=$1; BFS=$2; SB=$3
echo "== 1. bfscheck ($BFS)"; $OPEN --bfscheck $BFS | tail -3
echo "== 2. symballs ($SB)"; $OPEN --symballs $SB
echo "== 3. symcheck"
for a in xxyxY,xy,12 xxyxY,xY,12 xxyXYY,xyy,12 xyXYxY,xx,12 xxxyXYxyy,xy,12 xxyyXY,xyx,12 xxyXyy,y,11 xxxyy,xYxy,12; do
  $OPEN --symcheck $a | tail -2; done
echo "== 4. capdiff"; $OPEN --capdiff xxxyXXyyxYYYXy,xxxxyXy,26,26,33,2 | head -12
