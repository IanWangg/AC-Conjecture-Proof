#!/usr/bin/env bash
# Round 51, track thick: reproduction of research/round-51-thick.md (run from the repository root; W = scratch dir).
# Heavy steps are marked with their wall-clock times on a shared 4-vCPU machine (nice -n 10, ulimit -v 3000000).
set -euo pipefail
REPO=$(pwd); E=$REPO/experiments; W=${W:-/tmp/thick51}; mkdir -p $W/bin $W/dm $W/cert $W/q2 $W/och $W/walk
C=$REPO/certificates
# ---- builds
g++ -O2 -std=c++17 -o $W/bin/dm      $E/round51_thick_dm.cpp
g++ -O2 -std=c++17 -o $W/bin/merid   $E/round50_thick_merid.cpp
g++ -O2 -std=c++17 -o $W/bin/pslq    $E/round48_thick_pslq.cpp
g++ -O2 -std=c++17 -o $W/bin/lowidx  $E/round48_thick_lowidx.cpp
g++ -O2 -std=c++17 -o $W/bin/m3s     $E/round49_thick_m3s.cpp
run() { nice -n 10 bash -c "ulimit -v 3000000; $*"; }
# ---- section 2.2: validation at m <= 16 (7 s + 10 min)
run $W/bin/dm --dmenum 8 16 $W/dm/t16
run $W/bin/dm --dmfilter $W/dm/t16.dm.tsv $W/dm/t16.dmorb.tsv > $W/dm/t16.filter
#   all orbits with m <= 16 from Round 50's L26 orbit table (results/round50_thick_classify_L26.txt.gz: key, m, class)
zcat $REPO/results/round50_thick_classify_L26.txt.gz | awk -F'\t' '$2 <= 16 {print $1}' > $W/dm/m16.keys
run $W/bin/dm --dtest < $W/dm/m16.keys > $W/dm/m16.dtest
python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < $W/dm/t16.dm.tsv | tail -2
awk '{v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL"||$i=="D_OK") v=$i; print $2"\t"v}' $W/dm/m16.dtest > $W/dm/m16.verdicts
python3 -I -B $E/round51_thick_lemmas.py < $W/dm/m16.verdicts | tail -3
# ---- section 2.3: m = 27, 28 (21 min + 12 s + 4 min)
run $W/bin/dm --dmenum 27 28 $W/dm/L28
run $W/bin/dm --dmfilter $W/dm/L28.dm.tsv $W/dm/L28.dmorb.tsv > $W/dm/L28.filter
awk -F'\t' '$5=="CAND"{print $1}' $W/dm/L28.filter > $W/dm/L28.cand.keys
run $W/bin/dm --dtest --list $W/dm/L28.cand.list < $W/dm/L28.cand.keys > $W/dm/L28.cand.dtest
python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < $W/dm/L28.dm.tsv | tail -1          # "# DM 6084"
awk '{v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL"||$i=="D_OK") v=$i; print $2"\t"v}' $W/dm/L28.cand.dtest > $W/dm/L28.verdicts
python3 -I -B $E/round51_thick_lemmas.py < $W/dm/L28.verdicts | tail -1
# ---- section 2.4: certificates for the 1,645 D_FAIL orbits
cd $W/cert
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); print $2"\t"m}' $W/dm/L28.cand.dtest > dfail.tsv
run $W/bin/pslq 61 11 --trace < dfail.tsv > ps61.txt                     # 4 min: 1,522 QUOT
grep NONE ps61.txt | cut -f1 > none.keys; awk 'NR==FNR{n[$1]=1; next} ($1 in n)' none.keys dfail.tsv > none.tsv
run $W/bin/lowidx 8 2000000 < none.tsv > li8.txt                          # 7 min: 43 LOWINDEX
grep -v LOWINDEX li8.txt | cut -f1 > left80.keys; awk 'NR==FNR{n[$1]=1; next} ($1 in n)' left80.keys dfail.tsv > left80.tsv
zcat $REPO/results/round50_thick_classify_L26.txt.gz > class26f.txt   # Round 50 table m <= 26 (key, m, S3|NONS3, reason)
run $W/bin/m3s --steps class26f.txt --show 2 < left80.tsv > m3s80.txt     # 4 min
#   steps22.tsv = first NONS3 STEP per orbit (NAME, ORBIT key, member, new triple, target key); see the report
python3 -I -B $E/round49_thick_transport.py steps22.tsv tr22.json $C/round50_thick_nontrivial_m25_26.json \
  $C/round49_thick_nontrivial_m24.json $C/round49_thick_nontrivial_m23_rest.json $C/round48_thick_nontrivial_m23.json \
  $C/round48_thick_nontrivial_m19_22.json $C/round47_thick_nontrivial_L18.json       # 21 transported
