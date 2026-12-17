#!/bin/bash
# round56_thick_runs.sh -- Round 56, track thick: reproduction of research/round-56-thick.md.  Written for this round.
# Set W to an empty scratch directory first; every heavy step runs under nice -n 10 with a 3 GB address-space limit.
# Inputs from earlier rounds: results/round55_thick_m33_L33ab.{dm,dmorb}.tsv.gz (Round 55's m = 33 segments 1-2),
# results/round55_thick_m33.txt (the 156 open D_FAIL orbits), Round 55's dtest list of the two S2(a) orbits
# (s3long.list: dm52 --dtest --list s3long.list < s3long.keys), Round 54's slide outputs (esc.slide, esc31.slide,
# s3all.slide: experiments/round54_thick_runs.sh section 3), Round 55's census list cen142.keys (results/round54_thick_census.tsv
# rows OPEN with a two-generator form).
set -e
: "${W:?set W to a scratch directory}"
E=/home/user/ac-conjecture-proof/experiments
C=/home/user/ac-conjecture-proof/certificates
RS=/home/user/ac-conjecture-proof/results
L=/home/user/ac-conjecture-proof/lean
B=$W/bin
heavy() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
mkdir -p $B
g++ -O2 -std=c++17 -o $B/dm52 $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq $E/round48_thick_pslq.cpp
cd $W
# ---------------------------------------------------------------- section 1.1: independent DM check of the S2(a) counterexamples
printf 'xYY,yyyZ,xyxZZyyyzyyyZZxZZyyyzyyyZZ\nxYYY,xYYYYZ,xxYYYXzxxYYYYYYYxzYYYxz\n' > s3long.keys
heavy timeout 300 $B/dm52 --dtest --list s3long.list < s3long.keys > s3long.dtest
python3 -I -B $E/round56_thick_dmverify.py < s3long.list > s3long.verify          # DM 12, CUTVERTEX 29, LOOP 48, NOT_MINIMAL 37
python3 -I -B $E/round51_thick_dmcheck.py --cols 2,3 < s3long.list                 # third program: DM 12 ...
#   GAP: the two DM dual readings present the trivial group (Size(F/rels) = 1), see research/round-56-thick.md 1.1
# ---------------------------------------------------------------- section 1.2: level slides of the DM diagrams of S^3
python3 -I -B $E/round54_thick_slide.py s3long.list > s3long.slide                  # 144 slides, all REDUCING_CUT
printf 'xY,xYYYYYYYZ,xxxxxxyXzxxxxxzyxxxxxz\nxY,xYYYYZ,xxxyXzxxxyXzxxxzxxxzyxxzy\nxY,xxxZ,xxxzxxxZZyxxyZZxxxzxxxZZyZZ\n' > s3_33L2.keys
heavy timeout 100 $B/dm52 --dtest --list s3_33L2.list < s3_33L2.keys > s3_33L2.dtest || true   # third key cut by the limit after its DM reading
python3 -I -B $E/round54_thick_slide.py s3_33L2.list > s3_33L2.slide
python3 -I -B $E/round56_thick_s3slides.py esc.slide esc31.slide s3all.slide s3long.slide s3_33L2.slide > $RS/round56_thick_s3slides.txt
# ---------------------------------------------------------------- section 2: m = 33, segment 3 and the chain on the complete enumeration
mkdir -p m33 && cd m33
heavy $B/dm52 --dmenum 33 33 L33s3 --from 1203 --timelimit 4800                    # COMPLETE from 1203 to 1261
zcat $RS/round55_thick_m33_L33ab.dm.tsv.gz > L33ab.dm.tsv; zcat $RS/round55_thick_m33_L33ab.dmorb.tsv.gz > L33ab.dmorb.tsv
awk -F'\t' 'NF==6' L33s3.dm.tsv > L33s3c.dm.tsv
cat L33ab.dm.tsv L33s3c.dm.tsv | awk -F'\t' '!seen[$1"|"$5]++' > L33abc.dm.tsv           # 14,551 DM diagrams
cat L33ab.dmorb.tsv L33s3.dmorb.tsv | awk -F'\t' '!seen[$1]++' > L33abc.dmorb.tsv         # 8,234 orbits
heavy $B/dm52 --dmfilter L33abc.dm.tsv L33abc.dmorb.tsv > L33abc.filter                  # CAND 4,482, PRE_D_OK 3,752 (final)
awk -F'\t' '$5=="CAND"{print $1}' L33abc.filter | sort > L33abc.cand.sorted
#   dfail33.tsv: Round 55's 1,562 D_FAIL orbits (key, m); the other 2,920 candidates are new
cut -f1 dfail33.tsv | sort > tested.sorted
comm -23 L33abc.cand.sorted tested.sorted > L33abc.new.keys
heavy timeout 1500 $B/dm52 --dtest --list L33abc.new.list < L33abc.new.keys > L33abc.new.dtest   # 2,920 / 2,920 D_FAIL
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' L33abc.new.dtest > dfail33new.tsv
heavy timeout 900 $B/pslq 13 7 --trace < dfail33new.tsv > dfail33new.p13
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t33"}' dfail33new.p13 > dfail33new.n13
heavy timeout 900 $B/pslq 61 11 --trace --pmin 17 < dfail33new.n13 > dfail33new.p61
awk -F'\t' '$2 ~ /^NONE/ {print $1"\t33"}' dfail33new.p61 > dfail33new.n61
heavy timeout 900 $B/pslq 113 7 --trace --pmin 67 < dfail33new.n61 > dfail33new.p113
awk -F'\t' '$2 ~ /^NONE/ {print $1}' dfail33new.p113 > dfail33new.open
#   S^3 orbits by Tietze substitution over all 8,234 orbit keys (Round 55's obviously_trivial of round55_thick_m33sum.py,
#   applied to every key of L33abc.dmorb.tsv; output L33abc.triv: 21 lines S3<TAB>key<TAB>verdict, all PRE_D_OK)
# independent check of every DM diagram of the union and of every diagram listed by --dtest (new verifier)
grep -v '^#' L33abc.dm.tsv > all.tsv
heavy timeout 600 python3 -I -B $E/round56_thick_dmverify.py --cols 3,4 < all.tsv > all.verify            # DM 14,551
heavy timeout 900 python3 -I -B $E/round56_thick_dmverify.py < L33abc.new.list > newlist.verify           # DM 4,493
gzip -9 -c L33abc.dm.tsv > $RS/round56_thick_m33_L33abc.dm.tsv.gz
gzip -9 -c L33abc.dmorb.tsv > $RS/round56_thick_m33_L33abc.dmorb.tsv.gz
gzip -9 -c L33abc.filter > $RS/round56_thick_m33_filter.tsv.gz
python3 -I -B $E/round55_thick_collect.py dfail33new.tsv $C/round56_thick_m33_pslq.json "..." dfail33new.p13 dfail33new.p61 dfail33new.p113
python3 -I -B $E/round48_thick_permcheck.py $C/round56_thick_m33_pslq.json                       # 2,497 / 2,497
cd ..
# ---------------------------------------------------------------- section 2.2: the 579 open D_FAIL orbits (Round 55's 156 + 423 new)
mkdir -p open && cd open
grep -P "^\s+OPEN\t" $RS/round55_thick_m33.txt | awk -F'\t' '{print $2}' > open156.keys
cut -f1 ../m33/dfail33new.n61 | sort -u > n61.sorted
grep -P '\tQUOT' ../m33/dfail33new.p113 | cut -f1 | sort -u > p113cert.sorted
comm -23 n61.sorted p113cert.sorted > newopen.keys                                         # 423
cat open156.keys newopen.keys | awk 'NF' | sort -u > openall.keys                          # 579
python3 -I -B $E/round55_thick_levelset.py $(cat open156.keys) > open156.levelset          # three with a length-3 relator
heavy timeout 300 python3 -I -B $E/round54_thick_tight.py --prim --fast < openall.keys > openall.prim
awk -F'\t' '$2 ~ /PRIM/ {print $1}' openall.prim > primall.keys                            # 246
awk -F'\t' '$2 !~ /PRIM/ {print $1}' openall.prim > tightall.keys                          # 333
heavy timeout 1080 python3 -I -B -u $E/round54_thick_pslsearch.py 7,11,13,17,19,23 6 < tightall.keys > tightall.psl     # 297
heavy timeout 1800 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 12 --fast < primall.keys > primall.scan     # 233
grep -P '\tQUOT' tightall.psl | cut -f1 | sort -u > tightall.cert; sort -u tightall.keys | comm -23 - tightall.cert > tightrem.keys
grep -P '\tQUOT' primall.scan | cut -f1 | sort -u > primall.cert; sort -u primall.keys | comm -23 - primall.cert > primrem.keys
heavy timeout 300 python3 -I -B $E/round56_thick_relprod.py --maxper 2 --cut 1 < tightrem.keys > tightrem.relprod
grep '^#NONE' tightrem.relprod | cut -f2 > tightrem.none1
heavy timeout 300 python3 -I -B $E/round56_thick_relprod.py --maxper 2 --cut 0 < tightrem.none1 > tightrem.relprod0
cat tightrem.relprod tightrem.relprod0 | grep -v '^#' > tightrem.mod; cut -f1 tightrem.mod > tightrem.modkeys
heavy timeout 600 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 12 --fast < tightrem.modkeys > tightrem.scan  # 12 keys
awk -F'\t' 'NR==FNR {orig[$1]=$2; next} ($1 in orig) {k=$1; $1=orig[k]; print}' OFS='\t' tightrem.mod tightrem.scan > tightrem.scan.orig
heavy timeout 420 python3 -I -B -u $E/round54_thick_pslsearch.py 7,11,13,17,19,23 6 < primrem.keys > primrem.psl          # 2
cat tightall.psl primall.scan tightrem.scan.orig primrem.psl | grep -P '\tQUOT' | cut -f1 | sort -u > cert.sofar
sort -u openall.keys | comm -23 - cert.sofar > left.keys                                   # 35
awk '{print $1"\t33"}' left.keys > left.m
heavy timeout 900 $B/pslq 199 7 --trace --pmin 114 < left.m > left.p199                   # 4
grep -P '\tQUOT' left.p199 | cut -f1 | sort -u > left.p199.cert; comm -23 left.keys left.p199.cert > left2.keys   # 31
heavy timeout 900 gap -q -o 2g -c "'KEYFILE := \"left2.keys\";'" $E/round55_thick_gq.g < /dev/null > left2.gq     # stops at once: coset-enumeration error
heavy timeout 720 gap -q -o 2g -c "'KEYFILE := \"left2.keys\";'" $E/round56_thick_gq.g < /dev/null > left2.gq3    # stopped by hand after 3 min, no line
sort left2.keys > l2.s; sort primall.keys > pa.s; comm -12 l2.s pa.s > left2.prim; comm -23 l2.s pa.s > left2.tight     # 7 + 24
heavy timeout 720 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 100 --fast < left2.prim > left2.prim.scan             # 7 / 7
heavy timeout 780 python3 -I -B -u $E/round54_thick_tight.py --scan3b 29,31,37,41,43,47 xy 30 < left2.tight > left2.tight.scan3b
python3 -I -B $E/round55_thick_collect.py openall.keys tmp.json "..." tightall.psl primall.scan tightrem.scan.orig primrem.psl left.p199 left2.prim.scan left2.tight.scan3b \
  | grep '^OPEN' | cut -f2 > final_open.keys                                                                   # 7
