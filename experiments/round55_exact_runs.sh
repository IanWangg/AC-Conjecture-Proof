#!/bin/bash
# Round 55, track exact: reproduction of every computation in research/round-55-exact.md.
# usage: round55_exact_runs.sh SECTION      (WD = working directory; inputs are copied from Round 54's exact scratch, see `inputs`)
# Heavy steps run as nice -n 10 with ulimit -v 3000000, one at a time.  Sections in the order they were run:
#   inputs build geq check p140 sep queue cert results lean
set -e
E=$(cd "$(dirname "$0")" && pwd); R=$E/../results; C=$E/../certificates
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact55}; R54=${R54:-/tmp/claude-0/s/481689775154/scratchpad/exact54}
mkdir -p $WD; cd $WD; mkdir -p bin src b27 q t4 ctl logs sep r54in f3 e34
H="nice -n 10 bash -c"
case "$1" in
inputs)        # pair lists, Round 52's T4 tallies / Round 53's sigma = 4 verdicts, Round 54's verdict files (copied, read only)
  cp $R54/s4/cert_v20b_b27_pairs.txt b27/pairs27.txt; grep -v "^xxxxxxyxYYxyXXXXXy xxyxxyxxyxYxy " b27/pairs27.txt > b27/pairs26.txt
  echo "xxxxxxyxYYxyXXXXXy xxyxxyxxyxYxy 140" > b27/p140.txt; grep "^xxxxxxyxYYxyXXXXXy " b27/pairs27.txt > b27/pair_p140.txt
  cp $R54/s4/cert_f3_b21_pairs.txt f3/pairs_f3.txt; cp $R54/s4/cert_e562_b34_pairs.txt e34/pairs_e34.txt
  cp $R54/t4/tally_*.txt $R54/t4/cand4r_*.out t4/; cp $R54/s4/nf4_open_seg1.out t4/nf4_r53.out
  cat $R54/pipe/c3s4_v22_b24*.out | grep "^CERT3" | grep SKIP-BUDGET | awk '{print $3, $13, $17}' | sort -u > q/skip_v22_pairs.txt
  grep "^CERT3" $R54/pipe/c3s4_e562_b32.out | grep SKIP-BUDGET | awk '{print $3, $13, $17}' > q/skip_e32only.txt
  grep -h "^CERT3" $R54/u3/b27_u3ign.out | awk '{for(i=1;i<=NF;i++){if($i=="u")u=$(i+1); if($i=="lines")l=$(i+1)}; print $3, u, l}' | sort -u > q/u3pairs.txt
  cp $R54/s4/cand54_a.out $R54/s4/cand54_b.out b27/
  echo "xxxxxxxxyXXXXyXyyxYXY xyxyxyxyxY 1" > b27/v22b.txt; echo "xxxxxxyxYxYXYYYXXXXXXy xYxYYYYYY 1" > b27/v22a.txt
  cd $R54; cp s4/sel_v22.txt pipe/t3_v22_seg1.out pipe/t3_v22_seg2.out s4/nf_v22p1.out s4/nf3_v22_seg1.out s4/nf3_v22_seg2.out \
    s4/nf3_v22_seg3.out s4/nf4_open_seg1.out t4/tally_v22_b24.txt t4/cand4r_v22_b24.out pipe/c3s4_e562_b32.out t4/tally_e562_b32.txt \
    t4/cand4r_e562_b32.out pipe/t3_e562b32_seg1.out s4/nf3_e562b32_seg1.out s4/s4c54_v22.txt s4/s4c54_e562_b32.txt pipe/c3_lam4.out \
    pipe/tally_lam4.txt pipe/c3_lam7.out pipe/tally_lam7.txt ring/ol_s3_r54.out ring/ol_lam7_r54.out pipe/pt54_lam4.txt \
    pipe/pt54_lam7.txt ring/q54_s3.txt ring/q_s3.txt mc/multi_e562_b34_s3_lam4.out $WD/r54in/
  mkdir -p $WD/u3; cp u3t/b27_u3_sorted.txt u3t/t3u_b27_seg1.out $WD/u3/ ;;     # U3SITE: weak C3 candidates, T3^U verdicts (R54)
