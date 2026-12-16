#!/bin/bash
# Round 54 `stable` (research/round-54-stable.md): every command behind sections 1-4, as run.
#
#   bash experiments/round54_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  S52 = Round 52's stable scratch (spine files small.txt, ak3.txt,
#   b3.txt, r107s.txt, down/e562_13.txt = E562v13).
#   STEP: build | chain | paths | lowidx | walks | walkq | gq | slack3 | lean
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R=$(dirname "$E")
S52=/tmp/claude-0/s/481689775154/scratchpad/stable52
mkdir -p "$S" "$S/chain" "$S/an" "$S/walk" "$S/down"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  for b in "mm35 round35_stable_mm.cpp" "cdeg51 round51_stable_cdeg.cpp" "qfix52 round52_stable_qfix.cpp" \
           "down53 round53_stable_down.cpp" "walk53 round53_stable_walk.cpp" \
           "pathfind54 round54_stable_pathfind.cpp" "track54 round54_stable_track.cpp"; do
    set -- $b
    g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/$1" "$E/$2"
  done
  cp "$S52"/{small.txt,ak3.txt,b3.txt,r107s.txt} "$S/"
  cp "$S52"/down/e562_13.txt "$S/down/"
fi

if [ "$STEP" = chain ]; then
  # Sections 1.1, 1.2, 1.4, 2.2-2.4: the chain spines P_4 .. P_60: faces, Tietze labels in D_inf and D_q, H_Sigma
  # images, the explicit potential, D_q certificates (line-checked), head walks; P_4 / P_6 = Round 53's classes;
  # cdeg51 up to degree 6 on P_4 .. P_16
  cd chain
  python3 -B "$E/round54_stable_chain.py" slots 4 60 > chainslots.txt
  python3 -B "$E/round54_stable_chain.py" lt 4 60 > chain4_60.lt
  python3 -B "$E/round54_stable_chain.py" check 4 60 --cert chain_Dq.bcert > chain_check.txt
  python3 -B "$E/round54_stable_chain.py" head 4 60 > chain_head.txt
  python3 -B "$E/round48_stable_bcheck.py" chain_Dq.bcert
  [ "$(../mm35 canon chainslots.txt P4 | head -1)" = "$(awk '$2==4' "$R/results/round53_stable_d7.lt" | sed -n 2p | cut -d' ' -f3-)" ] && echo "P4 = Round 53 Gamma_3 class"
  [ "$(../mm35 canon chainslots.txt P6 | head -1)" = "$(sed -n 1p "$R/results/round53_stable_d11.lt" | cut -d' ' -f3-)" ] && echo "P6 = Round 53 Gamma_5 class"
  head -n 13 chain4_60.lt > chain4_16.lt
  ../cdeg51 chain4_16.lt --dmax 6 > chain4_16.cdeg
fi

