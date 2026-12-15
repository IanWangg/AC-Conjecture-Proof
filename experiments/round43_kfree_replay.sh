#!/bin/bash
# Round 43 kfree: independent replay of all Round 42 grid certificates (Q8, Q9, Q107 and the 17 NOSHAPE grids)
# with round43_kfree_ballcheck.py.  Usage: round43_kfree_replay.sh REPO OUTDIR [SUB]
# Writes OUTDIR/replay_<name>.txt (checker output) and OUTDIR/perbox_<name>.jsonl (box-by-box results).
REPO="$1"; OUT="$2"; SUB="${3:-3}"
mkdir -p "$OUT"
for name in q8 q9 q107 ns0 ns1 ns2 ns3 ns4 ns5 ns6 ns7 ns8 ns10 ns11 ns12 ns13 ns14 ns15 ns16 ns17; do
  python3 "$REPO/experiments/round43_kfree_ballcheck.py" "$REPO/certificates/round42_kfree_${name}_grid.json" \
      --sub "$SUB" --retry 4,6,8 --perbox "$OUT/perbox_${name}.jsonl" > "$OUT/replay_${name}.txt" 2>&1
  echo "$name: $(tail -n 2 "$OUT/replay_${name}.txt" | head -n 1)" >> "$OUT/replay_summary.txt"
done
echo DONE >> "$OUT/replay_summary.txt"
