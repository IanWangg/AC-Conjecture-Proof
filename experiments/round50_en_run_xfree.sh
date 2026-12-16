#!/bin/bash
# Round 50 en: reproduce results/round50_en_xfree.txt (local search of §1, Theorem 1.6, and its checks).
# Usage: bash experiments/round50_en_run_xfree.sh BUILD_DIR OUT_FILE      (about 15 minutes on one core)
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$1"; OUT="$2"
mkdir -p "$BIN"
g++ -O2 -o "$BIN/round50_en_xfree" "$REPO/experiments/round50_en_xfree.cpp"
g++ -O2 -o "$BIN/round50_en_xfree_plain" "$REPO/experiments/round50_en_xfree_plain.cpp"
{
echo "# Round 50 en, local search (research/round-50-en.md §1). Main runs: budget 221, KCAP 90, RCD 10."
for S in x X; do for M in 1 0; do
  echo "## round50_en_xfree $S 221 90 10 $M"; t0=$(date +%s); "$BIN/round50_en_xfree" $S 221 90 10 $M; echo "wall $(( $(date +%s) - t0 )) s"
done; done
echo "# Check 1: memo + return-cost search vs plain DFS (no memo, no return cost), small budgets, both modes"
for S in x X; do for B in 40 60 80; do for M in 0 1; do
  a=$("$BIN/round50_en_xfree" $S $B 90 10 $M | sed -n 2p); b=$("$BIN/round50_en_xfree_plain" $S $B $M | sed -n 2p)
  if [ "$a" == "$b" ]; then r=AGREE; else r=DIFFER; fi
  echo "$S B=$B MODE=$M $r :: $a"
done; done; done
echo "# Check 2: independent Python brute force (MODE 0), budget 40"
for S in x X; do
  a=$("$BIN/round50_en_xfree" $S 40 90 10 0 | sed -n 2p); b=$(python3 "$REPO/experiments/round50_en_xfree_brute.py" $S 40 | grep "min cost")
  if [ "$a" == "$b" ]; then r=AGREE; else r=DIFFER; fi
  echo "$S B=40 MODE=0 $r :: $a :: $b"
done
echo "# Threshold (Theorem 1.6) from the two MODE 1 tables"
} > "$OUT" 2>&1
python3 "$REPO/experiments/round50_en_threshold.py" "$OUT" >> "$OUT" 2>&1
