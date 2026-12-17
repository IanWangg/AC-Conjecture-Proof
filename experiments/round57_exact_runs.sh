#!/bin/bash
# Round 57, track exact: reproduction of every run of research/round-57-exact.md.
# usage: round57_exact_runs.sh SECTION   (sections in order: inputs build swap ctl py extra check rd b2526 e34 gap cert lean q3)
# Working directory: $WD (scratch); heavy jobs run under nice and a 3 GB ulimit, one at a time.
set -e
R=/home/user/ac-conjecture-proof; E=$R/experiments; WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact57}
mkdir -p $WD; cd $WD; mkdir -p bin src u3 e34/out gap chk cert ctl q3 logs py rd e562u3 s4u3
H="nice -n 10 bash -c"
case "$1" in
inputs)   # input lists (results/round57_exact_inputs.txt.gz):
  #   u3/u3_b27.txt     the 70 U3SITE pairs of V20b bwl 27 (W u lines; Round 55's u3 list = results/round53_exact_u3.txt CERT3 lines)
  #   u3/u3_b2526.txt   the PAIR U3SITE lines of results/round50_exact_{b25lam5,b26lam5}.txt.gz (tag W u lines; 21 + 21, same 21 pairs)
  #   u3/swap_in.txt    one CERT3 line per pair line of both lists: 'CERT3 tag W s u u u lines k NEW3:u NEW3:u^-1'
  #   u3/b2526_c3in.txt the 21 distinct (W, u) of u3_b2526.txt;  e34/queue37.txt  the 37 E562 bwl 34 pairs Round 56 left (W s lines,
  #                     in the order of Round 56's e34_c.txt)
  #   e562u3/{pairs,swap_in}.txt, s4u3/{pairs,swap_in}.txt  the 2 + 15 U3SITE pairs of item 5 (tag W u k L=.. lines; CERT3 lines)
  #   rd/all.in         the 70 + 21 + 2 + 15 pairs with their L (random walk, section 1.7)
  zcat $R/results/round57_exact_inputs.txt.gz | awk '/^## /{f=$2; next} f{print > f}' ;;
build)    # the swapped test: Round 49's engine patched by round57_exact_swap.py; Round 56's generator; Round 53's DR2 side engine
  python3 $E/round57_exact_swap.py $E/round49_exact_tile.cpp src/swaptile.cpp
  g++ -O2 -march=native -std=c++17 -o bin/swaptile src/swaptile.cpp
  g++ -O2 -march=native -std=c++17 -o bin/charsep $E/round56_exact_charsep.cpp
  g++ -O2 -march=native -std=c++17 -I$E -o bin/tgensep $E/round56_exact_tgensep.cpp
  python3 $E/round53_exact_c3side.py patch $E/round48_exact_dr3.cpp src/dr3side2.cpp; g++ -O2 -std=c++17 -o bin/dr3side2 src/dr3side2.cpp ;;
swap)     # section 1.3: the swapped test on u and u^-1 (sigma' = 1 u-shell anchored, budget 2 + SWAPEXTRA); about 1 s per run
  for x in 0 2 4; do
    SWAP=1 SWAPEXTRA=$x TRACE=1 bin/swaptile test u3/swap_in.txt 1 > u3/swap_x$x.out 2> u3/swap_x$x.err            # without Lemma W
    SWAP=1 SWAPW=1 SWAPEXTRA=$x TRACE=1 bin/swaptile test u3/swap_in.txt 1 > u3/swapW_x$x.out 2> u3/swapW_x$x.err  # with Lemma W
  done
  SWAP=0 bin/swaptile test u3/swap_in.txt 1 > u3/noswap.out 2>/dev/null ;;   # regression: SWAP=0 is Round 49's engine
ctl)      # section 1.4: positive controls, Round 46's 18 genuine sigma = 2 partners (results/round46_exact_validate.txt section 3)
  grep "^PAIR CAPCLOSED" $R/results/round46_exact_validate.txt | python3 -c "
