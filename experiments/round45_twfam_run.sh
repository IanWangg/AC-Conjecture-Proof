#!/bin/bash
# Round 45 twfam: reproduce every computation of research/round-45-twfam.md (section 4).
# usage: bash experiments/round45_twfam_run.sh WORKDIR      (WORKDIR: a scratch directory, created if missing)
# Writes the binary and all raw outputs into WORKDIR; nothing is written elsewhere.  Total run time about 6 minutes.
set -e
[ -n "$1" ] || { echo "usage: $0 WORKDIR" >&2; exit 1; }
WD=$(realpath -m "$1"); mkdir -p "$WD"
REPO=$(cd "$(dirname "$0")/.." && pwd)
EXP=$REPO/experiments
gcc -O2 -o "$WD/funnel" "$EXP/round45_twfam_funnel.c"
# words: c5 (R38 c1), the members of length 344 and 504 (results/round41_twfam_short.txt)
C5=YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx
M344=$(grep -v '^#' "$REPO/results/round41_twfam_short.txt" | awk 'NF && length($NF)==344 {print $NF; exit}')
M504=$(grep -v '^#' "$REPO/results/round41_twfam_short.txt" | awk 'NF && length($NF)==504 {print $NF; exit}')
printf 'c5 %s\nm344 %s\nm504 %s\n' "$C5" "$M344" "$M504" > "$WD/words_all.txt"
# (1) Proposition F and Lemma l checks
(cd "$EXP" && python3 round45_twfam_funnel.py check 3000) > "$WD/pycheck.txt"
# (2) core cosets (5 core edges x 8 orderings, deduplicated modulo Gamma)
(cd "$EXP" && python3 round45_twfam_funnel.py core "$WD/words_all.txt") > "$WD/core_all.txt"
# (3) funnel scans with the Proposition Q check
"$WD/funnel" $C5 12 16 60 > "$WD/q_c5_12_d16.txt"
"$WD/funnel" $C5 2_52 16 60 > "$WD/q_c5_2_52_d16.txt"
"$WD/funnel" $M344 12 12 60 > "$WD/q_m344_12_d12.txt"
"$WD/funnel" $M344 2_52 12 60 > "$WD/q_m344_2_52_d12.txt"
"$WD/funnel" $M504 12 10 60 > "$WD/q_m504_12_d10.txt"
"$WD/funnel" $M504 2_52 10 60 > "$WD/q_m504_2_52_d10.txt"
# (4) Proposition Q on 40 random cyclically reduced words (seed 45), depth 10, both tops
python3 - > "$WD/randwords.txt" <<'PY'
import random
random.seed(45)
inv = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
out = 0
while out < 40:
    n = random.randint(8, 60)
    w = []
    while len(w) < n:
        c = random.choice('xXyY')
        if w and inv[c] == w[-1]:
            continue
        w.append(c)
    if inv[w[0]] == w[-1]:
        continue
    print(''.join(w)); out += 1
PY
: > "$WD/q_rand.txt"
while read -r w; do for t in 12 2_52; do
  "$WD/funnel" "$w" $t 10 0 | grep -E '^# (\||Prop)' | tr '\n' ' ' >> "$WD/q_rand.txt"; echo >> "$WD/q_rand.txt"
done; done < "$WD/randwords.txt"
# (5) twist families top(2,5/2).R^k.S around the slope 5/2: lengths for k = 0..K, all suffixes S of depth <= D
tw52() {  # WORD TAG D K
  local raw="$WD/tw52_$2.raw"; : > "$raw"
  for k in $(seq 0 $4); do
    P=$(printf 'R%.0s' $(seq 1 $k)); [ "$k" -eq 0 ] && P=""
    "$WD/funnel" "$1" 2_52 "$3" 100000000 - $P | awk -v k=$k '$1=="E"{print k, $3, $4, $5}' >> "$raw"
  done
  sort -k2,2 -k3,3 -k1,1n "$raw" | awk -v K=$4 '
  { key=$2" "$3; v[key,$1]=$4; keys[key]=1 }
  END { for (key in keys) { mn=1e18; for (k=0;k<=K;k++) if (v[key,k]<mn) mn=v[key,k]
          inc=1e18; for (k=K-3;k<=K;k++) { d=v[key,k]-v[key,k-1]; if (d<inc) inc=d }
          s=""; for (k=0;k<=K;k++) s=s" "v[key,k]
          printf "%s min %d atK %d mininc_last4 %d lengths%s\n", key, mn, v[key,K], inc, s } }' | sort > "$WD/tw52_$2.txt"
}
tw52 $C5 c5_d8_k12 8 12
tw52 "$M344" m344_d8_k12 8 12
tw52 "$M504" m504_d7_k10 7 10
echo "done: outputs in $WD"
