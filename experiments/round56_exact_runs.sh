#!/bin/bash
# Round 56, track exact: reproduction of the computations in research/round-56-exact.md.
# usage: round56_exact_runs.sh SECTION   (WD = working directory; Round 55's exact scratch R55 is read only, for its T4 tallies)
# Heavy steps run as nice -n 10 with ulimit -v 3000000, one at a time.  Sections in the order they were run:
#   inputs build sep gen gap q3 cert check results lean
# The input lists (pairs, the words of the one-author lemmas, the hard words) are also in results/round56_exact_inputs.txt.gz
# (section headers "## NAME"); `inputs` extracts them from there.
set -e
E=$(cd "$(dirname "$0")" && pwd); R=$E/../results; C=$E/../certificates
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact56}; R55=${R55:-/tmp/claude-0/s/481689775154/scratchpad/exact55}
mkdir -p $WD; cd $WD; mkdir -p bin src sep r50 dead q q3 f3 e34 gap/hw cert chk logs
H="nice -n 10 bash -c"
case "$1" in
inputs)        # input lists (from results/round56_exact_inputs.txt.gz) and the T4 tallies of Round 55 (read only)
  zcat $R/round56_exact_inputs.txt.gz | awk '/^## /{f=$2; next} f{print > f}'
  #   sep/r49_455.txt   SURV lines of R49's KEEP words (results/round49_exact_s3_lam36_filter.txt.gz, KEEP W u v)
  #   r50/b25.in r50/b26.in r50/oth.in   RING-* words of results/round50_exact_{b25lam5,b26lam5}.txt.gz, round50_exact_others.txt
  #   dead/all_dead.txt  the 6,272 OL-DEAD / NF-DEAD / NF4-DEAD triples of Rounds 51-55 (W u v verdict); dead/upg_open.in the 6 extra
  #   f3/f3_unreached.txt f3/f3_hang14.txt f3/f3_hang6.txt q/skip_v22_rest11.txt q/skip_e32.txt e34/e34_rest43.txt e34/e34_b.txt e34/e34_c.txt   pair lists
  #   sep/unsep272.txt q3/all283.txt   the Q3 test words;  gap/hw/all.txt  the hard words
  mkdir -p t4; cp $R55/t4/tally_*.txt $R55/t4/cand4r_*.out $R55/t4/nf4_r53.out t4/ ;;
build)
  g++ -O2 -march=native -std=c++17 -o bin/charsep $E/round56_exact_charsep.cpp
  g++ -O2 -march=native -std=c++17 -I$E -o bin/tgensep $E/round56_exact_tgensep.cpp
  g++ -O2 -march=native -std=c++17 -o bin/slsep2 $E/round55_exact_slsep.cpp
  g++ -O2 -o bin/permsep $E/round48_exact_permsep.cpp ;;
