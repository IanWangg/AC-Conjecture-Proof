#!/bin/bash
# Round 47 twfam: reproduction of research/round-47-twfam.md (run from the repository root).
#   bash experiments/round47_twfam_run.sh WORKDIR [quick]
# 'quick' skips the 504-member slice-0 box (about 1.4 h; resumable, see round47_twfam_slice0.sh) and the depth-9 trees.
# Every heavy step is niced and memory-limited.
set -e
WD=${1:?usage: round47_twfam_run.sh WORKDIR [quick]}
QUICK=${2:-}
mkdir -p "$WD"
EXP=experiments
export PYTHONDONTWRITEBYTECODE=1
run() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

# programs
[ -x "$WD/orbits" ] || gcc -O2 -o "$WD/orbits" $EXP/round46_twfam_orbits.c
[ -x "$WD/xorbit" ] || gcc -O2 -Wall -o "$WD/xorbit" $EXP/round47_twfam_xorbit.c

# words (cyclically reduced) of the members
python3 -c "
import sys; sys.path.insert(0, '$EXP')
from round46_twfam_orbitdrv import word
from round36_peak_wh import cred
for t in ('m344', 'm504'):
    open('$WD/' + t + '.txt', 'w').write(cred(word(t)) + '\n')
"
W344=$(cat "$WD/m344.txt"); W504=$(cat "$WD/m504.txt")

# section 2: alternating triples (Lemmas T, P, Proposition A)
{
  for t in m344 m504 wmin c5; do run python3 $EXP/round47_twfam_triple.py stretch $t; done
  for t in m344 m504; do run python3 $EXP/round47_twfam_triple.py fsm $t; done
  run python3 $EXP/round47_twfam_triple.py fsmcheck 3000 1
  run python3 $EXP/round47_twfam_triple.py control 3000 5
  if [ "$QUICK" != quick ]; then
    run python3 $EXP/round47_twfam_triple.py tree m344 9
    run python3 $EXP/round47_twfam_triple.py tree m504 9
  else
    run python3 $EXP/round47_twfam_triple.py tree m344 6
  fi
} > "$WD/triple.txt" 2>&1

# section 4: c5 effective (w_min boxes with Lemma G* certificates, explicit (i)-cosets, checks)
run "'$WD/xorbit' xYXXXYxxx xYY Y cert12 24 > '$WD/cert12_wmin.txt'"
run "'$WD/xorbit' xYXXXYxxx xYY Y certchi 24 210 > '$WD/certchi_wmin.txt'"
run "'$WD/orbits' xYXXXYxxx xYY Y chi 24 8 210 > '$WD/r46chi_wmin_KM8.txt'"
run "'$WD/orbits' xYXXXYxxx xYY Y 12 24 8 24 > '$WD/r46o12_wmin_KM8.txt'"
{
  run python3 $EXP/round47_twfam_effc5.py "$WD/cert12_wmin.txt" "$WD/certchi_wmin.txt"
  run python3 $EXP/round47_twfam_effc5.py mcheck "$WD/cert12_wmin.txt" "$WD/certchi_wmin.txt"
  run python3 $EXP/round47_twfam_effc5.py gcheck "$WD/cert12_wmin.txt" 1000000 1
  # all 12432 orbits would take about 50 min in Python; the report uses the 72 hit orbits + 600 random others
  run python3 $EXP/round47_twfam_effc5.py gcheck "$WD/certchi_wmin.txt" 600 47
  for p in "r46o12_wmin_KM8 cert12_wmin" "r46chi_wmin_KM8 certchi_wmin"; do
    set -- $p
    grep '^O' "$WD/$1.txt" | grep HIT | awk '{for(i=1;i<=NF;i++) if($i=="HIT"){split($(i+1),a,"="); split($(i+2),b,"="); print $2,$3,$4,a[2],b[2]}}' | sort > "$WD/_a.txt"
    grep '^H' "$WD/$2.txt" | awk '{print $2,$3,$4,$5,$7}' | sort > "$WD/_b.txt"
    echo "# R46 program (|k| <= 8) vs Lemma G* certificates: $1 $(wc -l < "$WD/_a.txt") hits, $2 $(wc -l < "$WD/_b.txt") hits, differences $(diff "$WD/_a.txt" "$WD/_b.txt" | grep -c '^[<>]' || true)"
  done
} > "$WD/effc5.txt" 2>&1

