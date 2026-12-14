#!/bin/bash
# Round 38, track census: randomized matrix screens of C1 (b,q,d = 3,11,4) with experiments/round38_census_mscan.c.
# Inputs written by experiments/round38_census_export.g (sporadic groups) and round38_census_export2.g (SL(n,p)).
# Usage (from the scratch directory containing mscan and the ms_*.txt inputs):
#   nice -n 10 bash -c 'ulimit -v 3000000; bash REPO/experiments/round38_census_screen1.sh' > screen1.txt
set -e
echo "== controls (census class (4,3,8,5) -> PSL(2,13), parameters 3,13,5)"
./mscan ms_ctl_L2_13_perm.txt 3 13 5 bfs 0 1 | grep -v '^HIT[XYS]'
./mscan ms_ctl_SL2_13.txt 3 13 5 gl 20000 1 | grep -v '^HIT[XYS]'
./mscan ms_ctl_L2_13_permtr.txt 3 13 5 fast 25600 1 | grep -v '^HIT[XYS]'
echo "== PSL(4,11) (SL(4,11), projective, uniform GL-conjugates)"
./mscan ms_SL4_11.txt 3 11 4 gl 30000000 2
echo "== PSL(6,3) (SL(6,3), projective, uniform GL-conjugates)"
./mscan ms_SL6_3.txt 3 11 4 gl 30000000 3
echo "== HN (133-dim, GF(5))"
./mscan ms_HN.txt 3 11 4 fast 2000000 4
echo "== ON (154-dim, GF(3))"
./mscan ms_ON.txt 3 11 4 fast 600000 5
