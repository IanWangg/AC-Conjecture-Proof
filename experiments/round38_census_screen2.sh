#!/bin/bash
# Round 38, track census: randomized matrix screens of C1, second batch (Ly, J4), experiments/round38_census_mscan.c.
# Usage (scratch directory with mscan and ms_Ly.txt, ms_J4.txt from experiments/round38_census_export.g):
#   nice -n 10 bash -c 'ulimit -v 3000000; bash REPO/experiments/round38_census_screen2.sh' > screen2.txt
set -e
echo "== Ly (111-dim, GF(5))"
./mscan ms_Ly.txt 3 11 4 fast 6000000 6
echo "== J4 (112-dim, GF(2))"
./mscan ms_J4.txt 3 11 4 fast 4000000 7
