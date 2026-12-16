#!/bin/bash
# Round 51 `stable` (research/round-51-stable.md): every command behind sections 1-3.
#
#   bash experiments/round51_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  O50 = Round 50's stable scratch (spine files small.txt, e562.txt,
#   r107s.txt, ...; census region files cen/*.all, *.lo, *.hi as written by experiments/round50_stable_runs.sh).
#   STEP: build | f8 | e562 | e562verify | v20 | qfix | r107c12 | degree | mmcheck
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
O50=/tmp/claude-0/s/481689775154/scratchpad/stable50
C=$O50/cen
mkdir -p "$S" "$S/down" "$S/deg"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
extract() {  # extract PATHFILE SPINEFILE NAME: the last block of a path file as a named spine
  python3 -I -c "
L = open('$1').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith('step')][-1]
V = int(L[i].split()[1])
open('$2', 'w').write('$3 %d\n' % V + '\n'.join(L[i + 1:i + 1 + 4 * V]) + '\n')
print(V)"
}

if [ "$STEP" = build ]; then
  for b in "down51 round51_stable_down.cpp" "cdeg51 round51_stable_cdeg.cpp" "qfix51 round51_stable_qfix.cpp" \
           "mm35 round35_stable_mm.cpp" "walk49 round49_stable_walk.cpp" "quot50 round50_stable_quot.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/$1" "$E/$2"
  done
  cp "$O50"/{small.txt,spines.txt,r107s.txt,e562.txt,ak3.txt,b3.txt,ak2.txt} "$S/"
  cp "$O50"/down/{v20a11.txt,v20b13f.txt} "$S/"
  ./down51 selftest r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv 30000
  ./down51 search r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1
  ./down51 search small.txt V22small 15 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --quiet 1 --order V
fi

if [ "$STEP" = f8 ]; then
  # Section 1.2: F8small, cap V0 + 2 = 18, exhaustive
  cd down
  lim "timeout 2800 ../down51 search ../small.txt F8small 18 T,Tinv,N,Ninv,L,Linv --target 15 --tw0 1 --order V --timelimit 2600 --maxstates 22000000 --path F8small_c18.path" > F8small_c18.out 2> F8small_c18.err
fi

if [ "$STEP" = e562 ]; then
  # Section 1.3: E562small cap 22 (order V), then the iterated descent: slack 1, 2, 3 (order V) from each new spine
  cd down
  lim "timeout 2800 ../down51 search ../e562.txt E562small 22 T,Tinv,N,Ninv,L,Linv --target 19 --tw0 1 --order V --timelimit 2600 --maxstates 19000000 --path E562small_c22.path" > E562small_c22.out 2> E562small_c22.err
  V=$(extract E562small_c22.path e562_19.txt E562v19); cur=e562_19.txt; name=E562v19
  while true; do
    found=0
    for sl in 1 2 3; do
      cap=$((V + sl)); tl=600; [ $sl = 2 ] && tl=1500; [ $sl = 3 ] && tl=2400
      lim "timeout $((tl + 200)) ../down51 search $cur $name $cap T,Tinv,N,Ninv,L,Linv --target $((V - 1)) --tw0 1 --order V --timelimit $tl --maxstates 22000000 --path ${name}_c$cap.path" > ${name}_c$cap.out 2> ${name}_c$cap.err
      if grep -q "status=untwisted" ${name}_c$cap.out; then echo "UNTWISTED $name cap $cap"; break 2; fi
      if grep -q "status=target" ${name}_c$cap.out; then
        nV=$((V - 1)); nname=E562v$nV
        extract ${name}_c$cap.path e562_$nV.txt $nname > /dev/null
        cur=e562_$nV.txt; name=$nname; V=$nV; found=1
        break
      fi
    done
    [ $found = 1 ] || break
  done
  echo "final $name $V"
fi

