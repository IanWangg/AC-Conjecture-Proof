#!/bin/bash
# Round 53, track exact: reproduction of every computation in research/round-53-exact.md.
# usage: round53_exact_runs.sh SECTION      (WD = working directory; heavy steps are run as nice -n 10 with ulimit -v 3000000,
#                                            in resumable segments of < 90 min; one heavy job at a time)
# Inputs from earlier rounds: results/round50_exact_dr2.txt, round49_exact_q3.txt, round49_exact_q3b.txt,
# round49_exact_sigma4_b27.txt, round48_exact_s3_lam36.cert.gz, round46_exact_validate.txt; Round 52's T4 outputs
# (WD/t4/cand4r_*.out, WD/t4/tally_*.txt = Round 52 scratch t4/, made by round52_exact_runs.sh t4); Round 51's DR2^full outputs of
# E562 bwl 34 lambda3 = 4 (WD/dr2/dr2_e562_b34_s3_lam4_?.out, the --noc3 build of round48_exact_dr3.cpp, round51_exact_runs.sh);
# Round 52's E562 bwl 34 files (WD/pipe/c3_lam{1,7}.out, tally_lam{1,7}.txt, ring/surv_lam7.txt, ring/nf_lam7.out,
# mc/multi_e562_b34_s3_lam{1,4}.out); the split closure files WD/split/*.txt ("W s mult", made by round48/49_exact_runs.sh).
set -e
E=$(cd "$(dirname "$0")" && pwd); R=$E/../results; C=$E/../certificates
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact53}
cd $WD; mkdir -p bin src pipe ring s4 u3 nf4
H="nice -n 10 bash -c"
case "$1" in
build)         # the C++ engines: R48's dr3 with the side-file / --ignore-u3 options (Round 53 patch), R49's tile (T_3 / T_4)
  python3 $E/round53_exact_c3side.py patch $E/round48_exact_dr3.cpp src/dr3side2.cpp
  g++ -O2 -std=c++17 -o bin/dr3side src/dr3side2.cpp          # (the runs of section 3/4 used the build without --ignore-u3:
                                                               #  identical code path when the option is not given)
  cp bin/dr3side bin/dr3side2
  g++ -O2 -std=c++17 -o bin/tile $E/round49_exact_tile.cpp ;;
controls)      # section 2.2: sigma = 2 controls, sigma = 4 positive controls (2-fold covers), sigma = 3 regression (each < 5 min)
  python3 $E/round53_exact_nf4.py controls > nf4/controls.out
  python3 $E/round53_exact_nf4.py cover > nf4/cover.out
  python3 $E/round53_exact_nf4.py regress ring/escdep.txt 3 > nf4/regress_escdep.out ;;   # escdep.txt = R52's 44 escape-dependent
e562)          # section 3.  lambda3 = 7: escape-free Lemma 1L' (sigma = 3) on R52's 666 unreached T_3-tileable words, in segments
  # ring/rem666_sorted.txt = the SURV lines of ring/surv_lam7.txt without a verdict in ring/nf_lam7.out, sorted by pair size
  $H "ulimit -v 3000000; timeout 85m python3 $E/round52_exact_nofold.py test ring/rem666_sorted.txt 3 > ring/nf_lam7_seg1.out"   # (stopped after 12 min, 109 verdicts)
  # lambda3 = 4: weak C3 from R51's DR2^full output (side file), T_3, Lemma 1L'
  python3 $E/round53_exact_c3side.py side dr2/dr2_e562_b34_s3_lam4_?.out > pipe/side_lam4.txt
  $H "ulimit -v 3000000; timeout 85m bin/dr3side --full --dr2side pipe/side_lam4.txt certify3 split/e562_b34_s3_lam4.txt 34 > pipe/c3_lam4.out"
  grep " CAND3" pipe/c3_lam4.out > pipe/cand_lam4.txt
  $H "ulimit -v 3000000; timeout 85m bin/tile test pipe/cand_lam4.txt 3 > pipe/t3_lam4_seg1.out"
  python3 $E/round52_exact_t3resume.py merge pipe/cand_lam4.txt pipe/t3_lam4_seg*.out > pipe/t3_lam4.merged
  python3 $E/round49_exact_tally.py pipe/cand_lam4.txt pipe/t3_lam4.merged > pipe/tally_lam4.txt
  grep "^KEEP" pipe/t3_lam4.merged | sed 's/^KEEP/SURV/' > ring/surv_lam4.txt
  # queue: lambda3 = 4 words sorted by pair size (pairs with fewest T_3-tileable words first), then the rest of lambda3 = 7
  python3 - <<'EOF'
