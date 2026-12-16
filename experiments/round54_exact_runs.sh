#!/bin/bash
# Round 54, track exact: reproduction of every computation in research/round-54-exact.md.
# usage: round54_exact_runs.sh SECTION
# WD = working directory: a copy of Round 53's working directory (round53_exact_runs.sh; it holds Round 52's T4 outputs t4/, the
# split closure files split/, the Round 53 outputs pipe/ s4/ ring/ u3/ and the engines bin/tile, bin/dr3side built there).
# Heavy steps run as nice -n 10 with ulimit -v 3000000, one at a time, each well under 90 minutes; Lemma 1L' runs are resumable
# (re-run on the words without a verdict line; which words a time box reaches depends on the machine load, the verdicts do not).
set -e
E=$(cd "$(dirname "$0")" && pwd); R=$E/../results; C=$E/../certificates
WD=${WD:-/tmp/claude-0/s/481689775154/scratchpad/exact54}
cd $WD; mkdir -p bin src pipe ring s4 u3 u3t nf4b b27 f3
H="nice -n 10 bash -c"
case "$1" in
build)         # the U3SITE tile engine (section 4); bin/tile and bin/dr3side are Round 53's builds (round53_exact_runs.sh build)
  python3 $E/round54_exact_u3tile.py $E/round49_exact_tile.cpp src/tile_u3.cpp
  g++ -O2 -std=c++17 -o bin/tile_u3 src/tile_u3.cpp
  # sanity: without U3TILE the patched engine must reproduce R49's engine byte for byte
  grep -m1 "^CERT3 W xxxxyxYxyxyXXXXyyXXYxYY " u3/b27_u3ign.out | cut -d" " -f1-181 > u3t/test1.txt     # (its first 150 candidates)
  bin/tile test u3t/test1.txt 3 > u3t/test1_orig.out; bin/tile_u3 test u3t/test1.txt 3 > u3t/test1_u3off.out
  cmp u3t/test1_orig.out u3t/test1_u3off.out && echo "tile_u3 without U3TILE: identical"
  U3TILE=1 bin/tile_u3 test u3t/test1.txt 3 > u3t/test1_u3on.out      # (16 KEEP, a superset of the 3 KEEP of R49's engine)
  ;;
v22)           # section 2: V22 bwl 24 (L = 28) - T3 on the 19 pairs Round 53 did not reach, Lemma 1L' (sigma = 3) on the kept words
  python3 $E/round52_exact_t3resume.py rem s4/sel_v22.txt pipe/t3_v22_seg1.out > s4/rem_v22_t3.txt
  $H "ulimit -v 3000000; timeout 85m bin/tile test s4/rem_v22_t3.txt 3 > pipe/t3_v22_seg2.out"          # (14.5 min)
  python3 - <<'PY'
import collections, glob
c3 = {}
for ln in open('s4/sel_v22.txt'):
    f = ln.split(); c3[(f[2], f[f.index('u') + 1])] = [x[5:] for x in f if x.startswith('NEW3:')]
t3 = {}
for fn in ('pipe/t3_v22_seg1.out', 'pipe/t3_v22_seg2.out'):
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t3[(f[2], f[4], f[6])] = f[0]
done = set()
for fn in ['s4/nf_v22p1.out', 's4/nf3_v22_seg1.out', 's4/nf3_v22_seg2.out']:
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0].startswith('NF-') and f[0] != 'NF-TIMEOUT': done.add((f[2], f[4], f[6]))
keep = collections.defaultdict(list)
for p in c3:
    for v in c3[p]:
        s = t3.get((p[0], p[1], v))
        if s is not None and s != 'DROP' and (p[0], p[1], v) not in done: keep[p].append(v)
order = sorted(keep, key=lambda p: (len(keep[p]), p))
with open('s4/surv_v22_q3.txt', 'w') as o:
    for p in order:
        for v in sorted(keep[p], key=lambda w: (len(w), w)): o.write('SURV W %s u %s v %s\n' % (p[0], p[1], v))
