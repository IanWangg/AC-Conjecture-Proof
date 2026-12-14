#!/bin/bash
# Round 37 `stable`: run sequence of research/round-37-stable.md Section 2 (higher twist).
# Usage: bash round37_stable_runs.sh EXACT_BINARY INPUT_DIR OUT_DIR PART
#   (Round 37 ran: V22 cap 15 separately (Section 2.1), then PART A's two BFS runs, then PART A2, then PART B.)
#   PART A: V22 and E562 (exhaustive BFS at small caps with exact tests at every tw, anneals and descents on the
#           score S(P) = sum_J sum_p h_J(p), p in {3,5,7,11,13});
#   PART B: the other candidates at the largest exhaustive caps of Rounds 33-35 and time-limited larger caps.
# Each step is a separate process; run the whole script under  nice -n 10 bash -c 'ulimit -v 3000000; ...'.
X=$1; IN=$2; OUT=$3; PART=$4
mkdir -p $OUT
run() { name=$1; shift; echo "== $name: $*"; $X "$@" --flag $OUT/${name}_flag.lt --cert $OUT/${name}_cert.txt \
          > $OUT/${name}.out 2> $OUT/${name}.err; tail -n 6 $OUT/${name}.out; }
SP="--scorep 3,5,7,11,13"
if [ "$PART" = A ]; then
  run e562_c21 bfs $IN/e562.txt E562small 21 T,Tinv,N,Ninv --timelimit 600
  run e562_c22 bfs $IN/e562.txt E562small 22 T,Tinv,N,Ninv --timelimit 600 --testtw 12
fi
if [ "$PART" = A ] || [ "$PART" = A2 ]; then
  run v22_ann18 anneal $IN/small.txt V22small 18 T,Tinv,N,Ninv,L,Linv --temp 1.0 --lam 0.5 --seed 3701 --twmax 10 \
      --timelimit 480 $SP
  run e562_ann25 anneal $IN/e562.txt E562small 25 T,Tinv,N,Ninv,L,Linv --temp 1.0 --lam 0.5 --seed 3702 --twmax 11 \
      --timelimit 480 $SP
  run v22_desc18 descent $IN/small.txt V22small 18 T,Tinv,N,Ninv --twmax 10 --timelimit 360 --maxstates 3000000 $SP
  run e562_desc25 descent $IN/e562.txt E562small 25 T,Tinv,N,Ninv --twmax 11 --timelimit 360 --maxstates 3000000 $SP
fi
if [ "$PART" = B ]; then
  run c4_c10 bfs $IN/spines.txt C4 10 T,Tinv,N,Ninv --timelimit 600
  run r107_c12 bfs $IN/r107s.txt R107small 12 T,Tinv,N,Ninv --timelimit 600
  run r137_c11 bfs $IN/small.txt R137small 11 T,Tinv,N,Ninv --timelimit 600
  run u18a_c12 bfs $IN/small.txt U18asmall 12 T,Tinv,N,Ninv --timelimit 300
  run v20c_c13 bfs $IN/small.txt V20csmall 13 T,Tinv,N,Ninv --timelimit 300
  run f8_c18 bfs $IN/small.txt F8small 18 T,Tinv,N,Ninv --timelimit 180
  run v20a_c15 bfs $IN/small.txt V20asmall 15 T,Tinv,N,Ninv --timelimit 180
  run v20b_c16 bfs $IN/small.txt V20bsmall 16 T,Tinv,N,Ninv --timelimit 180
fi