build)         # R49's engine, its GEQ patch (section 1), the generator (section 2) and its U3SITE build (section 5), slsep (section 3)
  g++ -O2 -std=c++17 -o bin/tile $E/round49_exact_tile.cpp
  python3 $E/round55_exact_geq.py $E/round49_exact_tile.cpp src/tile_geq.cpp; g++ -O2 -std=c++17 -o bin/tile_geq src/tile_geq.cpp
  g++ -O2 -std=c++17 -I$E -o bin/tgen2 $E/round55_exact_tgen.cpp
  python3 $E/round54_exact_u3tile.py $E/round49_exact_tile.cpp src/tile_u3.cpp; g++ -O2 -std=c++17 -DU3SRC -Isrc -o bin/tgenu2 $E/round55_exact_tgen.cpp
  g++ -O2 -march=native -std=c++17 -o bin/slsep2 $E/round55_exact_slsep.cpp
  g++ -O2 -o bin/permsep $E/round48_exact_permsep.cpp; g++ -O2 -march=native -std=c++17 -o bin/open42 $E/round42_exact_open.cpp ;;
geq)           # section 1: the sigma = 2 controls of Round 46 with the extended applicability (none is at equality)
  python3 $E/round55_exact_nfgeq.py geqcontrols > logs/geqcontrols.out ;;
check)         # section 2.2: R49 cand (= R54's runs), R49 gen and tgen on two V22 bwl 24 pairs; tgen vs R49 test on the 140-line pair
  $H "ulimit -v 3000000; timeout 15m bin/tile gen b27/v22b.txt 28 3 > b27/gen_v22b.out"          # R49 gen: 14,321,415 nodes, 6 words
  $H "ulimit -v 3000000; timeout 10m bin/tgen2 b27/v22b.txt 28 3 > b27/tgen_v22b.out"            # 6 words (= cand54_b kept)
  $H "ulimit -v 3000000; timeout 10m bin/tgen2 b27/v22a.txt 28 3 > b27/tgen_v22a.out"            # 35 words (= cand54_a kept)
  python3 $E/round55_exact_tgencheck.py make b27/tgen_p140.out xxxxxxyxYYxyXXXXXy 3000 55 b27/mut_p140.txt
  $H "ulimit -v 3000000; GEQ=1 timeout 15m bin/tile_geq test b27/mut_p140.txt 3 > b27/mut_p140_test.out"
  python3 $E/round55_exact_tgencheck.py compare b27/tgen_p140.out xxxxxxyxYYxyXXXXXy b27/mut_p140_test.out
  $H "ulimit -v 3000000; GEQ=1 timeout 6m bin/tile_geq cand b27/p140.txt 25 3 > b27/cand25_p140.out" ;;  # R49 cand, |v| <= 25
p140)          # section 4: generator at L = 27 (GEQ), PSL(2, p) separation of every word, Lemma 1L' (second route), the OPEN words
  $H "ulimit -v 3000000; GEQ=1 timeout 20m bin/tgen2 b27/p140.txt 27 3 > b27/tgen_p140.out"      # 1,697 words, 64 s
  python3 $E/round55_exact_surv.py b27/surv_p140.txt b27/tgen_p140.out
  bin/slsep2 31 b27/surv_p140.txt > sep/p140.slout; python3 $E/round55_exact_slcheck.py sep/p140.slout | tail -1   # 1,697 SLSEP
  $H "ulimit -v 3000000; timeout 85m python3 $E/round55_exact_nfgeq.py test b27/surv_p140.txt 3 60 > b27/nf_p140.out"  # stopped at 1,211
  echo "CERT3 W xxxxxxyxYYxyXXXXXy u xxyxxyxxyxYxy NEW3:XXYXyyXYYXyyXYxyxYYxyyxYYxy" > sep/open1.txt; bin/permsep 8 sep/open1.txt
  echo "xxxxxxyxYYxyXXXXXy xxyxxyxxyxYxy XXYXyyXYYXyyXYxyxYYxyyxYYxy 33 2000000" > sep/open1.mc; bin/open42 --mincap sep/open1.mc
  python3 $E/../experiments/round55_exact_cert.py b27/pair_p140.txt t4/tally_v20b_b27.txt t4/cand4r_v20b_b27.out --tile b27/tgen_p140.out \
      --nf b27/nf_p140.out --nf4 t4/nf4_r53.out --sep sep/p140.slout --cert q/cert_p140.txt --label "V20b bwl 27 L 27, the 140-line pair" ;;
