#!/bin/bash
# Round 32 (stable): King's equations on the supports of the dimension-0 fusion rings of
# results/round32_stable_rings*.txt, with w = a dimension function, strict unit, t free.
# Usage:  experiments/round32_stable_charts.sh NAME [NAME ...]   (run from the repository root)
#   prints, for every chart, the generator command and the Singular output (NGENS/NVARS, then
#   UNIT_IDEAL, or DIM/VDIM/GBSIZE/TVALS/reduced Groebner basis/BUBBLES = bubble weights mod the ideal).
# Heavy charts (r5p5, r5p7, r5p37, ng17, r5p13) take minutes to tens of minutes; run them under
#   nice -n 10 bash -c 'ulimit -v 3000000; ...'
# Needs Singular. Scratch files go to $TMPDIR (default /tmp).
set -e
G="$(dirname "$0")/round32_stable_ngchart.py"
W="${TMPDIR:-/tmp}/round32_stable_charts.$$"
mkdir -p "$W"
args() {
  case "$1" in
    fib)      echo "--m 2 --p 5 --dims 1,3 --triads 111" ;;
    ver7)     echo "--m 3 --p 7 --dims 1,3,5 --triads 111,112,122" ;;
    reps3)    echo "--m 3 --p 3 --dims 1,2,1 --triads 111,112" ;;
    reps3_q)  echo "--m 3 --p 0 --dims 1,2,1 --triads 111,112" ;;
    repd5)    echo "--m 4 --p 5 --dims 1,2,2,1 --triads 112,113,122,223" ;;
    repd5_q)  echo "--m 4 --p 0 --dims 1,2,2,1 --triads 112,113,122,223" ;;
    repd7)    echo "--m 5 --p 7 --dims 1,2,2,1,2 --triads 112,113,124,144,223,224,344" ;;
    repd7_q)  echo "--m 5 --p 0 --dims 1,2,2,1,2 --triads 112,113,124,144,223,224,344" ;;
    ng17)     echo "--m 5 --p 17 --dims 1,9,1,1,1 --triads 111,112,113,114,234" ;;
    r5p13)    echo "--m 5 --p 13 --dims 1,7,2,7,1 --triads 111,112,123,133,134,222,224,233" ;;
    r5p5)     echo "--m 5 --p 5 --dims 1,1,4,4,1 --triads 111,112,113,114,122,123,133,222,233,234" ;;
    r5p7)     echo "--m 5 --p 7 --dims 1,6,5,5,5 --triads 111,112,113,114,123,124,134,222,223,244,333,334,444" ;;
    r5p37)    echo "--m 5 --p 37 --dims 1,28,28,24,1 --triads 111,112,113,122,123,124,133,222,223,233,334" ;;
    *) echo "unknown chart $1" >&2; exit 1 ;;
  esac
}
for nm in "$@"; do
  a=$(args "$nm")
  echo "=== $nm: python3 -B experiments/round32_stable_ngchart.py $a $nm.sing; Singular -q $nm.sing"
  python3 -B "$G" $a "$W/$nm.sing"
  Singular -q "$W/$nm.sing"
done
rm -rf "$W"