if [ "$STEP" = e562verify ]; then
  # Section 1.3: independent verification of every segment (Round 33 verifier via Round 34's E562 wrapper), the
  # concatenated certificate, its verification, the link to Round 34's path, and the verdicts of the new spines
  cd down
  for p in E562small_c22.path E562v*_c*.path; do
    [ "$(grep -c '^step' "$p")" -gt 1 ] || continue
    lim "timeout 3000 python3 -B $E/round34_e562_pathverify.py $R/results/round34_e562_spine.json $p --cand E562" > ${p%.path}.verify 2>&1
  done
  extract "$R/certificates/round34_e562_stable_path.txt" r34_e562_end.txt R34end > /dev/null
  ../mm35 canon r34_e562_end.txt R34end > a.c; ../mm35 canon ../e562.txt E562small > b.c
  cmp a.c b.c && echo "Round 34's path ends at E562small"
  python3 -B "$R/experiments/round51_stable_concat.py" e562_desc.path E562small_c22.path $(ls -tr E562v*_c*.path)
  lim "timeout 5000 python3 -B $E/round34_e562_pathverify.py $R/results/round34_e562_spine.json e562_desc.path --cand E562" > e562_desc.verify 2>&1
  # the seven new spines as "tw V canonical-code" lines (tw from the search outputs) and their verdicts
  rm -f e562_desc.lt
  for vt in 19:10 18:10 17:6 16:7 15:9 14:5 13:4; do
    v=${vt%:*}; t=${vt#*:}
    ../mm35 canon e562_$v.txt E562v$v | awk -v t=$t -v v=$v '{print t, v, $0}' >> e562_desc.lt
  done
  ../walk49 dtest e562_desc.lt --degn 6
  ../cdeg51 e562_desc.lt --stopfirst 1 --maxleavesn 50000000
fi

if [ "$STEP" = v20 ]; then
  # Section 1.4: V20a11 slack 4 and V20b13 slack 3, order V, 600 s each (not exhaustive)
  cd down
  lim "timeout 800 ../down51 search ../v20a11.txt V20a11 15 T,Tinv,N,Ninv,L,Linv --target 10 --tw0 1 --order V --timelimit 600 --maxstates 22000000 --path V20a11_c15.path" > V20a11_c15.out 2> V20a11_c15.err
  lim "timeout 800 ../down51 search ../v20b13f.txt V20b13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order V --timelimit 600 --maxstates 22000000 --path V20b13_c16.path" > V20b13_c16.out 2> V20b13_c16.err
fi

if [ "$STEP" = qfix ]; then
  # Section 2: Q_A5 / Q_S5 by boundary propagation; validation on Bing's census region (line by line against Round
  # 50's quot50), then R107's, AK3's and C4's tw >= 5 classes, U18asmall's region and E562's new spines;
  # every certificate checked by Round 48's line checker
  cd deg
  awk '$1>=1' $C/Bing_c4.lo > bing_lo.lt
  lim "../qfix51 bing_lo.lt --maxnodes 200000000" > bing_lo.qfix 2> /dev/null
  paste -d'|' <(awk '$1>=1' $C/Bing_c4.lo.q | awk '{print ($5>0?1:0), ($8>0?1:0)}') \
              <(awk '{a=$(NF-2); s=$(NF-1); sub("QA5=","",a); sub("QS5=","",s); print a, s}' bing_lo.qfix) | sort | uniq -c
  lim "../qfix51 $C/R107small_c11.lo --maxnodes 300000000 --cert r107lo.qfix.cert" > r107lo.qfix 2> /dev/null
  lim "../qfix51 $C/R107small_c11.hi --maxnodes 300000000 --cert r107hi.qfix.cert" > r107hi.qfix 2> /dev/null
  for t in AK3_c8.hi C4_c9.hi; do
    lim "timeout 400 ../qfix51 $C/$t --maxnodes 300000000 --cert $t.qfix.cert" > $t.qfix 2> /dev/null
  done
  # U18asmall: both groups until the 600 s limit (197 of 388 classes), then the rest for A5 only
  lim "timeout 600 ../qfix51 $C/U18asmall_c11.all --maxnodes 300000000 --cert U18asmall_c11.qfix.cert" > U18asmall_c11.qfix 2> /dev/null
  sed -n "$(( $(wc -l < U18asmall_c11.qfix) + 1 )),\$p" $C/U18asmall_c11.all > u18a_rest.lt
  lim "timeout 500 ../qfix51 u18a_rest.lt --groups A5 --maxnodes 50000000 --cert u18a_rest_A5.qfix.cert" > u18a_rest_A5.qfix 2> /dev/null
  ../qfix51 ../down/e562_desc.lt --groups A5 --maxnodes 20000000 --cert e562_desc.qfixA5.cert > e562_desc.qfixA5 2> /dev/null
  for f in r107lo.qfix.cert r107hi.qfix.cert AK3_c8.hi.qfix.cert C4_c9.hi.qfix.cert U18asmall_c11.qfix.cert \
           u18a_rest_A5.qfix.cert e562_desc.qfixA5.cert; do
    python3 -B "$E/round48_stable_bcheck.py" $f
    python3 -B "$E/round49_stable_certstat.py" $f
  done
fi

if [ "$STEP" = r107c12 ]; then
  # Section 2.3: the complete V <= 12 component of R107small (all moves, all tw; 26,479 classes), sorted by (V, tw),
  # then Q_A5 for every class (A5 only, 900 s limit)
  cd down
  lim "../down51 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --dumptw 99 --dumpfile R107small_c12.all" > R107small_c12.out
  sort -k2,2n -k1,1n -s R107small_c12.all > ../deg/r107c12.sorted.lt
  cd ../deg
  lim "timeout 900 ../qfix51 r107c12.sorted.lt --groups A5 --maxnodes 20000000 --cert r107c12.qfix.cert" > r107c12.qfix 2> /dev/null
  python3 -B "$E/round48_stable_bcheck.py" r107c12.qfix.cert
  python3 -B "$E/round49_stable_certstat.py" r107c12.qfix.cert
  # the classes outside Q_A5, and three independent checks: Round 50's quot50 (all of Hom(Gamma, S5)), GAP
  # (GQuotients onto A5 / S5 with boundary images), and their certificates (walk49, cdeg51, qfix51 for S5)
  grep -n 'QA5=0\|QA5=?' r107c12.qfix | cut -d: -f1 > noA5.lines
  awk 'NR==FNR {want[$1]=1; next} (FNR in want)' noA5.lines r107c12.sorted.lt > r107c12_noA5.lt
  lim "timeout 900 ../quot50 r107c12_noA5.lt --stop 0 --maxleaves 50000000" > r107c12_noA5.q
  python3 -B "$E/round51_stable_gq.py" r107c12_noA5.lt noA5s.g
  nice -n 10 timeout 400 gap -q -o 2g noA5s.g < /dev/null > noA5s.gap.out
  lim "timeout 300 ../qfix51 r107c12_noA5.lt --groups S5 --maxnodes 300000000 --cert r107c12_noA5_S5.cert" > r107c12_noA5.qfixS5 2> /dev/null
  ../walk49 dtest r107c12_noA5.lt --degn 6 > r107c12_noA5.dtest
  ../cdeg51 r107c12_noA5.lt --stopfirst 1 --maxleavesn 50000000 --cert r107c12_noA5_cdeg.cert > r107c12_noA5.cdeg
  # S5 on the low-tw part: all V <= 11 classes and the V = 12 classes with tw <= 4, sorted by (tw, V), 360 s
  head -2938 r107c12.sorted.lt | sort -k1,1n -k2,2n -s > r107c12_lowS5t.lt
  lim "timeout 360 ../qfix51 r107c12_lowS5t.lt --groups S5 --maxnodes 100000000 --cert r107c12_lowS5t.cert" > r107c12_lowS5t.qfix 2> /dev/null
  for f in r107c12_noA5_S5.cert r107c12_noA5_cdeg.cert r107c12_lowS5t.cert; do
    python3 -B "$E/round48_stable_bcheck.py" $f
    python3 -B "$E/round49_stable_certstat.py" $f
  done
fi

if [ "$STEP" = degree ]; then
  # Section 3: least certificate degree; the two d = 7 classes (GAP and the exhaustive C++ test), and the census
  cd deg
  awk '$(NF-3)=="D7" && $1==2' $C/Bing_c4.all | cut -d' ' -f1-95 > bing_d7_tw2.lt
  TMPDIR=$S/deg python3 -B "$E/round51_stable_degree.py" bing_d7_tw2.lt --nmax 7 --cert bing_d7_tw2.bcert
  ../cdeg51 bing_d7_tw2.lt --maxleavesn 2000000000
  python3 -B "$E/round48_stable_bcheck.py" bing_d7_tw2.bcert
  python3 -B "$E/round49_stable_certstat.py" bing_d7_tw2.bcert
  awk '$1>=1 && $1<=4' $C/Bing_c4.all | awk '$(NF-3)!="SURV"' > bing_nf.all
  ../cdeg51 bing_nf.all --maxleavesn 50000000 --stopfirst 1 > bing_nf.cdeg
  ../cdeg51 $C/Bing_c4.open5.lt --maxleavesn 50000000 --stopfirst 1
  awk '$1>=5' $C/Bing_c4.all | cut -d' ' -f1-95 > bing_hi.lt
  ../cdeg51 bing_hi.lt --maxleavesn 50000000 --stopfirst 1 > bing_hi.cdeg
  for t in R107small_c11 AK3_c8 C4_c9 U18asmall_c11; do
    awk '{out=""; for(i=1;i<=NF;i++){ if ($i ~ /^[0-9]+$/) out=out (i>1?" ":"") $i; else break}; print out}' $C/$t.all > $t.all.lt
    ../cdeg51 $t.all.lt --stopfirst 1 --maxleavesn 50000000 > $t.all.cdeg
    awk '{print $(NF-1)}' $t.all.cdeg | sort | uniq -c
  done
fi

if [ "$STEP" = mmcheck ]; then
  # Section 1.5: second check of the F8 count with mm35's own (string) store, breadth-first
  cd down
  lim "timeout 1500 ../mm35 search ../small.txt F8small 18 T,Tinv,N,Ninv,L,Linv --target 15 --tw0 1 --timelimit 1300 --maxstates 5500000" > F8small_c18_mm35.out 2> F8small_c18_mm35.err
fi
