#!/bin/bash
# Round 47 twfam: slice 0 of the {2,5/2}-funnel for the 504-member (research/round-47-twfam.md, section 1).
# Box |2m - 5n| <= 450, 0 <= n <= 1410 (half-plane), fast (i)-hit test (mode chif of round46_twfam_orbits.c),
# split into resumable segments in n (each well under 90 minutes); a segment whose output already ends with the
# '# chif' summary line is skipped, so the script can be restarted after an interruption.
# usage: bash experiments/round47_twfam_slice0.sh WORKDIR [m504|m344]
#   WORKDIR: existing scratch directory (absolute path); outputs WORKDIR/slice0_<tag>_<nmin>_<nmax>.txt
set -e
export PYTHONDONTWRITEBYTECODE=1
WD="$1"; TAG="${2:-m504}"
[ -n "$WD" ] && [ -d "$WD" ] || { echo "usage: $0 WORKDIR [m504|m344]"; exit 1; }
EXP="$(cd "$(dirname "$0")" && pwd)"
[ -x "$WD/orbits" ] || gcc -O2 -o "$WD/orbits" "$EXP/round46_twfam_orbits.c"
W=$(cd "$EXP" && python3 -c "
import sys; sys.path.insert(0, '.')
from round46_twfam_orbitdrv import word
from round36_peak_wh import cred
print(cred(word('$TAG')))")
if [ "$TAG" = m504 ]; then K=450; SEGS="0:576 577:814 815:997 998:1151 1152:1287 1288:1410"
else K=342; SEGS="0:443 444:627 628:768 769:887 888:991 992:1086"; fi
for seg in $SEGS; do
  a=${seg%%:*}; b=${seg##*:}
  out="$WD/slice0_${TAG}_${a}_${b}.txt"
  if [ -f "$out" ] && grep -q '^# chif' "$out"; then echo "skip $out (complete)"; continue; fi
  echo "run segment n = $a..$b  $(date)"
  nice -n 10 bash -c "ulimit -v 3000000; '$WD/orbits' '$W' yyyX YxYYYxYYY chif $K 1 $b $a" > "$out.part"
  mv "$out.part" "$out"
  tail -n 1 "$out"
done
echo "all segments done $(date)"
