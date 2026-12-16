#!/bin/bash
# Round 50 `stable` (research/round-50-stable.md): every command behind sections 2-4.
#   STEP order used in Round 50: build, r107, r107check, down, v20a, v20b, pycheck, census, nmove, gapcheck.
#
#   bash experiments/round50_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  O49 = Round 49's stable scratch (spine files spines.txt, small.txt,
#   r107s.txt, e562.txt, ak3.txt, b3.txt and ak2/ak2.txt, as written by experiments/round49_stable_runs.sh build and
#   q1ctl); the R107 survivor list and the 2,000-line sample are the committed Round 49 results.
#   STEP: build | r107 | r107check | down | v20a | pycheck | census | gapcheck
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
O49=/tmp/claude-0/s/481689775154/scratchpad/stable49
mkdir -p "$S"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/walk49" "$E/round49_stable_walk.cpp"
  g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/mm35" "$E/round35_stable_mm.cpp"
  g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/quot50" "$E/round50_stable_quot.cpp"
  cp "$O49"/{spines.txt,small.txt,r107s.txt,e562.txt,ak3.txt,b3.txt} "$S/"
  cp "$O49/ak2/ak2.txt" "$S/ak2.txt"
fi

if [ "$STEP" = r107 ]; then
  # Section 3: the 10,042 R107 survivors not in Round 49's sample, degree <= 6 boundary test, four segments
  zcat "$R/results/round49_stable_r107_survivors.txt.gz" > r107_surv_all.lt
  python3 -I -c "
samp = set(open('$R/results/round49_stable_r107_sample2000.lt'))
open('r107_rest.lt', 'w').writelines(l for l in open('r107_surv_all.lt') if l not in samp)"
  split -n l/4 -d --additional-suffix=.lt r107_rest.lt r107seg
  for s in 00 01 02 03; do
    [ -f r107seg$s.done ] && continue
    lim "timeout 5000 ./walk49 dtest r107seg$s.lt --degn 6 --cert r107seg$s.cert" > r107seg$s.dt 2> r107seg$s.err && touch r107seg$s.done
  done
fi

if [ "$STEP" = r107check ]; then
  cat r107seg0{0,1,2,3}.cert > r107rest.cert
  cat r107seg0{0,1,2,3}.dt > r107rest.dt
  lim python3 -B "$E/round48_stable_bcheck.py" r107rest.cert > r107rest.bcheck
  lim python3 -B "$E/round49_stable_certstat.py" r107rest.cert > r107rest.certstat
fi

if [ "$STEP" = down ]; then
  # Section 4.1: downward searches, all six moves, tw unrestricted, caps V0+1 and V0+2
  mkdir -p down; cd down
  for spec in "ak3.txt AK3 7" "spines.txt C4 8" "small.txt R137small 9" "r107s.txt R107small 10" \
              "small.txt U18asmall 10" "small.txt V20csmall 10" "small.txt V22small 13" "small.txt V20asmall 13" \
              "small.txt V20bsmall 14" "small.txt F8small 16" "e562.txt E562small 20" "ak2.txt AK2 5"; do
    set -- $spec
    c=$(( $3 + 1 )); t=$(( $3 - 1 ))
    lim "timeout 900 ../mm35 search ../$1 $2 $c T,Tinv,N,Ninv,L,Linv --target $t --tw0 1 --timelimit 600 --path $2_m$c.path" > $2_m$c.out 2> $2_m$c.err
  done
  # cap V0+2 (the larger ones with larger budgets, as run in Round 50)
  for spec in "ak3.txt AK3 7 600" "spines.txt C4 8 600" "small.txt R137small 9 600" "r107s.txt R107small 10 600" \
              "small.txt U18asmall 10 600" "small.txt V20csmall 10 600" "small.txt V22small 13 600" \
              "small.txt V20asmall 13 1500" "small.txt V20bsmall 14 1500" "e562.txt E562small 20 600" \
              "small.txt F8small 16 600"; do
    set -- $spec
    c=$(( $3 + 2 )); t=$(( $3 - 1 ))
    lim "timeout $(( $4 + 120 )) ../mm35 search ../$1 $2 $c T,Tinv,N,Ninv,L,Linv --target $t --tw0 1 --timelimit $4 --maxstates 4500000 --path $2_m$c.path" > $2_m$c.out 2> $2_m$c.err
  done
fi

if [ "$STEP" = v20a ]; then
  # Section 4.2: from the 12-vertex class found by the V20asmall cap-15 search (last block of V20asmall_m15.path)
  cd down
  python3 -I -c "
