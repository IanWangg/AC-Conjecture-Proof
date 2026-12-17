#!/bin/bash
# Round 57, track thick: the commands behind research/round-57-thick.md (run in this order; W = scratch directory).
# Heavy jobs: nice -n 10, ulimit -v 3000000, one at a time.  Paths of Rounds 53-56 scratch files are given as they
# were on the machine of this round (thick53..thick56 = the earlier rounds' scratch directories, read only).
set -e
R=/home/user/ac-conjecture-proof
E=$R/experiments; RS=$R/results; C=$R/certificates; L=$R/lean
W=/tmp/claude-0/s/481689775154/scratchpad/thick57; P=/tmp/claude-0/s/481689775154/scratchpad
B=$W/bin; mkdir -p $B $W/val $W/hot $W/m34 $W/lean
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

# ---------------------------------------------------------------- section 4: the engine and its validation
g++ -O2 -std=c++17 -o $B/dm52 $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/dm57 $E/round57_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq $E/round48_thick_pslq.cpp
cd $W/val
TIMEFORMAT='%R s real, %U s user'
time heavy $B/dm52 --dmenum 23 23 t_dm52 > t_dm52.out 2> t_dm52.err      # 109.6 s real, 65.7 s user
time heavy $B/dm57 --dmenum 23 23 t_dm57 > t_dm57.out 2> t_dm57.err      #  37.7 s real, 32.7 s user
for x in dm.tsv dmorb.tsv; do cmp t_dm52.$x t_dm57.$x; done              # identical
diff <(sed 1d t_dm52.dmsum.txt) <(sed 1d t_dm57.dmsum.txt)                # identical apart from the timing line
# m = 25: dm52 (a25) against an intermediate build of round57_thick_dm.cpp that had the balanced-weights change only
#   (before the trace fast path was added; not kept): dm.tsv and dmorb.tsv identical (2,348 DM diagrams), 149.9 s vs 120.7 s
# DM57_ORIGINAL=1 $B/dm57 ... runs the original weight recursion and trace loop.

# ---------------------------------------------------------------- section 1.3: the HOT wave of D2 for the DM diagrams of S^3
cd $W/hot
cat $P/thick54/q3/s3all.list $P/thick54/q3/esc.list $P/thick54/q3/esc31.list $P/thick56/s2a/s3long.list $P/thick56/s2a/s3_33L2.list > s3dm104.list
awk -F'\t' '$4=="DUALMIN"' s3dm104.list > s3dm104.dm.list                 # 104 DM diagrams (dmverify: DM 104)
python3 -I -B $E/round57_thick_triv.py --dm $RS/round56_thick_m33_L33abc.dm.tsv.gz m33s3.list   # 26 DM readings with trivial group
python3 -I -B $E/round57_thick_hotd2.py --fast < s3dm104.list > s3dm104f.hot                     # 302 pairs, all WAVE
python3 -I -B $E/round57_thick_hotd2.py --fast < m33s3.list > m33s3f.hot                         # 78 pairs, all WAVE
python3 -I -B $E/round57_thick_hotd2.py < s3dm104.list > s3dm104.hot     # without --fast: dmverify DM check + minimality of R(D2'), R*(D2')
# (results/round57_thick_hotd2_s3.tsv.gz = s3dm104f.hot + m33s3f.hot; results/round57_thick_s3dm.list.gz = the 130 input lines)

# ---------------------------------------------------------------- section 1.5: m = 33 S^3 census
python3 -I -B $E/round57_thick_triv.py --keys < <(zcat $RS/round56_thick_m33_L33abc.dmorb.tsv.gz | grep -v '^#' | cut -f1) > m33keys.triv   # 21
cut -f2 m33s3.list > extra.keys     # the 26 readings; the 5 that are not first_triple of an S^3 orbit:
heavy timeout 120 $B/dm57 --orbit --maxstates 2000 --timelimit 5 < extra5.keys > extra5.orbit                         # 3 of the 21 orbits

# ---------------------------------------------------------------- section 1.4: Criterion H_k on the D_FAIL diagrams of m = 31-33
for p in "L31 $P/thick53/dm/L31.cand" "L32 $P/thick54/dm/L32.cand" "L33a $P/thick55/m33/L33.cand" "L33b $P/thick55/m33/L33ab.new" "L33n $P/thick56/m33/L33abc.new"; do
  set -- $p
  heavy python3 -I -B $E/round57_thick_hotd2.py --fast < $2.list > $1.hot
  python3 -I -B $E/round57_thick_hkorbit.py $2.dtest $1.hot $1.hkorb