sep)           # section 3 / 6: PSL(2, p) separation of Round 54's open words (V22 bwl 24, E562 bwl 32, E562 bwl 34) and the tallies
  cd r54in
  python3 $E/round55_exact_sepcert.py open sel_v22.txt tally_v22_b24.txt cand4r_v22_b24.out --t3 t3_v22_seg1.out t3_v22_seg2.out \
      --nf3 nf_v22p1.out nf3_v22_seg1.out nf3_v22_seg2.out nf3_v22_seg3.out --nf4 nf4_open_seg1.out > ../sep/open_v22.txt      # 2,154
  python3 $E/round55_exact_sepcert.py open c3s4_e562_b32.out tally_e562_b32.txt cand4r_e562_b32.out --t3 t3_e562b32_seg1.out \
      --nf3 nf3_e562b32_seg1.out --nf4 nf4_open_seg1.out > ../sep/open_e32.txt                                                  # 64,270
  cd ..
  $H "ulimit -v 3000000; bin/slsep2 31 sep/open_v22.txt > sep/sl_v22.out"
  $H "ulimit -v 3000000; bin/slsep2 31 sep/open_e32.txt > sep/sl_e32.out"; grep "^SLUNSEP" sep/sl_e32.out | cut -d' ' -f1-7 > sep/open_e32_r2.txt
  $H "ulimit -v 3000000; bin/slsep2 61 sep/open_e32_r2.txt > sep/sl_e32_r2.out"
  $H "ulimit -v 3000000; timeout 900 bin/slsep2 61 r54in/q54_s3.txt > sep/sl_e34.out" || true        # stopped by me at p = 41 (2,884)
  python3 - <<'PY'
sep = set(tuple(l.split()[2:7:2]) for l in open('sep/sl_e34.out') if l.startswith('SLSEP'))
open('sep/open_e34_r2.txt', 'w').writelines(l for l in open('r54in/q54_s3.txt') if tuple(l.split()[2:7:2]) not in sep)
PY
  $H "ulimit -v 3000000; timeout 8m bin/slsep2 59 sep/open_e34_r2.txt 41 > sep/sl_e34_r2.out" || true
  grep "^SLUNSEP" sep/sl_e34_r2.out | awk '{print "CERT3 W "$3" u "$5" NEW3:"$7}' > sep/unsep23.c3          # the last 23 words
  bin/permsep 8 sep/unsep23.c3 > sep/unsep23.perm; python3 $E/round48_exact_sepcheck.py sep/unsep23.perm     # 20 SEP, checked
  grep "^UNSEP" sep/unsep23.perm | awk '{print "SURV W "$3" u "$5" v "$7}' > sep/unsep3b.txt
  $H "ulimit -v 3000000; timeout 400 python3 $E/round53_exact_nf4.py test sep/unsep3b.txt 3 120 > sep/unsep3.nf"  # 3 NF-DEAD
  { cat r54in/ol_s3_r54.out; sed 's/^NF-/OL-/' sep/unsep3.nf; } > sep/ol_s3_r55.out
  { cat r54in/ol_lam7_r54.out; sed 's/^NF-/OL-/' sep/unsep3.nf; } > sep/ol_lam7_r55.out
  python3 - <<'PY'
