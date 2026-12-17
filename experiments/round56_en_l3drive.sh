#!/bin/bash
# Round 56 en (research/round-56-en.md §2): level-1 + level-3 (twisted Fox components) for the final survivors of a
# segment: for every line "W s t1 t2 ..." of FINALIN, GAP's GQuotients onto the target list with composition factors of
# the permutation modules over GF(2, 3, 5, 7) (round56_en_epimods.g), then round56_en_twfox.py on all candidates plus the
# control t = s.  usage: round56_en_l3drive.sh FINALIN PREFIX   (outputs in $EN56/l3/PREFIX_*)
E=${EN56:-/tmp/claude-0/s/481689775154/scratchpad/en56}
EXP=/home/user/ac-conjecture-proof/experiments
FIN=$1; P=$2; mkdir -p $E/l3; cd $E/l3 || exit 1
i=0
while read -r W s rest; do
  i=$((i+1)); tag=${P}_$(printf %03d $i); [ -f $tag.done ] && continue
  ts=$(echo $rest | tr ' ' '\n' | awk '{printf "%s\"%s\"", (NR>1?", ":""), $1}')
  cat > $tag.g <<GAPEOF
TMAX := 5;; PMAX := 150;;
Read("$EXP/round56_en_epimods.g");
grp := [ ["A7", AlternatingGroup(7)], ["S7", SymmetricGroup(7)], ["A8", AlternatingGroup(8)], ["S8", SymmetricGroup(8)],
  ["PSL(2,11)", PSL(2,11)], ["PSL(2,13)", PSL(2,13)], ["PSL(2,17)", PSL(2,17)], ["PSL(2,19)", PSL(2,19)],
  ["PSL(2,23)", PSL(2,23)], ["PSL(2,25)", PSL(2,25)], ["PSL(2,27)", PSL(2,27)], ["PSL(2,29)", PSL(2,29)], ["PSL(2,31)", PSL(2,31)],
  ["PSL(3,3)", PSL(3,3)], ["PSU(3,3)", P(PSU(3,3))], ["M11", MathieuGroup(11)] ];
EpiMods(["$W"], "$s", [$ts], grp, [2,3,5,7], 25, "$tag.epi");
QUIT;
GAPEOF
  nice -n 10 bash -c "ulimit -v 3000000; timeout 600 gap -q -o 2500m $tag.g < /dev/null" > $tag.gaplog 2>&1
  [ -f $tag.epi ] && nice -n 10 bash -c "ulimit -v 3000000; timeout 900 python3 $EXP/round56_en_twfox.py $W $s $(echo $rest | tr ' ' ','),$s $tag.epi $tag.cert --maxbase 60000" > $tag.log 2>&1
  echo "$tag $W $s $rest" >> ${P}_cases.txt
  touch $tag.done
done < $FIN
echo "L3DONE $P $(date)"
