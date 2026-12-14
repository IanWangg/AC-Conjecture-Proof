#!/bin/bash
# Round 38, track census: C1 screen of G2(11) (7-dim, GF(11)), experiments/round38_census_mscan.c, mode walk.
# Input ms_G2_11.txt of experiments/round38_census_exportG2.g (the six powers x, ..., x^6 of one element of order 7 as
# representatives: they cover every class of elements of order 7).
# Usage: nice -n 10 bash -c 'ulimit -v 3000000; bash REPO/experiments/round38_census_screen4.sh' > screen4.txt
set -e
echo "== G2(11) (7-dim over GF(11), random walk)"
./mscan ms_G2_11.txt 3 11 4 walk 30000000 31
