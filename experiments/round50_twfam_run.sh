#!/bin/bash
# Round 50 twfam: reproduction driver (research/round-50-twfam.md).
# usage: bash experiments/round50_twfam_run.sh WD STAGE     (run from the repository root; WD = scratch directory)
#   boxes658 : w658's slice-0 boxes, full certification, the segments not finished in Round 49:
#              P = 5 (K = 510): n in [531, 1060], [1061, 1590];  P = 7 (K = 504): n in [0, 524], [525, 1048], [1049, 1572]
#              (round49_twfam_pcert.c; resumable: finished segments are skipped; each segment 9-24 min here)
#   py658    : independent Python re-checks of samples of every new segment (R48's checker on w658 rotated by one
#              letter for P = 5, round49_twfam_pycheck7.py for P = 7)
#   pq       : Proposition PQ (random funnel words), the chain automaton (exhaustive; whole funnel and slice 0, with
#              the zero-chain flanks) and its concrete checks (random and exhaustive short slice-0 words),
#              the type II family in the frame basis, tail periodicity, homology types (python, a few minutes)
#   lean     : lake env lean ACResearch/Round50/TwFamPQ.lean
set -e
WD=${1:?WD}; STAGE=${2:?STAGE}
R=$(pwd)
mkdir -p "$WD"
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $1"; }
case "$STAGE" in
boxes658)
  [ -s "$WD/w658.txt" ] || python3 "$R/experiments/round49_twfam_w658.py" info "$WD" > /dev/null
  [ -x "$WD/pcert" ] || gcc -O2 -o "$WD/pcert" "$R/experiments/round49_twfam_pcert.c"
  run2() {  # options tagout mode K nmin nmax
    local opt=$1 pre=$2 mode=$3 K=$4 a=$5 b=$6 out="$WD/${2}_w658_${3}_${5}_${6}.txt"
    if [ -s "$out" ] && grep -q '^# summary' "$out"; then echo "skip $out"; return; fi
    local W; W=$(cat "$WD/w658.txt")
    local t0=$(date +%s)
    heavy "timeout 5400 '$WD/pcert' $opt $W yyyX YxYYYxYYY $mode $K $a $b 2000 > '$out.part' && mv '$out.part' '$out'"
    echo "$out $(( $(date +%s) - t0 )) s: $(tail -1 "$out" | cut -c1-300)"
  }
  # s* = 164: K_5 = 18 + 3 s* = 510, slice 0 n <= 3 (K_5 + 20) = 1590; K_7 = 12 + 3 s* = 504, n <= 1572
  run2 "" p5 boxchi 510 531 1060
  run2 "" p5 boxchi 510 1061 1590
  run2 "-P7" p7 boxchi 504 0 524
  run2 "-P7" p7 boxchi 504 525 1048
  run2 "-P7" p7 boxchi 504 1049 1572
  ;;
py658)
  # samples: no orbit of the large-n segments has ||g|| <= 300 (||g|| is about 2n), so those get a larger MAXELL and
  # few random orbits (P = 7: the Python evaluation of a 1000+-syllable orbit takes minutes, hence 2 resp. 1 orbits
  # with MAXELL 1080 resp. 2120 and a 540 s resp. 1800 s timeout; these are the parameters of the Round 50 run)
  W1=$(python3 -c "w = open('$WD/w658.txt').read().split()[0]; print(w[1:] + w[:1])")
  for f in p5_w658_boxchi_531_1060 p5_w658_boxchi_1061_1590; do
    heavy "python3 '$R/experiments/round48_twfam_pycheck.py' '$W1' '$WD/$f.txt' 4 5041 3300 0" | tail -1 | sed "s/^# pycheck [xyXY]* /# pycheck w658(rotated by 1) $f /"
  done
  heavy "python3 '$R/experiments/round49_twfam_pycheck7.py' '$WD/w658.txt' '$WD/p7_w658_boxchi_0_524.txt' 30 5031 300" | tail -1
  heavy "timeout 540 python3 '$R/experiments/round49_twfam_pycheck7.py' '$WD/w658.txt' '$WD/p7_w658_boxchi_525_1048.txt' 2 5052 1080" | tail -1
  heavy "timeout 1800 python3 '$R/experiments/round49_twfam_pycheck7.py' '$WD/w658.txt' '$WD/p7_w658_boxchi_1049_1572.txt' 1 5053 2120" | tail -1
  ;;
pq)
  P="$R/experiments/round50_twfam_pq.py"
  python3 "$P" homology
  for t in m344 m504 w658; do python3 "$P" chainfsm "$t" | tail -1; done
  for t in m344 m504 w658; do python3 "$P" chainfsm0 "$t" | tail -1; done
  for t in m344 m504 w658; do for p in 5 7; do python3 "$P" slice0zero "$t" "$p"; done; done
  python3 "$P" slice0words m344 5 7 100 50 'y,X;Y,x'
  python3 "$P" slice0words m504 7 4 10 51 all
  python3 "$P" slice0words w658 7 4 10 52 all
  python3 "$P" slice0words w658 5 4 10 53 all
  for t in m344 m504 w658; do python3 "$P" chaincheck "$t" 300 7; done
  python3 "$P" pq m344 5 400 2 | tail -1
  python3 "$P" pq m344 7 300 3 | tail -1
  for t in m504 w658; do for p in 5 7; do python3 "$P" pq "$t" "$p" 150 11 | tail -1; done; done
  for a in 'm344 5 4' 'm344 7 3' 'm504 5 3' 'w658 5 3' 'w658 7 3'; do python3 "$P" typeII $a | tail -1; done
  python3 "$P" tail m344 5 | tail -1
  python3 "$P" tail w658 7 | tail -1
  ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH
  (cd "$R/lean" && nice -n 5 lake env lean ACResearch/Round50/TwFamPQ.lean)
  ;;
*) echo "unknown stage $STAGE"; exit 1 ;;
esac
