#!/bin/bash
# Round 48 twfam: reproduction of research/round-48-twfam.md (sections 1-4).
# usage: bash experiments/round48_twfam_run.sh WD [step]
#   WD   a scratch directory (outputs, binaries); step = all (default) | build | boxes | reduce | pycheck | partners | lean
# Heavy steps follow the machine rules: nice -n 10, ulimit -v 3000000, every segment well under 90 min (total ~1 h).
set -e
REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
EXP=$REPO/experiments
WD=${1:?usage: round48_twfam_run.sh WD [step]}; STEP=${2:-all}
mkdir -p "$WD"
export PYTHONDONTWRITEBYTECODE=1

if [ "$STEP" = all ] || [ "$STEP" = build ]; then
  gcc -O2 -o "$WD/fastcert" "$EXP/round48_twfam_fastcert.c"
  gcc -O2 -o "$WD/xorbit" "$EXP/round47_twfam_xorbit.c"
  for t in m344 m504; do       # the members of results/round41_twfam_short.txt, cyclically reduced
    python3 -c "import sys; sys.path.insert(0, '$EXP'); from round46_twfam_orbitdrv import word; \
from round36_peak_wh import cred; print(cred(word('$t')))" > "$WD/$t.txt"
  done
  # validation against Round 47's xorbit: c5's w_min boxes and the 344-member's {1,2} box at K = 40 (seconds)
  # (compare the 'H m n s k' sets: xorbit covers all u, fastcert the half-plane n > 0 or n = 0 < m)
  "$WD/fastcert" xYXXXYxxx xYY Y box12 24 0 24 7 > "$WD/val_c5_12.txt"
  "$WD/xorbit" xYXXXYxxx xYY Y cert12 24 > "$WD/val_c5_12_xorbit.txt"
  "$WD/fastcert" xYXXXYxxx xYY Y boxchi 24 0 210 7 > "$WD/val_c5_chi.txt"
  "$WD/xorbit" xYXXXYxxx xYY Y certchi 24 210 > "$WD/val_c5_chi_xorbit.txt"
  "$WD/fastcert" "$(cat "$WD/m344.txt")" yyyX YxYYYxYYY box12 40 0 40 50 > "$WD/val_m344_12_40.txt"
  "$WD/xorbit" "$(cat "$WD/m344.txt")" yyyX YxYYYxYYY cert12 40 > "$WD/val_m344_12_40_xorbit.txt"
  for f in val_c5_12 val_c5_chi val_m344_12_40; do
    tail -1 "$WD/$f.txt"
    diff <(grep '^H' "$WD/$f.txt" | awk '{print $2, $3, $4, $5}' | sort) \
         <(grep '^H' "$WD/${f}_xorbit.txt" | awk '($3 > 0) || ($3 == 0 && $2 > 0) {print $2, $3, $4, $5}' | sort) \
      && echo "$f: hit sets identical to xorbit (half-plane)"
  done
fi

if [ "$STEP" = all ] || [ "$STEP" = boxes ]; then
  CHK=${CHK:-2000}
  seg() {  # tag mode K NMIN NMAX   (resumable: a finished segment is skipped)
    local out=$WD/seg_$1_$2_$4_$5.txt
    if [ -s "$out" ] && grep -q '^# summary' "$out"; then echo "skip $out"; return; fi
    echo "start $out $(date +%T)"
    nice -n 10 bash -c "ulimit -v 3000000; '$WD/fastcert' '$(cat "$WD/$1.txt")' yyyX YxYYYxYYY $2 $3 $4 $5 $CHK > '$out.tmp'"
    mv "$out.tmp" "$out"; echo "done $out $(date +%T)"
  }
  seg m344 box12 342 0 342          # {1,2} box, ||Bu||_1 <= 342            (~1.5 min)
  seg m504 box12 450 0 450          # {1,2} box, ||Bu||_1 <= 450            (~4 min)
  seg m344 boxchi 342 0 540         # slice-0 box |2m - 5n| <= 342, n <= 1086 (~4 + 9 min)
  seg m344 boxchi 342 541 1086
  seg m504 boxchi 450 0 450         # slice-0 box |2m - 5n| <= 450, n <= 1410 (~40 min in all)
  seg m504 boxchi 450 451 800
  seg m504 boxchi 450 801 1110
  seg m504 boxchi 450 1111 1410
  grep -h '^# box\|^# summary\|^FILTER-BUG\|^FORMULA-MISMATCH\|NOCERT dir' "$WD"/seg_*.txt