import collections
def q(fn):
    L = [l for l in open(fn) if l.startswith('SURV')]
    c = collections.Counter((l.split()[2], l.split()[4]) for l in L)
    return sorted(L, key=lambda l: (c[(l.split()[2], l.split()[4])], l.split()[2], l.split()[4], l.split()[6]))
done7 = set(tuple(l.split()[2:7:2]) for l in open('ring/nf_lam7_seg1.out'))
rest7 = [l for l in q('ring/rem666_sorted.txt') if tuple(l.split()[2:7:2]) not in done7]
open('ring/q_s3.txt', 'w').writelines(q('ring/surv_lam4.txt') + rest7)
EOF
  $H "ulimit -v 3000000; timeout 85m python3 $E/round53_exact_nf4.py test ring/q_s3.txt 3 30 > ring/nf_s3_seg1.out" ;;   # (stopped after 11 verdicts; resumable: rerun on the words without a line)
e562tally)     # section 3 tallies (NF-* read as OL-*; MULTI flags from R51's mincap runs)
  cat ring/nf_s3_seg*.out | sed 's/^NF-/OL-/' > ring/ol_s3.out
  sed 's/^NF-/OL-/' ring/nf_lam7.out ring/nf_lam7_seg1.out > ring/ol_lam7_r53.out; cat ring/ol_s3.out >> ring/ol_lam7_r53.out
  python3 $E/round51_exact_pipetally.py pipe/c3_lam4.out pipe/tally_lam4.txt ring/ol_s3.out mc/multi_e562_b34_s3_lam4.out > pipe/pt_lam4.txt
  python3 $E/round51_exact_pipetally.py pipe/c3_lam7.out pipe/tally_lam7.txt ring/ol_lam7_r53.out > pipe/pt_lam7.txt ;;
s4c3)          # section 4: weak C3 of the sigma_max = 4 files from the known DR2^full (side files), then T_3 and Lemma 1L' (sigma = 3)
  sec() { awk -v s="## $2" '$0==s{f=1;next} /^## /{f=0} f' $1; }
  sec $R/round50_exact_dr2.txt e562_b32_s4 > pipe/dr2_e562_b32_s4.out
  sec $R/round50_exact_dr2.txt v20b_b25_s4 > pipe/dr2_v20b_b25_s4.out
  sec $R/round50_exact_dr2.txt v20b_b26_s4 > pipe/dr2_v20b_b26_s4.out
  sec $R/round49_exact_q3.txt v22_b24_s4 > pipe/dr2_v22_b24_s4.out
  for b in e562_b32 v20b_b25 v20b_b26 v22_b24; do python3 $E/round53_exact_c3side.py side pipe/dr2_${b}_s4.out > pipe/side_${b}_s4.txt; done
  for b in e562_b32 v20b_b25 v20b_b26; do
    $H "ulimit -v 3000000; timeout 15m bin/dr3side --full --maxsig 4 --dr2side pipe/side_${b}_s4.txt certify3 split/${b}_s4.txt $(grep -m1 '^CERT3' pipe/dr2_${b}_s4.out | awk '{print $7}') > pipe/c3s4_$b.out"
  done
  # V22 bwl 24 (L = 28): the first 4 pairs at 2*10^7 steps per pair, the other 123 at 5*10^6
  head -4 split/v22_b24_s4.txt > s4/v22_first4.txt; tail -n +5 split/v22_b24_s4.txt > s4/v22_rest.txt
  $H "ulimit -v 3000000; timeout 12m bin/dr3side --full --maxsig 4 --steps 20000000 --dr2side pipe/side_v22_b24_s4.txt certify3 s4/v22_first4.txt 28 > pipe/c3s4_v22_b24_part1.out"
  $H "ulimit -v 3000000; timeout 12m bin/dr3side --full --maxsig 4 --steps 5000000 --dr2side pipe/side_v22_b24_s4.txt certify3 s4/v22_rest.txt 28 > pipe/c3s4_v22_b24_part2.out"
  # pairs that are S4-NONE and DR2-EXACT1 in Round 52's T4 tally, CAND3 lines sorted by number of candidates
  python3 $E/round53_exact_s4cert.py select t4/tally_v22_b24.txt s4/sel_v22.txt pipe/c3s4_v22_b24_part1.out pipe/c3s4_v22_b24_part2.out
  $H "ulimit -v 3000000; timeout 15m bin/tile test s4/sel_v22.txt 3 > pipe/t3_v22_seg1.out"     # resumable (round52_exact_t3resume.py rem)
  # Lemma 1L' (sigma = 3) on the T_3-kept words: pairs whose candidates are all T_3-tested first, fewest kept words first
  python3 - <<'EOF'
