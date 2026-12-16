#!/bin/bash
# Round 45, track exact: reproduction of research/round-45-exact.md.  Run from a scratch directory (WD), not from the repository:
#   WD=/path/to/scratch bash experiments/round45_exact_runs.sh STEP
# Inputs (read only): Round 44 Q2 pk/lines files ($Q44 = exact44/q2: pk_TAG.txt, lines_TAG.txt for TAG in v22_b24 f3_b21 e562_b32
# v20b_b25 v20b_b26 v20b_b27), Round 43's end checkpoint of V20b bwl 27 L 27 ($X43/runs/ck2.bin) and seed files ($X43/seeds).
# Steps:
#   build     compile round42_exact_open.cpp (balls, phase 2), round43_exact_open.cpp (--resume/--capcls), round42_exact_sepbatch.c
#   pairs     Round 44's TWOLAYER / CAPCLOSED pairs against DR_1 and DR_2 (section 2.1)
#   census    sigma_max census of the C(7) \ P3 lines (section 2.4)
#   validate  200 random C(7) \ P3 lines with 2P2 < n: balls of cap LM + 2m + 2 vs DR_2 (section 2.2)
#   dccheck   the double-cap classes of Round 44: balls vs DR_2 with non-singular cores, 100 s per line (section 2.2)
#   certify   conditional certificates on samples of closure lines (section 2.3); certsing: the same with singular cores;
#   mincap    open42 --mincap for the MULTI partners; e34: E562 bwl 34 lines, pk, census and certify sample
#   full      every line of V22 bwl 24 and F3 bwl 21 (complete closures), same protocol, then --mincap (section 2.3)
#   nonc7     non-C(7) lines of V20b bwl 27: extraction, balls at cap and cap + 4, comparison (sections 3.1-3.2)
#   capcls    resume Round 43's end checkpoint with --capcls for the non-exact classes (section 3.3)
#   p2        phase 2 (family test) on the extended signature; sep: separation of the new FAMOPEN cases + both checkers
#   lean      compile lean/ACResearch/Round45/ExactStrip.lean
set -e
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
SCR=${SCR:-/tmp/claude-0/s/481689775154/scratchpad}
Q44=${Q44:-$SCR/exact44/q2}; X43=${X43:-$SCR/exact43}
cd "${WD:?set WD to a scratch directory}"
mkdir -p bin q1 q3 q3cap/seeds q3cap/sep
H="nice -n 10 bash -c"
DR2="python3 $E/round45_exact_dr2.py"
case "$1" in
build)
  g++ -O2 -march=native -std=c++17 -o bin/open42 $E/round42_exact_open.cpp
  g++ -O2 -march=native -std=c++17 -o bin/open43 $E/round43_exact_open.cpp
  gcc -O2 -o bin/sepbatch $E/round42_exact_sepbatch.c ;;
pairs)
  $DR2 pairs $ROOT/results/round44_exact_twolayer.txt > q1/pairs.txt ;;                       # 101 s
census)
  for a in "v22_b24 28" "f3_b21 26" "e562_b32 32" "v20b_b25 26" "v20b_b26 26" "v20b_b27 27"; do set -- $a
    echo "$1 L $2: $(python3 $E/round45_exact_census.py $Q44/pk_$1.txt $Q44/lines_$1.txt $2)"; done ;;
validate)
  for t in v22_b24 f3_b21 e562_b32 v20b_b25 v20b_b27; do $DR2 lines $Q44/lines_$t.txt 45 40 0 2 lt; done > q1/val_all.in
  $H "ulimit -v 3000000; timeout 2400 bin/open42 --ballwords q1/val_all.in > q1/val_all.ball"             # 109 s
  TLIM=60 $H "ulimit -v 3000000; $DR2 compare q1/val_all.ball > q1/val_all.cmp" ;;                      # 42 s
dccheck)
  # input q1/dc.in: one line "W u CAP 400000 LM" per distinct (W, u) of the CAPCLOSED 2P2 < n pairs, LM = max(|u|, 3(n-P3)-1),
  # CAP = min(60, LM + 2m + 2) (listed in results/round45_exact_validate.txt)
  $H "ulimit -v 3000000; timeout 1200 bin/open42 --ballwords q1/dc.in > q1/dc.ball"
  TLIM=100 DR2SING=0 $H "ulimit -v 3000000; $DR2 compare q1/dc.ball > q1/dc.cmp" ;;                # 218 s
certify)
  # 3,000 random lines per closure (random.Random(45)), non-singular cores, 8 s per (W, u), 8 minutes per closure
  for a in "v22_b24 28" "f3_b21 26" "e562_b32 32" "v20b_b25 26" "v20b_b26 26" "v20b_b27 27"; do set -- $a
    python3 -c "import random; L=[x for x in open('$Q44/lines_$1.txt').read().split('\n') if x]; random.Random(45).shuffle(L); print('\n'.join(L[:3000]))" > q1/cs_$1.txt
    DR2SING=0 TLIM=8 $H "ulimit -v 3000000; timeout 480 $DR2 certify q1/cs_$1.txt $2 > q1/cs_$1.cert"; done ;;
