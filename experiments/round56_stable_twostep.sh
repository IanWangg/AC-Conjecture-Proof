#!/bin/bash
# Round 56 `stable` (research/round-56-stable.md, section 4): the tw-2 classes two moves away from a class list through
# one intermediate twist MID (tw 2 -> MID -> 2), with the A5 Gamma-types of what is reached (Gamma changes only
# through such steps, Corollary 2.2).
#   bash round56_stable_twostep.sh IN.lt PREFIX MID S        (S = scratch with bin/nbr56, bin/epi56)
set -eu
IN=$1; P=$2; MID=$3; S=$4
E=$(cd "$(dirname "$0")" && pwd)
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
lim "$S/bin/nbr56 $IN --twmax $MID > ${P}_n1.nbr"
awk -v m=$MID '$3==m' ${P}_n1.nbr | cut -d' ' -f3- | sort -u > ${P}_mid.lt
echo "first step: $(awk '{print $2, "tw="$3}' ${P}_n1.nbr | sort | uniq -c | tr -s ' ' | tr '\n' ';')"
echo "distinct tw-$MID classes: $(wc -l < ${P}_mid.lt)"
lim "$S/bin/nbr56 ${P}_mid.lt --twmax 2 > ${P}_n2.nbr"
echo "second step (to tw <= 2): $(awk '{print $2, "tw="$3}' ${P}_n2.nbr | sort | uniq -c | tr -s ' ' | tr '\n' ';')"
awk '$3<=2' ${P}_n2.nbr | cut -d' ' -f3- | sort -u > ${P}_t2.lt
echo "distinct tw <= 2 classes reached: $(wc -l < ${P}_t2.lt) (by tw: $(awk '{print $1}' ${P}_t2.lt | sort | uniq -c | tr -s ' ' | tr '\n' ';'))"
awk '$1==2' ${P}_t2.lt > ${P}_t2only.lt
lim "python3 -I -B $E/round56_stable_gamma.py ${P}_t2only.lt --out ${P}_t2.pres"
lim "$S/bin/epi56 ${P}_t2.pres A5 > ${P}_t2.A5"
echo "A5 types of the tw-2 classes reached (|Hom|, epis, epis/Aut):"
awk '{print $6, $7, $8}' ${P}_t2.A5 | sort | uniq -c | sort -rn