L = open('V20asmall_m15.path').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith('step')][-1]
V = int(L[i].split()[1])
open('v20a12.txt', 'w').write('V20a12 %d\n' % V + '\n'.join(L[i + 1:i + 1 + 4 * V]) + '\n')"
  lim "../mm35 descend v20a12.txt V20a12 2 T,Tinv,N,Ninv,L,Linv --order Vtw --tw0 1 --timelimit 300 --path V20a12_desc.path" > V20a12_desc.out
  python3 -I -c "
L = open('V20a12_desc.path').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith('step')][-1]
V = int(L[i].split()[1])
open('v20a11.txt', 'w').write('V20a11 %d\n' % V + '\n'.join(L[i + 1:i + 1 + 4 * V]) + '\n')"
  lim "timeout 2400 ../mm35 search v20a11.txt V20a11 14 T,Tinv,N,Ninv,L,Linv --target 10 --tw0 1 --timelimit 2100 --maxstates 6500000 --path V20a11_m14.path" > V20a11_m14.out
  # the concatenated certificate (30 moves, 13 -> 11) and its independent verification
  python3 -B "$E/round33_stable_pathverify.py" "$R/certificates/round50_stable_v20a_13to11.path" --cand V20a
  ../mm35 canon v20a11.txt V20a11 | awk '{print 7, 11, $0}' > v20a11.lt
  ../walk49 dtest v20a11.lt --degn 6
fi

if [ "$STEP" = v20b ]; then
  # Section 4.3: from the 13-vertex class found by the V20bsmall cap-16 search (last block of V20bsmall_m16.path)
  cd down
  python3 -I -c "
L = open('V20bsmall_m16.path').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith('step')][-1]
V = int(L[i].split()[1])
open('v20b13.txt', 'w').write('V20b13 %d\n' % V + '\n'.join(L[i + 1:i + 1 + 4 * V]) + '\n')"
  lim "timeout 400 ../mm35 descend v20b13.txt V20b13 2 T,Tinv,N,Ninv,L,Linv --order Vtw --tw0 1 --timelimit 300 --path V20b13_desc.path" > V20b13_desc.out
  # the certificate = V20bsmall_m16.path followed by V20b13_desc.path without its first block
  cat V20bsmall_m16.path > v20b_14to13.path
  awk 'BEGIN{n=0} /^step/{n++} n>=2{print}' V20b13_desc.path >> v20b_14to13.path
  python3 -I -c "
L = open('V20b13_desc.path').read().split('\n')
i = [k for k, l in enumerate(L) if l.startswith('step')][-1]
V = int(L[i].split()[1])
open('v20b13f.txt', 'w').write('V20b13 %d\n' % V + '\n'.join(L[i + 1:i + 1 + 4 * V]) + '\n')"
  python3 -B "$E/round33_stable_pathverify.py" "$R/certificates/round50_stable_v20b_14to13.path" --cand V20b
  # local minimality of V20b13 at slack 2
  lim "timeout 960 ../mm35 search v20b13f.txt V20b13 15 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --timelimit 840 --maxstates 4500000 --path V20b13_m15.path" > V20b13_m15.out
  ../mm35 canon v20b13f.txt V20b13 | awk '{print 6, 13, $0}' > v20b13f.lt
  ../walk49 dtest v20b13f.lt --degn 6
fi

if [ "$STEP" = pycheck ]; then
  # Section 4.1, second check: Round 32's Python engine, slack 1, all six moves
  cd down
  run() { lim "timeout 300 python3 -B $E/round32_stable_moves.py search --spine $1 --inp $2 --slack 1 --moves T,Tinv,N,Ninv,L,Linv --maxstates 2000000 --timelimit 240" > py_$1_s1.out 2>&1; }
  run C4 "$R/results/round31_spines_spines.json"
  run R107small "$R/results/round32_stable_spines_R107small.json"
  run AK3 "$O49/ak3.json"
  for n in R137small V20csmall U18asmall V20asmall V22small; do
    run $n "$R/results/round33_stable_spines_small.json"
  done
  # the new spines V20a11, V20b13 (slot encoding -> Round 32 face lists)
  for spec in "v20a_spines.json v20a11.txt V20a11" "v20b_spines.json v20b13f.txt V20b13"; do
    set -- $spec
    python3 -B -c "
import sys, json
sys.path.insert(0, '$E')
from round33_stable_pathverify import read_path
out = {name: {'faces': P.matveev_code()} for name, P in read_path('$2')}
json.dump(out, open('$1', 'w'))"
    run $3 $1
  done
