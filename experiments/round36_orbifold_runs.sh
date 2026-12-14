#!/bin/bash
# Round 36 `orbifold`: the orbifold criterion in pruned BFS searches and anneals on the candidate components.
# Usage: bash round36_orbifold_runs.sh ORBMM_BINARY INPUT_DIR OUT_DIR
# INPUT_DIR holds spines.txt (C4), r107s.txt (R107small), small.txt (R137small, U18asmall, V20asmall, V20bsmall,
# V20csmall, V22small, F8small) and e562.txt (E562small), as in round-35-stable section 6.
# Every class with tw <= 4 met is tested (S3, D5, S4, A5 cascade); passes go to OUT_DIR/*_pass.lt.
B=$1; I=$2; O=$3
run() {  # name file poly cap maxtw secs
  echo "== $1 $(date +%T)"
  nice -n 10 bash -c "ulimit -v 3000000; $B orbsearch $I/$2 $3 $4 T,Tinv,N,Ninv --maxtw $5 --orbtw 4 --timelimit $6 --maxstates 6000000 --out $O/$1_pass.lt" > $O/$1.out 2> $O/$1.err
  tail -4 $O/$1.out
}
ann() {  # name file poly cap temp lam seed secs
  echo "== $1 $(date +%T)"
  nice -n 10 bash -c "ulimit -v 3000000; $B orbanneal $I/$2 $3 $4 T,Tinv,N,Ninv,L,Linv --temp $5 --lam $6 --seed $7 --orbtw 4 --timelimit $8 --out $O/$1_pass.lt" > $O/$1.out 2> $O/$1.err
  tail -4 $O/$1.out
}
run c4_c12_t5      spines.txt C4        12 5 420
run r107_c13_t5    r107s.txt  R107small 13 5 300
run r137_c12_t5    small.txt  R137small 12 5 240
run u18a_c13_t5    small.txt  U18asmall 13 5 240
run v20c_c14_t5    small.txt  V20csmall 14 5 240
run v22_c16_t5     small.txt  V22small  16 5 240
run v20a_c15_t5    small.txt  V20asmall 15 5 180
run v20b_c16_t5    small.txt  V20bsmall 16 5 180
run f8_c18_t5      small.txt  F8small   18 5 180
run e562_c22_t5    e562.txt   E562small 22 5 180
ann c4_ann13       spines.txt C4        13 0.8 0.5 361 150
ann r107_ann14     r107s.txt  R107small 14 0.8 0.5 362 150
ann r137_ann13     small.txt  R137small 13 0.8 0.5 363 150
ann v20c_ann14     small.txt  V20csmall 14 0.8 0.5 364 120
ann e562_ann24     e562.txt   E562small 24 0.8 0.5 365 120
echo "== done $(date +%T)"
