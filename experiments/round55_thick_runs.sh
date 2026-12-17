#!/bin/bash
# round55_thick_runs.sh -- Round 55, track thick: reproduction of research/round-55-thick.md.  Written for this round.
# Set W to an empty scratch directory first; every heavy step runs under nice -n 10 with a 3 GB address-space limit.
# Inputs: repository files (Round 54 results), Round 53/54 scratch lists produced by experiments/round53_thick_runs.sh
# and experiments/round54_thick_runs.sh (L31.cand.list, L32.cand.list, the S^3 lists esc.list, esc31.list, s3all.list).
set -e
: "${W:?set W to a scratch directory}"
E=/home/user/ac-conjecture-proof/experiments
C=/home/user/ac-conjecture-proof/certificates
RS=/home/user/ac-conjecture-proof/results
B=$W/bin
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
mkdir -p $B
g++ -O2 -std=c++17 -o $B/dm52 $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq $E/round48_thick_pslq.cpp
cd $W
# ---------------------------------------------------------------- section 1: Lemma H / Criterion H data (results/round55_thick_hot.txt)
python3 -I -B $E/round55_thick_hot.py esc.list esc31.list s3all.list > S3.hot      # S^3: 17 readings, 14 with a length-2 relator, CUT2 14/14
python3 -I -B $E/round55_thick_hot.py L31.cand.list > L31.hot                        # m = 31 D_FAIL: 3,928 readings, 220 length-2, NO-CUT2 220
python3 -I -B $E/round55_thick_hot.py L32.cand.list > L32.hot                        # m = 32 D_FAIL: 3,591 readings, 321 length-2, NO-CUT2 321
# ---------------------------------------------------------------- section 2: the 200 open m = 32 D_FAIL orbits
grep -v '^#' $RS/round54_thick_m32.txt | awk -F'\t' '$2=="CAND/D_FAIL" && $3=="OPEN" {print $1}' > open200.keys
python3 -I -B $E/round54_thick_tight.py --prim < open200.keys > open200.prim
awk -F'\t' '$2 ~ /PRIM/ {print $1}' open200.prim > prim94.keys                        # 94 with a primitive relator
awk -F'\t' '$2 !~ /PRIM/ {print $1}' open200.prim > tight106.keys                     # 106 tight (53 with a two-generator relator)
heavy python3 -I -B -u $E/round54_thick_tight.py --scan2 5 3000 45 --fast < prim94.keys > prim94.scan 2> prim94.scan.log    # 90 / 94
heavy python3 -I -B -u $E/round54_thick_pslsearch.py 7,11,13,17,19,23,29 20 < tight106.keys > tight106.psl                  # 95 / 106
# leftovers: left.prim (4 keys of prim94 without QUOT), left.tight2 (9 tight leftovers with a two-generator relator), left.tight3 (2)
heavy python3 -I -B -u $E/round54_thick_pslsearch.py 31-113 150 < left.tight2 > left.tight2.psl                             # 7 / 9
heavy python3 -I -B -u $E/round54_thick_tight.py --scan2 150 6000 420 --fast < left.prim > left.prim.scan 2> left.prim.scan.log  # 4 / 4
# gq.keys = left.tight3 + the 2 keys of left.tight2 still open (the x^4YXY orbits)
heavy timeout 1500 gap -q -o 2g -c "'KEYFILE := \"gq.keys\";'" $E/round55_thick_gq.g < /dev/null > gq.out               # A6 for left.tight3; NONE for the 2
# the two x^4YXY orbits: exact PSL(2,C) characters (gcd over CF(20); tr y is a root of the minimal polynomial of 2cos(2 pi/47))
heavy timeout 1200 gap -q -o 2g $E/round55_thick_x4char.g < /dev/null > x4char.out
heavy timeout 1500 gap -q -o 2g $E/round55_thick_torus.g < /dev/null > torus.out           # same + the three census torus orbits
python3 -I -B $E/round55_thick_x4cert.py 281 > x4cert.quot                                  # PSL(2,281) for both
python3 -I -B $E/round55_thick_collect.py open200.keys $C/round55_thick_nontrivial_m32open.json "Round 55 thick: ..." \
    prim94.scan tight106.psl left.tight2.psl left.prim.scan gq.out x4cert.quot             # 200 / 200
