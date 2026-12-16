#!/bin/bash
# round54_thick_runs.sh -- Round 54, track thick: reproduction of research/round-54-thick.md.  Written for this round.
# Set W to an empty scratch directory first; every heavy step runs under nice -n 10 with a 3 GB address-space limit.
# Inputs are files of the repository (Round 53 results) or lists written by earlier lines of this script.
set -e
: "${W:?set W to a scratch directory}"
E=/home/user/ac-conjecture-proof/experiments
C=/home/user/ac-conjecture-proof/certificates
RS=/home/user/ac-conjecture-proof/results
B=$W/bin
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
mkdir -p $B
g++ -O2 -std=c++17 -o $B/dm52   $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq   $E/round48_thick_pslq.cpp
g++ -O2 -std=c++17 -o $B/lowidx $E/round48_thick_lowidx.cpp
cd $W

# ---------------------------------------------------------------- section 1: the 33 tight D_FAIL orbits of m = 31
grep -v '^#' $RS/round53_thick_m31.txt | awk '{print $1}' | grep , > open33.keys        # the 33 keys (column 1)
python3 -I -B $E/round54_thick_tight.py --prim < open33.keys > prim33.txt               # 14 with a primitive relator
awk -F'\t' '$2 ~ /PRIM/ {print $1}' prim33.txt > prim14.keys
awk -F'\t' '$2 !~ /PRIM/ {print $1}' prim33.txt > tight19.keys
heavy python3 -I -B $E/round54_thick_tight.py --scan2 5 3000 100 < prim14.keys > prim14.scan     # 14 certificates, 37 s
# three-generator F_q-point scan (positive-dimensional components sliced); used for 7 of the 19:
#   q lists as in the report: 53..97 for the 5 generic ones (DIM 0), 53..233 for xYzxYZZ,.., 41..281 for xxxYXXY,yzyZZ..
heavy python3 -I -B $E/round54_thick_tight.py --scan3b 53,59,61,67,71,73,79,83,89,97 xy 150 < tight19.keys > tight19.scan3b
# finite-order analysis of the traces (Singular eliminants over F_32003)
heavy python3 -I -B $E/round54_thick_tight.py --orders 32003 xy 100 < tight19.keys > tight19.orders
# exhaustive numpy search for PSL(2,p) images (p <= 113, 30 s per orbit; all 33)
heavy python3 -I -B $E/round54_thick_pslsearch.py 5-113 30 < open33.keys > open33.psl
# assemble (smallest q per orbit -> main file; a certificate of the other method -> _alt file), check
#   certificates/round54_thick_nontrivial_m31tight.json, certificates/round54_thick_nontrivial_m31tight_alt.json
python3 -I -B $E/round48_thick_permcheck.py $C/round54_thick_nontrivial_m31tight.json      # 33 / 33
python3 -I -B $E/round48_thick_permcheck.py $C/round54_thick_nontrivial_m31tight_alt.json  # 18 / 18
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round54_thick_nontrivial_m31tight.json $W       # GAP: 33 / 33
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round54_thick_nontrivial_m31tight_alt.json $W   # GAP: 18 / 18
# Lean (32 orbits; the PSL(2,431) certificate on 432 points is left out, see the report)
#   python3 -I -B $E/round54_thick_leangen.py $C/round54_thick_nontrivial_m31tight.json KEY1 ... KEY32 \
#       > /home/user/ac-conjecture-proof/lean/ACResearch/Round54/ThickCert31.lean
#   cd /home/user/ac-conjecture-proof/lean && nice -n 5 lake env lean ACResearch/Round54/ThickCert31.lean   # 121 s

