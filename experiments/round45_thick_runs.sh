#!/bin/bash
# Round 45 (track thick): run the exact thickenability test over every orbit of the Round 44 cap-closed
# Aut-quotient AC components (round25_c4_orbit checkpoints; regenerate them with the commands of
# research/round-44-public.md section 7 if the scratch copies are gone).
# Usage: bash experiments/round45_thick_runs.sh COMPDIR OUTDIR
#   COMPDIR = directory with the *.ckpt files of Round 44 (read only), OUTDIR = scratch output directory.
set -euo pipefail
COMP=${1:?compdir}; OUT=${2:?outdir}
REPO=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$OUT/bin"
g++ -O2 -std=c++17 -o "$OUT/bin/r45thick" "$REPO/experiments/round45_thick_test.cpp"
for name in C4_c26 F3_R107_c28 V20b_F5_c32 V22_F6_c34 R48_c27 R137_c28 U18a_c30 V20a_c32 V20c_c32 F8_c36 F9_c38 \
            E_4__c35 E_5__c37 E_6__c39 E_7__c41 E_9__c41 E_10__c43 E_11__c45 E_12__c47 C1_c34 \
            AK2ctrl_c16 AK3_c21 P1_c22 P2_c22 R325_c28 C3_c28 U18c_c30; do
  [ -f "$COMP/$name.ckpt" ] || { echo "missing $name"; continue; }
  nice -n 10 bash -c "ulimit -v 3000000; timeout 5400 '$OUT/bin/r45thick' --ckpt '$COMP/$name.ckpt' '$OUT/$name'"
done
# independent check of every positive witness (lineage W's evaluator + own re-implementation)
cat "$OUT"/*.positives.txt > "$OUT/all_positives.txt"
python3 -B "$REPO/experiments/round45_thick_witness_check.py" "$OUT/all_positives.txt"
