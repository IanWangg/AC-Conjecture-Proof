#!/bin/bash
# Round 53, track thick: reproduction of every computation in research/round-53-thick.md.
# Heavy steps run under `nice -n 10` with `ulimit -v 3000000`, one at a time; each is < 90 min.
# Scratch layout (any directory works): $W/bin (binaries), $W/open13, $W/dm, $W/cert, $W/q3, $W/lean.
set -eu
REPO=/home/user/ac-conjecture-proof
E=$REPO/experiments; R=$REPO/results; C=$REPO/certificates
W=${W:-/tmp/thick53}; B=$W/bin
mkdir -p $B $W/open13 $W/dm $W/cert $W/q3 $W/lean
heavy() { nice -n 10 bash -c 'ulimit -v 3000000; exec "$@"' heavy "$@"; }

# ---------------------------------------------------------------- binaries (Round 48-52 sources, unchanged)
g++ -O2 -std=c++17 -o $B/dm52   $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq   $E/round48_thick_pslq.cpp
g++ -O2 -std=c++17 -o $B/lowidx $E/round48_thick_lowidx.cpp
g++ -O2 -std=c++17 -o $B/m3s    $E/round49_thick_m3s.cpp

# ---------------------------------------------------------------- section 1: the 13 open orbits of m = 29, 30
cd $W/open13
grep -A13 "UNCERTIFIED orbits" $R/round52_thick_certification.txt | tail -13 | cut -f1,2 > open13.tsv
# two-generator orbits (a generator occurs once in a relator) and tight orbits
for k in $(cut -f1 open13.tsv); do python3 -I -B $E/round53_thick_fqvar.py --probe "$k" 32003 > /dev/null 2>&1 && echo "$k"; done > two7.keys
grep -v -f two7.keys open13.tsv | cut -f1 > tight6.keys
heavy python3 -I -B $E/round53_thick_fqvar.py --scan 5 700 60 < two7.keys > two7.scan 2> two7.scanlog        # 7/7, ~20 s
heavy python3 -I -B $E/round53_thick_fqvar.py --scan3 5 400 60 xz,xy < tight6.keys > tight6.scan 2> tight6.scanlog   # 6/6, ~3 min
# (cert13.json = the QUOT lines of two7.scan and tight6.scan in permcheck format = certificates/round53_thick_nontrivial_open13.json)
python3 -I -B $E/round48_thick_permcheck.py $C/round53_thick_nontrivial_open13.json                   # 13/13
python3 -I -B $E/round48_thick_permcheck.py $C/round52_thick_nontrivial_m29_30.json $C/round53_thick_nontrivial_open13.json   # 2893/2893
# variety data of results/round53_thick_open13.txt: --probe KEY 32003 (two-generator), --probe3 KEY 32003 PAIR (tight)
#   python3 -I -B $E/round53_thick_fqvar.py --probe KEY 32003 > p.sing ; Singular -q < p.sing
# GAP second check (relators trivial, image order): gapcheck13.g is generated from the JSON (see research/round-53-thick.md 1.2)
# Lean (kernel) check:
python3 -I -B $E/round53_thick_leangen.py $C/round53_thick_nontrivial_open13.json > $REPO/lean/ACResearch/Round53/ThickCert.lean
# export PATH=$HOME/.elan/bin:$PATH; cd $REPO/lean; nice -n 5 lake env lean ACResearch/Round53/ThickCert.lean

# ---------------------------------------------------------------- section 2: m = 31 (one segment; resume with --from S if NEXT S)
cd $W/dm
heavy $B/dm52 --dmenum 31 31 L31s1 --timelimit 4500 > L31s1.out 2> L31s1.err
heavy $B/dm52 --dmfilter L31s1.dm.tsv L31s1.dmorb.tsv > L31.filter 2> L31.filter.err
awk -F'\t' '$5=="CAND"{print $1}' L31.filter > L31.cand.keys
heavy $B/dm52 --dtest --list L31.cand.list < L31.cand.keys > L31.cand.dtest 2> L31.dtest.err
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' \
    L31.cand.dtest > $W/cert/dfail31.tsv