import glob   # the T4-kept words of every S4-OPEN pair of the seven sigma_max = 4 files without an NF4-DEAD verdict (11, all E562 bwl 34)
nf4 = {tuple(l.split()[2:7:2]): l.split()[0][4:] for l in open('t4/nf4_r53.out') if l.startswith('NF4-')}
out = []
for tf in sorted(glob.glob('t4/tally_*.txt')):
    tag = tf.split('tally_')[1][:-4]
    op = set((l.split()[2], l.split()[4]) for l in open(tf) if l.startswith('T4R') and l.split()[-1] == 'S4-OPEN')
    for l in open('t4/cand4r_%s.out' % tag):
        f = l.split()
        if not f or f[0] != 'CAND' or 'kept' not in f or (f[2], f[f.index('u') + 1]) not in op: continue
        out += ['SURV W %s u %s v %s\n' % (f[2], f[f.index('u') + 1], v) for v in f[f.index('kept') + 2:] if nf4.get((f[2], f[f.index('u') + 1], v)) != 'DEAD']
open('sep/open_t4.txt', 'w').writelines(out)
PY
  bin/slsep2 31 sep/open_t4.txt > sep/sl_t4.out
  for f in sep/p140.slout sep/sl_v22.out sep/sl_e32.out sep/sl_e32_r2.out sep/sl_e34.out sep/sl_e34_r2.out sep/sl_t4.out; do python3 $E/round55_exact_slcheck.py $f | tail -1; done
  cat sep/p140.slout sep/sl_*.out q/sl_*.out u3/sl_u3*.out 2>/dev/null | awk '$1=="SLSEP"{key=$3" "$5; if (key!=last) {print key; last=key} print "  "$7" psl "$9" "$11" "$13}' > sep/en_format_all.txt
  python3 $E/round53_en_pslcheck.py sep/en_format_all.txt                     # the en track's independent checker (again in `results`)
  rm -f sep/cert_sep_v22e32.txt; cd r54in                                     # (s4 mode appends to its --cert file)
  python3 $E/round55_exact_sepcert.py s4 sel_v22.txt tally_v22_b24.txt cand4r_v22_b24.out --t3 t3_v22_seg1.out t3_v22_seg2.out \
      --nf3 nf_v22p1.out nf3_v22_seg1.out nf3_v22_seg2.out nf3_v22_seg3.out --nf4 nf4_open_seg1.out --sep ../sep/sl_v22.out \
      --cert ../sep/cert_sep_v22e32.txt > ../sep/s4c_v22_sep.txt
  python3 $E/round55_exact_sepcert.py s4 c3s4_e562_b32.out tally_e562_b32.txt cand4r_e562_b32.out --t3 t3_e562b32_seg1.out \
      --nf3 nf3_e562b32_seg1.out --nf4 nf4_open_seg1.out --sep ../sep/sl_e32.out ../sep/sl_e32_r2.out --cert ../sep/cert_sep_v22e32.txt \
      > ../sep/s4c_e32_sep.txt
  cd ..; python3 - <<'PY'
drop = set(tuple(l.split()[2:7:2]) for l in open('u3/t3u_b27_seg1.out') if l.startswith('DROP'))
out = []
for l in open('u3/b27_u3_sorted.txt'):
    f = l.split()
    if f and f[0] == 'CERT3':
        W = f[2]; u = f[f.index('u') + 1]
        out += ['SURV W %s u %s v %s\n' % (W, u, x[5:]) for x in f if x.startswith('NEW3:') and (W, u, x[5:]) not in drop]
open('u3/open_u3.txt', 'w').writelines(out)                                     # 23,066 of 58,300
PY
  $H "ulimit -v 3000000; bin/slsep2 31 u3/open_u3.txt > u3/sl_u3.out"
  grep "^SLUNSEP" u3/sl_u3.out | cut -d' ' -f1-7 | sed 's/^SLUNSEP/SURV/' > u3/open_u3_r2.txt
  $H "ulimit -v 3000000; timeout 8m bin/slsep2 61 u3/open_u3_r2.txt 37 > u3/sl_u3_r2.out" || true
  python3 $E/round55_exact_sepcert.py u3 u3/b27_u3_sorted.txt u3/t3u_b27_seg1.out --sep u3/sl_u3.out u3/sl_u3_r2.out > u3/u3c.txt
  cd r54in
  python3 $E/round55_exact_sepcert.py pipe c3_lam4.out tally_lam4.txt ../sep/ol_s3_r55.out multi_e562_b34_s3_lam4.out \
      --sep ../sep/sl_e34.out ../sep/sl_e34_r2.out ../sep/unsep23.perm > ../sep/pt_lam4_sep.txt
  python3 $E/round55_exact_sepcert.py pipe c3_lam7.out tally_lam7.txt ../sep/ol_lam7_r55.out - \
      --sep ../sep/sl_e34.out ../sep/sl_e34_r2.out ../sep/unsep23.perm > ../sep/pt_lam7_sep.txt ;;