PY
  $H "ulimit -v 3000000; timeout 30m python3 $E/round53_exact_nf4.py test s4/surv_v22_q3.txt 3 60 > s4/nf3_v22_seg3.out" ;;
check)         # section 2: second implementation (R49's tile cand: its own weak C3 generator + T3) on two newly certified V22 pairs
  echo "xxxxxxyxYxYXYYYXXXXXXy xYxYYYYYY 1" > s4/pair54_a.txt
  echo "xxxxxxxxyXXXXyXyyxYXY xyxyxyxyxY 1" > s4/pair54_b.txt
  $H "ulimit -v 3000000; timeout 6m bin/tile cand s4/pair54_a.txt 28 3 > s4/cand54_a.out"     # 1,847 candidates, kept 35 (= T3 KEEP set)
  $H "ulimit -v 3000000; timeout 6m bin/tile cand s4/pair54_b.txt 28 3 > s4/cand54_b.out"    # 3,651 candidates, kept 6 (= T3 KEEP set)
  echo "xxxxyxxxyXYXXXYXYYxyyyy xyyyyxYYY 33" > s4/pair54_c.txt                                # E562 bwl 32, the 33-line pair
  $H "ulimit -v 3000000; timeout 6m bin/tile cand s4/pair54_c.txt 32 3 > s4/cand54_c.out" ;;
v20b)          # section 2: V20b bwl 25/26 (L = 26) - the 58 T3-kept words of pair W = xxxxxxyXXXXXYXyyXY not reached in Round 53
  cat s4/nf3_v20b26_seg1.out s4/nf3_v20b26_seg2.out | awk '{print $3" "$5" "$7}' | sort -u > s4/done_v20b.keys
  grep -h "^KEEP" pipe/t3_v20b26_seg1.out pipe/t3_v20b26_seg2.out | sed 's/^KEEP/SURV/' \
    | awk -v kf=s4/done_v20b.keys 'BEGIN{while((getline l < kf)>0){k[l]=1}} !(($3" "$5" "$7) in k)' > s4/surv_v20b26_rem.txt
  $H "ulimit -v 3000000; timeout 20m python3 $E/round53_exact_nf4.py test s4/surv_v20b26_rem.txt 3 60 > s4/nf3_v20b26_seg3.out" ;;  # (1 min)
e562b32)       # section 2: E562 bwl 32 (L = 32) - T3 on the 232,298 weak C3 candidates of the 12 selected pairs, Lemma 1L' on the kept
  python3 $E/round53_exact_s4cert.py select t4/tally_e562_b32.txt s4/sel_e562b32.txt pipe/c3s4_e562_b32.out
  $H "ulimit -v 3000000; timeout 30m bin/tile test s4/sel_e562b32.txt 3 > pipe/t3_e562b32_seg1.out"
  # (resumable: python3 $E/round52_exact_t3resume.py rem s4/sel_e562b32.txt pipe/t3_e562b32_seg*.out > s4/rem_e562b32.txt)
  python3 - <<'PY'
import collections, glob
c3 = {}
for ln in open('s4/sel_e562b32.txt'):
    f = ln.split(); c3[(f[2], f[f.index('u') + 1])] = [x[5:] for x in f if x.startswith('NEW3:')]
t3 = {}
for fn in sorted(glob.glob('pipe/t3_e562b32_seg*.out')):
    for ln in open(fn):
        f = ln.split()
        if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t3[(f[2], f[4], f[6])] = f[0]
full = [p for p in c3 if all((p[0], p[1], v) in t3 for v in c3[p])]
keep = collections.defaultdict(list)
for (W, u, v), s in t3.items():
    if s != 'DROP': keep[(W, u)].append(v)
order = sorted(full, key=lambda p: len(keep[p])) + sorted([p for p in keep if p not in full], key=lambda p: len(keep[p]))
with open('s4/surv_e562b32.txt', 'w') as o:
    for p in order:
        for v in sorted(keep[p], key=lambda w: (len(w), w)): o.write('SURV W %s u %s v %s\n' % (p[0], p[1], v))
PY
  $H "ulimit -v 3000000; timeout 15m python3 $E/round53_exact_nf4.py test s4/surv_e562b32.txt 3 60 > s4/nf3_e562b32_seg1.out" ;;