python3 -I -B $E/round48_thick_permcheck.py $C/round55_thick_nontrivial_m32open.json        # 200 / 200
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round55_thick_nontrivial_m32open.json $W # 200 / 200, |image| = |named group|
python3 -I -B $E/round48_thick_permcheck.py $C/round54_thick_m32_partial_nontrivial.json    # Round 54 certificates: 3740 / 3740
# ---------------------------------------------------------------- section 2.4: m = 33 enumeration (segments 1, 2) and the chain
heavy $B/dm52 --dmenum 33 33 L33s1 --timelimit 4200
#   this run was stopped by a machine restart after ~2,300 s; its last progress line was "skeleton 950 ...", and the DM
#   table is flushed at every progress line, so skeleta 0-949 are complete.  Keep the complete lines (6 fields):
awk -F'\t' 'NF==6' L33s1.dm.tsv > L33s1c.dm.tsv
heavy $B/dm52 --dmenum 33 33 L33s2 --from 950 --timelimit 1440                     # prints NEXT S (resume: --from S)
awk -F'\t' 'NF==6' L33s2.dm.tsv > L33s2c.dm.tsv
#   chain (Round 53/54): first on segment 1 alone, then on segments 1 + 2 for the candidate orbits not tested before
heavy $B/dm52 --dmmerge L33all L33s1c.dm.tsv > L33all.merge.out
heavy $B/dm52 --dmfilter L33all.dm.tsv L33all.dmorb.tsv > L33.filter
awk -F'\t' '$5=="CAND"{print $1}' L33.filter > L33.cand.keys
heavy timeout 600 $B/dm52 --dtest --list L33.cand.list < L33.cand.keys > L33.cand.dtest
#   union of the two segments (no re-merge needed: --dmfilter only reads column 1 of both tables)
cat L33s1c.dm.tsv L33s2c.dm.tsv | awk -F'\t' '!seen[$1"|"$5]++' > L33ab.dm.tsv          # 7,633 DM diagrams
cat L33all.dmorb.tsv L33s2.dmorb.tsv | awk -F'\t' '!seen[$1]++' > L33ab.dmorb.tsv          # 4,335 orbits
echo "union: $(grep -vc '^#' L33ab.dm.tsv) distinct DM diagrams, $(grep -vc '^#' L33ab.dmorb.tsv) orbits" > L33ab.merge.out
heavy $B/dm52 --dmfilter L33ab.dm.tsv L33ab.dmorb.tsv > L33ab.filter                        # CAND 1,562 (PRE_D_OK provisional)
awk -F'\t' '$5=="CAND"{print $1}' L33ab.filter | sort > L33ab.cand.sorted
awk '{print $2}' L33.cand.dtest | sort -u > tested.sorted
comm -23 L33ab.cand.sorted tested.sorted > L33ab.new.keys
heavy timeout 300 $B/dm52 --dtest --list L33ab.new.list < L33ab.new.keys > L33ab.new.dtest     # 1,126 / 1,126 D_FAIL
cat L33.cand.dtest L33ab.new.dtest | awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' > dfail33.tsv
#   Criterion H on all DM readings and on the candidate lists
grep -v '^#' L33ab.dm.tsv | cut -f3 | sort -u > L33ab.readings
python3 -I -B $E/round55_thick_hot.py --keys L33ab.readings > L33ab.hot
python3 -I -B $E/round55_thick_hot.py L33.cand.list L33ab.new.list > L33abcand.hot
#   PSL(2,p) quotients of the D_FAIL orbits (trace search), certificates, two checks, summary
heavy timeout 600 $B/pslq 13 7 --trace < dfail33.tsv > dfail33.p13
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t33"}' dfail33.p13 > dfail33.n13
heavy timeout 600 $B/pslq 61 11 --trace --pmin 17 < dfail33.n13 > dfail33.p61
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t33"}' dfail33.p61 > dfail33.n61
heavy timeout 600 $B/pslq 113 7 --trace --pmin 67 < dfail33.n61 > dfail33.p113
cut -f1 dfail33.tsv > dfail33.keys
python3 -I -B $E/round55_thick_collect.py dfail33.keys $C/round55_thick_m33_partial.json "Round 55 thick: ..." dfail33.p13 dfail33.p61 dfail33.p113
python3 -I -B $E/round48_thick_permcheck.py $C/round55_thick_m33_partial.json > permcheck33.out
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round55_thick_m33_partial.json $W > gapchk33.out
#   S2(a) check: the two S^3 orbits whose keys have no relator of length <= 2 (dtest: level set, DM diagrams, D_OK),
#   and an independent pure-Python level set (two controls of known size 17 and 42)
printf 'xYY,yyyZ,xyxZZyyyzyyyZZxZZyyyzyyyZZ\nxYYY,xYYYYZ,xxYYYXzxxYYYYYYYxzYYYxz\n' > s3long.keys
heavy timeout 120 $B/dm52 --dtest --list s3long.list < s3long.keys > s3long.dtest
python3 -I -B $E/round55_thick_levelset.py xYY,yyyZ,xyxZZyyyzyyyZZxZZyyyzyyyZZ xYYY,xYYYYZ,xxYYYXzxxYYYYYYYxzYYYxz \
    x,xY,xzxZyzxZyzxZyzxZyZxzyZxzyZxzyZ xY,xxxZ,xxxzxxxZZyxxyZZxxxzxxxZZyZZ > levelset.out