if [ "$STEP" = paths ]; then
  # Section 1.3: Bing -> P_4 and P_V -> P_{V+1} (V = 4 .. 13) by bidirectional BFS inside V <= V + 2; locality
  # (track54: original vertices touched, isomorphism extending j -> j + 1); Round 33's verifier on every path.
  # (Run in $S/an; the paths are certificates/round54_stable_path_Bing_P4.path, ..._P{V}_P{V+1}.path.)
  cd an
  cp ../chain/chainslots.txt chainslots.txt
  cat ../b3.txt chainslots.txt > b3chain.txt
  lim "../pathfind54 b3chain.txt Bing P4 6 T,Tinv,N,Ninv,L,Linv --maxstates 6000000 --path bing_p4.path"
  for V in 4 5 6 7 8 9 10 11 12 13; do
    W=$((V + 1))
    lim "../pathfind54 chainslots.txt P$V P$W $((V + 2)) T,Tinv,N,Ninv,L,Linv --maxstates 8000000 --path c_p${V}p${W}.path"
    ../track54 chainslots.txt P$V c_p${V}p${W}.path P$W 4 1 | tail -4
  done > ../chain/track.txt
  for f in bing_p4.path c_p*p*.path; do
    echo "== $f"; nice -n 10 python3 -B "$E/round33_stable_pathverify.py" $f --cand C4 --nocert | tail -2
  done
  # endpoints: first / last polyhedron of every path against mm35 canon of Bing / P_V / P_{V+1}
  ends() {  # PATHFILE -> slot file with polyhedra "start" and "end"
    python3 - "$1" << 'PYEOF'
import sys
blocks = []
for l in open(sys.argv[1]).read().split('\n'):
    if l.startswith('step'):
        blocks.append([l])
    elif l.strip() and blocks:
        blocks[-1].append(l)
for nm, b in (('start', blocks[0]), ('end', blocks[-1])):
    print(nm, b[0].split()[1]); print('\n'.join(b[1:]))
PYEOF
  }
  ends bing_p4.path > endtmp.txt
  [ "$(../mm35 canon endtmp.txt start)" = "$(../mm35 canon ../b3.txt Bing)" ] && \
    [ "$(../mm35 canon endtmp.txt end)" = "$(../mm35 canon chainslots.txt P4)" ] && echo "Bing -> P4: endpoints yes"
  for V in 4 5 6 7 8 9 10 11 12 13; do
    W=$((V + 1)); ends c_p${V}p${W}.path > endtmp.txt
    [ "$(../mm35 canon endtmp.txt start)" = "$(../mm35 canon chainslots.txt P$V)" ] && \
      [ "$(../mm35 canon endtmp.txt end)" = "$(../mm35 canon chainslots.txt P$W)" ] && echo "P$V -> P$W: endpoints yes"
  done
fi

if [ "$STEP" = lowidx ]; then
  # Section 2.4: GAP low index up to index 10 on P_7 (Gamma_6) and P_9 (Gamma_8)
  cd chain
  awk '$2==7 || $2==9' chain4_60.lt > p7p9.lt
  TMPDIR=$S/chain timeout 1500 nice -n 10 python3 -B "$E/round53_stable_lowidx.py" p7p9.lt --nmax 10 --cert p7p9_n10.bcert > p7p9_n10.deg
fi

if [ "$STEP" = walks ]; then
  # Section 3: low-tw biased walks (Metropolis mu = 1.5, 2.5) at caps V0 + 8 (V22small: V0 + 10), 10 walks x 4000
  # steps, a class every 10 steps; distinct classes with tw <= 3
  cd walk
  W() { nice -n 10 ../walk53 $1 $2 $3 --steps 4000 --walks 10 --every 10 --seed $4 --mu $5 --out ${2}_c$3_s$4.lt 2> ${2}_c$3_s$4.log; }
  W ../ak3.txt AK3 15 541 1.5; W ../ak3.txt AK3 15 542 2.5
  W ../small.txt R137small 17 541 1.5; W ../small.txt R137small 17 542 2.5
  W ../small.txt U18asmall 18 541 1.5; W ../small.txt U18asmall 18 542 2.5
  W ../small.txt V20csmall 18 541 1.5; W ../small.txt V20csmall 18 542 2.5
  W ../small.txt V22small 23 541 1.5; W ../small.txt V22small 23 542 2.5
  W ../down/e562_13.txt E562v13 21 541 1.5; W ../down/e562_13.txt E562v13 21 542 2.5
  for sp in AK3 R137small U18asmall V20csmall V22small E562v13; do
    cat ${sp}_c*_s54*.lt | sort -u > u_$sp.lt
    awk '$1<=3' u_$sp.lt > low_$sp.lt
  done
  # second check of tw, V, chi of every class (Round 34's Python face tracer); u_P7.lt from step calib
  nice -n 10 python3 -B "$E/round54_stable_twcheck.py" u_*.lt
fi

