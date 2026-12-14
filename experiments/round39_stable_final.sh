#!/bin/bash
# Round 39 `stable`: the standard final test on an lt file (lines "tw V code"; research/round-39-stable.md §3):
#   (1) the battery of round37_stable_exact with the S4 stage up to k <= 6 (Round 38 calibration: exact on B^3's
#       component at caps 4-5), every certificate re-checked by round37_stable_certcheck.py (+ negative control);
#   (2) the classes it does not certify ("FLAGGED") go to the prover round38_stable_freeproof.py, every freeness
#       certificate re-checked by round38_stable_freecheck.py (+ negative control);
#   (3) flagged classes the prover leaves open (listed in its output) go by hand to GAP (round38_stable_gapfree.g) and
#       Whitehead (round38_stable_whitehead.py); in Round 39 nothing was flagged, so (2)-(3) never ran.
# Usage: bash round39_stable_final.sh EXACT37_BINARY LTFILE OUTPREFIX
EX=$1; IN=$2; O=$3
R=$(cd "$(dirname "$0")/.." && pwd)
$EX test $IN --ks4 6 --ka5 5 --k3 9 --kv4 8 --cert ${O}_cert.txt > ${O}_battery.txt 2> ${O}_battery.err
tail -n 12 ${O}_battery.err
paste -d'|' $IN ${O}_battery.txt | awk -F'|' '$2 ~ /FLAGGED/ {print $1}' > ${O}_flag.lt
echo "flagged: $(wc -l < ${O}_flag.lt)"
python3 -B $R/experiments/round37_stable_certcheck.py ${O}_cert.txt | tail -n 2
python3 -B $R/experiments/round37_stable_certcheck.py ${O}_cert.txt --negctl | tail -n 2
if [ -s ${O}_flag.lt ]; then
  python3 -B $R/experiments/round38_stable_freeproof.py ${O}_flag.lt --cert ${O}_free.txt --budget 30 | tail -n 3
  python3 -B $R/experiments/round38_stable_freecheck.py ${O}_free.txt | tail -n 2
  python3 -B $R/experiments/round38_stable_freecheck.py ${O}_free.txt --negctl | tail -n 2
fi
