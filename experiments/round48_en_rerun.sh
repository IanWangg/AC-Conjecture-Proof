#!/bin/bash
# Round 48, track en (research/round-48-en.md §1): rerun stored E(n) closures with the guarded engine (round48_en_guard.py) and
# compare them with the stored runs.  LIST lines: label n mode tag WL L seedfile original_log [extra flags]
# (mode und|dir; tag - | d2 | d4 | f2 | m).  usage: SC=<scratch> BIN=<guarded open40> bash round48_en_rerun.sh LIST
SC=${SC:?set SC}; BIN=${BIN:?set BIN}; EXP=/home/user/ac-conjecture-proof/experiments
while read -r label n mode tag WL L seeds orig extra; do
  [ -z "$label" ] && continue
  WD=$SC/rerun/$label; mkdir -p $WD/runs; cp $seeds $WD/runs/en${n}_s12.seeds; ln -sf $BIN $WD/open40
  T=""; [ "$tag" != "-" ] && T=$tag
  t0=$(date +%s)
  nice -n 10 bash -c "ulimit -v 3000000; WD=$WD WLX=$WL LX=$L TAGX=$T bash $EXP/round40_en_run.sh $EXP $n $mode $extra"
  echo "$label $(( $(date +%s) - t0 ))s $(tail -1 $WD/runs/run_en${n}_${mode}${T}.txt)"
done < "$1"
echo BATCHDONE