if [ "$STEP" = walkq ]; then
  # Section 3: Q_A5 and Q_S5 on every distinct walk class with tw <= 3 (qfix52; witnesses line-checked)
  cd walk
  for sp in R137small U18asmall V20csmall V22small E562v13 AK3; do
    lim "timeout 1500 ../qfix52 low_$sp.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 54 --cert low_$sp.cert" > low_$sp.qfix 2> low_$sp.err
    python3 -B "$E/round48_stable_bcheck.py" low_$sp.cert | tail -1
    python3 -B "$E/round54_stable_certcover.py" low_$sp.lt low_$sp.cert
  done
fi

if [ "$STEP" = gq ]; then
  # Section 3: GAP epimorphisms onto A5, S5, PSL(2,7), PSL(2,8), PSL(2,11), A6 and boundary images, on 10 random
  # least-tw classes per spine in the window V0 + 4 .. V0 + 8 (sample: gq_sample.py inline below, seed 54)
  cd walk
  python3 - << 'PYEOF'
import random
random.seed(54)
V0 = dict(AK3=7, R137small=9, U18asmall=10, V20csmall=10, V22small=13, E562v13=13)
out = open('gq_sample.lt', 'w'); tags = open('gq_sample.tags', 'w')
for sp, v0 in V0.items():
    rows = [l.split() for l in open('low_%s.lt' % sp)]
    rows = [r for r in rows if v0 + 4 <= int(r[1]) <= v0 + 8]
    mt = min(int(r[0]) for r in rows)
    pool = [r for r in rows if int(r[0]) == mt]
    for r in random.sample(pool, min(10, len(pool))):
        out.write(' '.join(r) + '\n'); tags.write(sp + '\n')
PYEOF
  # classes 1-14 ran in one GAP process; GAP 4.12.1's GQuotients stopped with an error on class 15, so classes
  # 15-60 ran one GAP process per class (75 s each, error catching and isomorphic re-presentations, see the header
  # of round54_stable_gq.py)
  python3 -B "$E/round54_stable_gq.py" gq_sample.lt gq_sample.g
  lim "timeout 3000 gap -q -o 2g gq_sample.g < /dev/null" > gq_sample.out
  mkdir -p pc
  python3 -B "$E/round54_stable_gq.py" gq_sample.lt pc/gq --start 15 --perclass
  for i in $(seq 15 60); do
    timeout 75 nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g pc/gq_$i.g < /dev/null > pc/gq_$i.out 2>&1"
    echo "$i exit $?" >> pc/status.txt
  done
  python3 -B "$E/round54_stable_gqtab.py" .
  # (the per-class runs were made in the order 15-39, 51-60, 40-50.)  Second check of "no epimorphism onto PSL(2,7)"
  # on the E562v13 sample (classes 51-60): GQuotients onto GL(3,2) = PSL(3,2) ~ PSL(2,7), acting on the 7 nonzero
  # vectors of F_2^3 (Image(IsomorphismPermGroup(GL(3,2)))), on the same presentations
  mkdir -p gl32
  for i in $(seq 51 60); do
    python3 - pc/gq_$i.g gl32/gl_$i.g << 'PYEOF'
import sys
s = open(sys.argv[1]).read()
a = s.index('TG := ['); b = s.index('\n', s.index('TN := ['))
open(sys.argv[2], 'w').write(s[:a] + 'TG := [Image(IsomorphismPermGroup(GL(3,2)))];;\nTN := ["GL(3,2)"];;' + s[b:])
PYEOF
    timeout 120 nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g gl32/gl_$i.g < /dev/null > gl32/gl_$i.out 2>&1"
  done
fi