import sys
inv = lambda w: w[::-1].swapcase()
A = open('ctl/ctlA.txt', 'w'); B = open('ctl/ctlB.txt', 'w')
for ln in sys.stdin:
    f = ln.split(); W, u, v = f[3], f[5], f[7]
    A.write('CERT3 ctlA %s s %s u %s lines 1 NEW3:%s NEW3:%s\n' % (W, u, u, u, inv(u)))
    B.write('CERT3 ctlB %s s %s u %s lines 1 NEW3:%s NEW3:%s\n' % (W, u, u, v, inv(v)))"
  for w in 0 1; do
    SWAP=1 SWAPW=$w SWAPEXTRA=4 bin/swaptile test ctl/ctlA.txt 0 > ctl/ctlA_w$w.out 2>/dev/null   # swapped: outer u, sigma' = 0, tau' = 2
    SWAP=1 SWAPW=$w SWAPEXTRA=0 bin/swaptile test ctl/ctlB.txt 2 > ctl/ctlB_w$w.out 2>/dev/null   # relaxed direct: outer v, sigma = 2
  done
  SWAP=1 SWAPW=1 SWAPEXTRA=0 bin/swaptile test ctl/ctlB.txt 1 > ctl/ctlB_s1.out 2>/dev/null ;;     # wrong sigma: drops allowed
py)       # section 1.5: second implementation (Round 49's separately written Python filter, patched the same way; no Lemma W)
  mkdir -p py; python3 $E/round57_exact_swappy.py $E/round49_exact_gapfilter.py py/gapfilter_swap.py
  for x in 0 2 4; do SWAP=1 SWAPEXTRA=$x python3 py/gapfilter_swap.py test u3/swap_in.txt 1 > py/swap_x$x.out; done
  SWAP=1 SWAPEXTRA=4 python3 py/gapfilter_swap.py test ctl/ctlA.txt 0 > py/ctlA.out
  SWAP=1 SWAPEXTRA=0 python3 py/gapfilter_swap.py test ctl/ctlB.txt 2 > py/ctlB.out
  python3 -c "
v = lambda f: {tuple(l.split()[2:7:2]): l.split()[0] for l in open(f) if l.startswith(('KEEP', 'DROP', 'HANG'))}
for x in (0, 2, 4):
    a, b = v('u3/swap_x%d.out' % x), v('py/swap_x%d.out' % x)
    print('budget', 2 + x, 'words', len(a), 'C++ / Python disagreements', sum(a[k] != b.get(k) for k in a))" ;;
extra)    # item 5: the swapped test on E562 bwl 34's 2 U3SITE pairs (e562u3; sigma_max = 3, L = 34) and on the 15 U3SITE pairs of the
          # sigma_max = 4 files (s4u3; Round 53's results/round53_exact_s4.txt.gz CERT3 U3SITE lines), with and without Lemma W,
          # and by the second implementation (lists: results/round57_exact_inputs.txt.gz)
  for d in e562u3 s4u3; do for x in 0 2 4; do
    SWAP=1 SWAPW=1 SWAPEXTRA=$x bin/swaptile test $d/swap_in.txt 1 > $d/swapW_x$x.out 2>/dev/null
    SWAP=1 SWAPEXTRA=$x bin/swaptile test $d/swap_in.txt 1 > $d/swap_x$x.out 2>/dev/null
    SWAP=1 SWAPEXTRA=$x python3 py/gapfilter_swap.py test $d/swap_in.txt 1 > $d/py_x$x.out
  done; done ;;
check)    # section 1.5: independent small-cancellation facts (C(7), 2P2 < n, sigma_max = 3, tau_max = 1) of the 112 pair lines;
          # pieces of the 140-line pair and of the six F3 pairs of Theorem G^O' (section 3)
  python3 $E/round57_exact_check.py u3/swap_in.txt > chk/check_all.txt
  echo "p140 xxxxxxyxYYxyXXXXXy xxyxxyxxyxYxy 140 L=27" > chk/p140.txt; python3 $E/round57_exact_check.py chk/p140.txt > chk/p140.out
  awk '{print "f3 "$1" "$2" 1 L=26"}' /tmp/claude-0/s/481689775154/scratchpad/exact56/f3/f3_hang6.txt > chk/f3six.txt   # Round 56's list
  python3 $E/round57_exact_check.py chk/f3six.txt > chk/f3six.out ;;
