#!/bin/bash
# Round 49, track exact: reproduction of research/round-49-exact.md.  Run from a scratch directory (WD), not from the repository:
#   WD=/path/to/scratch bash experiments/round49_exact_runs.sh STEP
# Inputs (read only): results/round48_exact_s3_lam36_left.txt.gz (the 582 open lambda3 in {3,6} pairs, 72,633 candidates),
# results/round46_exact_full_*.cert.gz (SKIP-SIGMA lines), results/round46_exact_validate.txt (sigma = 2 controls).
# Steps:
#   build     bin/tile (round49_exact_tile.cpp), bin/dr3 (round48_exact_dr3.cpp), bin/dr2only (dr3 + --noc3, round49_exact_noc3.py),
#             bin/permsep (round48_exact_permsep.cpp), bin/open42g (round42_exact_open.cpp guarded by round48_en_guard.py)
#   split     the SKIP-SIGMA lines of the seven R46 closures by sigma_max and lambda3 (round49_exact_split.py)
#   filter36  T_3 on the 72,633 candidates (four chunks, 11 min), tally, permsep 8 and cap-32 mincap on the 455 survivors
#   checks    positive controls (T_2 on the 18 strip partners, T_0 on 40 ladder / bead partners) and C++ / Python comparison
#   sigma4    weak C4 + T_4 and DR2^full on the 40 sigma = 4 pairs of V20b bwl 27
#   q3        DR2^full on the sigma_max >= 3 lines of V22 bwl 24, mincap of its MULTI partners, weak C3 + T_3 on its sigma_max = 3
#             lines, permsep 8 on the T_3 / T_4 survivors (run after sigma4)
#   q3b       E562 bwl 32 (sigma_max = 3) and F3 bwl 21 lambda3 = 5: weak C3, mincap of every DR2 word <= L, the non-exact F3 lines
#             (cap-44 mincap, independent Python check), T_3 + permsep 8 on E562; DR2^full only on F3 sigma_max = 4 and lambda3 = 2
#             with mincap of their DR2 words (run after q3)
#   lean      compile lean/ACResearch/Round49/ExactTile.lean
set -e
export PYTHONDONTWRITEBYTECODE=1
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E"); RES=$ROOT/results
cd "${WD:?set WD to a scratch directory}"
mkdir -p bin src runs split py res mc
H="nice -n 10 bash -c"
case "$1" in
build)
  g++ -O2 -std=c++17 -o bin/tile $E/round49_exact_tile.cpp
  g++ -O2 -std=c++17 -o bin/dr3 $E/round48_exact_dr3.cpp
  python3 $E/round49_exact_noc3.py $E/round48_exact_dr3.cpp src/dr2only.cpp
  g++ -O2 -std=c++17 -o bin/dr2only src/dr2only.cpp
  g++ -O2 -std=c++17 -o bin/permsep $E/round48_exact_permsep.cpp
  python3 $E/round48_en_guard.py $E/round42_exact_open.cpp src/open42g.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open42g src/open42g.cpp ;;
split)
  for t in v20b_b25 v20b_b26 v20b_b27 v22_b24 f3_b21 e562_b32 e562_b34; do
    python3 $E/round49_exact_split.py $RES/round46_exact_full_$t.cert.gz split $t; done ;;
