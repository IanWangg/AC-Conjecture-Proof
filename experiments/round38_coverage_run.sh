#!/bin/bash
# Round 38, track coverage: F3 bwl 21 closure with the Round 37 flags and seeds (f3_A_c28 / f3_B_c30), L 26, undirected frozen
# search (--symbfs); extra flags are appended (e.g. --c16exact).  Run in a working directory WD (default .) that contains the seeds/
# directory of Round 37 and a runs/ directory.  Output runs/TAG.{out,err,sig,infstab,cls}.
# usage: round38_coverage_run.sh OPEN TAG [extra flags...]     (OPEN = binary built from experiments/round38_coverage_open.cpp)
cd "${WD:-.}"
OPEN=$1; TAG=$2; shift 2
nice -n 10 bash -c "ulimit -v 3000000; timeout 5400 $OPEN --symbfs $* --ref '1,-3,0,-1;-1,0,-1,1;-1,0,0,-1' --wl 16 --bwl 21 --L 26 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --twl 40 --famtest 30 100000 --famtestmax 20000 --famshow 100000 --hubshow 100000 --maxnodes 3000000 --infstab runs/$TAG.infstab --sig runs/$TAG.sig --dumpclasses runs/$TAG.cls seeds/f3_A_c28.seeds seeds/f3_B_c30.seeds" > runs/$TAG.out 2> runs/$TAG.err
echo EXIT $? >> runs/$TAG.out