done
# L33a/L33b/L33n use the dtest files L33.cand.dtest, L33ab.new.dtest, L33abc.new.dtest (same prefixes as the lists)

# ---------------------------------------------------------------- section 2: m = 34
cd $W/m34
heavy $B/dm57 --dmenum 34 34 L34s1 --timelimit 4800 > L34s1.out 2> L34s1.err
bash $E/round57_thick_m34chain.sh      # filter, triv, dtest (part), pslq <= 113 on all CAND, open orbits: dtest, H_k, pslsearch, scan2

# ---------------------------------------------------------------- section 3: Lean (keys in certificates/round57_thick_leankeys.tsv)
cd $W/lean
K=$C/round57_thick_leankeys.tsv
for f in $(grep -v '^#' $K | cut -f1 | uniq); do awk -F'\t' -v f=$f '$1==f{print $3}' $K > $f.keys; done
d2728="Certificates: certificates/round51_thick_nontrivial_m27_28.json, D_FAIL orbits of m = 27, 28 (Round 51)"
d2930="Certificates: certificates/round52_thick_nontrivial_m29_30.json, D_FAIL orbits of m = 29, 30 (Round 52)"
d31="Certificates: certificates/round53_thick_nontrivial_m31.json, D_FAIL orbits of m = 31 (Round 53)"
for s in a b c d e f g; do python3 -I -B $E/round57_thick_leanmob.py $C/round51_thick_nontrivial_m27_28.json ThickMob28$s.keys ThickMob28$s "$d2728" > $L/ACResearch/Round57/ThickMob28$s.lean; done
for s in a b c d e f g h i j k l; do python3 -I -B $E/round57_thick_leanmob.py $C/round52_thick_nontrivial_m29_30.json ThickMob30$s.keys ThickMob30$s "$d2930" > $L/ACResearch/Round57/ThickMob30$s.lean; done
for s in a b c d e f g h i j k; do python3 -I -B $E/round57_thick_leanmob.py $C/round53_thick_nontrivial_m31.json ThickMob31$s.keys ThickMob31$s "$d31" > $L/ACResearch/Round57/ThickMob31$s.lean; done
python3 -I -B $E/round57_thick_leanmob.py $C/round53_thick_nontrivial_open13.json ThickMobO13.keys ThickMobO13 "Certificates: certificates/round53_thick_nontrivial_open13.json, the 13 D_FAIL orbits of m = 29, 30 certified in Round 53" > $L/ACResearch/Round57/ThickMobO13.lean
python3 -I -B $E/round57_thick_leanmob.py $C/round54_thick_nontrivial_m31tight.json ThickMob31T.keys ThickMob31T "Certificates: certificates/round54_thick_nontrivial_m31tight.json, the 33 tight D_FAIL orbits of m = 31 (Round 54)" > $L/ACResearch/Round57/ThickMob31T.lean
python3 -I -B $E/round57_thick_leangen.py $C/round51_thick_nontrivial_m27_28.json ThickPerm28 ThickPerm28.keys "D_FAIL orbits of m = 27, 28 (Round 51) whose certificate is not a prime-field PSL(2, p) Moebius certificate." > $L/ACResearch/Round57/ThickPerm28.lean
python3 -I -B $E/round57_thick_leangen.py $C/round52_thick_nontrivial_m29_30.json ThickPerm30 ThickPerm30.keys "D_FAIL orbits of m = 29, 30 (Round 52) whose certificate is not a prime-field PSL(2, p) Moebius certificate." > $L/ACResearch/Round57/ThickPerm30.lean
# compile, one file at a time (summary: name, rc, time, #print axioms lines, lines with exactly [propext, Classical.choice, Quot.sound], errors)
export PATH=$HOME/.elan/bin:$PATH
cd $L
for nm in ThickPerm28 ThickPerm30 ThickMob28{a..g} ThickMob30{a..l} ThickMob31{a..k} ThickMobO13 ThickMob31T; do
  nice -n 5 lake env lean ACResearch/Round57/$nm.lean > $W/lean/$nm.log 2>&1; echo "$nm rc=$?"
done