python3 -I -B $E/round55_thick_m33sum.py . > $RS/round55_thick_m33.txt    # then s3long.dtest and levelset.out were appended
gzip -c L33ab.dm.tsv > $RS/round55_thick_m33_L33ab.dm.tsv.gz; gzip -c L33ab.dmorb.tsv > $RS/round55_thick_m33_L33ab.dmorb.tsv.gz
# census (section 3.3; NOT run this round): PSL(2,p), 113 < p < 200, for the 142 open two-generator census orbits
#   heavy timeout 1200 $B/pslq 199 7 --trace --pmin 114 < cen142.keys > cen142.p199
# ---------------------------------------------------------------- section 3: explicit-matrix certificates, census torus orbits, Lean
python3 -I -B $E/round55_thick_mob.py --quot --census > mob.quot     # m31 PSL(2,431) orbit, the 2 x^4YXY orbits, 3 census orbits
#   -> certificates/round55_thick_mobius.json (first 3 lines); the last 3 lines (census torus orbits) go to census_tight below
# the other 3 tight census orbits: a relator replaced by a primitive product of two relators (same normal closure), then --scan2
printf 'xYYYZXyyyXYYX,xxxxzzXyyy,xyyxYYYzzyy\nxYYYZxzz,xyXZXzyZ,XzyZyZyZyZyZyZy\n' > tight2mod.keys
heavy python3 -I -B -u $E/round54_thick_tight.py --scan2 5 3000 60 --fast < tight2mod.keys > tight2mod.scan      # PSL(2,31), PSL(2,37)
#   t2cand.keys: the 48 keys obtained from xYYYZZXzyy,xzzxzzyyxZ,xxxYYZxzzxZ by replacing r_i by a reduced product of
#   cyclic rotations of r_i^(+-1) and r_j^(+-1) shorter than |r_i|+|r_j|-2 (report section 3.2); 8 have a primitive relator
python3 -I -B $E/round54_thick_tight.py --prim < t2cand.keys | grep PRIM | cut -f1 > t2prim.keys
heavy python3 -I -B -u $E/round54_thick_tight.py --scan2 5 3000 30 --fast < t2prim.keys > t2prim.scan            # PSL(2,41)
#   the QUOT lines are re-keyed to the original presentations (tightprim.quot) and collected with the 3 torus lines:
python3 -I -B $E/round55_thick_collect.py tight6.keys $C/round55_thick_census_tight.json "Round 55 thick: ..." tight6.quot
python3 -I -B $E/round48_thick_permcheck.py $C/round55_thick_mobius.json $C/round55_thick_census_tight.json     # 9 / 9 (original relators)
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round55_thick_mobius.json $W                               # 3 / 3
heavy python3 -I -B $E/round54_thick_gapcheck.py $C/round55_thick_census_tight.json $W                         # 6 / 6
#   python3 -I -B $E/round55_thick_mob.py --lean --fromcert $C/round55_thick_census_tight.json prim3.keys --ns ThickCensus \
#       > /home/user/ac-conjecture-proof/lean/ACResearch/Round55/ThickCensus.lean   (prim3.keys: the 3 non-torus keys; header edited)
#   cd /home/user/ac-conjecture-proof/lean && nice -n 5 lake env lean ACResearch/Round55/ThickCensus.lean      # 8 s
python3 -I -B $E/round55_thick_mob.py --lean --census > /home/user/ac-conjecture-proof/lean/ACResearch/Round55/ThickMob.lean
#   (then the header line "Orbits: ..." was edited by hand to name o1-o6)
# Lean permutation-table certificates for the 170 m = 32 orbits of degree <= 104:
#   python3 -I -B $E/round55_thick_leangen.py $C/round55_thick_nontrivial_m32open.json KEY1 ... KEY170 \
#       > /home/user/ac-conjecture-proof/lean/ACResearch/Round55/ThickCert32.lean   (keys sorted by degree, degree <= 104)
#   cd /home/user/ac-conjecture-proof/lean && nice -n 5 lake env lean ACResearch/Round55/ThickCert32.lean   # 528 s
#   cd /home/user/ac-conjecture-proof/lean && nice -n 5 lake env lean ACResearch/Round55/ThickMob.lean      # 43 s
# the 28 m = 32 orbits of degree >= 132 (results/round55_thick_m32open.tsv, Lean column) by matrices recovered from the permutations:
#   python3 -I -B $E/round55_thick_mob.py --lean --fromcert $C/round55_thick_nontrivial_m32open.json nolean28.keys --ns ThickMob32 \
#       > /home/user/ac-conjecture-proof/lean/ACResearch/Round55/ThickMob32.lean   (module-doc "Orbits:" paragraph edited by hand)
#   cd /home/user/ac-conjecture-proof/lean && nice -n 5 lake env lean ACResearch/Round55/ThickMob32.lean    # 119 s
