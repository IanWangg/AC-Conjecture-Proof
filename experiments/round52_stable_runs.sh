#!/bin/bash
# Round 52 `stable` (research/round-52-stable.md): every command behind sections 1-3.
#
#   bash experiments/round52_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S51 = Round 51's stable scratch (spine files b3.txt, r107s.txt, ...,
#   deg/r107c12.sorted.lt = R107's V <= 12 component sorted by (V, tw), written by
#   `bash experiments/round51_stable_runs.sh r107c12 S51`; down/e562_13.txt = E562v13, the end of
#   certificates/round51_stable_e562_desc.path, written by `round51_stable_runs.sh e562 S51`).
#   STEP: build | graph | qfix | check | transport | down | e562 | ak3 | slack3 | bing | bingthd | lean
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S51=/tmp/claude-0/s/481689775154/scratchpad/stable51
mkdir -p "$S" "$S/g" "$S/q" "$S/down" "$S/b3"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  for b in "down51 round51_stable_down.cpp" "cdeg51 round51_stable_cdeg.cpp" "qfix51 round51_stable_qfix.cpp" \
           "mm35 round35_stable_mm.cpp" "walk49 round49_stable_walk.cpp" \
           "graph52 round52_stable_graph.cpp" "down52 round52_stable_down.cpp" "qfix52 round52_stable_qfix.cpp" \
           "transport52 round52_stable_transport.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/$1" "$E/$2"
  done
  cp "$S51"/{small.txt,spines.txt,r107s.txt,e562.txt,ak3.txt,b3.txt,ak2.txt,v20a11.txt,v20b13f.txt} "$S/"
  cp "$S51"/deg/r107c12.sorted.lt "$S/"
  cp "$S51"/down/e562_13.txt "$S/down/"
fi

if [ "$STEP" = graph ]; then
  # Section 2.1: move graph of R107's V <= 12 component and its T-components (inside the cap; joins through common
  # T-neighbours at V = 13 (--tup 1) and V = 13, 14 (--tup 2, joins verified by exact canonical codes))
  lim "./graph52 r107c12.sorted.lt 12 T,Tinv,N,Ninv,L,Linv g/r107c12" > g/r107c12.out
  lim "./graph52 r107c12.sorted.lt 12 T,Tinv,N,Ninv,L,Linv g/r107c12u --tup 1" > g/r107c12u.out
  lim "./graph52 r107c12.sorted.lt 12 T,Tinv,N,Ninv,L,Linv g/r107c12u2 --tup 2" > g/r107c12u2.out
fi

if [ "$STEP" = qfix ]; then
  # Section 2.2: randomised restarts on Round 51's slowest classes, then Q_A5 and Q_S5 on the whole component
  # (a) one representative of every T-component (cap level) not decided by Round 51, a 1-in-280 sample of them, the
  #     deterministic qfix51 on the sample (Round 51's search), then qfix52 on the five slowest (the last five, tw 10)
  python3 -I "$E/round52_stable_reps.py" r107c12.sorted.lt g/r107c12.tcomp "$S51"/deg/r107c12_lowS5t.lt "$S51"/deg/r107c12_lowS5t.qfix g/s5reps.lt g/s5reps.idx
  awk 'NR%280==1' g/s5reps.lt > g/s5sample.lt
  lim "timeout 300 ./qfix51 g/s5sample.lt --groups S5 --maxnodes 20000000 --cert g/s5sample.cert" > g/s5sample.qfix 2> g/s5sample.err
  tail -5 g/s5sample.lt > g/slow5.lt
  lim "timeout 300 ./qfix52 g/slow5.lt --groups S5 --maxnodes 20000000 --restart 100000 --cert g/slow5.cert" > g/slow5.qfix 2> /dev/null
  # (b) the whole component
  ( time lim "timeout 5000 ./qfix52 r107c12.sorted.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 52 --cert q/r107c12_all.cert" > q/r107c12_all.qfix 2> q/r107c12_all.err ) 2> q/r107c12_all.time
