#!/bin/bash
# Round 37, track bridge: explore Fam(s', [T']) for every job line "s' T' P ..." of round37_bridge_newfam.py jobs.
# Run in a scratch directory containing open36 (g++ -O2 -std=c++17 experiments/round36_torus_open.cpp) and ref.txt.
# Usage: bash round37_bridge_runnew.sh jobs.txt L > newfam_L.txt   (E lines = T(2,.) end states with their reflection)
J=$1; L=$2; REF=$(cat ref.txt); mkdir -p signew; i=0
while read s T P wl m fn; do
  [ -z "$s" ] && continue; i=$((i+1))
  r=$(timeout 300 ./open36 --ref "$REF" --wl 60 --bwl 60 --L $L --budget 3000000 --depth 1 --node "$s,$T,$P" --sig signew/sig_${i}.txt 2>&1)
  st=$(echo "$r" | grep -o "states [0-9]*" | head -1); hb=$(echo "$r" | grep -o "hit budget: [0-9]*")
  tm=$(echo "$r" | grep -o "torus states met:.*"); te=$(echo "$r" | grep -o "T(2,P) end states: reflection in D [0-9]*, OUTSIDE D [0-9]*")
  co=$(echo "$r" | grep -o "frame coincidences outside D [0-9]*" | head -1)
  echo "JOB $i WL $wl m $m | $st | $hb | $tm | $te | $co"
  grep "^E " signew/sig_${i}.txt
done < $J
echo DONE
