#!/bin/bash
# Round 47, track en (research/round-47-en.md, section 3): the torus-ball closure Cl+(n, 0) and the slice-seeded closure Cl^K(n, 0)
# for n beyond Round 46's range.  Seeds: Round 40 base seed lines (BASE file, or "-" for none: Round 46 found the identical class
# set without them at n = 12) + the two base torus balls B1(n), B0(n) at cap L (experiments/round46_en_tballseeds.py); Cl^K adds the
# exact f0 slice words outside B0(n) (experiments/round47_en_missing.py, from the dump of experiments/round47_en_f0slice.cpp) in
# frame I.  Both closures are the Round 40 undirected closure (experiments/round40_en_run.sh, same flags as Round 46).
# usage: SC=<work dir with open40, bball, f0slice> bash experiments/round47_en_clk.sh n BASE
#   writes $SC/tb/runs (Cl+) and $SC/sl$n/runs (Cl^K); every closure runs under nice -n 10 and ulimit -v 3000000.
SC=${SC:?set SC}; EXP=/home/user/ac-conjecture-proof/experiments
n=$1; BASE=$2; L=$((2*n+22))
cd $SC; mkdir -p tb/runs f0 sl$n/runs; ln -sf ../open40 tb/open40; ln -sf ../open40 sl$n/open40
[ -s f0/all_n${n}_C$L.txt ] || ./f0slice $n $L f0/all_n${n}_C$L.txt > f0/log_n$n.txt
python3 -B $EXP/round47_en_missing.py $n f0/all_n${n}_C$L.txt f0/slice_n${n}_C$L.txt ./bball
python3 -B $EXP/round46_en_tballseeds.py $n $L 0 $BASE tb/runs/en${n}_s12.seeds ./bball
s=$(date +%s)
nice -n 10 bash -c "ulimit -v 3000000; WD=$SC/tb bash $EXP/round40_en_run.sh $EXP $n und"
echo "n=$n Cl+ closure $(( $(date +%s) - s ))s"
grep -E "^# nodes|T\(2,P\) end states|family test \(cap|^EXIT" tb/runs/run_en${n}_und.txt | cut -c1-300
SC=$SC bash $EXP/round46_en_slclose.sh $n
