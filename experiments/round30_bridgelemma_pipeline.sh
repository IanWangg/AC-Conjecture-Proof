#!/bin/bash
# Round 30, track bridgelemma: reproduction script (research/round-30-bridgelemma.md, Section 8).
# Usage: round30_bridgelemma_pipeline.sh WORKDIR SECTION
#   SECTION = build | calib | u18a | v20a | vother | dp | misc | all
# Every heavy step runs under nice -n 10 and ulimit -v 3000000 (shared machine rules).
# Approximate run times on the shared 4-vCPU machine: famenum U18a f0 cap 28: 5 min, cap 30: about 35 min;
# V20a f0 cap 30: 9 min, f1 cap 32: 5.5 min; closures: seconds to a few minutes each.
set -e
W=${1:?workdir}; S=${2:-all}
E=/home/user/ac-conjecture-proof/experiments
mkdir -p "$W"; cd "$W"
H() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

U18A_REF="1,-1,0,-1;-1,0,-3,1"
V20A_REF="1,1,0,-1;-1,0,3,1;-1,0,0,-1"
E59_REF="1,1,0,-1;-1,0,0,-1"
E120_REF="0,1,1,0;-1,0,0,-1"
# torus families "P,Q,c0,a,b,c,d": frozen relator x^P y^Q, partner c0 of the normalised base state, frame [[a,b],[c,d]]
U18A_F0="5,2,xyxxyxxyxxyxxyxxyxYXXYXXY,1,-2,0,1"
U18A_F1="9,2,yxxxyxxxyxYXXXYx,0,1,1,-3"
V20A_F0="7,2,xYXXXYXXXYxyxxxyxxxyxxxyxxxyxxxy,1,-3,0,-1"
V20A_F1="9,2,yxxxyxxxyxxxyxYXXXYXXXYx,0,1,-1,3"
E59_F0="5,2,xxxyxxxyxxxyxxyxxyxxyxxy,1,-2,0,-1"
E59_F1="4,3,yXyXyxYxYx,0,1,-1,-1"
E120_F0="4,3,yXyXyXyxYxYxYx,0,1,-1,0"
E120_F1="7,2,xxxxyxxxxyxxxxyxxxyxxxyxxxyxxxy,1,-3,1,-4"

if [[ $S == build || $S == all ]]; then
  g++ -O2 -march=native -std=c++17 -o famenum $E/round30_bridgelemma_famenum.cpp
  g++ -O2 -march=native -std=c++17 -o r25orb  $E/round25_c4_orbit.cpp
  g++ -O2 -march=native -std=c++17 -o r26junc $E/round26_families_junctions.cpp
  ./famenum --fam "$U18A_F0" --cap 20 --selftest
fi

if [[ $S == calib || $S == all ]]; then
  # positive controls: the teleport closure finds the known escapes of E59 / E120 at a lower cap than the plain search
  H ./famenum --fam "$E59_F0" --cap 20 --out e59_f0_c20.seeds
  H ./famenum --fam "$E59_F1" --cap 20 --out e59_f1_c20.seeds
  cat e59_f0_c20.seeds e59_f1_c20.seeds > e59_c20.seeds
  for c in 19 20; do
    H ./r25orb --source xxxYXXY,xYxYxYYYYY --cap $c --store $((c+2)) --prodcap $((c+12)) --ref "\"$E59_REF\"" --stop-infinite
    H ./r25orb --source xxxYXXY,xYxYxYYYYY --cap $c --store $((c+2)) --prodcap $((c+12)) --ref "\"$E59_REF\"" --stop-infinite --seeds e59_c20.seeds
  done
  H ./famenum --fam "$E120_F0" --cap 25 --out e120_f0_c25.seeds
  H ./famenum --fam "$E120_F1" --cap 25 --out e120_f1_c25.seeds
  cat e120_f0_c25.seeds e120_f1_c25.seeds > e120_c25.seeds
  for c in 23 24; do
    H ./r25orb --source xxxYYYY,xyxyxyxYXYXYXY --cap $c --store $((c+2)) --prodcap $((c+12)) --ref "\"$E120_REF\"" --stop-infinite
    H ./r25orb --source xxxYYYY,xyxyxyxYXYXYXY --cap $c --store $((c+2)) --prodcap $((c+12)) --ref "\"$E120_REF\"" --stop-infinite --seeds e120_c25.seeds
  done