filter36)
  zcat $RES/round48_exact_s3_lam36_left.txt.gz > py/left_all.txt
  for K in 0 1 2 3; do $H "ulimit -v 3000000; bin/tile test py/left_all.txt 3 $K 4 > runs/filt4_$K.out"; done   # 11 min in all
  python3 $E/round49_exact_tally.py py/left_all.txt --mult split/v20b_b27_s3_lam3.txt,split/v20b_b27_s3_lam6.txt \
      runs/filt4_*.out > res/tally36.txt                     # 582 pairs: 407 CERTIFIED (1,497 lines), 175 OPEN (594), 455 words
  sed -n '/^# kept/,$p' res/tally36.txt | grep "^CERT3" > res/kept36_cert3.txt
  $H "ulimit -v 3000000; bin/permsep 8 res/kept36_cert3.txt > res/sep36_k8.txt"          # 0 SEP, 455 UNSEP
  grep -h "^KEEP" runs/filt4_*.out | awk '{print $3, $5, $7, 32, 3000000}' > mc/kept36_c32.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/kept36_c32.in > mc/kept36_c32.out"     # all 455: mincap > 32
  echo "xxxxxxyXXXXXYXXXXXYYYXyXy xxxxxxxxxxxyy XXXXXXXYxYxyyXXXXXYYYXy 27 3000000" > mc/dr2eq2.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/dr2eq2.in" ;;                           # the one DR2<=L = 2 pair: mincap 24
checks)
  python3 - "$E" "$RES" <<'PY'
import sys, re, gzip, random
sys.path.insert(0, sys.argv[1]); RES = sys.argv[2]
import round49_exact_gapfilter as G
from round47_exact_wordlib import Rel
# sigma = 2 strip / wrap-strip partners: T_2 must accept
acc = tot = 0
for ln in open(RES + '/round46_exact_validate.txt'):
    if not ln.startswith('PAIR'): continue
    f = ln.split()
    if '2P2<n' not in f[1]: continue
    W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = Rel(W)
    if not (R.c7() and not R.p3()): continue
    T = G.Rl(W, len(v) - 2 * (R.n - R.P[3])); tot += 1; acc += bool(G.tiling(T, v, u, 2))
print('sigma2 controls accepted', acc, 'of', tot)                                          # 18 of 18
rows = []
for t in ('v20b_b27', 'e562_b34', 'f3_b21'):
    for ln in gzip.open(RES + '/round46_exact_full_%s.cert.gz' % t, 'rt'):
        if ln.startswith('CERT2') and ' MULTI ' in ln:
            x = ln.split(); W = x[2]; u = x[x.index('u') + 1]
            for w in x[x.index('MULTI') + 1:]: rows.append((W, u, w.split('[')[0]))
random.seed(49); random.shuffle(rows); acc = 0
for W, u, v in rows[:40]:
    T = G.Rl(W, len(v)); acc += bool(G.tiling(T, v, u, 0))
print('sigma0 controls accepted', acc, 'of 40')                                            # 40 of 40
PY
  # C++ / Python agreement: 300 random words of the T_3 run and 40 random KEEP words
  (shuf -n 300 --random-source=<(yes 49) <(grep -h -E "^(KEEP|DROP)" runs/filt4_*.out); \
   grep -h "^KEEP" runs/filt4_*.out | shuf -n 40 --random-source=<(yes 7)) > py/xsample.txt
  python3 - "$E" py/xsample.txt <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import round49_exact_gapfilter as G
from round47_exact_wordlib import Rel
same = diff = 0
for ln in open(sys.argv[2]):
    f = ln.split(); verdict, W, u, v = f[0], f[2], f[4], f[6]
    R = Rel(W); T = G.Rl(W, len(v) - 3 * (R.n - R.P[3]))
    py = 'HANG' if not T.applicable(3) else ('KEEP' if G.tiling(T, v, u, 3) else 'DROP')
    same += py == verdict; diff += py != verdict
print('xcheck same', same, 'diff', diff)
PY
  ;;
sigma4)
  $H "ulimit -v 3000000; bin/tile cand split/v20b_b27_s4.txt 27 4 > runs/cand4_b27.out"          # 30 s
  $H "ulimit -v 3000000; bin/dr2only --full --noc3 --maxsig 4 certify3 split/v20b_b27_s4.txt 27 > runs/dr2_v20b_b27_s4.out"   # 17 min
  python3 - runs/cand4_b27.out runs/dr2_v20b_b27_s4.out <<'PY' > res/s4analysis.txt