# ---------------------------------------------------------------- section 2: m = 32 enumeration (resumable segments)
heavy $B/dm52 --dmenum 32 32 L32s1 --timelimit 2700                  # -> NEXT 597
heavy $B/dm52 --dmenum 32 32 L32s2 --from 597 --timelimit 3000       # -> NEXT 1237
heavy $B/dm52 --dmenum 32 32 L32s3 --from 1237 --timelimit 900       # -> COMPLETE from 1237 to 1261
# group verdicts for all orbits (results/round54_thick_m32.txt, certificates/round54_thick_m32_partial_nontrivial.json);
# first the orbits of segments 1-2 (GAP cap 300 s, classifier cap 240 s) ...
cat L32s1.dmorb.tsv L32s2.dmorb.tsv | grep -v '^#' | awk -F'\t' '!seen[$1]++ {print $1"\t"$2}' > o32.tsv
heavy $B/pslq 13 7 --trace < o32.tsv > o32.p13
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t32"}' o32.p13 > o32.n13
heavy $B/pslq 61 11 --trace --pmin 17 < o32.n13 > o32.p61
awk -F'\t' '$2 ~ /^NONE/ {print $1}' o32.p61 > o32.none
heavy python3 -I -B $E/round54_thick_tc.py 200000 $W 300 < o32.none > o32.tc
python3 -I -B $E/round54_thick_tight.py --prim --fast < o32.none > o32.prim
awk -F'\t' '$2 ~ /PRIM/ {print $3"\t"$1}' o32.prim > o32.two
heavy timeout 240 python3 -I -B -u $E/round53_thick_fqvar.py --classify 32003 20 < o32.two > o32.cls
# ... then the new orbits of segment 3 (o32b.*: GAP cap 120 s, classifier cap 60 s), appended to the o32.* files
grep -v '^#' L32s3.dmorb.tsv | awk -F'\t' '{print $1"\t"$2}' | awk -F'\t' 'NR==FNR{seen[$1]=1; next} !seen[$1]++' o32.tsv - > o32b.tsv
heavy $B/pslq 13 7 --trace < o32b.tsv > o32b.p13
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t32"}' o32b.p13 > o32b.n13
heavy $B/pslq 61 11 --trace --pmin 17 < o32b.n13 > o32b.p61
awk -F'\t' '$2 ~ /^NONE/ {print $1}' o32b.p61 > o32b.none
heavy python3 -I -B $E/round54_thick_tc.py 200000 $W 120 < o32b.none > o32b.tc
python3 -I -B $E/round54_thick_tight.py --prim --fast < o32b.none > o32b.prim
awk -F'\t' '$2 ~ /PRIM/ {print $3"\t"$1}' o32b.prim > o32b.two
heavy timeout 60 python3 -I -B -u $E/round53_thick_fqvar.py --classify 32003 20 < o32b.two > o32b.cls
for x in tsv p13 n13 p61 none tc prim two cls; do cat o32b.$x >> o32.$x; done
# the Round 53 chain on the complete list (research/round-54-thick.md section 2.1)
heavy $B/dm52 --dmmerge L32all L32s1.dm.tsv L32s2.dm.tsv L32s3.dm.tsv          # L32all.dm.tsv, L32all.dmorb.tsv
heavy $B/dm52 --dmfilter L32all.dm.tsv L32all.dmorb.tsv > L32.filter 2> L32.filter.err
awk -F'\t' '$5=="CAND"{print $1}' L32.filter > L32.cand.keys
heavy timeout 720 stdbuf -oL $B/dm52 --dtest --list L32.cand.list < L32.cand.keys > L32.cand.dtest 2> L32.dtest.err
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' \
    L32.cand.dtest > dfail32.tsv
heavy python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < L32all.dm.tsv > L32all.dmcheck            # second check: 7,041 DM
heavy python3 -I -B $E/round51_thick_dmcheck.py --cols 2,3 < L32.cand.list > L32.cand.list.dmcheck     # 4,002 listed diagrams
# follow-up on the D_FAIL orbits without a certificate (dfail32.open: D_FAIL keys with pslq 13 and pslq 61 NONE)
awk -F'\t' 'NR==FNR{n[$1]=1;next} ($1 in n){print $1}' o32.none dfail32.tsv > dfail32.open
awk '{print $1"\t32"}' dfail32.open > dfail32.open.tsv
heavy timeout 180 stdbuf -oL $B/pslq 113 11 --trace --pmin 62 < dfail32.open.tsv > dfail32.p113
python3 -I -B -c '
import sys
for l in sys.stdin:
    k = l.split("\t")[0].strip(); rs = k.split(",")
    if not any(r.count(g) + r.count(g.upper()) == 1 for r in rs for g in "xyz"): print(k)
' < dfail32.open > dfail32.tight
heavy timeout 150 python3 -I -B -u $E/round54_thick_pslsearch.py 11,13,17,19,23,29 8 < dfail32.tight > dfail32.psl
python3 -I -B $E/round54_thick_m32res.py $RS/round54_thick_m32.txt $C/round54_thick_m32_partial_nontrivial.json
python3 -I -B $E/round48_thick_permcheck.py $C/round54_thick_m32_partial_nontrivial.json