s4cert)        # section 2: per-pair verdicts (Round 53's criteria and program) and the certificate of the NEW certified pairs
  rm -f s4/cert54_all.txt
  python3 $E/round53_exact_s4cert.py s4/sel_v22.txt t4/tally_v22_b24.txt t4/cand4r_v22_b24.out --t3 pipe/t3_v22_seg*.out \
      --nf3 s4/nf_v22p1.out s4/nf3_v22_seg*.out --nf4 s4/nf4_open_seg*.out --cert s4/cert54_all.txt > s4/s4c54_v22.txt
  for b in v20b_b26 v20b_b25; do
    python3 $E/round53_exact_s4cert.py pipe/c3s4_$b.out t4/tally_$b.txt t4/cand4r_$b.out --t3 pipe/t3_v20b26_seg*.out \
        --nf3 s4/nf3_v20b26_seg*.out --cert s4/cert54_all.txt > s4/s4c54_$b.txt
  done
  python3 $E/round53_exact_s4cert.py pipe/c3s4_e562_b32.out t4/tally_e562_b32.txt t4/cand4r_e562_b32.out \
      --t3 pipe/t3_e562b32_seg*.out --nf3 s4/nf3_e562b32_seg*.out --nf4 s4/nf4_open_seg*.out --cert s4/cert54_all.txt > s4/s4c54_e562_b32.txt
  # keep the pair records that are not in Round 53's certificate (same format: '## CERT-S4MAX ...' header, T4R, CERT3, verdicts)
  zcat $C/round53_exact_s4max.txt.gz | grep "^## CERT-S4MAX" > s4/cert53_headers.txt
  python3 - <<'PY'
old = set(l.rstrip('\n') for l in open('s4/cert53_headers.txt'))
out = open('s4/cert54_new.txt', 'w'); keep = False; n = 0
out.write("# Round 54 exact: certificates of the sigma_max = 4 pairs certified exact in Round 54 and not in certificates/round53_exact_s4max.txt.gz\n"
          "# (research/round-54-exact.md section 2; Round 53's format and criteria, round53_exact_s4cert.py)\n"
          "# per pair: Round 52's T4R line (sigma <= 2: DR2 EXACT1; sigma = 4: S4-NONE), the certify3 line with all weak C3 candidates (NEW3),\n"
          "# and one verdict line per candidate (DROP = no T_3 tiling, R49 tile test; NF-DEAD = escape-free Lemma 1L' program at sigma = 3)\n"
          "# (a pair occurring in two closure files at the same L appears once per file)\n")
for ln in open('s4/cert54_all.txt'):
    if ln.startswith('## CERT-S4MAX'):
        keep = ln.rstrip('\n') not in old; n += keep
    if keep: out.write(ln)
print('new pair records', n)
PY
  gzip -9c s4/cert54_new.txt > $C/round54_exact_s4max.txt.gz ;;
e562b34)       # section 3: E562 bwl 34 (sigma_max = 3) - Lemma 1L' on the 2,989 T3-tileable words without a verdict, then the tallies
  python3 - <<'PY'
import collections
done = set()
for ln in open('ring/nf_s3_seg1.out'):
    f = ln.split()
    if len(f) >= 7 and f[0].startswith('NF-') and f[0] != 'NF-TIMEOUT': done.add((f[2], f[4], f[6]))
