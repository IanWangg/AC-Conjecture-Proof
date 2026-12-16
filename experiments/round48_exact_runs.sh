#!/bin/bash
# Round 48, track exact: reproduction of research/round-48-exact.md.  Run from a scratch directory (WD), not from the repository:
#   WD=/path/to/scratch bash experiments/round48_exact_runs.sh STEP
# Input (read only): Round 46's certificate results/round46_exact_full_v20b_b27.cert.gz (its SKIP-SIGMA lines).
# Steps:
#   build   bin/dr3 (round48_exact_dr3.cpp = round46_exact_dr2.cpp + certify3 / C3), bin/permsep, bin/open42 (round42_exact_open.cpp)
#   split   s3_lam0.txt (sigma 3, lambda3 0: 13,782 pairs / 25,587 lines), s3_lam36.txt (lambda3 3, 6: 3,818 / 9,665), s4.txt (40 / 572)
#   lam0    certify3 at L = 27 (26 min), independent C3 check (Python, 40 s), S_k separations (k <= 8, then 9 on the leftovers),
#           GAP quotients for the last 7, PERM certificates + Round 36 checker, mincap joins of the MULTI partners, U3SITE balls
#   lam36   certify3 (weak C3) of the lambda3 in {3, 6} pairs in two chunks (52 min), independent weak-C3 sample check, S_k
#           separations (k <= 7 on all, k = 8 on the leftovers), GAP quotients of degree >= 9 for pairs with <= 10 leftovers (12-minute
#           limit), MULTI joins, tally, compact HOM certificate + check
#   lean    compile lean/ACResearch/Round48/ExactS3.lean
set -e
export PYTHONDONTWRITEBYTECODE=1
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E"); RES=$ROOT/results
cd "${WD:?set WD to a scratch directory}"
mkdir -p bin runs u3 gap
H="nice -n 10 bash -c"
case "$1" in
build)
  g++ -O2 -std=c++17 -o bin/dr3 $E/round48_exact_dr3.cpp
  g++ -O2 -std=c++17 -o bin/permsep $E/round48_exact_permsep.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open42 $E/round42_exact_open.cpp ;;
split)
  python3 $E/round48_exact_split.py $RES/round46_exact_full_v20b_b27.cert.gz . ;;
lam0)
  $H "ulimit -v 3000000; bin/dr3 --full certify3 s3_lam0.txt 27 > runs/c3_lam0.out"
  python3 $E/round48_exact_c3check.py runs/c3_lam0.out > runs/c3check_lam0_all.txt          # 13767 agree, 0 differ
  grep " CAND3" runs/c3_lam0.out > runs/c3_lam0_cand.txt                                    # 28 pairs, 30 NEW3 words
  grep " MULTI" runs/c3_lam0.out > runs/c3_lam0_multi.txt                                   # 22 pairs
  $H "ulimit -v 3000000; bin/permsep 8 runs/c3_lam0_cand.txt > runs/sep_lam0.txt"           # 21 SEP, 9 UNSEP
  python3 $E/round48_exact_sepcheck.py runs/sep_lam0.txt
  python3 - <<'PY' > runs/unsep0_cert3.txt
d = {}
for l in open('runs/sep_lam0.txt'):
    f = l.split()
    if f and f[0] == 'UNSEP': d.setdefault((f[2], f[4]), []).append(f[6])
for (W, u), vs in d.items(): print('CERT3 W', W, 's', u, 'L 27 u', u, ' '.join('NEW3:' + v for v in vs))
PY
  awk '/^UNSEP/ {print $3, $5, $7, 37, 3000000}' runs/sep_lam0.txt > runs/mc_unsep0.in
  $H "ulimit -v 3000000; bin/open42 --mincap runs/mc_unsep0.in > runs/mc_unsep0.out"       # all > 37 (complete balls)
  $H "ulimit -v 3000000; bin/permsep 9 runs/unsep0_cert3.txt > runs/sep_lam0_k9.txt"        # 2 more SEP, 7 UNSEP
  python3 $E/round48_exact_gapsep.py gen runs/sep_lam0_k9.txt > gap/sep.g
  $H "ulimit -v 3000000; gap -q -o 2g gap/sep.g < /dev/null > gap/sepg.out"                 # 14 s: PSL(2,11), PSL(2,16), PSL(2,17), PSL(2,27)
  python3 $E/round48_exact_sep2perm.py R48S3L0 runs/sep_lam0.txt runs/sep_lam0_k9.txt > runs/perm_lam0.txt
  python3 $E/round48_exact_gapsep.py parse runs/sep_lam0_k9.txt gap/sepg.out R48S3L0G > runs/perm_lam0_gap.txt
  cat runs/perm_lam0.txt runs/perm_lam0_gap.txt | grep "^PERM" > runs/perm_all.txt
  python3 $E/round36_coord_sepcheck.py runs/perm_all.txt                                    # 30 PERM OK, ALL OK
  python3 $E/round36_coord_sepcheck.py $ROOT/certificates/round48_exact_s3_lam0_perm.txt
  python3 -c "