certsing)
  # the same samples with singular cores (empty rungs, copy segments), 400 s per closure (stopped after F3, E562 in this round)
  for a in "f3_b21 26" "e562_b32 32" "v20b_b27 27" "v20b_b25 26" "v22_b24 28"; do set -- $a
    DR2SING=1 TLIM=8 $H "ulimit -v 3000000; timeout 400 $DR2 certify q1/cs_$1.txt $2 > q1/csS_$1.cert" || true; done
  # status per pair (W, s): singular rerun against the certify run
  python3 -c "
import sys, collections
def st(fn):
    d = {}
    for ln in open(fn):
        if ln.startswith('CERT2'):
            f = ln.split(); d[(f[2], f[4])] = next(x for x in ('SKIP-SIGMA', 'U3SITE', 'SKIP-TIME', 'EXACT1', 'MULTI') if x in f)
    return d
tot = collections.Counter()
for tag in sys.argv[1:]:
    a = st('q1/cs_%s.cert' % tag); b = st('q1/csS_%s.cert' % tag); c = collections.Counter()
    for k, y in b.items(): c['same ' + a[k] if a[k] == y else a[k] + ' -> ' + y] += 1
    print('csS_%s.cert' % tag, dict(c)); tot += c
print('TOTAL', dict(tot))" e562_b32 f3_b21 v20b_b27 > q1/csS_compare.txt ;;
mincap)
  python3 -c "
import sys
for fn in sys.argv[1:]:
    for ln in open(fn):
        if ln.startswith('CERT2') and 'MULTI' in ln:
            f = ln.split(); W = f[2]; L = int(f[f.index('L') + 1]); u = f[f.index('u') + 1]
            for t in f[f.index('MULTI') + 1:]: print(W, u, t.split('[')[0], L, 3000000)" q1/cs_*.cert > q1/multi.in
  $H "ulimit -v 3000000; bin/open42 --mincap q1/multi.in > q1/multi.out" ;;
e34)
  # E562 bwl 34 L 34 (Round 44's closure): lines from the signature, piece data, census, certify sample
  awk '$1=="C"{print $3, $4}' ${SIG34:-$SCR/exact44/runs/sig_e562_b34_L34_s2.txt} > q1/lines_e562_b34.txt
  awk '{print $1}' q1/lines_e562_b34.txt | sort -u > q1/cls_e562_b34.txt
  g++ -O2 -march=native -std=c++17 -o bin/pk $E/round44_exact_pk.cpp
  $H "ulimit -v 3000000; bin/pk < q1/cls_e562_b34.txt > q1/pk_e562_b34.txt"
  python3 $E/round45_exact_census.py q1/pk_e562_b34.txt q1/lines_e562_b34.txt 34
  python3 -c "import random; L=[x for x in open('q1/lines_e562_b34.txt').read().split('\n') if x]; random.Random(45).shuffle(L); print('\n'.join(L[:3000]))" > q1/cs_e562_b34.txt
  DR2SING=0 TLIM=8 $H "ulimit -v 3000000; timeout 600 $DR2 certify q1/cs_e562_b34.txt 34 > q1/cs_e562_b34.cert"     # 84 s
  python3 -c "
import sys
for ln in open(sys.argv[1]):
    if ln.startswith('CERT2') and 'MULTI' in ln:
        f = ln.split(); W = f[2]; L = int(f[f.index('L') + 1]); u = f[f.index('u') + 1]
        for t in f[f.index('MULTI') + 1:]: print(W, u, t.split('[')[0], L, 3000000)" q1/cs_e562_b34.cert > q1/multi34.in
  $H "ulimit -v 3000000; bin/open42 --mincap q1/multi34.in > q1/multi34.out" ;;
full)
  for a in "v22_b24 28 900" "f3_b21 26 1200"; do set -- $a
    DR2SING=0 TLIM=8 $H "ulimit -v 3000000; timeout $3 $DR2 certify $Q44/lines_$1.txt $2 > q1/full_$1.cert" || true; done   # 526 s, 9-10 min
  python3 -c "
import sys
for fn in sys.argv[1:]:
    for ln in open(fn):
        if ln.startswith('CERT2') and 'MULTI' in ln:
            f = ln.split(); W = f[2]; L = int(f[f.index('L') + 1]); u = f[f.index('u') + 1]
            for t in f[f.index('MULTI') + 1:]: print(W, u, t.split('[')[0], L, 3000000)" q1/full_v22_b24.cert q1/full_f3_b21.cert > q1/multiF.in
  $H "ulimit -v 3000000; bin/open42 --mincap q1/multiF.in > q1/multiF.out" ;;