heavy timeout 400 gap -q -o 2g -c "'KEYFILE := \"final_open.keys\"; MAXC := 2000000;'" $E/round56_thick_tc.g < /dev/null > final_open.tc   # Todd-Coxeter: NOCLOSE x 7
cp final_open.keys left3.keys
heavy timeout 900 python3 -I -B -u $E/round54_thick_tight.py --scan3b 53,59,61,67,71,73,79,83,89,97 xy 120 < left3.keys > left3.scan3b   # 5 / 7
python3 -I -B $E/round55_thick_collect.py openall.keys tmp.json "..." tightall.psl primall.scan tightrem.scan.orig primrem.psl left.p199 left2.prim.scan left2.tight.scan3b left3.scan3b \
  | grep '^OPEN' | cut -f2 > left4.keys                                                                        # 2
heavy timeout 300 gap -q -o 2g -c "'KEYFILE := \"left4.keys\"; MAXC := 2000000;'" $E/round56_thick_tc.g < /dev/null > final_open2.tc   # NOCLOSE x 2
heavy timeout 600 python3 -I -B -u $E/round54_thick_tight.py --scan3b 29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97 yz,xz 280 < left4.keys > left4.scan3b   # 2 / 2 at q = 29
python3 -I -B $E/round55_thick_collect.py openall.keys $C/round56_thick_m33_open.json "..." tightall.psl primall.scan tightrem.scan.orig primrem.psl left.p199 left2.prim.scan left2.tight.scan3b left3.scan3b left4.scan3b   # 579 / 579
python3 -I -B $E/round48_thick_permcheck.py $C/round56_thick_m33_open.json
# GAP second check and image groups of every certificate file of this section and of Round 55's m = 33 file:
for f in $C/round55_thick_m33_partial.json $C/round56_thick_m33_pslq.json $C/round56_thick_m33_open.json $C/round56_thick_census.json; do
  python3 -I -B $E/round56_thick_imgsize.py $f $(basename $f .json).g
  gap -q -o 2g $(basename $f .json).g < /dev/null > $(basename $f .json).img