import collections
c3 = {}
for ln in open('s4/sel_v22.txt'):
    f = ln.split(); c3[(f[2], f[f.index('u') + 1])] = [x[5:] for x in f if x.startswith('NEW3:')]
t3 = {}
for ln in open('pipe/t3_v22_seg1.out'):
    f = ln.split()
    if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t3[(f[2], f[4], f[6])] = f[0]
full = [p for p in c3 if all((p[0], p[1], v) in t3 for v in c3[p])]
keep = collections.defaultdict(list)
for (W, u, v), s in t3.items():
    if s != 'DROP': keep[(W, u)].append(v)
order = sorted(full, key=lambda p: len(keep[p])) + sorted([p for p in keep if p not in full], key=lambda p: len(keep[p]))
with open('s4/surv_v22.txt', 'w') as o:
    for p in order:
        for v in sorted(keep[p]): o.write('SURV W %s u %s v %s\n' % (p[0], p[1], v))
EOF
  # (Round 53: the first pair's two words were run first, s4/nf_v22p1.out; then segment 1 = 12 min, segment 2 = the rest, 9 min)
  $H "ulimit -v 3000000; timeout 12m python3 $E/round53_exact_nf4.py test s4/surv_v22.txt 3 60 > s4/nf3_v22_seg1.out"
  awk '{print $3" "$5" "$7}' s4/nf3_v22_seg1.out | sort -u > s4/done_nf3.keys
  awk -v kf=s4/done_nf3.keys 'BEGIN{while((getline l < kf)>0){k[l]=1}} !(($3" "$5" "$7) in k)' s4/surv_v22.txt > s4/surv_v22_rem.txt
  $H "ulimit -v 3000000; timeout 9m python3 $E/round53_exact_nf4.py test s4/surv_v22_rem.txt 3 60 > s4/nf3_v22_seg2.out"   # (stopped after 36)
  # V20b bwl 26 (= bwl 25's pairs at the same L = 26): T_3 and Lemma 1L' on the 8 pairs with fewest weak C3 candidates
  python3 $E/round53_exact_s4cert.py select t4/tally_v20b_b26.txt s4/sel_v20b26.txt pipe/c3s4_v20b_b26.out
  head -8 s4/sel_v20b26.txt > s4/sel_v20b26_top8.txt
  $H "ulimit -v 3000000; timeout 10m bin/tile test s4/sel_v20b26_top8.txt 3 > pipe/t3_v20b26_seg1.out"
  grep "^KEEP" pipe/t3_v20b26_seg1.out | sed 's/^KEEP/SURV/' > s4/surv_v20b26.txt     # (Round 53: ordered by pair, fewest words first)
  $H "ulimit -v 3000000; timeout 12m python3 $E/round53_exact_nf4.py test s4/surv_v20b26.txt 3 60 > s4/nf3_v20b26_seg1.out"
  tail -n +9 s4/sel_v20b26.txt > s4/sel_v20b26_rest.txt                                  # the other 14 pairs
  $H "ulimit -v 3000000; timeout 7m bin/tile test s4/sel_v20b26_rest.txt 3 > pipe/t3_v20b26_seg2.out"
  grep "^KEEP" pipe/t3_v20b26_seg2.out | sed 's/^KEEP/SURV/' > s4/surv_v20b26_b.txt   # (Round 53: ordered by pair, fewest words first)
  $H "ulimit -v 3000000; timeout 8m python3 $E/round53_exact_nf4.py test s4/surv_v20b26_b.txt 3 60 > s4/nf3_v20b26_seg2.out" ;;
