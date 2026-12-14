#!/bin/bash
# Round 38 `stable`: low-twist anneals with the index-3 score (research/round-38-stable.md, section 2).
# Usage: bash round38_stable_runs.sh LOW_BINARY INPUT_DIR OUT_DIR PART [SECONDS]
#   INPUT_DIR holds the slot files (small.txt, e562.txt, spines.txt, r107s.txt) and the start files *.lt
#   (low-twist members dumped with round35_stable_mm search ... --dumptw).
#   Energy E = S2 + S3 + mu*tw + lam*max(0, V - V0) (round38_stable_low.cpp); every class with S2 = S3 = 0 goes
#   through the full battery; flagged classes -> OUT/<run>_flag.lt, low-twist classes -> OUT/<run>_dump.lt.
# Run the whole script under  nice -n 10 bash -c 'ulimit -v 3000000; ...'.
X=$1; IN=$2; OUT=$3; PART=$4; T=${5:-600}
mkdir -p $OUT
run() { name=$1; shift; echo "== $name: $*"; $X "$@" --flag $OUT/${name}_flag.lt --cert $OUT/${name}_cert.txt \
          --dump $OUT/${name}_dump.lt > $OUT/${name}.out 2> $OUT/${name}.err; tail -n 7 $OUT/${name}.out; }
COMMON="--temp 2.5 --lam 0.5 --twmax 6 --s3max 6 --dumptw 4 --p3 2,3,5,7,11 --scorep 3,5,7"
if [ "$PART" = V22 ]; then
  # from V22's reduced spine (V0 = 13, tw = 7) and from its tw = 3 members at cap 15 (round robin restarts)
  run v22_spine anneal $IN/small.txt V22small 18 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3801 --timelimit $T --twmax 8 --v0 13
  run v22_tw3 anneal $IN/small.txt V22small 18 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3802 --timelimit $T \
      --start $IN/v22c15_tw3.lt --restart 2000 --v0 15
fi
if [ "$PART" = E562 ]; then
  if [ -f $IN/e562c22_tw4.lt ]; then
    run e562_tw4 anneal $IN/e562.txt E562small 24 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3803 --timelimit $T \
        --start $IN/e562c22_tw4.lt --restart 2000 --v0 22
  else   # (Round 38 run: no tw = 4 dump; from the reduced spine, V0 = 20, twist allowed up to 12)
    run e562_spine anneal $IN/e562.txt E562small 24 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3803 --timelimit $T \
        --twmax 12 --v0 20
  fi
fi
if [ "$PART" = OTHERS ]; then
  run c4_tw2 anneal $IN/spines.txt C4 13 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3804 --timelimit $T \
      --start $IN/c4c10_tw2.lt --restart 2000 --v0 10
  run r107_tw2 anneal $IN/r107s.txt R107small 15 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3805 --timelimit $T \
      --start $IN/r107c12_tw2.lt --restart 2000 --v0 12 --s5max 3   # S2 + S3 is blind on R107's tw = 2 classes
  run r137_tw2 anneal $IN/small.txt R137small 14 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3806 --timelimit $T \
      --start $IN/r137c11_tw2.lt --restart 2000 --v0 11 --s5max 3
  run u18a_tw3 anneal $IN/small.txt U18asmall 15 T,Tinv,N,Ninv,L,Linv $COMMON --mu 1.5 --seed 3807 --timelimit $T \
      --start $IN/u18ac12_tw3.lt --restart 2000 --v0 12
fi
