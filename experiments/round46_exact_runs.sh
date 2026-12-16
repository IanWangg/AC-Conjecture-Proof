#!/bin/bash
# Round 46, track exact: reproduction of research/round-46-exact.md.  Run from a scratch directory (WD), not from the repository:
#   WD=/path/to/scratch bash experiments/round46_exact_runs.sh STEP
# Inputs (read only): Round 44 Q2 lines files ($Q44 = exact44/q2: lines_TAG.txt for TAG in v22_b24 f3_b21 e562_b32 v20b_b25
# v20b_b26 v20b_b27), Round 45's E562 bwl 34 lines ($Q45 = exact45/q2/lines_e562_b34.txt), Round 45's samples, Python
# certificates and ball files ($X45 = exact45/q1: cs_TAG.txt, cs_TAG.cert, val_all.ball, dc.ball), Round 43's end checkpoint of
# V20b bwl 27 L 27 ($X43/runs/ck2.bin) and its seed files.
# Steps:
#   build     compile round46_exact_dr2.cpp (bin/dr2), round42_exact_open.cpp (bin/open42), round43_exact_open.cpp (bin/open43),
#             the --capbudget build of round43 (bin/open46), round42_exact_sepbatch.c
#   validate  C++ DR_2 against Round 45's Python on its five 3,000-line samples (same flags as the Python: no --full) and on the
#             complete V22 bwl 24 / F3 bwl 21 closures; the samples again with --full (section 2.1)
#   pairs     Round 44's 18 CAPCLOSED pairs with 2P2 < n against DR_2 --full (section 2.1)
#   compare   independent check: Round 45's ball files (open42 --ballwords) against DR_2 --full (section 2.1)
#   certall   every closure line in the Theorem S range, DR_2 --full (section 2.2); mincap: open42 --mincap on the MULTI partners
#   cap8      resume Round 43's end checkpoint with --capcls at cap + 8 (ball budget 20,000); cap8b: the same with --capbudget
#   p2        phase 2 (family test) on an extended signature (DIR = c8 or c8b); sep: separation of new FAMOPEN cases + both checkers
#   lean      compile lean/ACResearch/Round46/ExactS.lean and print the axioms of every theorem
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
SCR=${SCR:-/tmp/claude-0/s/481689775154/scratchpad}
Q44=${Q44:-$SCR/exact44/q2}; Q45=${Q45:-$SCR/exact45/q2}; X45=${X45:-$SCR/exact45/q1}; X43=${X43:-$SCR/exact43}
cd "${WD:?set WD to a scratch directory}"
mkdir -p bin val q2 c8/seeds c8b sep
H="nice -n 10 bash -c"
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -Wall -o bin/dr2 $E/round46_exact_dr2.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open42 $E/round42_exact_open.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open43 $E/round43_exact_open.cpp
  bash $E/round46_exact_capbudget.sh bin/open46
  gcc -O2 -o bin/sepbatch $E/round42_exact_sepbatch.c ;;
validate)
  for a in "v22_b24 28" "f3_b21 26" "e562_b32 32" "v20b_b25 26" "v20b_b27 27"; do set -- $a
    $H "ulimit -v 3000000; bin/dr2 certify $X45/cs_$1.txt $2 > val/cs_$1.c0"                  # 10-60 s each
    python3 - $X45/cs_$1.cert val/cs_$1.c0 <<'PY'
import sys, collections
def st(fn):
    d = {}
    for ln in open(fn):
        if not ln.startswith('CERT2'): continue
        f = ln.split(); key = (f[2], f[4])
        s = next(x for x in ('SKIP-SIGMA', 'U3SITE', 'SKIP-TIME', 'SKIP-BUDGET', 'EXACT1', 'MULTI') if x in f)
        d[key] = (s, tuple(sorted(t.split('[')[0] for t in f[f.index('MULTI') + 1:])) if s == 'MULTI' else ())
    return d
