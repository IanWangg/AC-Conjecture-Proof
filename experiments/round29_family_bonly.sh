#!/bin/bash
# Round 29, track `family`: exact T(2,.) junction list (Round 28 Theorem A + gsol) of the B_c-family alone
# (frozen relator r_B = y^{c+1} x Y^c x, type T(2,2c+1), key (a^c b)^3 (ab)^2 of length 10) for large c.
# Prediction: Gbar-solutions exactly 4, at slopes (c,+-1); partner slopes (c,1),(c+1,1); reflections R_A, R_B R_A R_B.
# usage: bash experiments/round29_family_bonly.sh SKEL_BINARY WORKDIR c1 c2 ... > results/round29_family_bonly.txt
SKEL=$1; WD=$2; shift 2
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$WD"
for c in "$@"; do
  r2=$(printf 'y%.0s' $(seq 1 $((c+1))))x$(printf 'Y%.0s' $(seq 1 $c))x
  "$SKEL" --source "xxxxyXy,$r2" --Lt 30 --ref d6 --nocache --maxfam 4 --edges "$WD/e$c.txt" > "$WD/s$c.txt" 2>&1
  python3 -B "$HERE/round27_twisted_famfile.py" "F$c" "$WD/s$c.txt" "$WD/e$c.txt" 2>/dev/null | grep -E "^FAMILY F${c}_f1_" > "$WD/B$c.fam"
  out=$(python3 -B "$HERE/round28_finiteness_gsol.py" "$WD/B$c.fam" --ref '1,-3,0,-1;-1,0,-1,1;-1,0,0,-1' | grep -E 'FAMILY|LIFT|summary')
  echo "=== c=$c"
  echo "$out"
  sl=$(echo "$out" | grep -o "partner slope ([0-9-]*,[0-9-]*)" | tr '\n' ' ')
  ok=NO
  if echo "$out" | grep -q "solutions=4 at slopes \[($c, -1), ($c, 1)\]; cusp residue classes=0" && \
     [ "$sl" = "partner slope ($c,1) partner slope ($((c+1)),1) " ] && \
     echo "$out" | grep -q "($c,1) Rsrc=\[\[1, -3\], \[0, -1\]\] \[in ref\]" && \
     echo "$out" | grep -q "($((c+1)),1) Rsrc=\[\[-2, 3\], \[-1, 2\]\] \[in ref\]"; then ok=YES; fi
  echo "c=$c B_c SUMMARY matches_prediction=$ok"
done