for ln in open('runs/c3_lam0.out'):
    if ln.startswith('CERT3') and ' MULTI' in ln:
        f = ln.split(); W = f[2]; L = int(f[f.index('L') + 1]); u = f[f.index('u') + 1]
        for t in f[f.index('MULTI') + 1:]: print(W, u, t.split('[')[0], L, 3000000)" > runs/mc_multi0.in
  $H "ulimit -v 3000000; bin/open42 --mincap runs/mc_multi0.in > runs/mc_multi0.out"       # 20 joined <= 27, 2 not
  grep ">27" runs/mc_multi0.out | awk '{print $3, $5, $7, 40, 3000000}' > runs/mc_multi0_hi.in
  $H "ulimit -v 3000000; bin/open42 --mincap runs/mc_multi0_hi.in > runs/mc_multi0_hi.out" # both at cap 28
  python3 - $E <<'PY'                                                                     # independent check of the 2 non-exact pairs
import sys; sys.path.insert(0, sys.argv[1])
from round36_peak_frozen import connect, nbrs
from round36_peak_wh import cred, ccanon, inv
u = 'xxyxxyxxyxxyxxyxyxy'
for W, v in [('xxxxxxxyXXXXYYxyxxyxyyy', 'XXXXXXXYYYxyxxyxyyxxxxYXXXY'), ('xxxxxxxyXXXXyyyxyxxyxYY', 'XXXXXXXyyxyxxyxYYYxxxxYXXXY')]:
    C = sum(ccanon(cred((We[j:] + We[:j])[l:])) == ccanon(u) for We in (W, inv(W)) for j in range(len(W)) for l in range(1, len(W)))
    print(W, 'path cap 28:', connect(W, u, v, 28), 'cap 27:', connect(W, u, v, 27), 'F(u) <= 27:', len(nbrs(W, u, 27)), 'C(u):', C, 'B(u) needs cap >=', len(u) + 2 + len(W))
PY
  python3 - $E <<'PY' > u3/ball15.in
import sys; sys.path.insert(0, sys.argv[1]); from round47_exact_wordlib import Rel
seen = set()
for ln in open('runs/c3_lam0.out'):
    if ln.startswith('CERT3') and ' U3SITE' in ln:
        f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; L = int(f[f.index('L') + 1])
        if (W, u) in seen: continue
        seen.add((W, u)); R = Rel(W); cap = min(60, max(L, len(u)) + 2 * R.m + 4); print(W, u, cap, 400000, cap)
PY
  $H "ulimit -v 3000000; bin/open42 --ballwords u3/ball15.in > u3/ball15.out"
  python3 $E/round47_exact_u3scan.py u3/ball15.out                                           # 2 of 15 with a strongly reduced u'
  printf "xxxxyXXyxYxyxYXXXXYY xxxxyXXyxYXXXXy 1\nxxyXXyxxyXYXyXYxxYXXYY xxyXXyxxyXYxxYXXy 1\n" > u3/strong2.txt
  $H "ulimit -v 3000000; bin/dr3 --full certify3 u3/strong2.txt 27 > u3/strong2.out"
  printf "xxxxyXXyxYxyxYXXXXYY xxxxxyxYXXXXYYY xxxxyXXyxYXXXXy 27 3000000\nxxyXXyxxyXYXyXYxxYXXYY xxxYXXyyyxxyXXyxY xxyXXyxxyXYxxYXXy 27 3000000\n" > u3/mc_strong2.in
  $H "ulimit -v 3000000; bin/open42 --mincap u3/mc_strong2.in" ;;