rd)       # section 1.7: random walk partner search (heuristic) on the 108 U3SITE pairs (rd/all.in: the 70 + 21 pairs of section 1 and
          # the 2 + 15 of item 5, with L) and its positive control (rd/ctl.in: Round 46's 18 sigma = 2 partners, L = |v|);
          # Round 47's random descent (round57_exact_randdesc.py) on the control for comparison
  python3 -c "
for ln in open('ctl/ctlB.txt'):
    f = ln.split(); vs = [x[5:] for x in f if x.startswith('NEW3:')]
    print('ctl', f[2], f[6], 1, 'L=%d' % max(map(len, vs)), ' '.join(vs))" > rd/ctl.in
  $H "ulimit -v 3000000; for sl in 0 2 4 8; do python3 $E/round57_exact_randwalk.py rd/ctl.in 5\$sl 300 300 \$sl > rd/ctl_rw_s\$sl.out; done"
  $H "ulimit -v 3000000; python3 $E/round57_exact_randdesc.py rd/ctl.in 57 2000 > rd/ctl_rd.out"
  $H "ulimit -v 3000000; python3 $E/round57_exact_randwalk.py rd/all.in 578 300 300 8 > rd/all_rw_s8.out"           # 1 min
  $H "ulimit -v 3000000; timeout 1200 python3 $E/round57_exact_randwalk.py rd/all.in 5714 500 400 14 > rd/all_rw_s14.out"
  # the other open lines of Q1: V20b bwl 27's SKIP-BUDGET pair (results/round48_exact_s3_lam36.cert.gz), E562 bwl 32's SKIP pair
  # (R55 / R56), the NO-DR2 pairs of results/round53_exact_s4.txt.gz and round54_exact_s4.txt.gz, the 37 E562 bwl 34 queue pairs
  (echo "skipb27 xxxyxYXXYYXXYYXXyyyxxyyxxyy xxyXYYXXYYXXyxxyyxxyy 1 L=27"; echo "skip32 xxxxyxxyyXXYxyxyxxYYXXYXXXyXyxYY xyyyxYY 1 L=32"
   for f in round53_exact_s4 round54_exact_s4; do zcat $R/results/$f.txt.gz | awk '$1=="CERT3" && /NO-DR2/ {for(i=1;i<=NF;i++){if($i=="W")W=$(i+1); if($i=="u")u=$(i+1); if($i=="L")L=$(i+1)}; print "nodr2", W, u, 1, "L=" L}'; done | sort -u
   awk '{print "e34q", $1, $2, 1, "L=34"}' e34/queue37.txt) > rd/other.in
  $H "ulimit -v 3000000; python3 $E/round57_exact_randwalk.py rd/other.in 5751 300 300 8 > rd/other_rw_s8.out"
  $H "ulimit -v 3000000; timeout 1200 python3 $E/round57_exact_randwalk.py rd/other.in 57514 500 400 14 > rd/other_rw_s14.out" ;;