fi

if [ "$STEP" = check ]; then
  # Section 2.2: Round 48's line checker and the own gauge-free check (transport52 with no edges) on all 52,943 lines;
  # the 15 non-A5 classes against Round 51's 15 and against the T-components
  python3 -B "$E/round48_stable_bcheck.py" q/r107c12_all.cert
  : > g/empty.edges
  ./transport52 r107c12.sorted.lt g/empty.edges q/r107c12_all.cert --group A5 | head -2
  ./transport52 r107c12.sorted.lt g/empty.edges q/r107c12_all.cert --group S5 | head -1
  python3 -I - "$S" "$S51" << 'EOF'
import collections, sys
S, S51 = sys.argv[1], sys.argv[2]
q = [l for l in open(S + '/q/r107c12_all.qfix') if l.strip() and not l.startswith('action')]
L = [l for l in open(S + '/r107c12.sorted.lt') if l.strip()]
assert len(q) == len(L) == 26479
print('QS5=1:', sum('QS5=1' in l for l in q), 'QA5=1:', sum('QA5=1' in l for l in q), 'QA5=0:', sum('QA5=0' in l for l in q))
nonA5 = [i for i, l in enumerate(q) if 'QA5=0' in l]
for f in ['g/r107c12.tcomp', 'g/r107c12u.tcomp', 'g/r107c12u2.tcomp']:
    comp = dict(tuple(map(int, l.split())) for l in open(S + '/' + f))
    members = collections.defaultdict(list)
    for i, c in comp.items():
        members[c].append(i)
    cs = set(comp[i] for i in nonA5)
    bad = [i for c in cs for i in members[c] if 'QA5=0' not in q[i]]
    print(f, 'components of the 15:', len(cs), 'sizes', sorted(len(members[c]) for c in cs), 'members not QA5=0:', len(bad))
r51 = set(' '.join(l.split()[2:]) for l in open(S51 + '/deg/r107c12_noA5.lt') if l.strip())
print('same 15 as Round 51:', r51 == set(' '.join(L[i].split()[2:]) for i in nonA5))
EOF
fi

if [ "$STEP" = transport ]; then
  # Section 2.3: (a) 300 random N / Ninv edges with the first witness; (b) 150 N + 150 Ninv edges with source tw <= 4
  # with all S5 witnesses on 5 points of the sources (qfix52 --all; stopped by hand after 91 of 196 sources in the
  # recorded run); (c) 400 random T edges (positive control) for S5 and A5
  ./transport52 r107c12.sorted.lt g/r107c12.edges q/r107c12_all.cert --group S5 --sample 300 --seed 1 > g/tr_test.txt 2>&1
  python3 -I - "$S" << 'EOF'
import random, sys
S = sys.argv[1]
L = [l for l in open(S + '/r107c12.sorted.lt').read().split('\n') if l.strip()]
tw = [int(l.split()[0]) for l in L]
E = [l.split() for l in open(S + '/g/r107c12.edges')]
E = [(int(a), int(b), k, int(p)) for a, b, k, p in E if k in ('N', 'Ninv') and int(b) >= 0]
random.seed(52)
sel = [e for e in E if tw[e[0]] <= 4]
random.shuffle(sel)
N = [e for e in sel if e[2] == 'N'][:150]
Ni = [e for e in sel if e[2] == 'Ninv'][:150]
T = sorted(N + Ni)
src = sorted(set(e[0] for e in T))
open(S + '/g/trsel.edges', 'w').write(''.join('%d %d %s %d\n' % e for e in T))
open(S + '/g/trsrc.lt', 'w').write(''.join(L[i] + '\n' for i in src))
EOF
  lim "timeout 5000 ./qfix52 g/trsrc.lt --groups S5 --actions S5on5 --all 1 --maxnodes 300000000 --maxall 20000 --cert g/trsrc_all.cert" > g/trsrc_all.qfix 2> /dev/null || true
  ./transport52 r107c12.sorted.lt g/trsel.edges g/trsrc_all.cert --group S5 > g/trsel_all.txt 2>&1
  awk '$3=="T"' g/r107c12.edges | shuf -n 400 --random-source=<(yes) > g/tsel.edges
  ./transport52 r107c12.sorted.lt g/tsel.edges q/r107c12_all.cert --group S5 --tcontrol 1 > g/tsel_ctl.txt 2>&1
  ./transport52 r107c12.sorted.lt g/tsel.edges q/r107c12_all.cert --group A5 --tcontrol 1 > g/tsel_ctlA5.txt 2>&1
