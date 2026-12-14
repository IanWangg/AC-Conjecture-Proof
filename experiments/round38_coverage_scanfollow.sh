#!/bin/bash
# Round 38, track coverage: follow-up of a cap scan (research/round-38-coverage.md §3.4).  The components (W, s) of the DIFFERENT lines of a
# `--symbfs --famballs2` scan output are reprocessed under the closure's L = 26 rule with undirected balls of cap CAP and closed under the
# closure's rules (experiments/round37_exact_coverage_iterate.py); the FAMOPEN cases of the first round are collected, matched against
# earlier certificates and the new ones searched (sepsearch); output sep/TAG.cert (format of experiments/round36_coord_sepcheck.py).
# Run in a working directory WD (default .) with ./sepsearch (gcc -O2 -o sepsearch experiments/round36_coord_sepsearch.c), ./lowindex
# (g++ -O2 -o lowindex experiments/round33_bridge4_lowindex.cpp) and sep/, runs/.
# usage: round38_coverage_scanfollow.sh OPEN SIG SCANOUT TAG CAP PREV_CERT...
E=$(cd "$(dirname "$0")" && pwd)
cd "${WD:-.}"
OPEN=$1; SIG=$2; SCAN=$3; TAG=$4; CAP=$5; shift 5; PREV="$*"
REF='1,-3,0,-1;-1,0,-1,1;-1,0,0,-1'
grep DIFFERENT $SCAN | awk '{print $3, $5}' | sort -u > runs/${TAG}_diff.txt
awk 'NR==FNR{d[$1" "$2]=1; next} $1=="C" && (($3" "$4) in d){for(i=1;i<=NF;i++) if($i=="coset") f=$(i+1); print $3","$4","f}' runs/${TAG}_diff.txt $SIG | sort -u > runs/${TAG}.nodes
echo "components with different partner sets: $(wc -l < runs/${TAG}_diff.txt); nodes: $(wc -l < runs/${TAG}.nodes)"
nice -n 10 bash -c "ulimit -v 3000000; timeout 3000 python3 $E/round37_exact_coverage_iterate.py $OPEN $SIG '$REF' 21 26 runs/${TAG}.nodes --symbfs --bfscap $CAP" > runs/${TAG}_iter.txt 2>&1
grep -v '^  NEW' runs/${TAG}_iter.txt; echo "NEW children: $(grep -c '^  NEW' runs/${TAG}_iter.txt)"
nice -n 10 bash -c "ulimit -v 3000000; timeout 3000 $OPEN --ref '$REF' --wl 99 --bwl 21 --L 26 --budget 20000 --budget2 1 --depth 2 --nodes runs/${TAG}.nodes --famtest 30 100000 --famtestmax 20000 --famshow 100000 --sig runs/${TAG}_r1.sig --symbfs --bfscap $CAP" > runs/${TAG}_r1.out 2> runs/${TAG}_r1.err
grep '^# family test' runs/${TAG}_r1.out
python3 $E/round37_exact_sep.py cases $TAG runs/${TAG}_r1.out > sep/$TAG.cases
python3 $E/round37_exact_sep.py reuse sep/$TAG.cases --prev $PREV > sep/$TAG.reuse
tail -1 sep/$TAG.reuse
awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/$TAG.reuse > sep/$TAG.new
GR="P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43"
if [ -s sep/$TAG.new ]; then nice -n 10 bash -c "ulimit -v 3000000; timeout 3000 ./sepsearch $GR < sep/$TAG.new > sep/$TAG.sepout 2> sep/$TAG.seperr"; else : > sep/$TAG.sepout; fi
echo "sepsearch: $(grep -c SEPARATED sep/$TAG.sepout) separated, $(grep -c NOTFOUND sep/$TAG.sepout) not found"
grep NOTFOUND sep/$TAG.sepout | awk '{print $1}' > sep/$TAG.nf
if [ -s sep/$TAG.nf ]; then   # as in experiments/round37_exact_sep_pipeline.sh: permutation representations of low index (./lowindex)
  grep -F -w -f sep/$TAG.nf sep/$TAG.reuse | awk '$1=="NEW"' > sep/$TAG.nosep1
  awk '{print $3}' sep/$TAG.nosep1 | sort -u > sep/${TAG}_nosep_cls.txt
  nice -n 10 bash -c "ulimit -v 3000000; timeout 900 ./lowindex 8 < sep/${TAG}_nosep_cls.txt > sep/${TAG}_nosep.lis"
  python3 $E/round37_exact_sep.py perm sep/$TAG.nosep1 sep/${TAG}_nosep.lis > sep/$TAG.perm
else : > sep/$TAG.perm; fi
echo "perm: $(grep -c '^PERM' sep/$TAG.perm) PERM, $(grep -c '^NOSEP' sep/$TAG.perm) NOSEP"
python3 $E/round37_exact_sep.py assemble sep/$TAG.reuse sep/$TAG.sepout sep/$TAG.perm > sep/$TAG.cert
head -1 sep/$TAG.cert