rest = [l for l in open('ring/q_s3.txt') if l.startswith('SURV') and tuple(l.split()[2:7:2]) not in done]
c = collections.Counter((l.split()[2], l.split()[4]) for l in rest)
rest.sort(key=lambda l: (c[(l.split()[2], l.split()[4])], l.split()[2], l.split()[4], len(l.split()[6]), l.split()[6]))
open('ring/q54_s3.txt', 'w').writelines(rest)
PY
  $H "ulimit -v 3000000; timeout 22m python3 $E/round53_exact_nf4.py test ring/q54_s3.txt 3 30 > ring/nf54_s3_seg1.out"
  # tallies (Round 53's e562tally with the new segment; NF-* read as OL-*)
  cat ring/nf_s3_seg*.out ring/nf54_s3_seg*.out | sed 's/^NF-/OL-/' > ring/ol_s3_r54.out
  sed 's/^NF-/OL-/' ring/nf_lam7.out ring/nf_lam7_seg1.out > ring/ol_lam7_r54.out; cat ring/ol_s3_r54.out >> ring/ol_lam7_r54.out
  python3 $E/round51_exact_pipetally.py pipe/c3_lam4.out pipe/tally_lam4.txt ring/ol_s3_r54.out mc/multi_e562_b34_s3_lam4.out > pipe/pt54_lam4.txt
  python3 $E/round51_exact_pipetally.py pipe/c3_lam7.out pipe/tally_lam7.txt ring/ol_lam7_r54.out > pipe/pt54_lam7.txt ;;
u3)            # section 4: T3^U (budget 8, relaxed 3-site conditions) on all weak C3 candidates of the 70 U3SITE pairs of V20b bwl 27
  python3 - <<'PY'
rows = []
for ln in open('u3/b27_u3ign.out'):
    f = ln.split()
    if f and f[0] == 'CERT3' and 'CAND3' in f: rows.append((int(f[f.index('new') + 1]), ln))
rows.sort()          # by number of weak C3 candidates, then by line
open('u3t/b27_u3_sorted.txt', 'w').writelines(r[1] for r in rows)
PY
  $H "ulimit -v 3000000; U3TILE=1 timeout 10m bin/tile_u3 test u3t/b27_u3_sorted.txt 3 > u3t/t3u_b27_seg1.out"
  python3 - <<'PY' > u3t/u3_tally.txt
import collections
t = {}
for ln in open('u3t/t3u_b27_seg1.out'):
    f = ln.split()
    if len(f) >= 7 and f[0] in ('KEEP', 'DROP', 'HANG', 'LIMIT'): t[(f[2], f[4], f[6])] = f[0]
tot = collections.Counter()
for ln in open('u3t/b27_u3_sorted.txt'):
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; lines = int(f[f.index('lines') + 1])
    c = collections.Counter(t.get((W, u, x[5:]), 'untested') for x in f if x.startswith('NEW3:'))
    st = 'S3-CLOSED-TAU1' if set(c) == {'DROP'} else ('S3-UNTESTED' if c.get('untested') else 'S3-KEPT')
    tot[st] += 1; tot[st + '-lines'] += lines
    print('U3T3 %s W %s u %s lines %d %s' % (st, W, u, lines, dict(c)))
print('#', dict(tot))
PY
  tail -1 u3t/u3_tally.txt ;;
tau)           # section 4.1: the u-shell bound on the 70 U3SITE pairs (independent of Round 52's code)
  python3 $E/round54_exact_tau.py u3/b27_u3ign.out > u3t/tau_b27.txt ;;
brute)         # section 1.3: brute-force check of the fold pocket (1 min) and positive controls (seconds each)
  nice -n 15 python3 $E/round54_exact_nf4brute.py 12 4 > nf4b/brute12.out
  python3 $E/round54_exact_nf4brute.py 9 4 shells5 > nf4b/ctl_shells5.out
  python3 $E/round54_exact_nf4brute.py 9 4 i2 > nf4b/ctl_i2.out
  python3 $E/round54_exact_nf4brute.py 9 4 > nf4b/strict9.out ;;
probes)        # section 2.5: why V20b bwl 27 / F3 bwl 21 at sigma_max = 4 were not started (each < 1 min)
  echo "xxxxxxyxYYxyXXXXXy xxyxxyxxyxYxy 140" > b27/probe1.txt
  $H "ulimit -v 3000000; timeout 5m bin/dr3side --full --maxsig 4 --steps 20000000 --dr2side pipe/side_v20b_b27_s4.txt certify3 b27/probe1.txt 27 > b27/probe1.out"
  $H "ulimit -v 3000000; timeout 5m bin/tile gen b27/probe1.txt 27 3 > b27/gen_probe1.out"       # -> HANG (gmax 9, 2 gmax = n)
  python3 - <<'PY'      # F3 side file: the DR2-EXACT1 pairs of Round 52's T4 tally, plus Round 53's side entry