import sys
def inv(w): return w[::-1].swapcase()
def canon(w): return min(min(w[i:] + w[:i], inv(w)[i:] + inv(w)[:i]) for i in range(len(w)))
dr2 = {}
for ln in open(sys.argv[2]):
    f = ln.split()
    if f and f[0] == 'CERT3':
        st = [x for x in ('EXACT1', 'MULTI', 'U3SITE', 'SKIP-BUDGET') if x in f]
        dr2[(f[2], f[f.index('s') + 1])] = (st[0] if st else '?', [t.split('[')[0] for t in f[f.index('MULTI') + 1:]] if 'MULTI' in f else [])
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0] != 'CAND': continue
    W, s0, u = f[2], f[4], f[f.index('u') + 1]; kept = f[f.index('kept') + 2:]
    st, multi = dr2[(W, s0)]; known = {canon(x) for x in multi} | {canon(u)}
    rest = [v for v in kept if canon(v.split('[')[0]) not in known]
    cat = st if st in ('U3SITE', 'SKIP-BUDGET') else ('S4-OPEN' if rest else 'S4-NONE')
    print('S4 W %s s %s u %s lines %s dr2 %s dr2multi %d weakC4 %s T4kept %s outsideDR2 %d %s' % (W, s0, u, f[f.index('lines') + 1],
          st, len(multi), f[f.index('cands') + 1], f[f.index('kept') + 1], len(rest), cat) + ''.join(' NEW4:' + v for v in rest))
PY
  ;;
q3)
  for b in v22_b24_s3_lam1 v22_b24_s3_lam4 v22_b24_s4; do
    $H "ulimit -v 3000000; bin/dr2only --full --noc3 --maxsig 4 certify3 split/$b.txt 28 > runs/dr2_$b.out"; done
  grep -h " MULTI " runs/dr2_v22_b24_*.out | python3 -c '
import sys
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]
    for t in f[f.index("MULTI") + 1:]: print(W, u, t.split("[")[0], 28, 3000000)' > mc/v22_multi.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/v22_multi.in > mc/v22_multi.out"        # mincap 19, 22, 21, 28
  for b in v22_b24_s3_lam1 v22_b24_s3_lam4; do                                              # weak C3, then T_3 (5 min in all)
    $H "ulimit -v 3000000; bin/dr3 --full certify3 split/$b.txt 28 > runs/c3_$b.out"
    grep " CAND3" runs/c3_$b.out > runs/c3_${b}_cand.txt
    $H "ulimit -v 3000000; bin/tile test runs/c3_${b}_cand.txt 3 > runs/t3_$b.out"
    python3 $E/round49_exact_tally.py runs/c3_${b}_cand.txt runs/t3_$b.out > res/tally_$b.txt
    sed -n '/^# kept/,$p' res/tally_$b.txt | grep "^CERT3" > res/kept_$b.txt; done   # lam1: 41 of 81 certified; lam4: 184 of 303
  python3 - <<'PY' > res/s4_new4_cert3.txt      # the sigma = 4 T_4-tileable words outside DR2^full of EXACT1 pairs (after step sigma4)
import sys
for ln in open('res/s4analysis.txt'):
    f = ln.split()
    if f and f[0] == 'S4' and 'S4-OPEN' in f:
        print('CERT3 W %s s %s L 27 u %s CAND4 ' % (f[2], f[4], f[6]) + ' '.join('NEW3:' + t[5:] for t in f if t.startswith('NEW4:')))
PY
  cat res/kept_v22_b24_s3_lam1.txt res/kept_v22_b24_s3_lam4.txt res/s4_new4_cert3.txt > res/sep_in_q3s4.txt
  $H "ulimit -v 3000000; bin/permsep 8 res/sep_in_q3s4.txt > res/sep_q3s4_k8.txt"          # 402 SEP, 147 UNSEP (1 min)
  python3 $E/round48_exact_sepcheck.py res/sep_q3s4_k8.txt ;;                               # 402 OK