heavy python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < L31s1.dm.tsv > L31.dmcheck                 # second check: 9,477 DM
heavy python3 -I -B $E/round51_thick_dmcheck.py --cols 2,3 < L31.cand.list > L31.cand.list.dmcheck      # 4,252 listed diagrams: all DM
cd $W/cert
heavy $B/pslq 61 11 --trace < dfail31.tsv > p61_31.txt
grep -P '\tNONE' p61_31.txt | cut -f1 > miss31.keys
awk 'NR==FNR{n[$1]=1;next} ($1 in n)' miss31.keys dfail31.tsv > miss31.tsv
heavy python3 -I -B $E/round53_thick_fqvar.py --scan 13 600 60 90 < miss31.tsv > fq31.two.scan 2> fq31.two.log
grep NONE fq31.two.scan | cut -f1 > miss31b.keys
awk 'NR==FNR{n[$1]=1;next} ($1 in n)' miss31b.keys dfail31.tsv > miss31b.tsv
heavy python3 -I -B $E/round53_thick_fqvar.py --scan3 13 200 60 xy,xz,yz 240 < miss31b.tsv > fq31.three.scan 2> fq31.three.log
#   (Round 53 stopped this run after 5 orbits -- 240 s per orbit was too slow -- and restarted on the rest with 60 s per orbit:)
cut -f1 fq31.three.scan > done3.keys; awk 'NR==FNR{d[$1]=1;next} !($1 in d)' done3.keys miss31b.tsv > miss31c.tsv
heavy timeout 2820 python3 -I -B $E/round53_thick_fqvar.py --scan3 13 200 60 xy,xz,yz 60 < miss31c.tsv > fq31.three2.scan 2> fq31.three2.log
cut -f1 fq31.three2.scan > done3b.keys; awk 'NR==FNR{d[$1]=1;next} !($1 in d)' done3b.keys miss31c.tsv > miss31d.tsv
heavy timeout 330 python3 -I -B $E/round53_thick_fqvar.py --scan3 13 200 60 xy,xz,yz 60 < miss31d.tsv > fq31.three3.scan 2> fq31.three3.log
# merged certificate file: certificates/round53_thick_nontrivial_m31.json = the QUOT lines of p61_31.txt, fq31.two.scan,
# fq31.three.scan, fq31.three2.scan, fq31.three3.scan in permcheck format ({"description", "orbits": {key: {"method": "QUOT",
# "detail": <text after "QUOT ">, "minlen": 31}}}); results/round53_thick_{m31.txt,dfail_m31,dm_m31,dmorb_m31}; permcheck:
python3 -I -B $E/round48_thick_permcheck.py $C/round53_thick_nontrivial_m31.json
# GAP second check of the F_q-point certificates (fq31.*.scan QUOT lines): for each, P := the three permutations,
# every relator (word in P[1..3], capitals = inverses, right action) = (), Size(Group(P)) = q(q^2-1)/2, transitive.
# Corollary US'' consistency on the D_FAIL orbits (U / S / L features: 0 / 0 / 0; S2 in 123)
awk -F'\t' '{print $1"\tDF"}' dfail31.tsv | python3 -I -B $E/round52_thick_shapes.py --cap 3000 > shall.out

