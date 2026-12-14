#!/bin/bash
# Round 37, track census: E(n) bridges uniformly in n (computation; bounds, not finiteness).
# (1) r25orb closures (experiments/round25_c4_orbit.cpp) of E(n) modulo Aut(F2), canonical frame, REF = D (REFC), and
#     classification of every orbit up to the given excess (experiments/round37_census_eclass.py --fast);
# (2) exact open closures with torus re-entry (experiments/round37_census_open.cpp = round36_torus_open.cpp with the torus
#     level abort replaced by a counter) at matched bounds wl = bwl = 2n+20, L = 2n+22, seeds = orbits within excess 12;
# (3) n-shift comparison of the frozen classes (experiments/round37_census_eshift.py).
# Usage (from a scratch directory containing the binaries r25orb and open37c):
#   nice -n 10 bash -c 'ulimit -v 3000000; bash EXP/round37_census_ebridge.sh EXP' > results/round37_census_bridges.txt
EXP=$1
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
echo "## (1) r25orb closures and classification (excess = canonical length - base, base = 2n+17)"
for spec in "4 14" "5 16" "6 18" "7 20" "8 22" "9 18" "10 18" "11 14" "12 14"; do
  set -- $spec; n=$1; ex=$2; base=$((2*n+17)); cap=$((base+ex)); st=$((cap+2)); [ $st -gt 58 ] && st=58
  R=$(python3 -c "print('x'*$n+'y'+'X'*($n-1)+'y')")
  echo "### E($n): source $R,xyXYYYXYYYXyxyyy, cap $cap (excess $ex), store $st, prodcap 58"
  ./r25orb --source $R,xyXYYYXYYYXyxyyy --cap $cap --store $st --prodcap 58 --ref "$REFC" --stop-infinite --save en${n}_x.ckpt 2>&1 | grep -E "orbits stored|by canonical|group generated|coincidences"
  python3 -B $EXP/round34_e562_ckptseeds.py en${n}_x.ckpt $base $cap en${n}_x.seeds
  python3 -B $EXP/round37_census_eclass.py $n en${n}_x.seeds $ex 5 --fast
done
echo
echo "## (2) open closures, exact torus re-entry, matched bounds"
for n in 5 6 7 8 9 10 11 12; do
  base=$((2*n+17)); cap=$((base+14)); [ $cap -gt 56 ] && cap=56
  R=$(python3 -c "print('x'*$n+'y'+'X'*($n-1)+'y')")
  ./r25orb --source $R,xyXYYYXYYYXyxyyy --cap $cap --store $((cap+2)) --prodcap 58 --ref "$REFC" --stop-infinite --save en${n}_s.ckpt > /dev/null 2>&1
  python3 -B $EXP/round34_e562_ckptseeds.py en${n}_s.ckpt $base $((base+12)) en${n}_s12.seeds
  WL=$((2*n+20)); L=$((2*n+22))
  echo "### E($n): ./open37c --exacttorus --ref REFC --wl $WL --bwl $WL --L $L --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --famtest $((L+4)) 100000 --famtestmax 5000"
  ./open37c --exacttorus --ref "$REFC" --wl $WL --bwl $WL --L $L --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --sig en${n}_open.sig --famtest $((L+4)) 100000 --famtestmax 5000 --famshow 20 --dumpclasses en${n}_open.cls en${n}_s12.seeds 2>/dev/null | grep -E "^# seeds|^# nodes|^# round37|^# torus states|^# torus re-entry|^# family test|ESCAPE|COINC" | cut -c1-330
done
echo
echo "## (3) n-shift comparison of the frozen classes (runs of length >= n-3 lengthened by one)"
for n in 5 6 7 8 9 10 11; do python3 -B $EXP/round37_census_eshift.py en${n}_open.cls $n en$((n+1))_open.cls 3 | head -5; done
