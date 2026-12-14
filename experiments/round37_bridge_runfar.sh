#!/bin/bash
# Round 37, track bridge.  Run in a scratch directory containing: open36 (g++ -O2 -std=c++17 experiments/round36_torus_open.cpp),
# ref.txt (the program-frame D list, see research/round-37-bridge.md section 7), far_b30.txt (output of round37_bridge_far.py), sigfar/.
# Usage: bash round37_bridge_runfar.sh L   -> far_L$L.txt
# re-run every distance-2 family of the bwl-30 grid as a single frozen-family BFS at partner cap $1
L=$1; REF=$(cat ref.txt); out=far_L$L.txt; : > $out
while read k W s co d wl; do
  r=$(timeout 120 ./open36 --ref "$REF" --wl 60 --bwl 60 --L $L --budget 4000000 --depth 1 --node "$W,$s,$co" --sig sigfar/sig_${k}_L$L.txt 2>&1 | grep -E "^# nodes|torus states met|T\(2,P\) end")
  st=$(echo "$r" | grep -o "states [0-9]*" | head -1); hb=$(echo "$r" | grep -o "hit budget: [0-9]*"); tm=$(echo "$r" | grep -o "torus states met:.*")
  e=$(grep "^E " sigfar/sig_${k}_L$L.txt 2>/dev/null | head -2 | tr '\n' ' ')
  echo "$k WL $wl d $d minw_len ${#s} | $st | $hb | $tm | $e" >> $out
done < far_b30.txt
echo DONE >> $out
