#!/bin/bash
# Round 47, track exact: reproduction of research/round-47-exact.md.  Run from a scratch directory (WD), not from the repository:
#   WD=/path/to/scratch bash experiments/round47_exact_runs.sh STEP
# Inputs (read only): Round 46's certify outputs results/round46_exact_full_TAG.cert.gz, Round 44's results/round44_exact_twolayer.txt.
# Steps:
#   build   bin/dr2 (round46_exact_dr2.cpp, unchanged), bin/open42 (round42_exact_open.cpp, unchanged)
#   u3      the U3SITE pairs: balls of u, strongly reduced conjugates u', swap test (dr2 compare), DR2^full(u'; L), mincap joins,
#           tally (sections 2.1, 3.1)
#   rd      random descent test (section 2.2): 17 double caps + the strong centres of step u3 + 350 random closure pairs;
#           then 300 synthetic (W, u) (round47_exact_synth.py, section 2.3)
#   s3      sigma = 3 sample (section 3.3): 150 + 500 SKIP-SIGMA pairs of V20b bwl 27, balls of cap L + 2m + 2 against DR2^full(u; L)
#   c5      Question 3 (section 4): Brown / free-by-cyclic survey of Round 45's non-C(7) list; complete balls of the three C(5) classes
#           with s = xyxyxyxyxY up to cap 43 / 47
#   lean    compile lean/ACResearch/Round47/ExactCheck.lean and print the axioms of every theorem
set -e
export PYTHONDONTWRITEBYTECODE=1   # keep experiments/ free of __pycache__
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E"); RES=$ROOT/results
cd "${WD:?set WD to a scratch directory}"
mkdir -p bin u3 rd s3 c5
H="nice -n 10 bash -c"
export DR2=bin/dr2
case "$1" in
build)
  g++ -O2 -std=c++17 -o bin/dr2 $E/round46_exact_dr2.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open42 $E/round42_exact_open.cpp ;;
u3)
  python3 $E/round47_exact_u3swap.py pairs $RES/round46_exact_full_*.cert.gz > u3/u3pairs.txt                  # 323 pairs
  python3 $E/round47_exact_u3swap.py ballin u3/u3pairs.txt > u3/ball_all.in                                      # 232 (W, u)
  $H "ulimit -v 3000000; bin/open42 --ballwords u3/ball_all.in > u3/ball_all.out"                               # 25 s
  python3 $E/round47_exact_u3scan.py u3/ball_all.out > u3/u3scan.txt                                             # 35 with a strong u'
  python3 $E/round47_exact_u3swap.py swapball u3/ball_all.out u3/u3scan.txt > u3/swap.ball
  $H "ulimit -v 3000000; bin/dr2 --full --steps 200000000 compare u3/swap.ball > u3/swap.cmp"                     # 30 s
  python3 $E/round47_exact_u3swap.py info u3/u3pairs.txt u3/u3scan.txt > u3/swapinfo.out                          # 51 rows
  python3 $E/round47_exact_u3swap.py mincapin u3/swapinfo.out > u3/mincap.in
  $H "ulimit -v 3000000; bin/open42 --mincap u3/mincap.in > u3/mincap.out"
  python3 $E/round47_exact_u3swap.py tally u3/u3pairs.txt u3/mincap.in u3/mincap.out > u3/tally.txt             # 57 pairs, 61 lines
  python3 $E/round47_exact_u3flip.py u3/u3pairs.txt 3 500 > u3/flipscan.txt 2> u3/flip.err                        # site flips (3.1)
  python3 - $E <<'PY' > u3/open.ball                                       # balls of the open (W, u), LM = 3(n - P3) - 1
import sys; sys.path.insert(0, sys.argv[1]); from round47_exact_wordlib import Rel
strong = {tuple(l.split()[1:3]) for l in open('u3/u3scan.txt') if len(l.split()) > 13}
for ln in open('u3/ball_all.out'):
    f = ln.split()
    if tuple(f[1:3]) in strong: continue
    R = Rel(f[1]); f[4] = str(3 * (R.n - R.P[3]) - 1); print(' '.join(f))
PY
  $H "ulimit -v 3000000; bin/dr2 --full --steps 200000000 compare u3/open.ball > u3/open.cmp" ;;
rd)
  grep "^CAPCLOSED" $RES/round44_exact_twolayer.txt | grep ' 2P2<n ' | \
    awk '{for(i=1;i<NF;i++){if($i=="W")W=$(i+1); if($i=="u"&&u=="")u=$(i+1)}; print W, u; u=""}' | sort -u > rd/dc.in
  python3 - $RES <<'PY' > rd/all.in
import sys, random, gzip
rng = random.Random(47); res = sys.argv[1]
for ln in open('rd/dc.in'): print(ln, end='')
for ln in open('u3/u3scan.txt'):
    f = ln.split()
    for up in f[13:]: print(f[1], up)
