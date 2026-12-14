#!/bin/bash
# Round 35 `stable`: run round35_stable_cover.g over the records of a COV file in chunks, so that one slow
# record cannot stop the run.  A chunk that hits the time limit is cut; the first unfinished record is marked
# "TIMEOUT" in OUT (not a certificate) and skipped, and the run continues with the next record.
#
#   round35_stable_gapchunks.sh SRC.g START OUT.res [CHUNK=150] [TL=240]
#     SRC.g  : records "Add(COV, [...]);;" (round35_stable_cover.py --gap or round35_stable_thmcheck.py)
#     START  : 1-based index of the first record to process
#     OUT.res: results are appended (one line "[ name, tw, verdict, #gens, #rels ]" per record)
# Run from the directory holding SRC.g; GAP is called as gap -q -o 2g under nice -n 10 and ulimit -v 3000000.
SRC=$1; START=$2; OUT=$3; CH=${4:-150}; TL=${5:-240}
HERE=$(cd "$(dirname "$0")" && pwd)
N=$(grep -c '^Add(COV' "$SRC")
i=$START
while [ "$i" -le "$N" ]; do
  j=$((i + CH - 1)); [ "$j" -gt "$N" ] && j=$N
  { echo 'COV := [];;'; grep '^Add(COV' "$SRC" | sed -n "${i},${j}p"; } > chunk_$$.g
  before=$(grep -c '^\[' "$OUT" 2>/dev/null); before=${before:-0}
  echo "OUTNAME:=\"$OUT\";; Read(\"chunk_$$.g\");; Read(\"$HERE/round35_stable_cover.g\");;" \
    | timeout "$TL" nice -n 10 bash -c 'ulimit -v 3000000; gap -q -o 2g' > /dev/null 2>&1
  after=$(grep -c '^\[' "$OUT" 2>/dev/null); after=${after:-0}
  done_n=$((after - before))
  if [ "$done_n" -lt $((j - i + 1)) ]; then
    k=$((i + done_n))
    key=$(grep '^Add(COV' "$SRC" | sed -n "${k}p" | sed 's/^Add(COV, \["\([^"]*\)".*/\1/')
    echo "[ \"$key\", 0, \"TIMEOUT\", 0, 0 ]" >> "$OUT"
    i=$((k + 1))
  else
    i=$((j + 1))
  fi
done
rm -f chunk_$$.g
echo CHUNKS_DONE
