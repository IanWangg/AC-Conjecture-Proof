#!/bin/bash
# Round 43 `stable` (research/round-43-stable.md, section 3): resumable driver for the V = 6 all-twisted census
# (round41_stable_enumtw.cpp, partition --part R 500 10 of Round 41's run (A); parts 0-9 were done in Round 41).
#   bash round43_stable_census.sh S FIRST LAST DEADLINE_EPOCH
# S: scratch directory (absolute) holding the binary enumtw41 (built as in round41_stable_runs.sh).  Every part R in
# FIRST..LAST is run once (timeout 15 minutes; a part is complete iff its .done file exists, so the driver can be
# stopped and restarted at any time: an interrupted part is simply rerun).  The driver stops before starting a part
# after DEADLINE_EPOCH (seconds since 1970) or when the file S/q3v6/STOP exists.  Heavy-job rules: nice -n 10,
# ulimit -v 3000000.
S=$1; FIRST=$2; LAST=$3; DEADLINE=$4
mkdir -p "$S/q3v6"
cd "$S" || exit 1
for r in $(seq "$FIRST" "$LAST"); do
  base=q3v6/tw_v6_p${r}of500q10
  [ -e "$base.done" ] && continue
  [ -e q3v6/STOP ] && { echo "STOP file: stopping before part $r"; exit 0; }
  [ "$(date +%s)" -ge "$DEADLINE" ] && { echo "deadline: stopping before part $r"; exit 0; }
  t0=$(date +%s)
  if nice -n 10 bash -c "ulimit -v 3000000; timeout 15m ./enumtw41 6 $base.txt --part $r 500 10" > "$base.log" 2> "$base.err"; then
    echo "part $r complete in $(( $(date +%s) - t0 )) s" >> "$base.log"
    touch "$base.done"
  else
    echo "part $r FAILED or timed out after $(( $(date +%s) - t0 )) s" >> "$base.log"
  fi
done
echo "all parts $FIRST..$LAST processed"