b2526)    # section 1.6: V20b bwl 25 / 26 at lambda3 = 5 (L = 26), the 21 U3SITE pairs: tau_max, DR2^full without the U3SITE stop,
          # weak C3 (sigma = 3), PSL(2, p) separation of every weak C3 word, then S_k actions
  awk '{print "CERT3 x "$1" s "$2" u "$2}' u3/b2526_c3in.txt > u3/b2526_tau_in.txt
  python3 $E/round54_exact_tau.py u3/b2526_tau_in.txt > u3/b2526_tau.out
  $H "ulimit -v 3000000; bin/dr3side2 --full --ignore-u3 certify3 u3/b2526_c3in.txt 26 > u3/b2526_u3ign.out 2> u3/b2526_u3ign.err"
  awk '$1=="CERT3"{W=$3; for(i=1;i<=NF;i++){if($i=="u")u=$(i+1); if(substr($i,1,5)=="NEW3:") print W, u, substr($i,6)}}' u3/b2526_u3ign.out > u3/b2526_c3words.txt
  $H "ulimit -v 3000000; bin/charsep 61 u3/b2526_c3words.txt > u3/b2526_c3.cs 2> u3/b2526_c3.cs.err"
  awk '$1=="SLUNSEP"{print $3, $5, $7}' u3/b2526_c3.cs > u3/b2526_unsep19.txt
  $H "ulimit -v 3000000; bin/charsep 151 u3/b2526_unsep19.txt 67 > u3/b2526_unsep19.cs"
  awk 'BEGIN{print "TRIPLES := ["} $1=="SLUNSEP"{printf "%s[\"%s\", \"%s\", \"%s\"]\n", (n++ ? "," : ""), $3, $5, $7} END{print "];; MAXIDX := 10;;"}' u3/b2526_unsep19.cs > gap/u3_last3.g
  gap -q -o 2g gap/u3_last3.g $E/round56_exact_lowidx.g < /dev/null > gap/u3_last3.out ;;
e34)      # section 2: E562 bwl 34, sigma = 3 generation with separation inside, one pair per process (resumable; 85-minute segment)
  cat > e34/runner.sh <<'EOF'
#!/bin/bash
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact57}; cd $WD; mkdir -p e34/out
SEG=${1:-85}; PP=${2:-15}; T0=$(date +%s); n=0
while read -r W s ml; do
  n=$((n+1)); f=e34/out/p$(printf %02d $n).out
  if [ -f $f ] && grep -q '^TILE' $f; then continue; fi
  el=$(( ($(date +%s) - T0) / 60 )); left=$((SEG - el)); [ $left -lt 3 ] && break
  tl=$PP; [ $left -lt $tl ] && tl=$left
  echo "$W $s $ml" > e34/out/p$(printf %02d $n).in
  echo "$(date -u +%T) start p$n $W limit ${tl}m" >> logs/e34.log
  nice -n 10 bash -c "ulimit -v 3000000; GEQ=1 timeout ${tl}m bin/tgensep e34/out/p$(printf %02d $n).in 34 3 > $f 2> $f.err"
  echo "$(date -u +%T) end p$n rc $? $(grep -c ^SLSEP $f) slsep $(grep -c ^SLUNSEP $f) unsep $(grep -c ^TILE $f) tile" >> logs/e34.log
done < e34/queue37.txt
echo "$(date -u +%T) segment done" >> logs/e34.log
EOF
  chmod +x e34/runner.sh; ./e34/runner.sh 85 14 ;;
gap)      # section 2: S_k separation of the words PSL(2, p), p <= 61, did not separate in the E562 runs
  python3 -c "
import glob
tr = [tuple(l.split()[2:7:2]) for f in sorted(glob.glob('e34/out/p*.out')) for l in open(f) if l.startswith('SLUNSEP')]
open('gap/e34_unsep.g', 'w').write('TRIPLES := [\n' + '\n,'.join('[\"%s\", \"%s\", \"%s\"]' % t for t in tr) + '\n];; MAXIDX := 10;;\n')"
  gap -q -o 2g gap/e34_unsep.g $E/round56_exact_lowidx.g < /dev/null > gap/e34_unsep.out ;;