s4open)        # section 4: Lemma 1L' at sigma = 4 (Lemma NF4 + budget-8 rules) on Round 52's T4-kept words of the S4-OPEN pairs
  python3 $E/round53_exact_s4cert.py open t4 > s4/open4.txt        # SURV lines, pairs with fewest kept words first
  $H "ulimit -v 3000000; timeout 15m python3 $E/round53_exact_nf4.py test s4/open4.txt 4 20 > s4/nf4_open_seg1.out" ;;
s4cert)        # section 4: per-pair verdicts and the certificate of the certified sigma_max = 4 pairs
  rm -f s4/cert_s4max.txt
  python3 $E/round53_exact_s4cert.py s4/sel_v22.txt t4/tally_v22_b24.txt t4/cand4r_v22_b24.out --t3 pipe/t3_v22_seg*.out \
      --nf3 s4/nf_v22p1.out s4/nf3_v22_seg*.out --nf4 s4/nf4_open_seg*.out --cert s4/cert_s4max.txt > s4/s4c_v22.txt
  for b in v20b_b26 v20b_b25; do
    python3 $E/round53_exact_s4cert.py pipe/c3s4_$b.out t4/tally_$b.txt t4/cand4r_$b.out --t3 pipe/t3_v20b26_seg*.out \
        --nf3 s4/nf3_v20b26_seg*.out --cert s4/cert_s4max.txt > s4/s4c_${b#v20b_b}.txt
  done
  mv s4/s4c_26.txt s4/s4c_v20b26.txt; mv s4/s4c_25.txt s4/s4c_v20b25.txt
  gzip -9c s4/cert_s4max.txt > $C/round53_exact_s4max.txt.gz ;;
pycheck)       # section 4: second implementation of weak C3 + T_3 (R49's 'tile cand', separate code) on four certified pairs
  echo "xxxxxxyXXXXYxyyyxyXy xyyyyxY 1" > s4/pair_v22p1.txt
  $H "ulimit -v 3000000; timeout 8m bin/tile cand s4/pair_v22p1.txt 28 3 > s4/cand3_v22p1.out"
  for W in xxxxxxyXYxyxYYxxxxxxyy xxxxxxyXXXXYxYXYYYXy xxxxxxxxyXXXXyXYYxYXY; do grep -h "^CERT3 W $W " s4/sel_v22.txt | awk '{print $3, $5, 1}'; done > s4/pair_v22x.txt
  $H "ulimit -v 3000000; timeout 5m bin/tile cand s4/pair_v22x.txt 28 3 > s4/cand3_v22x.out"
  # (not run in Round 53: the Python tiling model on all candidates of a certified pair, ~0.3-1 s per word:
  #  python3 $E/round53_exact_s4cert.py allwords s4/sel_v22.txt xxxxxxyXXXXYxyyyxyXy > s4/all_v22p1.txt
  #  python3 $E/round53_exact_nf4.py test s4/all_v22p1.txt 3 60 > s4/py_v22p1.out)
  ;;
u3)            # section 5: DR2^full + weak C3 on the 70 U3SITE pairs of V20b bwl 27 (sigma_max = 3, L = 27) with the 3-site stop off
  zcat $R/round48_exact_s3_lam36.cert.gz | grep "^CERT3" | grep "U3SITE$" | awk '{print $3, $5, $(NF-1)}' > u3/b27_u3_in.txt
  $H "ulimit -v 3000000; timeout 8m bin/dr3side2 --full --ignore-u3 certify3 u3/b27_u3_in.txt 27 > u3/b27_u3ign.out" ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $E/../lean; nice -n 5 lake env lean ACResearch/Round53/ExactNF4.lean ;;
*) echo "sections: build controls e562 e562tally s4c3 s4open s4cert pycheck u3 lean"; exit 1 ;;
esac
