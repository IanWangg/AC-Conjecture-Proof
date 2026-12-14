#!/bin/bash
# Round 38, track census: randomized matrix screens of C1, third batch (PSL(4,23), PSp(4,43), Ly extended),
# experiments/round38_census_mscan.c; inputs from experiments/round38_census_export3.g (ms_SL4_23.txt, ms_Sp4_43.txt)
# and experiments/round38_census_export.g (ms_Ly.txt).
# Usage (scratch directory with mscan and the inputs):
#   nice -n 10 bash -c 'ulimit -v 3000000; bash REPO/experiments/round38_census_screen3.sh' > screen3.txt
set -e
echo "== PSL(4,23) (SL(4,23) projective, uniform GL-conjugates)"
./mscan ms_SL4_23.txt 3 11 4 gl 50000000 11
echo "== PSp(4,43) (Sp(4,43) projective, random walk)"
./mscan ms_Sp4_43.txt 3 11 4 walk 20000000 12
echo "== Ly (111-dim, GF(5)), second run, new seed"
./mscan ms_Ly.txt 3 11 4 fast 40000000 13