fi

if [[ $S == u18a || $S == all ]]; then
  H ./r25orb --source xxxyXXy,xyyyyyyxYYY --cap 30 --store 32 --prodcap 42 --ref "\"$U18A_REF\"" --save u18a_c30.ckpt
  H ./famenum --fam "$U18A_F1" --cap 30 --out u18a_f1_c30.seeds
  H ./famenum --fam "$U18A_F0" --cap 30 --out u18a_f0_c30.seeds
  cat u18a_f0_c30.seeds u18a_f1_c30.seeds > u18a_tele_c30.seeds
  ./r25orb --load u18a_c30.ckpt --lookup u18a_tele_c30.seeds --ref "$U18A_REF" | tail -1
  H ./r25orb --load u18a_c30.ckpt --seeds u18a_tele_c30.seeds --cap 30 --store 32 --prodcap 42 --ref "\"$U18A_REF\"" --stop-infinite --save u18a_c30_tele.ckpt
  ./r26junc --ckpt u18a_c30_tele.ckpt --lmax 30 --ref "$U18A_REF"
  # T(2,9) family up to length 32, compared with the stored (unexpanded) states of length 31-32
  H ./famenum --fam "$U18A_F1" --cap 32 --out u18a_f1_c32.seeds
  H ./r25orb --load u18a_c30_tele.ckpt --seeds u18a_f1_c32.seeds --cap 30 --store 32 --prodcap 42 --ref "\"$U18A_REF\"" --stop-infinite
fi

if [[ $S == v20a || $S == all ]]; then
  H ./r25orb --source xxxxYXXXY,xyyyxYYYYYY --cap 32 --store 33 --prodcap 44 --ref "\"$V20A_REF\"" --save v20a_c32.ckpt
  H ./famenum --fam "$V20A_F0" --cap 30 --out v20a_f0_c30.seeds
  H ./famenum --fam "$V20A_F1" --cap 32 --out v20a_f1_c32.seeds
  cat v20a_f0_c30.seeds v20a_f1_c32.seeds > v20a_tele.seeds
  ./r25orb --load v20a_c32.ckpt --lookup v20a_tele.seeds --ref "$V20A_REF" | tail -1
  H ./r25orb --load v20a_c32.ckpt --seeds v20a_tele.seeds --cap 32 --store 33 --prodcap 44 --ref "\"$V20A_REF\"" --stop-infinite --save v20a_c32_tele.ckpt
  ./r26junc --ckpt v20a_c32_tele.ckpt --lmax 32 --ref "$V20A_REF"
fi

if [[ $S == vother || $S == all ]]; then
  # V20b, V20c, V22 (families from results/round28_escape_families_{v20b,v20c,v22}.fam), all at cap 28
  vrun() { # name source ref f0 f1
    n=$1; src=$2; ref=$3; f0=$4; f1=$5
    H ./r25orb --source $src --cap 28 --store 30 --prodcap 40 --ref "\"$ref\"" --stop-infinite --save ${n}_c28.ckpt
    H ./famenum --fam "\"$f0\"" --cap 28 --out ${n}_f0_c28.seeds
    H ./famenum --fam "\"$f1\"" --cap 28 --out ${n}_f1_c28.seeds
    cat ${n}_f0_c28.seeds ${n}_f1_c28.seeds > ${n}_tele_c28.seeds
    H ./r25orb --load ${n}_c28.ckpt --seeds ${n}_tele_c28.seeds --cap 28 --store 30 --prodcap 40 --ref "\"$ref\"" --stop-infinite --save ${n}_c28_tele.ckpt
    ./r26junc --ckpt ${n}_c28_tele.ckpt --lmax 28 --ref "$ref"
    python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$ref" ${n}_f0_c28.seeds ${n}_f1_c28.seeds > dp_$n.txt
  }
  vrun v20b xxxxYXY,xyyyyyxYYYYYY "1,3,0,-1;-1,0,1,1;-1,0,0,-1" "5,2,xYXYXYXYXYxyxyxyxyxyxy,1,-1,0,-1" "11,2,yxxxxxyxxxxxyxxxxxyxYx,0,1,-1,5"
  vrun v20c xxxYXXY,xyyyyxYYYYYYY "1,1,0,-1;-1,0,3,1;-1,0,0,-1" "5,2,xYXXYXXYXXYxyxxyxxyxxyxxyxxyxxy,1,-2,0,-1" "11,2,yxxxxyxxxxyxYXXXXYx,0,1,-1,4"
  vrun v22  xxxxYXY,xyyyyyyxYYYYYYY "1,3,0,-1;-1,0,1,1;-1,0,0,-1" "5,2,xYXYXYXYXYXYxyxyxyxyxyxyxy,1,-1,0,-1" "13,2,yxxxxxxyxxxxxxyxxxxxxyxYx,0,1,-1,6"