# section 3: 504-member slice 0 (R46 program, six segments) and the independent re-check of every hit row
if [ "$QUICK" != quick ]; then
  bash $EXP/round47_twfam_slice0.sh "$WD" m504
  for f in "$WD"/slice0_m504_*.txt; do
    run "'$WD/xorbit' '$W504' yyyX YxYYYxYYY check '$f'"
  done > "$WD/slice0_check.txt" 2>&1
  run "'$WD/xorbit' '$W344' yyyX YxYYYxYYY check results/round46_twfam_chif_m344.txt" >> "$WD/slice0_check.txt" 2>&1
  # independent re-run of the sub-box 0 <= n <= 120 (all hits of the box have n <= 113), against the R46 program
  run "'$WD/xorbit' '$W504' yyyX YxYYYxYYY chif 450 0 120 > '$WD/subbox_xorbit.txt'"
  run "'$WD/xorbit' '$W504' yyyX YxYYYxYYY chif 450 121 576 > '$WD/subbox2_xorbit.txt'"     # about 8 min
  run "'$WD/orbits' '$W504' yyyX YxYYYxYYY chif 450 1 120 0 > '$WD/subbox_orbits.txt'"
  grep '^O' "$WD/subbox_xorbit.txt" | sort > "$WD/_x.txt"; grep '^O' "$WD/subbox_orbits.txt" | sort > "$WD/_o.txt"
  echo "# sub-box O rows: xorbit $(wc -l < "$WD/_x.txt"), orbits.c $(wc -l < "$WD/_o.txt"), differences $(diff "$WD/_x.txt" "$WD/_o.txt" | grep -c '^[<>]' || true)" >> "$WD/slice0_check.txt"
fi

# section 3.4: members, effective part (Lemma G* on every W_0-hit orbit; core; spines)
awk -v d="$WD" '/^# m344/{t="m344"} /^# m504/{t="m504"} /^O/{print > (d "/o12_" t ".txt")}' results/round46_twfam_orbits12_members_fast.txt
cat "$WD"/slice0_m504_*.txt 2>/dev/null | grep '^O' > "$WD/s0_m504.txt" || true
[ -s "$WD/s0_m504.txt" ] || zcat -f results/round47_twfam_slice0_m504.txt | grep '^O' > "$WD/s0_m504.txt"
grep '^O' results/round46_twfam_chif_m344.txt > "$WD/s0_m344.txt"
for t in m344 m504; do
  W=$(cat "$WD/$t.txt")
  run "'$WD/xorbit' '$W' yyyX YxYYYxYYY certlist '$WD/o12_$t.txt' > '$WD/certlist_o12_$t.txt'"
  run "'$WD/xorbit' '$W' yyyX YxYYYxYYY certlist '$WD/s0_$t.txt' > '$WD/certlist_slice0_$t.txt'"
done
# elliptic orbits of the four boxes (k = 0..9, both s)
run python3 $EXP/round47_twfam_members_eff.py ellrows 12 342 0 > "$WD/ell_o12_m344.txt"
run python3 $EXP/round47_twfam_members_eff.py ellrows 12 450 0 > "$WD/ell_o12_m504.txt"
run python3 $EXP/round47_twfam_members_eff.py ellrows chi 342 250 > "$WD/ell_s0_m344.txt"
run python3 $EXP/round47_twfam_members_eff.py ellrows chi 450 120 > "$WD/ell_s0_m504.txt"
for t in m344 m504; do
  W=$(cat "$WD/$t.txt")
  run "'$WD/xorbit' '$W' yyyX YxYYYxYYY certlist '$WD/ell_o12_$t.txt' > '$WD/certlist_ell_o12_$t.txt'"
  run "'$WD/xorbit' '$W' yyyX YxYYYxYYY certlist '$WD/ell_s0_$t.txt' > '$WD/certlist_ell_s0_$t.txt'"
done
{
  for t in m344 m504; do
    tail -n 1 "$WD/certlist_ell_o12_$t.txt" "$WD/certlist_ell_s0_$t.txt"
    run python3 $EXP/round47_twfam_members_eff.py $t "$WD/certlist_o12_$t.txt" "$WD/certlist_slice0_$t.txt"
    run python3 $EXP/round47_twfam_members_eff.py mcheck $t "$WD/certlist_o12_$t.txt" "$WD/certlist_slice0_$t.txt"
  done
} > "$WD/members_eff.txt" 2>&1
echo "done: $WD/triple.txt $WD/effc5.txt $WD/slice0_check.txt $WD/members_eff.txt"