lam36)
  for K in 0 1; do $H "ulimit -v 3000000; timeout 5000 bin/dr3 --full certify3 s3_lam36.txt 27 $K 2 > runs/c3_lam36_$K.out"; done   # 36 + 16 min
  cat runs/c3_lam36_0.out runs/c3_lam36_1.out > runs/c3_lam36.out
  grep " CAND3" runs/c3_lam36.out > runs/c3_lam36_cand.txt                                  # 3,195 pairs, 740,371 NEW3 words
  python3 $E/round48_exact_c3check36.py runs/c3_lam36.out 150 4848                          # independent weak C3 on a sample
  $H "ulimit -v 3000000; bin/permsep 7 runs/c3_lam36_cand.txt > runs/sep_lam36_k7.txt"      # 541,698 SEP, 198,673 UNSEP (90 s)
  python3 $E/round48_exact_sepcheck.py runs/sep_lam36_k7.txt
  python3 $E/round48_exact_homcert.py left runs/sep_lam36_k7.txt > runs/left36_cert3.txt    # leftovers, fewest first
  $H "ulimit -v 3000000; timeout 1200 bin/permsep 8 runs/left36_cert3.txt > runs/sep_lam36_k8.txt"   # 20-minute limit (partial)
  python3 $E/round48_exact_sepcheck.py runs/sep_lam36_k8.txt
  python3 $E/round48_exact_tally36.py runs/c3_lam36.out --sep runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt --mcin runs/mc_multi36.in
  $H "ulimit -v 3000000; bin/open42 --mincap runs/mc_multi36.in > runs/mc_multi36.out"     # 2 partners: mincap 26, 25
  python3 $E/round48_exact_tally36.py runs/c3_lam36.out --sep runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt --mincap runs/mc_multi36.out
  python3 $E/round48_exact_homcert.py make runs/c3_lam36.out runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt > runs/homcert36.txt
  python3 $E/round48_exact_homcert.py left runs/sep_lam36_k8.txt > gap/left36.txt              # 1,348 pairs, 74,890 words
  rm -f gap/gapres36.txt; python3 $E/round48_exact_gaphom.py gen gap/left36.txt 10 gap/gapres36.txt > gap/sep36.g   # 906 pairs
  $H "ulimit -v 3000000; timeout 720 gap -q -o 2g gap/sep36.g < /dev/null > gap/sep36.log 2>&1" || true
  python3 $E/round48_exact_gaphom.py hom gap/gapres36.txt runs/c3_lam36.out runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt > runs/gaphom36.txt
  cat runs/homcert36.txt runs/gaphom36.txt | grep "^HOM" > runs/hom36_all.txt
  python3 $E/round48_exact_homcert.py check runs/c3_lam36.out runs/hom36_all.txt
  python3 $E/round48_exact_tally36.py runs/c3_lam36.out --sep runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt --homok runs/gaphom36.txt --mcin runs/mc_multi36c.in > /dev/null
  $H "ulimit -v 3000000; bin/open42 --mincap runs/mc_multi36c.in > runs/mc_multi36c.out"   # 5 further DR2 words: mincap 13, 17, 25, 26, 27
  python3 $E/round48_exact_tally36.py runs/c3_lam36.out --sep runs/sep_lam36_k7.txt runs/sep_lam36_k8.txt --homok runs/gaphom36.txt --mincap runs/mc_multi36c.out
  python3 $E/round48_exact_homcert.py check $RES/round48_exact_s3_lam36.cert.gz $ROOT/certificates/round48_exact_s3_lam36_hom.txt
  python3 - $E <<'PY' > u3/ball36.in
import sys; sys.path.insert(0, sys.argv[1]); from round47_exact_wordlib import Rel
seen = set()
for ln in open('runs/c3_lam36.out'):
    if ln.startswith('CERT3') and ' U3SITE' in ln:
        f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; L = int(f[f.index('L') + 1])
        if (W, u) in seen: continue
        seen.add((W, u)); R = Rel(W); cap = min(60, max(L, len(u)) + 2 * R.m + 4); print(W, u, cap, 400000, cap)
PY
  $H "ulimit -v 3000000; bin/open42 --ballwords u3/ball36.in > u3/ball36.out"              # 70 complete balls, 330 MB
  python3 $E/round47_exact_u3scan.py u3/ball36.out > u3/u3scan36.txt ;;                      # dehnred 1, strong 0 on all 70
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $ROOT/lean; nice -n 5 lake env lean ACResearch/Round48/ExactS3.lean ;;
esac
