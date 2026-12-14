#!/bin/bash
# Round 39 `stable`: residual-energy anneals (research/round-39-stable.md, section 2).
# Usage: bash round39_stable_runs.sh RESID_BINARY DIR PART [SECONDS]
#   DIR holds the slot files (b3.txt, small.txt, spines.txt, r107s.txt, e562.txt) and the start files *_start.lt
#   (made with round39_stable_pick.py pick from the residual files of the complete components).
#   Energy E = resid + mu*tw + lam*max(0, V - V0); moves T, N, L~ and inverses; every class with tw <= 4 is dumped
#   with its residual to DIR/runs39/<run>_dump.txt, residual-0 classes to DIR/runs39/<run>_zero.lt.
# Run the whole script under  nice -n 10 bash -c 'ulimit -v 3000000; ...'.
X=$1; D=$2; PART=$3; T=${4:-300}
OUT=$D/runs39; mkdir -p $OUT
run() { name=$1; shift; echo "== $name: $*"; $X anneal "$@" --dump $OUT/${name}_dump.txt --zero $OUT/${name}_zero.lt \
          --report 60 > $OUT/${name}.out 2> $OUT/${name}.err; tail -n 12 $OUT/${name}.out; }
M=T,Tinv,N,Ninv,L,Linv
COMMON="--temp 2 --lam 0.5 --dumptw 4 --restart 3000"
case $PART in
  B3)   run b3cal $D/b3.txt Bing 7 $M $COMMON --mu 1.5 --seed 3901 --timelimit $T --twmax 8 --v0 5 --start $D/b3c5_tw6hard_start.lt ;;
  B3F)  run b3flat $D/b3.txt Bing 7 $M $COMMON --mu 0 --seed 3909 --timelimit $T --twmax 8 --twmin 5 --v0 5 --start $D/b3c5_tw6hard_start.lt
        # same-size control: B^3's own class at V = 9..12 (statistics only for V >= 9)
        run b3ctl $D/b3.txt Bing 12 $M $COMMON --mu 2 --seed 3910 --timelimit $T --twmax 8 --v0 12 --vmin 9 ;;
  B3T)  # B^3's class in the high-twist region (mu < 0 favours twist), every all-twisted class (tw = V + 1) dumped
        run b3top $D/b3.txt Bing 8 $M $COMMON --mu -3 --seed 3911 --timelimit $T --twmax 9 --twmin 4 --v0 8 --dumptop 1 \
            --start $D/b3c5_tw6hard_start.lt ;;
  V22S) # regenerate V22's tw = 2 members (Round 37 found 23 with its index-2 score S): energy S (--energy s) with Round 37's
        # parameters and seed (round37_stable_runs.sh v22_ann18: temp 1, lam 0.5, mu 0, seed 3701, tw <= 10, cap 18), so the
        # proposal/acceptance sequence is Round 37's, and --maxsteps 355840 is Round 37's step count; the residual is
        # computed only for the dumped classes (--lazy 1: every class with tw <= 2, with its residual)
        run v22s $D/small.txt V22small 18 $M --temp 1 --lam 0.5 --mu 0 --energy s --lazy 1 --maxsteps 355840 --dumptw 2 \
            --seed 3701 --timelimit $T --twmax 10 ;;
  V22T2) # residual walk from the regenerated tw = 2 members
        run v22tw2 $D/small.txt V22small 18 $M $COMMON --mu 2 --seed 3913 --timelimit $T --twmax 6 --v0 15 --start $D/v22tw2_start.lt ;;
  V22)  run v22 $D/small.txt V22small 18 $M $COMMON --mu 2 --seed 3902 --timelimit $T --twmax 8 --v0 15 --start $D/v22_start.lt ;;
  V22L) run v22low $D/small.txt V22small 18 $M $COMMON --mu 4 --seed 3903 --timelimit $T --twmax 5 --v0 15 --start $D/v22_start.lt ;;
  C4)   run c4 $D/spines.txt C4 13 $M $COMMON --mu 2 --seed 3904 --timelimit $T --twmax 8 --v0 10 --start $D/c4_start.lt ;;
  R107) run r107 $D/r107s.txt R107small 15 $M $COMMON --mu 2 --seed 3905 --timelimit $T --twmax 8 --v0 12 --start $D/r107_start.lt ;;
  R137) run r137 $D/small.txt R137small 14 $M $COMMON --mu 2 --seed 3906 --timelimit $T --twmax 8 --v0 11 --start $D/r137_start.lt ;;
  U18A) run u18a $D/small.txt U18asmall 15 $M $COMMON --mu 2 --seed 3907 --timelimit $T --twmax 8 --v0 12 --start $D/u18a_start.lt ;;
  E562) run e562 $D/e562.txt E562small 25 $M $COMMON --mu 2 --seed 3908 --timelimit $T --twmax 10 --v0 22 --start $D/e562_start.lt ;;
esac