fi

if [ "$STEP" = down ]; then
  # Section 1.1: validation of the transient top level on R107's component (exhaustive in both modes)
  cd down
  ../down52 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --order V --transient 0
  ../down52 search ../r107s.txt R107small 12 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --quiet 1 --order V --transient 1 --fpbits 20
fi

if [ "$STEP" = e562 ]; then
  # Section 1.2: E562v13 at slack 3 (cap 16), least (V, tw) first, top level transient
  cd down
  lim "timeout 2900 ../down52 search e562_13.txt E562v13 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 2700 --maxstates 14000000 --path E562v13_c16.path" > E562v13_c16.out 2> E562v13_c16.err
  # a found path would be checked with Round 33's verifier and Round 31's certifier:
  #   python3 -B experiments/round34_e562_pathverify.py results/round34_e562_spine.json PATH --cand E562
fi

if [ "$STEP" = ak3 ]; then
  # Section 1.3: AK3 (Round 49's certified 7-vertex spine) at slack 2 (cap 9, validation against Round 50's 31,971)
  # and slack 3 (cap 10), top level transient; a class with V <= 6 or tw = 0 would stop the search
  cd down
  lim "timeout 600 ../down52 search ../ak3.txt AK3 9 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order Vtw --transient 1 --fpbits 22 --quiet 1" > AK3_c9.out 2> AK3_c9.err
  lim "timeout 1600 ../down52 search ../ak3.txt AK3 10 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order Vtw --transient 1 --fpbits 25 --timelimit 1500 --maxstates 14000000 --path AK3_c10.path" > AK3_c10.out 2> AK3_c10.err
  # second check: Round 51's exact store (every class stored), same cap
  lim "timeout 700 ../down51 search ../ak3.txt AK3 10 T,Tinv,N,Ninv,L,Linv --target 6 --tw0 1 --order V --timelimit 650 --maxstates 6000000 --quiet 1" > AK3_c10_down51.out 2> AK3_c10_down51.err
fi

if [ "$STEP" = slack3 ]; then
  # Section 1.4: the other locally minimal spines at slack 3 (C4 first at slack 2 as a validation: Round 50 16,422);
  # time limits as in the recorded runs (the last ones were cut by a wall-clock deadline: see the .out files)
  cd down
  run() {  # run FILE NAME V0 CAP TL
    lim "timeout $(($5 + 30)) ../down52 search $1 $2 $4 T,Tinv,N,Ninv,L,Linv --target $(($3 - 1)) --tw0 1 --order Vtw --transient 1 --fpbits 25 --timelimit $5 --maxstates 14000000 --path ${2}_c$4.path" > ${2}_c$4.out 2> ${2}_c$4.err
  }
  run ../spines.txt C4 8 10 300
  run ../spines.txt C4 8 11 600
  run ../small.txt V20csmall 10 13 600
  run ../small.txt R137small 9 12 600
  run ../r107s.txt R107small 10 13 900
  run ../small.txt U18asmall 10 13 900
fi