for tag in ['v20b_b27', 'e562_b34', 'f3_b21', 'e562_b32', 'v20b_b26']:
    multi = []; ex = []
    for ln in gzip.open(f'{res}/round46_exact_full_{tag}.cert.gz', 'rt'):
        if not ln.startswith('CERT2'): continue
        f = ln.split()
        if 'MULTI' in f: multi.append((f[2], f[f.index('u') + 1]))
        elif 'EXACT1' in f: ex.append((f[2], f[f.index('u') + 1]))
    for W, u in rng.sample(multi, min(40, len(multi))) + rng.sample(ex, min(30, len(ex))): print(W, u)
PY
  $H "ulimit -v 3000000; python3 $E/round47_exact_randdesc.py rd/all.in 4747 2000 > rd/all.rd"                   # 4 min
  $H "ulimit -v 3000000; python3 $E/round47_exact_rdcmp.py rd/all.rd 50000000 > rd/all.cmp"                      # 2 min
  python3 $E/round47_exact_synth.py 4748 100 3 14 24 > rd/syn.in                                                # 300 synthetic (W, u)
  $H "ulimit -v 3000000; python3 $E/round47_exact_randdesc.py rd/syn.in 4749 2000 > rd/syn.rd"
  $H "ulimit -v 3000000; python3 $E/round47_exact_rdcmp.py rd/syn.rd 50000000 > rd/syn.cmp" ;;
s3)
  python3 - $RES $E <<'PY'
import sys, gzip, random, subprocess
sys.path.insert(0, sys.argv[2]); from round47_exact_wordlib import Rel
rows = []
for ln in gzip.open(sys.argv[1] + '/round46_exact_full_v20b_b27.cert.gz', 'rt'):
    if ln.startswith('CERT2') and 'SKIP-SIGMA' in ln:
        f = ln.split(); rows.append((f[2], f[4], int(f[6]), int(f[8])))
s3 = [r for r in rows if r[3] == 3]
rng = random.Random(4703); samp = rng.sample(s3, 150)
with open('s3/ball.in', 'w') as out:
    for W, s, L, sig in samp:
        u = subprocess.run(['bin/dr2', 'info', W, s, '1'], capture_output=True, text=True).stdout.split('\n')[1].split()[1]
        out.write(f"{W} {u} {min(60, L + 2 * Rel(W).m + 2)} 400000 {L}\n")
cache = {}
with open('s3/all.in', 'w') as out:
    for W, s, L, sig in s3:
        if W not in cache: cache[W] = Rel(W).m
        out.write(f"{W} {s} {min(60, L + 2 * cache[W] + 2)} 400000 {L}\n")
PY
  head -500 s3/all.in > s3/t500.in
  $H "ulimit -v 3000000; bin/open42 --ballwords s3/ball.in > s3/ball.out"                                       # 1 min
  $H "ulimit -v 3000000; bin/open42 --ballwords s3/t500.in > s3/t500.out"                                       # 3 min
  $H "ulimit -v 3000000; python3 $E/round47_exact_s3cmp.py s3/ball.out > s3/cmp.txt"
  $H "ulimit -v 3000000; python3 $E/round47_exact_s3cmp.py s3/t500.out > s3/cmp500.txt" ;;
c5)
  mkdir -p c5
  python3 $E/round47_exact_brown.py $RES/round45_exact_nonc7.txt > c5/brown.txt                                 # 1 min
  for c in 31 35 39 43; do echo "xxxxxxyXXXXYxyy xyxyxyxyxY $c 14000000 27"; done > c5/w1.in
  for c in 27 31 35 39 43 47; do echo "xxxxxyyxYXXXXYxyy xyxyxyxyxY $c 14000000 27"; done > c5/w2.in
  for c in 27 31 35 39 43 47; do echo "xxxxxxyXXXXXYYxyxyy xyxyxyxyxY $c 14000000 27"; done > c5/w3.in
  for w in w1 w2 w3; do $H "ulimit -v 3000000; bin/open42 --ballwords c5/$w.in > c5/$w.out"; done              # 3 min
  for w in w1 w2 w3; do awk '{print $1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11}' c5/$w.out; done ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH
  cp $ROOT/lean/ACResearch/Round47/ExactCheck.lean ExactCheckAx.lean
  for t in $(grep -E "^theorem " $ROOT/lean/ACResearch/Round47/ExactCheck.lean | awk '{print $2}'); do
    echo "#print axioms ACResearch.Round47.ExactCheck.$t" >> ExactCheckAx.lean; done
  WDABS=$(pwd)
  (cd $ROOT/lean && nice -n 5 lake env lean ACResearch/Round47/ExactCheck.lean && nice -n 5 lake env lean $WDABS/ExactCheckAx.lean) ;;
*) echo "unknown step $1"; exit 1 ;;
esac