queue)         # section 6: generator + separation on further pairs (q/runner9-13.sh; one job at a time, pairs with most lines first)
  $H "ulimit -v 3000000; GEQ=1 timeout 10m bin/tgen2 q/skip_v22_pairs.txt 28 3 > q/tg_skipv22.out" || true   # stopped after pair 1
  $H "ulimit -v 3000000; GEQ=1 timeout 30m bin/tgen2 b27/pairs26.txt 27 3 > q/tg_b27.out" || true    # 13 pairs before a machine restart
  python3 - <<'PY'
done = set((l.split()[2], l.split()[l.split().index('u') + 1]) for l in open('q/tg_b27.out') if l.startswith('TILE'))
open('b27/pairs26_rest.txt', 'w').writelines(l for l in open('b27/pairs26.txt') if tuple(l.split()[:2]) not in done)
PY
  $H "ulimit -v 3000000; GEQ=1 timeout 9m bin/tgen2 b27/pairs26_rest.txt 27 3 > q/tg_b27b.out" || true
  $H "ulimit -v 3000000; GEQ=1 timeout 8m bin/tgen2 e34/pairs_e34.txt 34 3 > q/tg_e34s4.out" || true
  $H "ulimit -v 3000000; GEQ=1 timeout 10m bin/tgen2 f3/pairs_f3.txt 26 3 > q/tg_f3.out" || true
  python3 $E/round55_exact_surv.py q/sv_skipv22.txt q/tg_skipv22.out; python3 $E/round55_exact_surv.py q/sv_b27.txt q/tg_b27.out q/tg_b27b.out
  for s in e34s4 f3; do python3 $E/round55_exact_surv.py q/sv_$s.txt q/tg_$s.out; done
  for s in skipv22 b27 e34s4 f3; do $H "ulimit -v 3000000; timeout 5m bin/slsep2 61 q/sv_$s.txt > q/sl_$s.out" || true
    python3 $E/round55_exact_slcheck.py q/sl_$s.out | tail -1; done
  # words not separated: Lemma 1L' (sigma = 3, GEQ applicability)
  grep -h "^SLUNSEP" q/sl_b27.out q/sl_f3.out q/sl_e34s4.out | awk '{print "SURV W "$3" u "$5" v "$7}' > q/unsep_gen.txt
  $H "ulimit -v 3000000; timeout 300 python3 $E/round55_exact_nfgeq.py test q/unsep_gen.txt 3 60 > q/unsep_gen.nf"
  $H "ulimit -v 3000000; timeout 300 python3 $E/round55_exact_nfgeq.py test q/b27_unsep2.txt 3 120 > q/b27_unsep2.nf"   # preview words
  # q/runner12.sh: the last 6 V20b bwl 27 pairs (lines 8-13 of pairs26_rest.txt), separation, Lemma 1L' on what is left
  sed -n 8,13p b27/pairs26_rest.txt > b27/pairs26_rest2.txt
  $H "ulimit -v 3000000; GEQ=1 timeout 11m bin/tgen2 b27/pairs26_rest2.txt 27 3 > q/tg_b27c.out" || true
  python3 $E/round55_exact_surv.py q/sv_b27c.txt q/tg_b27c.out
  $H "ulimit -v 3000000; timeout 4m bin/slsep2 61 q/sv_b27c.txt > q/sl_b27c.out" || true; python3 $E/round55_exact_slcheck.py q/sl_b27c.out | tail -1
  grep "^SLUNSEP" q/sl_b27c.out | awk '{print "SURV W "$3" u "$5" v "$7}' > q/unsep_b27c.txt
  $H "ulimit -v 3000000; timeout 4m python3 $E/round55_exact_nfgeq.py test q/unsep_b27c.txt 3 60 > q/unsep_b27c.nf"
  # q/runner13.sh: S_k (k <= 8) on the 241 U3SITE words left by PSL(2, p <= 61), its checker, the U3SITE re-tally
  grep "^SLUNSEP" u3/sl_u3_r2.out | awk '{print "CERT3 W "$3" u "$5" NEW3:"$7}' > u3/unsep_u3.c3
  $H "ulimit -v 3000000; timeout 7m stdbuf -oL bin/permsep 8 u3/unsep_u3.c3 > u3/unsep_u3.perm" || true
  python3 $E/round48_exact_sepcheck.py u3/unsep_u3.perm | tail -2                # 237 SEP, checked; 4 UNSEP
  # the 4 words S_k left: R54's T3^U engine on them (3 had never been T3^U-tested), then PSL(2, p), 67 <= p <= 113, on the one kept
  python3 $E/round54_exact_u3tile.py $E/round49_exact_tile.cpp src/tile_u3.cpp; g++ -O2 -std=c++17 -o bin/tile_u3 src/tile_u3.cpp
  python3 -c "