cert)     # sections 1.6, 2: checkers, verdicts, certificate records
  cat gap/u3_last3.out gap/e34_unsep.out | grep ^SEP | sort -u > chk/sep_all.txt
  python3 $E/round48_exact_sepcheck.py chk/sep_all.txt | tail -1
  cat u3/b2526_c3.cs u3/b2526_unsep19.cs e34/out/p*.out | awk '$1=="SLSEP"' | sort -u > chk/sl_all.txt
  python3 $E/round55_exact_slcheck.py chk/sl_all.txt | tail -1
  awk '$1=="SLSEP"{key=$3" "$5; if (key!=last) {print key; last=key} print "  "$7" psl "$9" "$11" "$13}' chk/sl_all.txt > chk/en_all.txt
  python3 $E/round53_en_pslcheck.py chk/en_all.txt | tail -1
  python3 $E/round57_exact_cert.py u3/swap_in.txt u3/swap_x4.out u3/swapW_x4.out chk/check_all.txt $R/results/round53_exact_u3.txt \
      u3/b2526_u3ign.out --sep u3/b2526_c3.cs u3/b2526_unsep19.cs --perm chk/sep_all.txt --cert cert/u3.cert > cert/u3.verdicts
  # E562 bwl 34 (sigma_max = 4): Round 56's record writer; sigma <= 2 and sigma = 4 from Round 55's T4 tallies (read only)
  R55=/tmp/claude-0/s/481689775154/scratchpad/exact55
  for f in e34/out/p*.in; do cat $f; done > e34/done_pairs.txt
  python3 $E/round56_exact_cert.py s4 e34/done_pairs.txt $R55/t4/tally_e562_b34.txt $R55/t4/cand4r_e562_b34.out --tile e34/out/p*.out \
      --sep e34/out/p*.out /tmp/claude-0/s/481689775154/scratchpad/exact56/dead/dead_all.sl --perm chk/sep_all.txt --nf4 $R55/t4/nf4_r53.out \
      --label e562_b34_r57 --thm "G/G=" --cert cert/s4_e34.cert > cert/e34.verdicts
  awk '$1=="SLSEP"' cert/s4_e34.cert | sort -u > chk/sl_e34cert.txt; python3 $E/round55_exact_slcheck.py chk/sl_e34cert.txt | tail -1
  awk '$1=="SEP"' cert/s4_e34.cert > chk/sep_e34cert.txt; python3 $E/round48_exact_sepcheck.py chk/sep_e34cert.txt | tail -1 ;;
lean)     # Lean: arithmetic of the swapped test and Lemma W, the shapes of the 112 pairs, four permutation certificates
  python3 $E/round57_exact_leanperm.py chk/sep_all.txt ACResearch.Round57.ExactPerm > chk/perm_block.lean   # pasted into ExactSwap.lean
  export PATH=$HOME/.elan/bin:$PATH; cd $R/lean; nice -n 5 lake env lean ACResearch/Round57/ExactSwap.lean ;;
q3)       # section 4: the SL(2)-blind words v1, v2 on W_k = x^k y x^-(k-1) y^-1 x^-1 y^2 x^-1 y^-1, u = x y x y^-4, k = 13..20
  python3 -c "
W = lambda k: 'x' * k + 'y' + 'X' * (k - 1) + 'YXyyXY'
v1, v2, u = 'XXYXyxYYxyyxYYxyXyxYYxy', 'XXyxYYxyXyxYYxyyxYYxyXY', 'xyxYYYY'
for k in range(13, 21):
    open('q3/wk%d.g' % k, 'w').write('TRIPLES := [\n[\"%s\", \"%s\", \"%s\"]\n,[\"%s\", \"%s\", \"%s\"]\n];; MAXIDX := 9;;\n' % (W(k), u, v1, W(k), u, v2))
for k, vs in [(14, [v2]), (19, [v1, v2]), (20, [v2])]:
    open('q3/wk%d_i10.g' % k, 'w').write('TRIPLES := [\n' + '\n,'.join('[\"%s\", \"%s\", \"%s\"]' % (W(k), u, v) for v in vs) + '\n];; MAXIDX := 10;;\n')"
  for k in 13 14 15 16 17 18 19 20; do timeout 60 gap -q -o 2g q3/wk$k.g $E/round56_exact_lowidx.g < /dev/null; done > q3/wk13_20_i9.out
  for k in 14 19 20; do timeout 120 gap -q -o 2g q3/wk${k}_i10.g $E/round56_exact_lowidx.g < /dev/null; done > q3/wk_i10.out
  cat q3/wk13_20_i9.out q3/wk_i10.out | grep ^SEP > q3/wk_sep.txt; python3 $E/round48_exact_sepcheck.py q3/wk_sep.txt | tail -1 ;;
*) echo "usage: $0 inputs|build|swap|ctl|py|check|b2526|e34|gap|cert|lean|q3"; exit 1 ;;
esac