nonc7)
  python3 $E/round45_exact_nonc7.py $Q44/pk_v20b_b27.txt $Q44/lines_v20b_b27.txt q3/nonc7_pairs.txt
  awk '{L=27; c=(length($2)>L?length($2):L); if (c+4<=60) print $1, $2, c, 100000, L}' q3/nonc7_pairs.txt > q3/all_small.in
  awk '{L=27; c=(length($2)>L?length($2):L); if (c+4<=60) print $1, $2, c+4, 300000, L}' q3/nonc7_pairs.txt > q3/all_big.in
  $H "ulimit -v 3000000; timeout 3000 bin/open42 --ballwords q3/all_small.in > q3/all_small.ball"       # 310 s
  $H "ulimit -v 3000000; timeout 3000 bin/open42 --ballwords q3/all_big.in > q3/all_big.ball"           # 1708 s
  $H "ulimit -v 3000000; $DR2 nccmp q3/nonc7_pairs.txt $Q44/lines_v20b_b27.txt q3/all_small.ball q3/all_big.ball > q3/nccmp.out" ;;
capcls)
  # classes: the NONEXACT lines of q3/nccmp.out, cap = the larger ball's cap (maximum per class), torus class x^11 y^2 left out
  grep '^NONEXACT' q3/nccmp.out | awk '{n=0; for(i=1;i<=NF;i++) if($i=="cap"){n++; if(n==2) c=$(i+1)}; sub(":","",c); W=$6;
    if (!(W in m) || c+0>m[W]) m[W]=c+0} END {for (W in m) print W, m[W]}' | sort | grep -vE '^x+[yY]+ ' > q3cap/caps.txt
  cp $X43/seeds/v20b_f0_c28.seeds $X43/seeds/v20b_f1_c28.seeds q3cap/seeds/     # the checkpoint stores the relative seed paths
  REF='1,3,0,-1;-1,0,1,1;-1,0,0,-1'
  BFS="--exacttorus --ref '$REF' --wl 21 --bwl 27 --L 27 --budget 20000 --depth 60 --hub --hslack 4 --hbudget 30000 --reenter --twl 40 --show 30 --hubshow 100000 --maxnodes 3000000 --symbfs --symconnect --descend"
  (cd q3cap && $H "ulimit -v 3000000; timeout 3600 stdbuf -oL ../bin/open43 $BFS --sig sig_cap.txt --dumpclasses cls_cap.txt --resume $X43/runs/ck2.bin --capcls caps.txt seeds/v20b_f0_c28.seeds seeds/v20b_f1_c28.seeds > seg.txt 2> seg.err") ;;  # 140 s
p2)
  (cd q3cap && $H "ulimit -v 3000000; timeout 3000 ../bin/open42 --exacttorus --ref '1,3,0,-1;-1,0,1,1;-1,0,0,-1' --wl 21 --bwl 27 --L 27 --famtest 31 100000 --famtestmax 20000 --famshow 100000 --infstab inf_cap.txt --symbfs --symconnect --famfromsig sig_cap.txt cls_cap.txt > p2.txt") ;;  # 92 s
sep)
  export LC_ALL=C
  (cd q3cap && grep -E '^(FAMOPEN|FAMESC)' p2.txt | sort > fam45.sorted && comm -13 $X43/runs/fam43.sorted fam45.sorted > fam_new.txt
   grep '^FAMOPEN' fam_new.txt > fam_new_open.txt
   python3 $E/round37_exact_sep.py cases v20b27cap fam_new_open.txt > sep/cases.txt
   python3 $E/round37_exact_sep.py reuse sep/cases.txt --prev $ROOT/certificates/round42_exact_v20b27_sep.txt > sep/reuse.txt
   awk '$1=="NEW"{print $2, "X", $3, $4, $5}' sep/reuse.txt > sep/new.txt
   $H "ulimit -v 3000000; ../bin/sepbatch P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 P19 S19 P23 S23 P29 S29 P31 S31 P37 S37 P41 S41 P43 S43 < sep/new.txt > sep/sepout.txt"
   python3 $E/round37_exact_sep.py assemble sep/reuse.txt sep/sepout.txt /dev/null > sep/cert.txt)
  (cd $ROOT && python3 experiments/round36_coord_sepcheck.py certificates/round45_exact_v20b27cap_sep.txt | tail -2 &&
   python3 experiments/round42_exact_sepcheck2.py certificates/round45_exact_v20b27cap_sep.txt) ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; (cd $ROOT/lean && nice -n 5 lake env lean ACResearch/Round45/ExactStrip.lean) ;;
*) echo "unknown step $1"; exit 1 ;;
esac