if [ "$STEP" = calib ]; then
  # Section 3.4: the same walks in B^3's class (from Bing's house, cap 10; from P_7, cap 15; from P_13, cap 21) and
  # qfix52 A5,S5 on their tw 2-3 classes; Q_A5 / Q_S5 of the chain spines P_4 .. P_16
  cd walk
  cp ../chain/chainslots.txt chainslots.txt
  W() { nice -n 10 ../walk53 $1 $2 $3 --steps 4000 --walks 10 --every 10 --seed $4 --mu $5 --out ${2}_c$3_s$4.lt 2> ${2}_c$3_s$4.log; }
  W ../b3.txt Bing 10 541 1.5; W ../b3.txt Bing 10 542 2.5
  W chainslots.txt P7 15 541 1.5; W chainslots.txt P7 15 542 2.5
  W chainslots.txt P13 21 541 1.5; W chainslots.txt P13 21 542 2.5
  for sp in Bing P7 P13; do
    cat ${sp}_c*_s54*.lt | sort -u > u_$sp.lt
    awk '$1==2 || $1==3' u_$sp.lt > low23_$sp.lt
    lim "timeout 1500 ../qfix52 low23_$sp.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 54 --cert low23_$sp.cert" > low23_$sp.qfix 2> low23_$sp.err
  done
  # independent check by GAP of qfix52's verdicts on 20 random tw-2 classes of the P_7 walk (16 "no", 4 "yes")
  mkdir -p xchk
  python3 - << 'PYEOF'
import random
lt = open('low23_P7.lt').read().split('\n'); q = open('low23_P7.qfix').read().split('\n')
rows = [(lt[i], 'QA5=0' in l, 'QS5=0' in l) for i, l in enumerate(q) if l.strip() and l.split()[0] == '2']
random.seed(54)
smp = random.sample([r for r in rows if r[1] and r[2]], 16) + random.sample([r for r in rows if not r[1]], 4)
with open('xchk/x.lt', 'w') as fo, open('xchk/x.exp', 'w') as fe:
    for r in smp:
        fo.write(r[0] + '\n'); fe.write('%s %s\n' % ('QA5=0' if r[1] else 'QA5=1', 'QS5=0' if r[2] else 'QS5=1'))
PYEOF
  python3 -B "$E/round54_stable_gq.py" xchk/x.lt xchk/x --groups A5,S5 --perclass
  for i in $(seq 1 20); do
    timeout 60 nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g xchk/x_$i.g < /dev/null > xchk/x_$i.out 2>&1"
  done
  cd ../chain
  lim "../qfix52 chain4_16.lt --groups A5,S5 --maxnodes 50000000 --restart 100000 --seed 54 --cert chain4_16_q.cert" > chain4_16.qfix
  python3 -B "$E/round48_stable_bcheck.py" chain4_16_q.cert | tail -1
  # GAP, six groups, on P_4 .. P_16 (one process per spine)
  mkdir -p pcq
  python3 -B "$E/round54_stable_gq.py" chain4_16.lt pcq/gq --perclass
  for i in $(seq 1 13); do
    timeout 120 nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g pcq/gq_$i.g < /dev/null > pcq/gq_$i.out 2>&1"
  done
fi

if [ "$STEP" = slack3 ]; then
  # Section 4: R107small at slack 3 (cap 13), least (V, tw) first, top level transient, one segment of at most
  # 4500 s with a checkpoint
  cd down
  lim "../down53 search ../r107s.txt R107small 13 T,Tinv,N,Ninv,L,Linv --target 9 --tw0 1 --order Vtw --transient 1 --fpbits 27 --timelimit 4500 --maxstates 20000000 --ckpt R107_c13.ck --path R107small_c13.path" > R107small_c13_seg1.out 2> R107small_c13_seg1.err
  # (R107small: status exhausted after 3723 s, so no checkpoint was written.)  V22small at slack 3 (cap 16),
  # segment 1 of 2700 s with a checkpoint; continue with --resume V22_c16.ck (and a new --ckpt name)
  lim "../down53 search ../small.txt V22small 16 T,Tinv,N,Ninv,L,Linv --target 12 --tw0 1 --order Vtw --transient 1 --fpbits 26 --timelimit 2700 --maxstates 8000000 --ckpt V22_c16.ck --path V22small_c16.path" > V22small_c16_seg1.out 2> V22small_c16_seg1.err
fi

if [ "$STEP" = lean ]; then
  export PATH=$HOME/.elan/bin:$PATH
  cd "$R/lean" && lake build ACResearch.Round53.StableDihedral && nice -n 5 lake env lean ACResearch/Round54/StableGammaN.lean
fi