# ---------------------------------------------------------------- section 3: S3 orbits next to D_FAIL
cd $W/q3
# 3.2: the 114 undecided PRE_D_OK orbits of m = 27, 28 (Round 52 results/round52_thick_q3.txt part 5)
sed -n 116,598p $R/round52_thick_q3.txt | awk -F'\t' '$2=="NONE"{print $1}' > und114.keys
zcat $R/round51_thick_dmorb_m27_28.tsv.gz | awk -F'\t' 'NR==FNR{k[$1]=1;next} ($1 in k){print $1"\t"$2}' und114.keys - > und114.tsv
heavy python3 -I -B $E/round53_thick_fqvar.py --classify 32003 60 < und114.tsv > und114.cls                # 114 NONEMPTY
grep red2 und114.cls | cut -f1 > und114.two; grep -v red2 und114.cls | cut -f1 > und114.tight
heavy python3 -I -B $E/round53_thick_fqvar.py --scan 5 400 60 < und114.two > und114.two.scan 2> und114.two.log
heavy python3 -I -B $E/round53_thick_fqvar.py --scan3 5 200 60 xy,xz,yz 240 < und114.tight > und114.tight.scan 2> und114.tight.log
# 3.3: the 2,336 PRE_D_OK orbits of m = 29, 30
zcat $R/round52_thick_dmorb_m29_30.tsv.gz | awk -F'\t' '!/^#/ && $7=="PRE_D_OK"{print $1"\t"$2}' > pre2930.tsv
heavy $B/pslq 13 7 --trace < pre2930.tsv > ps13.txt                                                      # 1,635 QUOT, 701 NONE
grep -P '\tNONE' ps13.txt | cut -f1 > none.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' none.keys pre2930.tsv > none.tsv
python3 -I -B $E/round52_thick_trivial.py < none.tsv > none.triv                                         # 16 TRIVIAL, 685 STUCK
grep TRIVIAL none.triv | cut -f1 > s3_2930.keys
grep STUCK none.triv | cut -f1 > stuck.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' stuck.keys pre2930.tsv > stuck.tsv
heavy python3 -I -B $E/round53_thick_fqvar.py --classify 32003 30 < stuck.tsv > stuck.cls                 # 1 EMPTY, 684 NONEMPTY
awk -F'\t' '$2!="EMPTY"{print $1}' stuck.cls > ne684.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' ne684.keys pre2930.tsv > ne684.tsv
heavy $B/pslq 31 11 --trace < ne684.tsv > ne684.ps31
(cat s3_2930.keys; echo 'x,yyyZZZZZ,xYYYYYYYzzzzzzzzzzzz') > s3all.keys
# GAP Todd-Coxeter (CosetTableFromGensAndRels, max 2000000 cosets) on the 17: index 1
awk '{print $1"\tS3"}' s3all.keys | python3 -I -B $E/round52_thick_shapes.py --cap 3000 > s3all.shapes
heavy $B/dm52 --dtest --list s3all.list < s3all.keys > s3all.dtest
# 3.4: the escaping orbits S29a, S29b and S17
printf 'xY,xYYYYYYZ,xxxxxyXzxxxxzyxxxxz\nxY,xxYYYxxZ,xxxYZyyXXyyZYxxxYZY\nxY,xYYYYYZ,xxxxyXzxxxxzxxxxzy\n' > esc.keys
heavy $B/dm52 --dtest --list esc.list < esc.keys > esc.dtest
awk -F'\t' '$4=="DUALMIN"{n++; print "e" n "\t" $2 "\t" $2}' esc.list | awk -F'\t' '!s[$2]++' > escdm1.tsv
python3 -I -B $E/round51_thick_knots.py < escdm1.tsv > escdm1.knots
python3 -I -B $E/round52_thick_knotid.py --match < escdm1.knots > escdm1.match
python3 -I -B $E/round53_thick_levelnbr.py esc.list > esc.nbr
python3 -I -B $E/round53_thick_levelnbr.py s3all.list > s3all.nbr
# 3.3 (continued): pslq 61 11 on the 31 + 248 orbits still uncertified (117 more certificates, all m = 29, 30)
awk 'NR==FNR{c[$1]=1;next} !($1 in c)' <(awk -F'\t' '$2 ~ /QUOT/{print $1}' und114.tight.scan) und114.tight > und114.left.keys
awk -F'\t' '$2 ~ /NONE/{print $1}' ne684.ps31 > ne684.left.keys
cat und114.left.keys ne684.left.keys > left279.keys
awk 'NR==FNR{n[$1]=1;next} ($1 in n)' left279.keys <(cat und114.tsv ne684.tsv) > left279.tsv
heavy $B/pslq 61 11 --trace < left279.tsv > left279.p61
# certificates/round53_thick_nontrivial_pre.json = QUOT lines of und114.two.scan, und114.tight.scan, ne684.ps31, left279.p61
python3 -I -B $E/round48_thick_permcheck.py $C/round53_thick_nontrivial_pre.json                        # 636/636

# ---------------------------------------------------------------- section 3.5: S3 orbits at m = 31
mkdir -p $W/q31; cd $W/q31
awk -F'\t' '$5=="PRE_D_OK"{print $1}' $W/dm/L31.filter > pre31.keys
awk -F'\t' 'NR==FNR{k[$1]=1;next} !/^#/ && ($1 in k){print $1"\t"$2}' pre31.keys $W/dm/L31s1.dmorb.tsv > pre31.tsv
heavy $B/pslq 13 7 --trace < pre31.tsv > ps13.txt                                                       # 1,831 QUOT, 739 NONE
grep -P '\tNONE' ps13.txt | cut -f1 > none.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' none.keys pre31.tsv > none.tsv
python3 -I -B $E/round52_thick_trivial.py < none.tsv > none.triv                                         # 25 TRIVIAL, 714 STUCK
grep TRIVIAL none.triv | cut -f1 > s3_31.keys
awk '{print $1"\tS3"}' s3_31.keys | python3 -I -B $E/round52_thick_shapes.py --cap 3000 > s3_31.shapes
# GAP Todd-Coxeter on the 25 (CosetTableFromGensAndRels, max 2000000 cosets; script generated from s3_31.keys): index 1
cat $W/q3/s3all.keys s3_31.keys > s3_42.keys
heavy python3 -I -B $E/round53_thick_fqvar.py --classify 32003 60 < s3_42.keys > s3_42.cls             # 42 EMPTY
grep -v "^#" s3_31.shapes | awk -F'\t' '$5 !~ /(^| )U( |$)/ && $5 !~ /(^| )S( |$)/ && $5 !~ /(^| )L( |$)/ {print $1}' > esc31.keys
heavy $B/dm52 --dtest --list esc31.list < esc31.keys > esc31.dtest
python3 -I -B $E/round53_thick_levelnbr.py esc31.list > esc31.nbr