fi

if [ "$STEP" = all ] || [ "$STEP" = reduce ]; then
  # all hits modulo Gamma (with the 28 core cosets and the {2,5/2} spines), and the matrices re-derived in Python
  python3 "$EXP/round47_twfam_members_eff.py" m344 "$WD"/seg_m344_*.txt
  python3 "$EXP/round47_twfam_members_eff.py" m504 "$WD"/seg_m504_*.txt
  python3 "$EXP/round47_twfam_members_eff.py" mcheck m344 "$WD"/seg_m344_*.txt
  python3 "$EXP/round47_twfam_members_eff.py" mcheck m504 "$WD"/seg_m504_*.txt
fi

if [ "$STEP" = all ] || [ "$STEP" = pycheck ]; then
  # independent Python re-check of sampled orbits: NSAMPLE random orbits with ||g|| <= MAXELL plus NHIT hit orbits
  # (the arguments used for results/round48_twfam_boxes.txt; ~1-3 min per segment)
  pyc() {  # segment-name tag NSAMPLE SEED MAXELL NHIT
    nice -n 10 bash -c "ulimit -v 3000000; python3 '$EXP/round48_twfam_pycheck.py' $2 '$WD/$1.txt' $3 $4 $5 $6" | tail -1
  }
  pyc seg_m344_box12_0_342        m344 300 21 120 300
  pyc seg_m344_boxchi_0_540       m344 300 22 120 300
  pyc seg_m344_boxchi_541_1086    m344  30 24 1200 0
  pyc seg_m504_box12_0_450        m504 300 31 120 400
  pyc seg_m504_boxchi_0_450       m504 300 32 120 400
  pyc seg_m504_boxchi_451_800     m504  20 33 1000 0
  pyc seg_m504_boxchi_801_1110    m504  12 34 1700 0
  pyc seg_m504_boxchi_1111_1410   m504  10 35 2600 0
fi

if [ "$STEP" = all ] || [ "$STEP" = partners ]; then
  python3 "$EXP/round48_twfam_partners.py"                    # the 4 cosets -> partners T, t (R44 part_B)
  python3 "$EXP/round48_twfam_p7bounded.py" 30                # T(2,5)/T(2,7) partners with |t| <= 30 (bounded)
  python3 "$EXP/round48_twfam_p7quot.py" 7 40 2 20000 7-14     # finite-quotient obstruction test for T(2,7) (~2 min)
  python3 "$EXP/round48_twfam_p7quot.py" 5 20 3 20000 6-12     # sanity: P = 5 (partners exist, never obstructed)
  python3 "$EXP/round48_twfam_p7ball.py" 5 10                   # Nielsen ball, sanity (min 34 = ||rho(c5)||)
  python3 "$EXP/round48_twfam_p7ball.py" 7 10
  python3 "$EXP/round48_twfam_p7ball.py" 7 14                   # ~4 min
  python3 "$EXP/round36_coord_sepcheck.py" "$REPO/certificates/round43_twfam_members_sep.txt"
  python3 "$EXP/round39_kadj_permcheck.py" "$REPO/certificates/round43_twfam_members_sep.txt" --order
fi

if [ "$STEP" = all ] || [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  (cd "$REPO/lean" && nice -n 5 lake env lean ACResearch/Round48/TwFamRuns.lean)
fi