run $W/bin/pslq 211 13 --trace --pmin 62 < ps211in.tsv > ps211.txt       # 8 min: 33 QUOT (incl. one m = 26 target)
#   second m3s pass with the certified m = 27, 28 orbits as an extra NONS3 table, then transport (7 steps, 6 orbits)
run $W/bin/m3s --steps class26f.txt,class2728cert.txt --show 3 < left_after_t5.tsv > m3s27.txt
python3 -I -B $E/round48_thick_li2json.py dfail.tsv cur.json ps61.txt li8.txt ps211.txt tr22.json tr_t5.json
python3 -I -B $E/round49_thick_transport.py steps6.tsv tr6.json cur.json $C/round50_thick_nontrivial_m25_26.json
#   GAP pass on the rest (GQuotients onto small simple groups; TC for triviality)
python3 -I -B $E/round51_thick_gapq.py left21.tsv gap21.json 75 50000
python3 -I -B $E/round51_thick_gapq.py left8.tsv gap8.json 150 1000000 'AlternatingGroup(6)|PSL(2,13)|SuzukiGroup(IsPermGroup,8)|PSL(2,41)|PSL(2,43)|PSL(2,47)|PSL(2,49)|PSU(3,4)|PSL(2,53)|MathieuGroup(12)|PSL(2,59)|PSL(2,61)'
#   triangle-group certificates for t1, t12, t13, t14 (section 2.4)
python3 -I -B $E/round51_thick_triangle.py > triangle.txt
python3 -I -B $E/round48_thick_li2json.py left8.tsv tri4.json triangle.txt
python3 -I -B $E/round51_thick_gapq.py left4.tsv gap4.json 120 50000 'AlternatingGroup(6)|PSL(2,13)|PSL(2,41)|PSL(2,43)|PSL(2,47)|PSL(2,53)|PSL(2,59)|PSL(2,61)|SuzukiGroup(IsPermGroup,8)|PSL(2,49)|PSU(3,4)|MathieuGroup(12)'
#   the last 4 (t15, t16, t18, t21): one GQuotients call per group with ExcludedOrders switched off (section 2.4)
for k in xYZxYZy,xZyzxZZyz,xxxZXyxxZXy xyXyXy,xxYZYzYZ,xxZZxxZZyzyZZ xYYZyxYZy,xyXzYxyzY,xyxYXZxzYZ xYYxYYY,xxxZXzXZ,xyzXZXzyzXZXz; do
  python3 -I -B $E/round51_thick_gapone.py $k > one.g
  nice -n 10 bash -c 'ulimit -v 3000000; timeout 240 gap -q -o 2g < one.g' > one_${k//,/_}.out 2>&1
  grep '^RES QUOT' one_${k//,/_}.out | head -1 | sed "s/^RES /$k\t/"
done > gpB2.txt                                   # PSL(2,17) for t18, t21, t15; t16: none for q = 17, 19, 23
python3 -I -B $E/round48_thick_li2json.py left4.tsv gpB3.json gpB2.txt
python3 -I -B $E/round51_thick_t16.py 5 200 --all > t16trace.txt   # t16: PSL(2,59), the only prime q <= 200
#   merge: li2json-style merge of ps61.txt li8.txt tr22.json ps211.txt tr_t5.json tr6.json gap21.json triangle.txt
#   gpB3.json t16trace.txt
#   into certificates/round51_thick_nontrivial_m27_28.json (first certificate per key)
# merged certificate file and the GAP-free check
python3 -I -B $E/round48_thick_permcheck.py $C/round51_thick_nontrivial_m27_28.json
# ---- section 4: Q2
python3 -I -B $E/round51_thick_rkfamily.py
printf 's11 x,xY,xZxZyzzz\ns13 x,yZ,xYYYYYzzzz\ns15a x,xY,xZZxZZyzzzzz\ns15b x,xY,xzxZZxzxZZyz\ns15c x,yZ,xYYYYYYzzzzz\n' > $W/q2/s3dm.keys
$W/bin/dm --dtest --list $W/q2/s3dm.list < $W/q2/s3dm.keys
python3 -I -B $E/round51_thick_knots.py < $W/q2/s3dm_knots.in       # lines "name triple" (results/round51_thick_q2.txt (3))
$W/bin/dm --dtest < $W/och/och.txt                                   # Ochiai's H, H', H'', H(n,m) (results file (5))
# ---- section 5: C4 slack 5 (resume Round 49's checkpoint; 900 s)
run $W/bin/merid --walk xxxxyXy,xyyyxYY 5 --notest --timelimit 2700 --maxstates 6000000 --ckpt $W/walk/C4_s5.ckpt --resume
python3 -I -B $E/round49_thick_walkhits.py $W/walk/C4_s5.ckpt $W/cert/class26f.txt
$W/bin/merid --stest --from 278406 --every 100000 < $W/walk/C4_s5.ckpt
# ---- section 5: F3_R107 slack 5 from scratch (600 s) and lookup in the m <= 26 table
run $W/bin/merid --walk xxxxyXy,xyyyyxYYY 5 --notest --timelimit 600 --maxstates 3000000 --ckpt $W/walk/R107_s5.ckpt
python3 -I -B $E/round49_thick_walkhits.py $W/walk/R107_s5.ckpt $W/cert/class26f.txt
echo "xYYY,xxZXZ,yzyZZ" | $W/bin/merid --orbit
# ---- Lean
# export PATH=$HOME/.elan/bin:$PATH; cd lean; nice -n 5 lake env lean ACResearch/Round51/ThickUnit.lean