done
cd ..
python3 -I -B $E/round56_thick_m33sum.py m33/L33abc.filter m33/dfail33.tsv m33/dfail33new.tsv m33/L33abc.triv $L/ACResearch/Round56 \
  $C/round55_thick_m33_partial.json:open/round55_thick_m33_partial.img $C/round56_thick_m33_pslq.json:open/round56_thick_m33_pslq.img \
  $C/round56_thick_m33_open.json:open/round56_thick_m33_open.img > $RS/round56_thick_m33.txt
# ---------------------------------------------------------------- section 3.2: the 142 census orbits
mkdir -p census && cd census          # cen142.keys: Round 55's list (results/round54_thick_census.tsv, OPEN rows with a two-generator form)
heavy timeout 900 python3 -I -B -u $E/round54_thick_tight.py --scan2 5 1500 12 --fast < cen142.keys > cen142.scan       # 140 and 141 in two runs
printf 'xYZYxZXZ,xYxZZZZZZZ,xYYYYYYYYYYYY\t0\n' > cenleft.m
$B/pslq 139 7 --trace --pmin 139 < cenleft.m > cenleft.p139                                                         # PSL(2,139)
python3 -I -B $E/round55_thick_collect.py cen142.keys $C/round56_thick_census.json "..." cen142.scan cenleft.p139    # 142 / 142
cd ..
# ---------------------------------------------------------------- section 3.1: Lean (Moebius encoding)
# key files: the certified keys of each certificate file in file order, split into parts; then for each part
#   python3 -I -B $E/round56_thick_leanmob.py CERT.json PART.keys NS "description" > $L/ACResearch/Round56/NS.lean
#   ThickMob33a..f     $C/round55_thick_m33_partial.json            (1,406 keys sorted, 235 per file)
#   ThickMob32a..j     $C/round54_thick_m32_partial_nontrivial.json (the 2,235 CAND/D_FAIL NONTRIVIAL rows of results/round54_thick_m32.txt, 224 per file)
#   ThickMob33na..nj   $C/round56_thick_m33_pslq.json               (2,497, 250 per file)
#   ThickMobOpenTa,Tb  $C/round56_thick_m33_open.json               (the 297 pslsearch keys of tightall.psl, 150 + 147)
#   ThickMobOpenPa,Pb  $C/round56_thick_m33_open.json               (the 233 scan2 keys of primall.scan, 117 + 116)
#   ThickMobOpenR      $C/round56_thick_m33_open.json               (the 18 keys of tightrem.scan.orig, primrem.psl, left.p199)
#   ThickMobOpenS      $C/round56_thick_m33_open.json               (the 7 keys of left2.prim.scan)
#   ThickMobOpenB      $C/round56_thick_m33_open.json               (the 17 keys certified in left2.tight.scan3b)
#   ThickMobOpenC      $C/round56_thick_m33_open.json               (the 5 keys certified in left3.scan3b)
#   ThickMobOpenD      $C/round56_thick_m33_open.json               (the 2 keys of left4.scan3b)
#   ThickCensus56      $C/round56_thick_census.json                 (142)
# compile each file: export PATH=$HOME/.elan/bin:$PATH; cd $L && nice -n 5 lake env lean ACResearch/Round56/NS.lean
#   (one '#print axioms' line per theorem: [propext, Classical.choice, Quot.sound])