q3b)
  for bL in e562_b32_s3_lam2:32 e562_b32_s3_lam5:32 f3_b21_s3_lam5:26; do                 # 4.5 min, 2.7 min, 7.5 min
    b=${bL%%:*}; L=${bL##*:}
    $H "ulimit -v 3000000; bin/dr3 --full certify3 split/$b.txt $L > runs/c3_$b.out"
    grep " CAND3" runs/c3_$b.out > runs/c3_${b}_cand.txt; done
  for b in e562_b32_s3_lam2 e562_b32_s3_lam5; do                                            # T_3: 2 min in all (F3: not run)
    $H "ulimit -v 3000000; bin/tile test runs/c3_${b}_cand.txt 3 > runs/t3_$b.out"
    python3 $E/round49_exact_tally.py runs/c3_${b}_cand.txt runs/t3_$b.out > res/tally_$b.txt
    sed -n '/^# kept/,$p' res/tally_$b.txt | grep "^CERT3" > res/kept_$b.txt; done          # lam2: 102 of 322; lam5: 23 of 76
  for b in e562_b32_s3_lam2 e562_b32_s3_lam5 f3_b21_s3_lam5; do                             # every DR2 word <= L (MULTI and CAND3)
    grep "^CERT3" runs/c3_$b.out | python3 -c '
import sys
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]; L = f[f.index("L") + 1]
    for t in f:
        if "[" in t: print(W, u, t.split("[")[0], L, 3000000)'; done > mc/q3b_dr2.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/q3b_dr2.in > mc/q3b_dr2.out"               # 17 words: 16 joined <= L, 1 not
  echo "xxxxxxyxyyxYxYXXy xxxxxxyXyxxxxyxxxxyxxxxy XXyXYXyXYYXXyXYYXXyXYY 44 3000000" > mc/f3_nonexact_hi.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/f3_nonexact_hi.in"                         # mincap 27, excess 3, ball 8
  python3 - "$E" xxxxxxyxyyxYxYXXy xxxxxxyXyxxxxyxxxxyxxxxy XXyXYXyXYYXXyXYYXXyXYY 26 <<'PY'    # independent check of row 7
import sys; sys.path.insert(0, sys.argv[1])
from round36_peak_frozen import connect, nbrs
from round36_peak_wh import ccanon
W, u, v, L = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
S = {ccanon(u)}; fr = [ccanon(u)]
while fr:
    nf = []
    for s in fr:
        for t in nbrs(W, s, L):
            if t not in S: S.add(t); nf.append(t)
    fr = nf
print('forward closure at cap', L, ':', len(S), 'words, lengths', sorted(len(s) for s in S), 'contains v:', ccanon(v) in S)
print('B-moves possible inside cap L (need |z| + 2 + |W| <= L):', min(len(s) for s in S) + 2 + len(W) <= L)
print('connect at cap', L, ':', connect(W, u, v, L), '; at cap', L + 1, ':', connect(W, u, v, L + 1))   # -1 ; 4
PY
  cat res/kept_e562_b32_s3_lam2.txt res/kept_e562_b32_s3_lam5.txt > res/sep_in_e562.txt
  $H "ulimit -v 3000000; bin/permsep 8 res/sep_in_e562.txt > res/sep_e562_k8.txt"            # 580 SEP, 49 UNSEP (30 s)
  python3 $E/round48_exact_sepcheck.py res/sep_e562_k8.txt                                    # 580 OK
  for b in e562_b32_s3_lam2 e562_b32_s3_lam5; do
    python3 $E/round49_exact_septally.py res/kept_$b.txt res/sep_e562_k8.txt | head -3; done # 193 / 46 pairs cleared; 27 / 7 open
  python3 - <<'PY' > py/xsample_e562.txt                                                     # Python vs C++ T_3: 180 words