left = set(tuple(l.split()[2:7:2]) for l in open('u3/unsep_u3.perm') if l.startswith('UNSEP'))
out = []
for l in open('u3/b27_u3_sorted.txt'):
    t = l.split()
    if t and t[0] == 'CERT3':
        W = t[2]; u = t[t.index('u') + 1]
        new = [x for x in t if x.startswith('NEW3:') and (W, u, x[5:]) in left]
        if new: out.append(' '.join([x for x in t if not x.startswith('NEW3:')] + new) + chr(10))
open('u3/left4.c3', 'w').writelines(out)"
  $H "ulimit -v 3000000; U3TILE=1 timeout 4m bin/tile_u3 test u3/left4.c3 3 > u3/left4.t3u"      # 3 DROP, 1 KEEP (as in R54)
  grep "^KEEP" u3/left4.t3u | awk '{print "SURV W "$3" u "$5" v "$7}' > u3/last1.txt
  $H "ulimit -v 3000000; timeout 5m bin/slsep2 113 u3/last1.txt 67 > u3/last1.sl" || true
  grep "xxxxxxyXXXXXyXYYYXYXY" u3/left4.c3 > u3/last1.c3                                     # q/runner14.sh: S_k, k <= 10, on it
  $H "ulimit -v 3000000; timeout 6m stdbuf -oL bin/permsep 10 u3/last1.c3 > u3/last1.perm10" || true
  test -s u3/last1.perm10 && python3 $E/round48_exact_sepcheck.py u3/last1.perm10 | tail -1
  cat u3/t3u_b27_seg1.out u3/left4.t3u > u3/t3u_all.out
  python3 $E/round55_exact_sepcert.py u3 u3/b27_u3_sorted.txt u3/t3u_all.out --sep u3/sl_u3.out u3/sl_u3_r2.out u3/unsep_u3.perm u3/last1.sl u3/last1.perm10 > u3/u3c.txt ;;
cert)          # sections 4 and 6: per-pair verdicts (S4C lines) and the certificate records of the pairs certified with tgen
  for a in "b27/pairs27.txt v20b_b27 b27/tgen_p140.out q/tg_b27.out q/tg_b27b.out q/tg_b27c.out" "q/skip_v22_pairs.txt v22_b24 q/tg_skipv22.out" \
           "f3/pairs_f3.txt f3_b21 q/tg_f3.out" "e34/pairs_e34.txt e562_b34 q/tg_e34s4.out"; do set -- $a
    python3 $E/round55_exact_cert.py $1 t4/tally_$2.txt t4/cand4r_$2.out --tile $3 $4 $5 $6 --nf b27/nf_p140.out q/b27_unsep2.nf q/unsep_gen.nf q/unsep_b27c.nf --nf4 t4/nf4_r53.out \
        --sep sep/p140.slout sep/sl_t4.out q/sl_b27.out q/sl_b27c.out q/sl_skipv22.out q/sl_f3.out q/sl_e34s4.out --cert q/cert_$2.txt --label "$2" > q/s4c_$2.txt; done ;;
