#!/bin/bash
# Round 46 twfam: reproduce all computations of research/round-46-twfam.md.
# usage: bash experiments/round46_twfam_run.sh WORKDIR        (WORKDIR: an existing scratch directory, absolute path)
# Total about 1.5 hours (step 5 about 22 minutes, step 5d about 25 minutes, the Python box re-check in step 6 about 6).
set -e
export PYTHONDONTWRITEBYTECODE=1                                  # no __pycache__ inside the repository
WD="$1"
[ -n "$WD" ] && [ -d "$WD" ] || { echo "usage: $0 WORKDIR (existing directory)"; exit 1; }
EXP="$(cd "$(dirname "$0")" && pwd)"
cd "$EXP"
gcc -O2 -o "$WD/orbits" round46_twfam_orbits.c
python3 round46_twfam_gbar.py                                   # toolkit self-test
C5W=$(python3 -c "
import sys; sys.path.insert(0, '.')
from round46_twfam_gbar import C5
from round36_peak_wh import cred
print(cred(C5))")
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
# 1. {1,2}-funnel, c5: all Theorem R orbits with ||Bu||_1 <= 114, k in [-3, 3]
heavy "$WD/orbits $C5W yX YxY 12 114 3 0" > "$WD/o_c5_12_K114.txt"
# 2. {1,2}-funnel, members (fast mode: half-plane, k = 0, and k = +-1 for W_0-hits); basis gam = XXXYXXYXXY, dlt = XXY
for t in m344:342 m504:450; do
  tag=${t%%:*}; K=${t##*:}
  W=$(python3 -c "
import sys; sys.path.insert(0, '.')
from round46_twfam_orbitdrv import word
from round36_peak_wh import cred
print(cred(word('$tag')))")
  heavy "$WD/orbits $W yyyX YxYYYxYYY 12 $K -1 0" > "$WD/o_${tag}_12_fast.txt"
done
# 3. {2,5/2}-funnel slices, c5 sign-preserving orderings: |2m - 5n| <= 24, |n| <= 210, k in [-4, 4]
heavy "$WD/orbits $C5W yX YxY chi 24 4 210" > "$WD/o_c5_chi_K24_N210_KM4.txt"
heavy "$WD/orbits $C5W yX YxY chih 24 4 210 0" > "$WD/o_c5_chih_K24_N210.txt"
# 4. Lemma N checks
python3 round46_twfam_near52.py random 300 30 1
python3 round46_twfam_near52.py ident 40
python3 round46_twfam_near52.py r45 100000 c5 4
python3 round46_twfam_near52.py r45 100000 m344 64
python3 round46_twfam_near52.py r45 100000 m504 64
python3 round46_twfam_near52.py funnel c5 4 2
# 5. {2,5/2}-funnel slices, c5 mixed orderings: |2m - 5n| <= 114, 0 <= n <= 4440 (half-plane), certificate mode
heavy "$WD/orbits $C5W yX YxY chih 114 4 4440 0" > "$WD/o_c5_chih_K114_N4440.txt"
# 5b. derivation 1: the Whitehead-minimal representative xYXXXYxxx of c5 (s = 2 for all orderings), tiny boxes
heavy "$WD/orbits xYXXXYxxx xYY Y 12 24 4 0" > "$WD/o_wmin_12_K24.txt"
heavy "$WD/orbits xYXXXYxxx xYY Y chih 24 4 210 0" > "$WD/o_wmin_chih_K24_N210.txt"
python3 round46_twfam_near52.py geom
# 5d. 344-member, slice 0 of the {2,5/2}-funnel (section 6): box |2m - 5n| <= 342, 0 <= n <= 1086, fast (i)-hit test
W344=$(python3 -c "
import sys; sys.path.insert(0, '.')
from round46_twfam_orbitdrv import word
from round36_peak_wh import cred
print(cred(word('m344')))")
heavy "$WD/orbits $W344 yyyX YxYYYxYYY chif 342 1 1086 0" > "$WD/o_m344_chif.txt"      # about 25 minutes
python3 round46_twfam_xcheck.py m344 "$WD/o_m344_chif.txt" 0 5                          # re-check of all hit rows
# 5c. Lemma N' (slices 1 <= k < k1(V)) and the members on the {2,5/2}-funnel (section 6)
python3 round46_twfam_near52.py nprime 30000 2
python3 round46_twfam_near52.py slices
python3 round46_twfam_near52.py k1dist m344 8
python3 round46_twfam_near52.py k1dist m504 8
# 6. independent Python re-checks
python3 round46_twfam_xcheck.py c5 "$WD/o_c5_12_K114.txt" 400 3
python3 round46_twfam_xcheck.py c5 "$WD/o_c5_chi_K24_N210_KM4.txt" 200 1
python3 round46_twfam_xcheck.py m344 "$WD/o_m344_12_fast.txt" 0 5
python3 round46_twfam_xcheck.py m504 "$WD/o_m504_12_fast.txt" 0 5
python3 round46_twfam_xcheck.py hits m344 "$WD/o_m344_12_fast.txt" 100
python3 round46_twfam_xcheck.py hits m504 "$WD/o_m504_12_fast.txt" 80
python3 round46_twfam_xcheck.py hits c5 "$WD/o_c5_12_K114.txt" 114
heavy "python3 round46_twfam_xcheck.py box c5 114 4440 8 46"    # Python re-check of step-5 verdicts at random u
tail -n 3 "$WD"/o_*.txt