sep)           # section 1: R49's 455 (slsep p <= 31, then <= 61, then charsep 67..113), R50's lists, the words of the one-author lemmas
  $H "ulimit -v 3000000; bin/slsep2 31 sep/r49_455.txt > sep/sl_r49_455.out"
  grep ^SLUNSEP sep/sl_r49_455.out > sep/r49_455_r2.txt; $H "ulimit -v 3000000; bin/slsep2 61 sep/r49_455_r2.txt 37 > sep/sl_r49_455_r2.out"
  grep ^SLUNSEP sep/sl_r49_455_r2.out | awk '{print $3, $5, $7}' > q3/new11.txt; $H "ulimit -v 3000000; bin/charsep 113 q3/new11.txt 67 > q3/new11_113.cs"
  cat sep/sl_r49_455.out sep/sl_r49_455_r2.out q3/new11_113.cs | grep ^SLSEP > sep/r49_all.sl
  for f in b25 b26 oth; do $H "ulimit -v 3000000; bin/charsep 61 r50/$f.in > r50/$f.cs"; done
  cat r50/b25.cs r50/b26.cs r50/oth.cs | grep ^SLUNSEP | awk '{print $3, $5, $7}' > r50/unsep18.in
  $H "ulimit -v 3000000; bin/charsep 151 r50/unsep18.in 67 > r50/unsep18.cs"; cat r50/*.cs | grep ^SLSEP > r50/all.sl
  awk '{print $1, $2, $3}' dead/all_dead.txt > dead/all_dead.in; $H "ulimit -v 3000000; bin/charsep 61 dead/all_dead.in > dead/all_dead.cs"
  grep ^SLUNSEP dead/all_dead.cs | awk '{print $3, $5, $7}' > dead/unsep52.in; $H "ulimit -v 3000000; bin/charsep 151 dead/unsep52.in 67 > dead/unsep52.cs"
  $H "ulimit -v 3000000; bin/charsep 151 dead/upg_open.in 67 > dead/upg_open.cs"
  cat dead/all_dead.cs dead/unsep52.cs dead/upg_open.cs | grep ^SLSEP > dead/dead_all.sl ;;
gen)           # section 2: the generator with separation inside (one job at a time)
  $H "ulimit -v 3000000; GEQ=1 timeout 15m bin/tgensep f3/f3_unreached.txt 26 3 > q/tgs_f3u.out"
  $H "ulimit -v 3000000; GEQ=1 OTILE=1 timeout 20m bin/tgensep f3/f3_hang14.txt 26 3 > q/tgs_f3o.out"
  $H "ulimit -v 3000000; GEQ=1 timeout 80m bin/tgensep q/skip_v22_rest11.txt 28 3 > q/tgs_v22skip.out"
  $H "ulimit -v 3000000; GEQ=1 OTILE=1 GOM=1 timeout 12m bin/tgensep f3/f3_hang6.txt 26 3 > q/tgs_f3gom.out"
  $H "ulimit -v 3000000; GEQ=1 timeout 12m bin/tgensep q/skip_e32.txt 32 3 > q/tgs_e32skip.out"
  $H "ulimit -v 3000000; GEQ=1 timeout 10m bin/tgensep e34/e34_rest43.txt 34 3 > q/tgs_e34_a.out"
  # e34/e34_b.txt: the pairs of e34_rest43.txt without a TILE line in tgs_e34_a.out, g_max ascending (round56_exact_pieces.py)
  $H "ulimit -v 3000000; GEQ=1 timeout 22m bin/tgensep e34/e34_b.txt 34 3 > q/tgs_e34_b.out"
  # e34/e34_c.txt: the pairs of e34_b.txt without a TILE line in tgs_e34_a/b.out; the pair e34b was working on at its timeout moved last
  $H "ulimit -v 3000000; GEQ=1 timeout 15m bin/tgensep e34/e34_c.txt 34 3 > q/tgs_e34_c.out" ;;
gap)           # sections 1.2, 1.3, 2.1, 3.3: permutation actions (GAP low-index subgroups), reuse of known actions on further words
  python3 - <<'PY'
import collections
def gfile(fn, tr, maxidx):
    open(fn, 'w').write('TRIPLES := [' + ', '.join('["%s", "%s", "%s"]' % tuple(t[:3]) for t in tr) + '];\nMAXIDX := %d;\n' % maxidx)
unsep = lambda f: [[l.split()[2], l.split()[4], l.split()[6]] for l in open(f) if l.startswith('SLUNSEP')]
gfile('gap/hard3.g', [l.split() for l in open('q3/hard3.txt') if l.strip()], 12)   # R49's last two words, the F3 word of 2.1 (G^O)
gfile('gap/r50h4.g', unsep('r50/unsep18.cs'), 12)                                  # R50's last four words
gfile('gap/hw/wf3.g', unsep('f3/gom_unsep.cs'), 10)                                # the F3 word of 2.1 (G^O')
PY
  cd gap; for b in hard3 r50h4; do $H "ulimit -v 3000000; timeout 15m gap -q -o 2g $b.g $E/round56_exact_lowidx.g < /dev/null > $b.out"; done; cd ..
  python3 $E/round56_exact_gapreuse.py gap/hw/all.txt gap/hard3.out gap/r50h4.out > gap/hw/reuse.sep 2> gap/hw/reuse.no
  python3 - <<'PY'      # one GAP file per relator of the hard words (gap/hw/all.txt), skipped if reuse separated all its words
import collections
done = set(tuple(l.split()[2:7:2]) for l in open('gap/hw/reuse.sep') if l.startswith('SEP'))
groups = collections.OrderedDict()
for l in open('gap/hw/all.txt'):
    t = l.split()
    if t: groups.setdefault(t[0], []).append(tuple(t[:3]))
for i, (W, ts) in enumerate(groups.items()):
    fn = 'gap/hw/w%02d' % i
    open(fn + '.g', 'w').write('TRIPLES := [' + ', '.join('["%s", "%s", "%s"]' % t for t in ts) + '];\nMAXIDX := 10;\n')
    if all(t in done for t in ts): open(fn + '.skip', 'w').write('')
PY
  for g in gap/hw/w*.g; do b=$(basename ${g%.g}); [ -e gap/hw/$b.skip ] && continue
    (cd gap/hw; $H "ulimit -v 3000000; timeout 100s gap -q -o 2g $b.g $E/round56_exact_lowidx.g < /dev/null > $b.out 2>&1") || true; done ;;
q3)            # section 3: reversal / F2 classification, exact blindness (Singular), images
  python3 $E/round56_exact_q3.py q3/all283.txt > q3/q3_class.out
  for f in q3/g17.in q3/g19.in q3/r50h.in q3/h*.in; do b=${f%.in}; python3 $E/round56_exact_charvar.py $(cat $f) > $b.sing
    $H "ulimit -v 3000000; timeout 120s Singular -q $b.sing < /dev/null" 2>&1 | grep -v redefin > $b.cvout || true; done
  python3 $E/round56_exact_images.py xxxxxyyxxyXXXYYXyyy xyxyxyxyxyyy 41 > q3/img17.out
  mkdir -p fam; for k in 3 4 5 6 7 8 9 10 11 12; do W=$(python3 -c "print('x'*$k+'y'+'X'*($k-1)+'YXyyXY')")    # section 3.4
    for v in XXYXyxYYxyyxYYxyXyxYYxy XXyxYYxyXyxYYxyyxYYxyXY; do echo "$W xyxYYYY $v"; done; done > fam/wk.in
  $H "ulimit -v 3000000; bin/charsep 61 fam/wk.in > fam/wk.cs"
  python3 - <<'PY'
tr = [l.split() for l in open('fam/wk.in')]
open('fam/wk.g', 'w').write('TRIPLES := [' + ', '.join('["%s", "%s", "%s"]' % tuple(t) for t in tr) + '];\nMAXIDX := 10;\n')
PY
  (cd fam; $H "ulimit -v 3000000; timeout 240s gap -q -o 2g wk.g $E/round56_exact_lowidx.g < /dev/null > wk.out") ;;
cert)          # sections 1-2: per-pair verdicts and certificate records
  P=$E/round56_exact_cert.py
  cat gap/hard3.out gap/r50h4.out gap/hw/reuse.sep gap/hw/w*.out 2>/dev/null | grep ^SEP | sort -u > chk/sep_all.txt   # every SEP line
  python3 $P r49 $R/round48_exact_s3_lam36.cert.gz $R/round49_exact_s3_lam36_filter.txt.gz --sep sep/r49_all.sl --perm chk/sep_all.txt --cert cert/r49.cert > cert/r49.verdicts
  rm -f cert/r50.cert
  python3 $P r50 $R/round50_exact_b25lam5.txt.gz v20b_b25_lam5 26 --sep r50/all.sl --perm chk/sep_all.txt --cert cert/r50.cert > cert/r50_b25.verdicts
  python3 $P r50 $R/round50_exact_b26lam5.txt.gz v20b_b26_lam5 26 --sep r50/all.sl --perm chk/sep_all.txt --cert cert/r50.cert > cert/r50_b26.verdicts
  python3 $P r50 $R/round50_exact_others.txt v22b24_e562b32_s3 auto --sep r50/all.sl --perm chk/sep_all.txt --cert cert/r50.cert > cert/r50_oth.verdicts
  python3 $P upg $C/round53_exact_s4max.txt.gz $C/round54_exact_s4max.txt.gz $C/round55_exact_s4max.txt.gz --sep dead/dead_all.sl \
      --perm chk/sep_all.txt --cert cert/upg.cert > cert/upg.verdicts
  cat f3/f3_unreached.txt f3/f3_hang14.txt > f3/f3_18.txt
  python3 $P s4 f3/f3_18.txt t4/tally_f3_b21.txt t4/cand4r_f3_b21.out --tile q/tgs_f3u.out q/tgs_f3o.out q/tgs_f3gom.out \
      --sep q/tgs_f3u.out q/tgs_f3o.out q/tgs_f3gom.out dead/dead_all.sl --perm chk/sep_all.txt --nf4 t4/nf4_r53.out --label f3_b21 \
      --thm "G/G=/G^O'" --cert cert/s4_f3.cert > cert/f3_18.verdicts
  python3 $P s4 q/skip_v22_rest11.txt t4/tally_v22_b24.txt t4/cand4r_v22_b24.out --tile q/tgs_v22skip.out --sep q/tgs_v22skip.out \
      dead/dead_all.sl --perm chk/sep_all.txt --nf4 t4/nf4_r53.out --label v22_b24 --thm "G/G=" --cert cert/s4_v22.cert > cert/v22.verdicts
  python3 $P s4 q/skip_e32.txt t4/tally_e562_b32.txt t4/cand4r_e562_b32.out --tile q/tgs_e32skip.out --sep q/tgs_e32skip.out \
      dead/dead_all.sl --perm chk/sep_all.txt --nf4 t4/nf4_r53.out --label e562_b32 --thm "G/G=" --cert cert/s4_e32.cert > cert/e32.verdicts
  python3 $P s4 e34/e34_rest43.txt t4/tally_e562_b34.txt t4/cand4r_e562_b34.out --tile q/tgs_e34_a.out q/tgs_e34_b.out q/tgs_e34_c.out --sep q/tgs_e34_a.out q/tgs_e34_b.out q/tgs_e34_c.out \
      dead/dead_all.sl --perm chk/sep_all.txt --nf4 t4/nf4_r53.out --label e562_b34 --thm "G/G=" --cert cert/s4_e34.cert > cert/e34.verdicts ;;
check)         # section 1.5: every SLSEP line by both checkers, every SEP line by sepcheck; charsep against slsep
  cat sep/r49_all.sl r50/all.sl dead/dead_all.sl q/tgs_*.out | awk '$1=="SLSEP"' | sort -u > chk/sl_all.txt
  python3 $E/round55_exact_slcheck.py chk/sl_all.txt | tail -1
  awk '$1=="SLSEP"{key=$3" "$5; if (key!=last) {print key; last=key} print "  "$7" psl "$9" "$11" "$13}' chk/sl_all.txt > chk/en_all.txt
  python3 $E/round53_en_pslcheck.py chk/en_all.txt | tail -1
  python3 $E/round48_exact_sepcheck.py chk/sep_all.txt | tail -1
  bin/slsep2 61 q3/test40.txt > q3/test40.sl; bin/charsep 61 q3/test40.txt > q3/test40.cs   # same 38 separated, same first primes
  bin/charsep 61 q3/r55_sample3000.in > q3/r55_sample3000.cs ;;                              # random sample of R55's SLSEP lines
results)       # the files in results/ and certificates/
  for f in r49 r50 upg; do gzip -9c cert/$f.cert > $C/round56_exact_$f.txt.gz; done
  cat cert/s4_*.cert | gzip -9 > $C/round56_exact_s4max.txt.gz ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $E/../lean; nice -n 5 lake env lean ACResearch/Round56/ExactDescent.lean ;;
*) echo "usage: $0 inputs|build|sep|gen|gap|q3|cert|check|results|lean"; exit 1 ;;
esac