import random
random.seed(49)
for fn in ['runs/t3_e562_b32_s3_lam2.out', 'runs/t3_e562_b32_s3_lam5.out']:
    K = [l for l in open(fn) if l.startswith('KEEP')]; D = [l for l in open(fn) if l.startswith('DROP')]
    for x in random.sample(K, min(40, len(K))) + random.sample(D, min(50, len(D))): print(x, end='')
PY
  python3 - "$E" py/xsample_e562.txt <<'PY'
import sys
sys.path.insert(0, sys.argv[1])
import round49_exact_gapfilter as G
from round47_exact_wordlib import Rel
same = diff = 0
for ln in open(sys.argv[2]):
    f = ln.split(); verdict, W, u, v = f[0], f[2], f[4], f[6]
    R = Rel(W); T = G.Rl(W, len(v) - 3 * (R.n - R.P[3]))
    py = 'HANG' if not T.applicable(3) else ('KEEP' if G.tiling(T, v, u, 3) else 'DROP')
    same += py == verdict; diff += py != verdict
print('xcheck same', same, 'diff', diff)                                                     # 180, 0
PY
  for b in f3_b21_s4 f3_b21_s3_lam2; do                                                      # DR2^full only: 5 min, 9 min
    $H "ulimit -v 3000000; bin/dr2only --full --noc3 --maxsig 4 certify3 split/$b.txt 26 > runs/dr2_$b.out"; done
  grep -h "^CERT3" runs/dr2_f3_b21_s4.out runs/dr2_f3_b21_s3_lam2.out | python3 -c '
import sys
for ln in sys.stdin:
    f = ln.split(); W = f[2]; u = f[f.index("u") + 1]; L = f[f.index("L") + 1]
    for t in f:
        if "[" in t: print(W, u, t.split("[")[0], L, 3000000)' > mc/q3b_dr2only.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/q3b_dr2only.in > mc/q3b_dr2only.out"       # 35 words: 33 joined <= 26, 2 not
  printf "xxxxxyXXyyxxYxyXY xxxxxyxxxyxxxyxxxyXXy XXYxYXyXXYxYXyXXYxYXyXYXy 44 3000000\nxxxxxyXYxyxyyxYxYXy xxxxxyxxxxyxxxxyxxxxyXYxyy XXyXYXyXYYXXyXYYXXyXYY 44 3000000\n" > mc/f3_nonexact2_hi.in
  $H "ulimit -v 3000000; bin/open42g --mincap mc/f3_nonexact2_hi.in"                       # mincap 28 and 29 (excess 3)
  python3 - "$E" <<'PY'                                       # independent check of the two (forward closure, B-move bound, connect)
import sys; sys.path.insert(0, sys.argv[1])
from round36_peak_frozen import connect, nbrs
from round36_peak_wh import ccanon
for W, u, v, mc in [('xxxxxyXXyyxxYxyXY', 'xxxxxyxxxyxxxyxxxyXXy', 'XXYxYXyXXYxYXyXXYxYXyXYXy', 28),
                    ('xxxxxyXYxyxyyxYxYXy', 'xxxxxyxxxxyxxxxyxxxxyXYxyy', 'XXyXYXyXYYXXyXYYXXyXYY', 29)]:
    S = {ccanon(u)}; fr = [ccanon(u)]
    while fr:
        nf = []
        for s in fr:
            for t in nbrs(W, s, 26):
                if t not in S: S.add(t); nf.append(t)
        fr = nf
    print(W, 'cap-26 forward closure', sorted(len(s) for s in S), 'contains v', ccanon(v) in S,
          'B-moves inside cap', min(len(s) for s in S) + 2 + len(W) <= 26, 'connect', [connect(W, u, v, c) for c in range(26, mc + 1)])
PY
  ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $ROOT/lean; nice -n 5 lake env lean ACResearch/Round49/ExactTile.lean ;;
esac