a, b = st(sys.argv[1]), st(sys.argv[2]); c = collections.Counter()
for k in a:
    if k not in b: c['missing'] += 1
    elif a[k] == b[k]: c['same ' + a[k][0]] += 1
    else:
        c[a[k][0] + ' -> ' + b[k][0]] += 1
        if a[k][0] != 'SKIP-TIME': print('DIFF', k, a[k], b[k])
print(sys.argv[2], dict(c))
PY
    $H "ulimit -v 3000000; bin/dr2 --full certify $X45/cs_$1.txt $2 > val/cs_$1.cF"; done
  $H "ulimit -v 3000000; bin/dr2 certify $Q44/lines_v22_b24.txt 28 > val/full_v22_b24.c0"         # 10.5 s
  $H "ulimit -v 3000000; bin/dr2 certify $Q44/lines_f3_b21.txt 26 > val/full_f3_b21.c0" ;;        # 36 s
pairs)
  grep '^CAPCLOSED' $ROOT/results/round44_exact_twolayer.txt | grep ' 2P2<n ' > val/cc_lt.txt          # the 18 pairs with 2P2 < n
  $H "ulimit -v 3000000; bin/dr2 --full --steps 50000000 pairs val/cc_lt.txt > val/pairs_lt.out"       # 37 s
  # Round 45's six misses with 2P2 >= n (section 2.1)
  grep -E "^TWOLAYER W (xxxxxxxxxxxyyyXYXXYYYYYYY .* u (YYxxxxxxxxxx|Yxxxxxxxxxx) |xxxxxxxxxxxyyyyXYYYXYXYYYYY .* u (XXXXXXXXXXy|XXXXXXXXXXyy) |xxxxxyxxxxyxxxxyXyxYxYXyyxY .* u YxyXyXYxxxxxyxxxxyX |xxxxxxxxxxyXXyyXYYXYXXXyy .* u XYXXXyy )" $ROOT/results/round44_exact_twolayer.txt > val/miss6.txt
  $H "ulimit -v 3000000; bin/dr2 --full --steps 20000000 pairs val/miss6.txt > val/miss6.out"        # 36 s
  grep -v "xxxxxxxxxxyXXyyXYYXYXXXyy\|xxxxxyxxxxyxxxxyXyxYxYXyyxY" val/miss6.txt > val/miss4.txt        # the four budget hits
  $H "ulimit -v 3000000; timeout 420 bin/dr2 --full --steps 200000000 pairs val/miss4.txt > val/miss6b.out" ;;
compare)
  for b in dc val_all; do $H "ulimit -v 3000000; timeout 480 bin/dr2 --full --steps 50000000 compare $X45/$b.ball > val/cmp_$b.txt"; done ;;
certall)
  for a in "v20b_b27 27 $Q44" "e562_b34 34 $Q45" "e562_b32 32 $Q44" "v20b_b26 26 $Q44" "v20b_b25 26 $Q44" "f3_b21 26 $Q44" "v22_b24 28 $Q44"; do set -- $a
    $H "ulimit -v 3000000; timeout 4800 bin/dr2 --full certify $3/lines_$1.txt $2 > q2/full_$1.cert 2> q2/full_$1.err"; done ;;
mincap)
  python3 -c "
import sys
for fn in sys.argv[1:]:
    for ln in open(fn):
        if ln.startswith('CERT2') and 'MULTI' in ln:
            f = ln.split(); W = f[2]; L = int(f[f.index('L') + 1]); u = f[f.index('u') + 1]
            for t in f[f.index('MULTI') + 1:]: print(W, u, t.split('[')[0], L, 3000000)" q2/full_*.cert > q2/multi.in
  $H "ulimit -v 3000000; bin/open42 --mincap q2/multi.in > q2/multi.out" ;;
