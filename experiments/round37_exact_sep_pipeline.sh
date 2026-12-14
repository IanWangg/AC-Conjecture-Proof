#!/bin/bash
# Round 37, track exact: FAMOPEN cases of a round37_exact_open run -> certificate lines (research/round-37-exact.md §3).
# Run in a working directory WD (default .) that contains the binaries ./sepsearch (gcc -O2 -o sepsearch experiments/round36_coord_sepsearch.c) and
# ./lowindex (g++ -O2 -o lowindex experiments/round33_bridge4_lowindex.cpp) and a subdirectory sep/; output sep/TAG.cert (prepend a header).
# usage: sep_pipeline.sh TAG RUNOUT [PREV...]   (FAMOPEN cases of a round37_exact_open run -> sep/TAG.cert)
E=$(cd "$(dirname "$0")" && pwd)   # the experiments directory (computed before changing to WD)
cd "${WD:-.}"
TAG=$1; RUN=$2; shift 2; PREV="$*"
python3 $E/round37_exact_sep.py cases $TAG $RUN > sep/$TAG.cases
if [ -n "$PREV" ]; then python3 $E/round37_exact_sep.py reuse sep/$TAG.cases --prev $PREV > sep/$TAG.reuse; else python3 $E/round37_exact_sep.py reuse sep/$TAG.cases > sep/$TAG.reuse; fi
head -1 sep/$TAG.cases; tail -1 sep/$TAG.reuse
awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/$TAG.reuse > sep/$TAG.new
GR="P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43"
nice -n 10 bash -c "ulimit -v 3000000; timeout 3000 ./sepsearch $GR < sep/$TAG.new > sep/$TAG.sepout 2> sep/$TAG.seperr"
echo "sepsearch: $(grep -c SEPARATED sep/$TAG.sepout) separated, $(grep -c NOTFOUND sep/$TAG.sepout) not found"
grep NOTFOUND sep/$TAG.sepout | awk '{print $1}' > sep/$TAG.nf
grep -F -w -f sep/$TAG.nf sep/$TAG.reuse | awk '$1=="NEW"' > sep/$TAG.nosep1
awk '{print $3}' sep/$TAG.nosep1 | sort -u > sep/${TAG}_nosep_cls.txt
if [ -s sep/${TAG}_nosep_cls.txt ]; then
  nice -n 10 bash -c "ulimit -v 3000000; timeout 900 ./lowindex 8 < sep/${TAG}_nosep_cls.txt > sep/${TAG}_nosep.lis"
  python3 $E/round37_exact_sep.py perm sep/$TAG.nosep1 sep/${TAG}_nosep.lis > sep/$TAG.perm
else : > sep/$TAG.perm; fi
echo "perm: $(grep -c '^PERM' sep/$TAG.perm) PERM, $(grep -c '^NOSEP' sep/$TAG.perm) NOSEP"
python3 $E/round37_exact_sep.py assemble sep/$TAG.reuse sep/$TAG.sepout sep/$TAG.perm > sep/$TAG.cert
head -1 sep/$TAG.cert
