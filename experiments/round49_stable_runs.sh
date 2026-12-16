#!/bin/bash
# Round 49 `stable` (research/round-49-stable.md): every command behind sections 1-4.
#
#   bash experiments/round49_stable_runs.sh STEP S
#
#   S = absolute scratch directory (outputs).  R47 (Round 47's tw = V tables, as written by
#   experiments/round47_stable_runs.sh twv) and O36 (Round 35/36's spine files spines.txt, small.txt, r107s.txt,
#   e562.txt, b3.txt, as written by round-35-stable section 6) are set below.  Section numbers refer to the report.
#   Not scripted (one-off checks, commands in the report): the dihedral program on R107 survivors, the degree-5 stage
#   on the 7 structured layer survivors, walk49 hcheck on the samples (report sections 3.3, 3.4, 4.2).
#   STEP: build | q2 | q1 | q1b | q1sample | q1check | q3 | q1ctl
# Every heavy job: nice -n 10, ulimit -v 3000000, at most 90 minutes, one at a time.
set -eu
STEP=$1
S=$2
E=$(cd "$(dirname "$0")" && pwd)
R47=/tmp/claude-0/s/481689775154/scratchpad/stable47/twv
O36=/tmp/claude-0/s/481689775154/scratchpad/orbifold36
mkdir -p "$S"
cd "$S"
lim() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }

if [ "$STEP" = build ]; then
  g++ -O2 -march=native -std=c++17 -I "$E" -o "$S/walk49" "$E/round49_stable_walk.cpp"
  # AK(3) spine (Round 31 builder and certifier) and the earlier candidates' spines
  python3 -B "$E/round49_stable_spines.py" "$S/ak3.json" AK3
  python3 -B "$E/round33_stable_export.py" spines "$S/ak3.txt" --inp "$S/ak3.json"
  cp "$O36"/{spines.txt,small.txt,r107s.txt,e562.txt,b3.txt} "$S/"
fi

if [ "$STEP" = q2 ]; then
  # Section 1: the open V = 6 rows 10,001-24,393 of Round 47's open6.lt, segments of 5,000 rows
  for seg in 2 3 4; do
    a=$((seg*5000)); b=$(( (seg+1)*5000 )); [ $b -gt 24393 ] && b=24393
    lim python3 -B "$E/round48_stable_bdry.py" "$R47/open6.lt" o6seg$seg --lim 5000 --nmax 4 --batch 50 --rows $a:$b
    python3 -B "$E/round48_stable_bcheck.py" o6seg$seg.bcert
    python3 -B -c "
lt = list(open('$R47/open6.lt'))
o = open('o6free$seg.lt', 'w')
for l in open('o6seg$seg.ver'):
    p = l.split()
    if p[-1] == 'FREE_THM_D':
        o.write(lt[int(p[0]) - 1])
"
    lim python3 -B "$E/round48_stable_kerfree.py" o6free$seg.lt ko6free$seg.out --batch 100
  done
fi

if [ "$STEP" = q1 ] || [ "$STEP" = q1b ]; then
  # Section 3: the candidates' classes.  dsearch = BFS of the pruned graph (V <= cap, tw <= maxtw), every class
  # classified (TW0 / THMC / D3 / D5 / D7 / B4 / B5 / B6 / SURV); danneal = Metropolis walk on the defect energy.
  W="$S/walk49"
  bfs() {  # tag file name cap maxtw secs maxstates [extra options]
    lim "$W dsearch $2 $3 $4 T,Tinv,N,Ninv --maxtw $5 --timelimit $6 --maxstates $7 --out $1.surv --cert $1.b4cert ${8:-}" > $1.out 2> $1.err
    tail -3 $1.out
  }
  ann() {  # tag file name cap maxtw temp lam mu seed secs [extra options]
    lim "$W danneal $2 $3 $4 T,Tinv,N,Ninv,L,Linv --maxtw $5 --temp $6 --lam $7 --mu $8 --seed $9 --timelimit ${10} --out $1.surv --cert $1.b4cert ${11:-}" > $1.out 2> $1.err
    tail -3 $1.out
  }
  if [ "$STEP" = q1 ]; then
    # first batch (without the degree-5/6 stage; the positive-control anneal used the first energy, in which a
    # tw = 0 class had energy -100 and B4 did not count)
    bfs b3_c5 b3.txt Bing 5 4 300 3000000
    ann b3_ann b3.txt Bing 9 5 1.0 0.3 0.2 491 60
    bfs ak3_c11  ak3.txt    AK3        11 6 480 3000000
    bfs c4_c12   spines.txt C4         12 6 480 3000000
    bfs r107_c14 r107s.txt  R107small  14 6 480 3000000
  else
    # second batch, with the boundary test on Gamma-sets of size 5 and 6 for the survivors of B4
    bfs u18a_c14 small.txt  U18asmall  14 6 360 3000000 "--degn 6"
    bfs v20b_c17 small.txt  V20bsmall  17 6 360 2500000 "--degn 6"
    bfs v22_c15  small.txt  V22small   15 8 360 2500000 "--degn 6"
    bfs e562_c22 e562.txt   E562small  22 9 360 1500000 "--degn 6"
    ann ak3_ann   ak3.txt    AK3        14 8 1.0 0.3 0.2 492 150 "--degn 6"
    ann c4_ann    spines.txt C4         15 8 1.0 0.3 0.2 493 150 "--degn 6"
    ann r107_ann  r107s.txt  R107small  16 8 1.0 0.3 0.2 494 150 "--degn 6"
    ann u18a_ann  small.txt  U18asmall  16 8 1.0 0.3 0.2 495 150 "--degn 6"
    ann v20b_ann  small.txt  V20bsmall  20 8 1.0 0.3 0.2 496 150 "--degn 6"
    ann v22_ann   small.txt  V22small   19 9 1.0 0.3 0.2 497 150 "--degn 6"
    ann e562_ann  e562.txt   E562small  26 10 1.0 0.3 0.2 498 150 "--degn 6"
    # the survivors of the first batch through the degree-5/6 stage; R107's 12,042 survivors are replaced by a
    # stratified sample of 2,000 (all 228 at tw = 3, 1,772 random at tw = 2; the full list is kept as .survall)
    if [ -s r107_c14.surv ] && [ ! -f r107_c14.survall ]; then
      cp r107_c14.surv r107_c14.survall
      python3 -B -c "