S = set()
for ln in open('t4/tally_f3_b21.txt'):
    f = ln.split()
    if f and f[0] == 'T4R' and f[f.index('dr2') + 1] == 'EXACT1': S.add('%s %s' % (f[2], f[4]))
S |= set(l.rstrip('\n') for l in open('pipe/side_f3_b21_s4.txt'))
open('f3/side_f3_b21_s4_exact1.txt', 'w').writelines(s + '\n' for s in sorted(S))
PY
  echo "xxxyxYxyxxxYY xxxxxxxxxxxYxxxxY 8" > f3/probe1.txt
  $H "ulimit -v 3000000; timeout 5m bin/dr3side --full --maxsig 4 --steps 20000000 --dr2side f3/side_f3_b21_s4_exact1.txt certify3 f3/probe1.txt 26 > f3/probe1b.out" ;;
results)       # the results files of this round (gzipped where large)
  { echo "## round54 exact: s4cert per-pair verdicts"; cat s4/s4c54_v22.txt s4/s4c54_v20b_b26.txt s4/s4c54_v20b_b25.txt s4/s4c54_e562_b32.txt
    echo "## T3 verdicts V22 bwl 24 (19 pairs not reached in Round 53)"; cat pipe/t3_v22_seg2.out
    echo "## T3 verdicts E562 bwl 32"; cat pipe/t3_e562b32_seg*.out
    echo "## Lemma 1L' (sigma = 3) verdicts"; cat s4/nf3_v22_seg3.out s4/nf3_v20b26_seg3.out s4/nf3_e562b32_seg*.out
    echo "## second implementation: R49's tile cand on two new V22 pairs and one E562 bwl 32 pair"; cat s4/cand54_a.out s4/cand54_b.out s4/cand54_c.out
    echo "## probes (section 2.5)"; cat b27/probe1.out b27/gen_probe1.out; grep -v "^CERT3" f3/probe1b.out; grep "^CERT3" f3/probe1b.out | cut -d' ' -f1-32
  } | gzip -9 > $R/round54_exact_s4.txt.gz
  { echo "## E562 bwl 34 tallies lambda3 = 4, 7 (Round 51's pipetally)"; grep -v "^PAIR" pipe/pt54_lam4.txt; grep -v "^PAIR" pipe/pt54_lam7.txt
    echo "## per pair lambda3 = 4"; grep "^PAIR" pipe/pt54_lam4.txt; echo "## per pair lambda3 = 7"; grep "^PAIR" pipe/pt54_lam7.txt
    echo "## Lemma 1L' verdicts of this round"; cat ring/nf54_s3_seg*.out; } | gzip -9 > $R/round54_exact_e562b34.txt.gz
  { echo "## tau (round54_exact_tau.py)"; cat u3t/tau_b27.txt; echo "## T3^U per pair"; cat u3t/u3_tally.txt
    echo "## T3^U verdicts"; cat u3t/t3u_b27_seg1.out; } | gzip -9 > $R/round54_exact_u3.txt.gz
  { echo "## strict, MMAX 12"; cat nf4b/brute12.out; echo "## strict, MMAX 9"; cat nf4b/strict9.out
    echo "## control shells5, MMAX 9"; cat nf4b/ctl_shells5.out
    echo "## control i2, MMAX 9 (summary lines and admissible counts per k)"; grep -v "^ADMISSIBLE" nf4b/ctl_i2.out
    grep "^ADMISSIBLE" nf4b/ctl_i2.out | awk '{print "admissible", $2, $3}' | sort | uniq -c; } > $R/round54_exact_nf4brute.txt ;;
lean)
  export PATH=$HOME/.elan/bin:$PATH; cd $E/../lean; nice -n 5 lake env lean ACResearch/Round54/ExactU3.lean ;;
*) echo "sections: build v22 check v20b e562b32 s4cert e562b34 u3 tau brute probes results lean"; exit 1 ;;
esac