cap8|cap8b)
  D=$PWD/$1; cp $X43/seeds/v20b_f0_c28.seeds $X43/seeds/v20b_f1_c28.seeds $D/ 2>/dev/null || true
  # caps.txt: the 112 non-torus non-exact classes of Round 45 (results/round45_exact_capcls.txt) at Round 45's cap + 4 + 4
  test -s $D/caps.txt || { echo "put caps.txt (W CAP lines) into $D"; exit 1; }
  B=bin/open43; CB=""; [ "$1" = cap8b ] && { B=bin/open46; CB="--capbudget ${CAPB:-100000}"; }
  REF='1,3,0,-1;-1,0,1,1;-1,0,0,-1'
  BFS="--exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 3000000 --symbfs --symconnect --descend"
  $H "ulimit -v 3000000; timeout 5000 $B $CB $BFS --sig $D/sig_cap.txt --dumpclasses $D/cls_cap.txt --resume $X43/runs/ck2.bin --capcls $D/caps.txt $D/v20b_f0_c28.seeds $D/v20b_f1_c28.seeds > $D/seg.txt 2> $D/seg.err" ;;
p2)
  D=$PWD/${DIR:-c8}
  $H "ulimit -v 3000000; timeout 3000 bin/open42 --exacttorus --ref '1,3,0,-1;-1,0,1,1;-1,0,0,-1' --wl 21 --bwl 27 --L 27 --famtest 31 100000 --famtestmax 20000 --famshow 100000 --infstab $D/inf_cap.txt --symbfs --symconnect --famfromsig $D/sig_cap.txt $D/cls_cap.txt > $D/p2.txt 2> $D/p2.err" ;;
sep)
  # new FAMOPEN lines against Round 45's FAM list (exact45/q3cap/fam45.sorted) -> cases / reuse -> sepbatch -> certificate
  export LC_ALL=C; D=$PWD/${DIR:-c8}; mkdir -p $D/sep
  (cd $D && grep -E '^(FAMOPEN|FAMESC)' p2.txt | sort > fam46.sorted && comm -13 ${PREV:-$SCR/exact45/q3cap/fam45.sorted} fam46.sorted > fam_new.txt
   comm -23 ${PREV:-$SCR/exact45/q3cap/fam45.sorted} fam46.sorted > fam_gone.txt
   grep '^FAMOPEN' fam_new.txt > fam_new_open.txt || true
   python3 $E/round37_exact_sep.py cases v20b27cap8 fam_new_open.txt > sep/cases.txt
   python3 $E/round37_exact_sep.py reuse sep/cases.txt --prev $ROOT/certificates/round45_exact_v20b27cap_sep.txt > sep/reuse.txt
   awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/reuse.txt > sep/new.txt
   $H "ulimit -v 3000000; $WD/bin/sepbatch P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43 < sep/new.txt > sep/sepout.txt"
   python3 $E/round37_exact_sep.py assemble sep/reuse.txt sep/sepout.txt /dev/null > sep/cert.txt)
  (cd $ROOT && python3 experiments/round36_coord_sepcheck.py certificates/round46_exact_v20b27cap8_sep.txt | tail -2 &&
   python3 experiments/round42_exact_sepcheck2.py certificates/round46_exact_v20b27cap8_sep.txt) ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH
  (cd $ROOT/lean && nice -n 5 lake env lean ACResearch/Round46/ExactS.lean)
  cp $ROOT/lean/ACResearch/Round46/ExactS.lean ExactS_axioms.lean; sed -i '$d' ExactS_axioms.lean
  for t in $(grep -oP '^theorem \K[A-Za-z_]+' ExactS_axioms.lean); do echo "#print axioms $t" >> ExactS_axioms.lean; done
  echo "end ACResearch.Round46.ExactS" >> ExactS_axioms.lean
  (cd $ROOT/lean && nice -n 5 lake env lean $OLDPWD/ExactS_axioms.lean) ;;
*) echo "unknown step"; exit 1 ;;
esac