if [ "$STEP" = bing ]; then
  # Section 3.3: B3's V <= 5 component (exhaustive), dihedral tests on its tw = 2 classes, the D7 classes' degree
  cd b3
  lim "timeout 600 ../down51 search ../b3.txt Bing 5 T,Tinv,N,Ninv,L,Linv --quiet 1 --dumptw 2 --dumpfile bing5_tw2.lt --maxstates 6000000" > bing5.out
  awk '$1==2' bing5_tw2.lt > bing5_t2.lt
  ../walk49 dtest bing5_t2.lt --primes 3,5,7 --deg4 0 > bing5_t2.dt357 2>&1
  head -n 12669 bing5_t2.dt357 | awk '{print NR, $NF}' > v357.txt
  awk '$2=="SURV"{print $1}' v357.txt > surv.idx
  awk 'NR==FNR{w[$1]=1;next} (FNR in w)' surv.idx bing5_t2.lt > bing5_surv.lt
  ../walk49 dtest bing5_surv.lt --primes 11,13,17 --deg4 0 | tail -6
  ../walk49 dtest bing5_surv.lt --primes 19,23,29 --deg4 0 | tail -6
  awk '$2=="D7"{print $1}' v357.txt > d7.idx
  awk 'NR==FNR{w[$1]=1;next} (FNR in w)' d7.idx bing5_t2.lt > bing5_d7.lt
  ../cdeg51 bing5_d7.lt --stopfirst 1 --maxleavesn 2000000000 --cert bing5_d7.cdegcert
  TMPDIR=$S/b3 python3 -B "$E/round51_stable_degree.py" bing5_d7.lt --nmax 8 --cert bing5_d7.bcert > bing5_d7.deg
  python3 -B "$E/round48_stable_bcheck.py" bing5_d7.bcert
  ../graph52 bing5_d7.lt 5 T,Tinv,N,Ninv,L,Linv d7g
  awk 'NR%60==1' bing5_surv.lt > surv_sample.lt
  ../cdeg51 surv_sample.lt --stopfirst 1 --maxleavesn 2000000000 > surv_sample.cdeg
  head -50 surv_sample.lt > s50.lt
  TMPDIR=$S/b3 python3 -B "$E/round48_stable_bdry.py" s50.lt s50 --batch 50 > s50.log 2>&1
fi

if [ "$STEP" = bingthd ]; then
  # Section 3.3: Theorem D (coset enumeration) on all 11,966 tw = 2 survivors of B3's V <= 5 component
  cd b3
  # (the recorded run was stopped by a wall-clock limit; .ver holds the rows finished, in input order)
  TMPDIR=$S/b3 lim "timeout 3000 python3 -B $E/round48_stable_bdry.py bing5_surv.lt survD --batch 50" > survD.log 2>&1 || true
  awk '{print $NF}' survD.ver | sort | uniq -c
  python3 -B "$E/round48_stable_bcheck.py" survD.bcert
  # independent freeness test on a 1-in-40 sample of the FREE_THM_D classes
  paste -d' ' <(awk '{print $NF}' survD.ver) bing5_surv.lt | awk '$1=="FREE_THM_D"{ $1=""; sub(/^ /,""); print }' > surv_free.lt
  awk 'NR%40==1' surv_free.lt > free_s40.lt
  TMPDIR=$S/b3 python3 -B "$E/round48_stable_kerfree.py" free_s40.lt free_s40.kf --batch 50 > free_s40.kflog 2>&1
  tail -2 free_s40.kflog
  # the 11 THMC classes: least degree by cdeg51
  awk '$2=="THMC"{print $1}' v357.txt > thmc.idx
  awk 'NR==FNR{w[$1]=1;next} (FNR in w)' thmc.idx bing5_t2.lt > bing5_thmc.lt
  ../cdeg51 bing5_thmc.lt --stopfirst 1 --maxleavesn 2000000000 > bing5_thmc.cdeg
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean" && nice -n 5 lake env lean ACResearch/Round52/StableDegree.lean
fi
