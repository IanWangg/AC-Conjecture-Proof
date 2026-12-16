#!/bin/bash
# Round 48, track en (research/round-48-en.md section 1): rerun of the Round 37 census E(n) open closures (n = 5..12,
# experiments/round37_census_ebridge.sh part (2)) with the guarded census engine (experiments/round48_en_guard.py applied to
# experiments/round37_census_open.cpp: pack_w aborts on words longer than 60 letters, the exact torus family start word is
# processed unpacked), on the stored seed files, and comparison with the stored outputs.
# usage: SEEDDIR=<dir with en${n}_s12.seeds and the stored en${n}_open.out/.cls> BIN=<guarded open37c> WD=<work dir> \
#        nice -n 10 bash -c 'ulimit -v 3000000; bash experiments/round48_en_census.sh'
REFC="-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
mkdir -p "$WD"; cd "$WD"
for n in 5 6 7 8 9 10 11 12; do
  WL=$((2*n+20)); L=$((2*n+22)); t0=$(date +%s)
  $BIN --exacttorus --ref "$REFC" --wl $WL --bwl $WL --L $L --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 \
    --sig en${n}_open.sig --famtest $((L+4)) 100000 --famtestmax 5000 --famshow 20 --dumpclasses en${n}_open.cls $SEEDDIR/en${n}_s12.seeds \
    > en${n}_open.out 2> en${n}_open.err
  ex=$?; echo "EXIT $ex" >> en${n}_open.out
  st() { grep -E "^# nodes|T\(2,P\) end states|^# torus states|family test \(cap" $1 | grep -oE "nodes [0-9]+|classes [0-9]+|reflection in D [0-9]+|OUTSIDE D [0-9]+|outside D [0-9]+|triples [0-9]+|FAMESC\) [0-9]+|FAMOPEN\) [0-9]+" | tr '\n' ' '; }
  a=$(st $SEEDDIR/en${n}_open.out); b=$(st en${n}_open.out)
  ca=$(awk '{print $1}' $SEEDDIR/en${n}_open.cls | sort -u); cb=$(awk '{print $1}' en${n}_open.cls | sort -u)
  plus=$(comm -13 <(echo "$ca") <(echo "$cb") | grep -c .); minus=$(comm -23 <(echo "$ca") <(echo "$cb") | grep -c .)
  lg=$(grep -oE "Round 48 guard: exact torus family start words longer than 60 letters \(processed unpacked\): [0-9]+" en${n}_open.out | grep -oE "[0-9]+$")
  [ "$a" = "$b" ] && same=same || same="DIFFERENT: $b"
  echo "E($n) $(( $(date +%s) - t0 ))s EXIT $ex | stored: $a | rerun: $same | class set +$plus -$minus | long starts processed unpacked: $lg"
done