fi

if [ "$STEP" = census ]; then
  # Section 2.2: all classes of the V <= V0+1 regions (all moves, tw unrestricted) with walk49's verdicts, then the
  # A5 / S5 census: exhaustive for tw <= 4, witness search (--stop 2, 300,000 leaves) for tw >= 5
  mkdir -p cen; cd cen
  for spec in "ak3.txt AK3 8" "spines.txt C4 9" "r107s.txt R107small 11" "small.txt U18asmall 11" "b3.txt Bing 4"; do
    set -- $spec
    lim "../walk49 dsearch ../$1 $2 $3 T,Tinv,N,Ninv,L,Linv --maxtw 99 --timelimit 120 --deg4 1 --sample $2_c$3.all --sampleprob 1.0" > $2_c$3.dsout
    awk '$1<=4' $2_c$3.all > $2_c$3.lo; awk '$1>=5' $2_c$3.all > $2_c$3.hi
  done
  # (Round 50: U18asmall_c11.lo was stopped by hand after 2 of its 56 classes, R107small_c11.hi after 52 of its 129
  #  classes; AK3_c8.hi and C4_c9.hi were not run)
  for t in R107small_c11 AK3_c8 C4_c9 Bing_c4 U18asmall_c11; do
    lim "timeout 1500 ../quot50 $t.lo --stop 0 --maxleaves 20000000" > $t.lo.q
  done
  for t in R107small_c11 AK3_c8 C4_c9; do
    lim "timeout 900 ../quot50 $t.hi --stop 2 --maxleaves 300000" > $t.hi.q
  done
fi

if [ "$STEP" = nmove ]; then
  # Section 2.2: single N moves between a class with A5 / S5 / S3 certificates and a free class (Bing's component)
  cd cen
  export TMPDIR="$S"
  for k in N Ninv; do
    lim "python3 -B $E/round50_stable_nwitness.py $S/cen $k" > nw_$k.out
    grep -v '^#' nw_$k.out > nw_$k.lt
    lim "python3 -B $E/round48_stable_bdry.py nw_$k.lt nw_${k}_b --nmax 6"
    python3 -B "$E/round48_stable_bcheck.py" nw_${k}_b.bcert
    python3 -B "$E/round49_stable_certstat.py" nw_${k}_b.bcert
    ../walk49 dtest nw_$k.lt --degn 6
    # independent move check with the C++ engine: Q's canonical code among the k-neighbours of P
    python3 -B -c "
import sys
sys.path.insert(0, '$E')
from round34_stable_twist import decode
l = open('nw_$k.lt').read().splitlines()
for name, line in (('P', l[0]), ('Q', l[1])):
    nums = line.split()
    V, partner, perm = decode(' '.join(nums[2:]))
    rows = [' '.join(map(str, [partner[h]] + [perm[h].get(s, -1) for s in range(4)] if isinstance(perm[h], dict) else [partner[h]] + list(perm[h]))) for h in range(4 * V)]
    open('nw_${k}_' + name + '.txt', 'w').write('%s %d\n' % (name, V) + '\n'.join(rows) + '\n')"
    ../mm35 canon nw_${k}_Q.txt Q > nw_${k}_Q.c
    ../mm35 neigh nw_${k}_P.txt P | grep -n -e '^[A-Za-z]' -e "$(cat nw_${k}_Q.c)"
  done
fi

if [ "$STEP" = gapcheck ]; then
  # Section 2.3: GAP (GQuotients) on 25 census classes, one GAP run per class.  The sample was drawn with
  # random.seed(5050): 2 random lines per (Q_A5, Q_S5, tw) stratum of Bing's component (as far as quot50 had got at
  # the time) and 3 random lines each of AK3, C4, R107; the 25 lines are listed (SAMPLE ...) in
  # results/round50_stable_gapquot.txt.
  cd cen
  export TMPDIR="$S"
  grep '^SAMPLE' "$R/results/round50_stable_gapquot.txt" | cut -d' ' -f5- > gapsample.lt
  : > gapsample.gq
  n=$(wc -l < gapsample.lt)
  for ((i=0; i<n; i++)); do
    lim "timeout 150 python3 -B $E/round50_stable_gapquot.py gapsample.lt gq_row.tmp --rows $i:$((i+1))" || echo "$i TIMEOUT_OR_ERROR" >> gapsample.gq
    cat gq_row.tmp >> gapsample.gq 2>/dev/null; rm -f gq_row.tmp
  done
  cat gapsample.gq
fi