results)       # the files in results/ and certificates/ (section 8)
  cat sep/p140.slout sep/sl_*.out q/sl_*.out u3/sl_u3*.out u3/last1.sl | awk '$1=="SLSEP"{key=$3" "$5; if (key!=last) {print key; last=key} print "  "$7" psl "$9" "$11" "$13}' > sep/en_format_all.txt
  $H "ulimit -v 3000000; python3 $E/round53_en_pslcheck.py sep/en_format_all.txt > sep/en_check_all.out 2>&1"     # every SLSEP line of the round
  { echo "# Round 55 exact: generator checks (section 2.2) and the sigma = 2 controls at the extended applicability (section 1)"
    for f in b27/tgen_v22a.out b27/tgen_v22b.out b27/gen_v22b.out q/regress_v22a.out; do echo "## $f"; grep -v "^TILE" $f; grep "^TILE" $f | cut -c1-400; done
    echo "## tgencheck compare (140-line pair, 3,000 near-misses)"; python3 $E/round55_exact_tgencheck.py compare b27/tgen_p140.out xxxxxxyxYYxyXXXXXy b27/mut_p140_test.out
    echo "## R49 cand at L = 25 on the 140-line pair"; grep -v "^KEEP\|^DROP" b27/cand25_p140.out | cut -c1-300
    echo "## geqcontrols"; cat logs/geqcontrols.out; } > $R/round55_exact_checks.txt
  { echo "# Round 55 exact: SLSEP lines (round55_exact_slsep.cpp), SLUNSEP lines, slcheck tallies, the en checker's verdict"
    for f in sep/p140.slout sep/sl_v22.out sep/sl_e32.out sep/sl_e32_r2.out sep/sl_e34.out sep/sl_e34_r2.out sep/sl_t4.out q/sl_*.out sep/unsep23.perm sep/unsep3.nf u3/sl_u3.out u3/sl_u3_r2.out u3/unsep_u3.perm u3/left4.t3u u3/last1.sl u3/last1.perm10 q/unsep_gen.nf q/unsep_b27c.nf; do echo "## $f"; cat $f; done
    for f in sep/p140.slout sep/sl_*.out q/sl_*.out u3/sl_u3*.out u3/last1.sl; do echo "## slcheck $f: $(python3 $E/round55_exact_slcheck.py $f | tail -1)"; done
    for f in sep/unsep23.perm u3/unsep_u3.perm u3/last1.perm10; do echo "## sepcheck $f: $(python3 $E/round48_exact_sepcheck.py $f | tail -1)"; done
    echo "## round53_en_pslcheck.py sep/en_format_all.txt"; cat sep/en_check_all.out; } | gzip -9 > $R/round55_exact_sep.txt.gz
  { echo "# Round 55 exact: the 140-line pair (section 4): TILE line, Lemma 1L' verdicts (stopped at 1,211), OPEN-word checks"
    cat b27/tgen_p140.out b27/nf_p140.out sep/open1.out sep/open1.mcout; } | gzip -9 > $R/round55_exact_p140.txt.gz
  { echo "# Round 55 exact: per-pair verdicts (sections 4-6)"; for f in q/s4c_*.txt sep/s4c_v22_sep.txt sep/s4c_e32_sep.txt sep/pt_lam4_sep.txt sep/pt_lam7_sep.txt u3/u3c.txt; do echo "## $f"; cat $f; done
    for f in q/tg_*.out; do echo "## $f"; cat $f; done; } | gzip -9 > $R/round55_exact_queue.txt.gz
  cat q/cert_v20b_b27.txt q/cert_v22_b24.txt q/cert_f3_b21.txt q/cert_e562_b34.txt sep/cert_sep_v22e32.txt | gzip -9 > $C/round55_exact_s4max.txt.gz ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $E/../lean
  nice -n 5 lake env lean ACResearch/Round55/ExactGeq.lean; nice -n 5 lake env lean ACResearch/Round55/ExactSep.lean ;;
*) echo "sections: inputs build geq check p140 sep queue cert results lean"; exit 1 ;;
esac