fi

if [[ $S == dp || $S == all ]]; then
  # family-length-1 (double partner) bridge candidates and their refutation
  python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$E59_REF"  e59_f0_c20.seeds e59_f1_c20.seeds > dp_e59.txt
  python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$E120_REF" e120_f0_c25.seeds e120_f1_c25.seeds > dp_e120.txt
  python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$U18A_REF" u18a_f0_c30.seeds u18a_f1_c30.seeds > dp_u18a.txt
  python3 -B $E/round30_bridgelemma_doublepartner.py --ref "$V20A_REF" v20a_f0_c30.seeds v20a_f1_c32.seeds > dp_v20a.txt
  python3 -B $E/round30_bridgelemma_separate.py --nmax 6 dp_u18a.txt > sep_u18a.txt
  python3 -B $E/round30_bridgelemma_sepcheck.py sep_u18a.txt
  python3 -B $E/round30_bridgelemma_separate.py --nmax 7 dp_e59.txt > sep_e59.txt
  python3 -B $E/round30_bridgelemma_separate.py --nmax 7 dp_e120.txt > sep_e120.txt
  python3 -B $E/round30_bridgelemma_sepcheck.py sep_e120.txt
  python3 -B $E/round30_bridgelemma_bscheck.py --jmax 40 dp_e59.txt dp_e120.txt dp_u18a.txt
  python3 -B $E/round30_bridgelemma_separate.py --nmax 7 dp_v20c.txt > sep_v20c.txt   # needs section vother
  python3 -B $E/round30_bridgelemma_sepcheck.py sep_v20c.txt
fi

if [[ $S == misc || $S == all ]]; then
  # adjacency / 4-syllable tables (checkpoints: R29 escape runs e59_c21.ckpt, e120_c26.ckpt; teleport closures above)
  for c in "e59_c21.ckpt 21" "e120_c26.ckpt 26" "u18a_c30_tele.ckpt 30" "v20a_c32_tele.ckpt 32"; do
    set -- $c; [ -f $1 ] || continue
    python3 -B $E/round30_bridgelemma_adjacency.py $1 $2 --list 3
    python3 -B $E/round30_bridgelemma_shapes.py $1 $2 --list 12
  done
  # the hub family of U18a and its T(2,9) partner (report Section 3, item 3)
  python3 -B $E/round30_bridgelemma_hubfam.py xxxxxxxxYYXyyy xxxxyxxxYYxyy 18
  ./famenum --fam "$U18A_F1" --cap 31 --rmin 17 --rmax 17 --out hub_f1_r17.seeds
  H ./r25orb --load u18a_c30_tele.ckpt --seeds hub_f1_r17.seeds --cap 30 --store 32 --prodcap 42 --ref "\"$U18A_REF\"" --stop-infinite
  # bounded frozen-family search for an open E120 candidate, and its positive control
  python3 -B $E/round30_bridgelemma_frozenbfs.py XXXXyyyxxxYYYY XXXXYxxxY XYYYYXyyy 16,20,24,28
  python3 -B $E/round30_bridgelemma_frozenbfs.py xxxyXXYYY xyxYYYxYYY YXXyxxxY 11
  # anatomy of the calibration escapes
  H ./r25orb --source xxxYXXY,xYxYxYYYYY --cap 20 --store 22 --prodcap 32 --ref "\"$E59_REF\"" --stop-infinite --seeds e59_c20.seeds --explain 3
  H ./r25orb --source xxxYYYY,xyxyxyxYXYXYXY --cap 24 --store 26 --prodcap 36 --ref "\"$E120_REF\"" --stop-infinite --seeds e120_c25.seeds --explain 3
fi