import random
L = open('r107_c14.survall').readlines()
t3 = [l for l in L if l.split()[0] == '3']; t2 = [l for l in L if l.split()[0] == '2']
random.seed(4949)
open('r107_c14.surv', 'w').writelines(t3 + random.sample(t2, 2000 - len(t3)))
"
    fi
    for t in ak3_c11 c4_c12 r107_c14; do
      [ -s $t.surv ] || continue
      lim "$W dtest $t.surv --degn 6 --cert $t.bncert" > $t.surv.dt 2> $t.surv.dterr
    done
  fi
fi

if [ "$STEP" = q1sample ]; then
  # random samples (with verdicts) of the classes met by 30-second prefixes of the BFS runs, for the independent
  # re-check of the THMC / D3 / D5 / D7 verdicts (round49_stable_recheck.py)
  W="$S/walk49"
  smp() {  # tag file name cap maxtw
    lim "$W dsearch $2 $3 $4 T,Tinv,N,Ninv --maxtw $5 --timelimit 30 --maxstates 3000000 --sample $1.smp --sampleprob 0.005" > $1.smpout 2> /dev/null
  }
  smp ak3_c11  ak3.txt    AK3        11 6
  smp c4_c12   spines.txt C4         12 6
  smp r107_c14 r107s.txt  R107small  14 6
  smp u18a_c14 small.txt  U18asmall  14 6
  smp v20b_c17 small.txt  V20bsmall  17 6
  smp v22_c15  small.txt  V22small   15 8
  smp e562_c22 e562.txt   E562small  22 9
fi

if [ "$STEP" = q1check ]; then
  # every B4 certificate through Round 48's line checker; survivors (if any) through Theorem D (GAP)
  for f in *.b4cert; do python3 -B "$E/round48_stable_bcheck.py" "$f"; done
  for f in *.surv; do
    [ -s "$f" ] || continue
    lim python3 -B "$E/round48_stable_bdry.py" "$f" "${f%.surv}.thmD" --lim 200000 --nmax 6 --batch 50
  done
fi

if [ "$STEP" = q3 ]; then
  # Section 4: the cascade THMC / D3 / D5 / D7 / B4 on the complete V = 3, 4, 5 layers, on all open V = 6 rows and on
  # random samples of the structured (3,000) and residual-0 (300) V = 6 rows (seed 4906)
  python3 -B - "$R47" <<'PYEOF'
import random, sys
R47 = sys.argv[1]
tab = [l.split() for l in open(R47 + '/v6.tab')]
lts = list(open(R47 + '/v6.lt'))
res = [int(l.split()[2]) for l in open(R47 + '/v6.res')]
st = [i for i, t in enumerate(tab) if dict(x.split('=', 1) for x in t[2:])['lp'] == 'FEAS']
fr = [i for i, r in enumerate(res) if r == 0]
random.seed(4906)
S = sorted(random.sample(st, 3000)); F = sorted(random.sample(fr, 300))
open('v6struct3000.lt', 'w').writelines(lts[i] for i in S)
open('v6free300.lt', 'w').writelines(lts[i] for i in F)
PYEOF
  for f in $R47/v3.lt $R47/v4.lt $R47/v5.lt $R47/open6.lt v6struct3000.lt v6free300.lt; do
    t=$(basename $f .lt)
    lim "$S/walk49 dtest $f --cert $t.b4cert" > $t.dt 2> $t.dt.err
    python3 -B "$E/round48_stable_bcheck.py" $t.b4cert
  done
fi

if [ "$STEP" = q1ctl ]; then
  # positive control from the same family: AK(2) = <x, y | x^2 = y^3, xyx = yxy> is AC-trivial, so its spine lies in
  # the class of B^3; same builder, same engine, same cap offset (V0 + 4) as AK(3)
  python3 -B "$E/round49_stable_spines.py" "$S/ak2.json" AK2
  python3 -B "$E/round33_stable_export.py" spines "$S/ak2.txt" --inp "$S/ak2.json"
  lim "$S/walk49 dsearch ak2.txt AK2 9 T,Tinv,N,Ninv --maxtw 6 --timelimit 120 --maxstates 3000000 --out ak2_c9.surv --cert ak2_c9.b4cert" > ak2_c9.out 2> ak2_c9.err
  python3 -B "$E/round48_stable_bcheck.py" ak2_c9.b4cert
  # Theorem D (GAP) on 100 random survivors (seed 4951)
  shuf -n 100 --random-source=<(yes 4951) ak2_c9.surv > ak2_c9_100.surv
  lim python3 -B "$E/round48_stable_bdry.py" ak2_c9_100.surv ak2_c9_100 --lim 200000 --nmax 4 --batch 50
fi
