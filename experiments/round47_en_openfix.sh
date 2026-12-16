#!/bin/bash
# Round 47, track en (research/round-47-en.md, section 3.2): build the Round 40 closure engine with one fix and rerun Cl+(n, 0).
# Bug: torus_exact_family() stores the start word of an exact torus family with pack_w(), which packs 2 bits per letter into
# 128 bits (at most 60 letters); a re-entry start word nu(W) is usually much longer (e.g. 293 letters at n = 14), the shifts wrap,
# and the unpacked "family word" is a different word.  That word is then processed as a state of the family and can spawn a
# node.  Fix: keep the start word only when it has at most 60 letters (a longer start word is longer than every partner bound,
# so nothing is lost; its state was already recorded by the parent node).
# usage: SC=<work dir> bash experiments/round47_en_openfix.sh n SEEDFILE      (writes $SC/fix$n/runs)
SC=${SC:?set SC}; EXP=/home/user/ac-conjecture-proof/experiments
n=$1; SEEDS=$2
mkdir -p $SC/fix$n/runs && cd $SC/fix$n
if [ ! -x ../open40fix ]; then
  sed 's|^  out.push_back(pack_w(canon_cyc(s)));$|  if (s.size() <= 60) out.push_back(pack_w(canon_cyc(s)));   // Round 47 en: pack_w holds <= 60 letters|' \
    $EXP/round40_en_open.cpp > ../open40fix.cpp
  grep -c "Round 47 en: pack_w" ../open40fix.cpp
  g++ -O2 -march=native -std=c++17 -o ../open40fix ../open40fix.cpp
fi
ln -sf ../open40fix open40
cp $SEEDS runs/en${n}_s12.seeds
nice -n 10 bash -c "ulimit -v 3000000; WD=$SC/fix$n bash $EXP/round40_en_run.sh $EXP $n und"
grep -E "^# exact torus famil|^# nodes|T\(2,P\) end states|family test \(cap|^EXIT" runs/run_en${n}_und.txt | cut -c1-260