# ---------------------------------------------------------------- section 2.2: S^3 census next to D_FAIL
# keys and m of the 876 census orbits: results/round54_thick_census.tsv (columns 2 and 1)
grep -v '^#' $RS/round54_thick_census.tsv | awk -F'\t' '$1 == 31 {print $2 "\t" $1}' > stuck714.tsv
grep -v '^#' $RS/round54_thick_census.tsv | awk -F'\t' '$1 <= 30 {print $2 "\t" $1}' > left162.tsv
python3 -I -B $E/round54_thick_tight.py --prim --fast < stuck714.tsv > stuck714.prim      # 655 two-generator forms
python3 -I -B $E/round54_thick_tight.py --prim --fast < left162.tsv > left162.prim        # 113 two-generator forms
awk -F'\t' '$2 ~ /PRIM/ {print $3 "\t" $1}' stuck714.prim > s655.two
heavy python3 -I -B $E/round53_thick_fqvar.py --classify 32003 20 < s655.two > s655.cls   # 1 EMPTY, 654 NONEMPTY
awk -F'\t' '$2 ~ /EMPTY/' s655.cls                                                         # x,yyyZZZZZ,xYYYYYYYYzzzzzzzzzzzzz
awk -F'\t' '$2 !~ /PRIM/ {print $1}' stuck714.prim > s59.tight
( echo 'x,yyyZZZZZ,xYYYYYYYYzzzzzzzzzzzzz'; cat s59.tight ) > tc60.keys
heavy python3 -I -B $E/round54_thick_tc.py 200000 $W 600 < tc60.keys > tc60.out          # ORDER 1 for the first, FAIL 59
grep -v -F 'x,yyyZZZZZ,xYYYYYYYYzzzzzzzzzzzzz' stuck714.tsv > s713.tsv
heavy $B/pslq 61 11 --trace --pmin 17 < s713.tsv > s713.p61                               # 558 QUOT
#   two209.tsv = the 96 two-generator NONE rows of s713.p61 + the 113 two-generator rows of left162.tsv
heavy $B/pslq 113 11 --trace --pmin 62 < two209.tsv > two209.p113                         # 67 QUOT
#   the 108 tight census orbits (no primitive relator): exhaustive numpy search
#   t24.keys = the 24 with a relator in two generators, t84.keys = the other 84, t13.keys = what is left of both
heavy python3 -I -B $E/round54_thick_pslsearch.py 5-113 15 < t24.keys > t24.psl               # 21 QUOT
heavy python3 -I -B $E/round54_thick_pslsearch.py 13,17 6 < t84.keys > t84.psl                # 71 QUOT
heavy python3 -I -B $E/round54_thick_pslsearch.py 5,7,11,19,23,29 18 < t13.keys > t13.psl     # 10 QUOT, 6 NONE
heavy python3 -I -B $E/round54_thick_tc.py 2000000 $W 150 < fam2.keys                       # x^4YXY family: FAIL (inconclusive)
python3 -I -B $E/round48_thick_permcheck.py $C/round54_thick_census_nontrivial.json       # 727 / 727
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round54_thick_census_nontrivial.json $W  # GAP: 727 / 727
heavy gap -q -o 2g $E/round54_thick_gquot.g < /dev/null      # the PSL(2,431) orbit: perfect, no epimorphism onto A5, PSL(2,p<=31)

# ---------------------------------------------------------------- section 3: level moves as handle slides
# esc.list, esc31.list, s3all.list: dm52 --dtest --list outputs of experiments/round53_thick_runs.sh;
# cand31.sample: the first 400 DUALMIN lines of Round 53's L31.cand.list (D_FAIL control)
python3 -I -B $E/round54_thick_slide.py esc.list > esc.slide           # 48 level moves: bond, slid = phi(R0), wave
python3 -I -B $E/round54_thick_slide.py esc31.list > esc31.slide       # 88
python3 -I -B $E/round54_thick_slide.py s3all.list > s3all.slide       # 1,642: 178 wave + 1,464 reducing bond
python3 -I -B $E/round54_thick_slide.py cand31.sample > cand31.slide   # control: 1,318, all slid diagrams DM
for f in esc esc31 s3all; do python3 -I -B $E/round54_thick_pendant.py $f.slide; done        # results/round54_thick_slide.txt
