#!/bin/bash
# Round 52, track thick: reproduction of every computation in research/round-52-thick.md.
# Heavy steps run under `nice -n 10` with `ulimit -v 3000000`, one at a time; each is < 90 min.
# Scratch layout (any directory works): $W/bin (binaries), $W/dm (enumeration), $W/cert (certification), $W/q3 (S3 part).
set -eu
REPO=/home/user/ac-conjecture-proof
E=$REPO/experiments; R=$REPO/results; C=$REPO/certificates
W=${W:-/tmp/thick52}; B=$W/bin
mkdir -p $B $W/dm $W/cert $W/q3 $W/lemma
heavy() { nice -n 10 bash -c 'ulimit -v 3000000; exec "$@"' heavy "$@"; }

# ---------------------------------------------------------------- binaries
g++ -O2 -std=c++17 -o $B/dm52   $E/round52_thick_dm.cpp
g++ -O2 -std=c++17 -o $B/pslq   $E/round48_thick_pslq.cpp
g++ -O2 -std=c++17 -o $B/lowidx $E/round48_thick_lowidx.cpp
g++ -O2 -std=c++17 -o $B/m3s    $E/round49_thick_m3s.cpp

# ---------------------------------------------------------------- section 2.1: validation (m <= 16; segments + merge)
cd $W/dm
heavy $B/dm52 --dmenum 8 16 v16                                   # 123 DM diagrams, 49 orbits (= Round 51)
heavy $B/dm52 --dmenum 8 16 v16a --timelimit 1                    # stops with NEXT 757
heavy $B/dm52 --dmenum 8 16 v16b --from 757                       # COMPLETE from 757 to 1261
heavy $B/dm52 --dmmerge v16m v16a.dm.tsv v16b.dm.tsv              # same 123 diagrams / 49 orbits as v16

# ---------------------------------------------------------------- section 2.2: m = 29 (959 s)
heavy $B/dm52 --dmenum 29 29 L29s1 --timelimit 5000 > L29s1.out 2> L29s1.err
heavy $B/dm52 --dmfilter L29s1.dm.tsv L29s1.dmorb.tsv > L29.filter 2> L29.filter.err      # 1,415 CAND, 1,377 PRE_D_OK
awk -F'\t' '$5=="CAND"{print $1}' L29.filter > L29.cand.keys
heavy $B/dm52 --dtest --list L29.cand.list < L29.cand.keys > L29.cand.dtest                 # 1,415 D_FAIL
python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < L29s1.dm.tsv                          # second check: 4,853 DM
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' \
    L29.cand.dtest > $W/cert/dfail29.tsv

# ---------------------------------------------------------------- section 2.3: m = 30 (one segment; resume with --from S if NEXT S)
heavy $B/dm52 --dmenum 30 30 L30s1 --timelimit 5000 > L30s1.out 2> L30s1.err
heavy $B/dm52 --dmfilter L30s1.dm.tsv L30s1.dmorb.tsv > L30.filter 2> L30.filter.err
awk -F'\t' '$5=="CAND"{print $1}' L30.filter > L30.cand.keys
heavy $B/dm52 --dtest --list L30.cand.list < L30.cand.keys > L30.cand.dtest
awk '{for(i=1;i<=NF;i++) if($i=="m") m=$(i+1); v=""; for(i=1;i<=NF;i++) if($i=="D_FAIL") v=$i; if (v=="D_FAIL") print $2"\t"m}' \
    L30.cand.dtest > $W/cert/dfail30.tsv
python3 -I -B $E/round51_thick_dmcheck.py --cols 3,4 < L30s1.dm.tsv

# ---------------------------------------------------------------- sections 2.4-2.5: certification chain
# tables: the Round 50 classification (m <= 26; `g3w --classify` output, as in Round 51) and the Round 51 D_FAIL keys
# (zcat $R/round51_thick_dfail_m27_28.tsv.gz | awk '{print $1"\t"$2"\tNONS3\tcert_r51"}' > $W/cert/class2728.txt)
cd $W/cert
cat dfail29.tsv dfail30.tsv > dfail2930.tsv
python3 -I -B $E/round52_thick_certify.py dfail2930.tsv chain --bin $B \
  --tables $W/cert/class26f.txt,$W/cert/class2728.txt \
  --certs $C/round47_thick_nontrivial_L18.json,$C/round48_thick_nontrivial_m19_22.json,$C/round48_thick_nontrivial_m23.json,$C/round49_thick_nontrivial_m23_rest.json,$C/round49_thick_nontrivial_m24.json,$C/round50_thick_nontrivial_m25_26.json,$C/round51_thick_nontrivial_m27_28.json \
  --passes 15324867 --gaptimeout 150 --passtimeout 900 --deadline $(( $(date +%s) + 3000 )) \
  --cvtimeout 60 --cvqmax 800 --cvqtimeout 150
# (Round 52 ran this as two invocations: --passes 1532 ... and, resuming from chain/cert.json, --passes 648 with pass 4
#  and pass 8 stopped early; the remaining orbits then went to the torus-relation search and to GAP:)
cp chain/missing.tsv miss61.tsv
python3 -I -B $E/round52_thick_torusq.py 5 1200 --time 40 < miss61.tsv > miss61.tq            # 12 certified
grep NONE miss61.tq | cut -f1 > left49.keys; awk 'NR==FNR{n[$1]=1;next} ($1 in n)' left49.keys miss61.tsv > left49.tsv
python3 -I -B $E/round52_thick_torusq_subst.py left49.tsv 6 > left49.tq                        # one/two transvections
# (Round 52 used single transvections |k| <= 4 first: 24 certified, then pairs |k| <= 3 + singles |k| <= 6: 8 more)
grep NONE left49.tq | cut -f1 > left17.keys; awk 'NR==FNR{n[$1]=1;next} ($1 in n)' left17.keys miss61.tsv > left17.tsv
python3 -I -B $E/round52_thick_certify.py left17.tsv chain7 --bin $B --passes 7 --gaptimeout 50   # GAP: 4 certified
python3 -I -B $E/round48_thick_permcheck.py chain/cert.json
# merged certificate file: certificates/round52_thick_nontrivial_m29_30.json (2,880 orbits; permcheck 2,880 OK)
# validation of the torus search on Round 51's t1, t12, t13, t14:
printf 'xYYYYYY,xxZZXZZy,xzzxZZZZZZZZZ\t28\nxYYZZxz,xxxxxxZXZ,yyyyyyyyyyyz\t28\nxYYZyZ,xxxxxxy,yzzzzyZyzzzzzyZ\t28\nxYYZyZ,yzzzzzzyZ,xxxxxxYxxxxxY\t28\n' > r51hard.tsv
python3 -I -B $E/round52_thick_torusq_subst.py r51hard.tsv 10                                  # PSL(2,419), 433, 419, 433

# validation of the new passes on Round 51's hardest orbits (names as in round-51-thick.md section 2.4)
#   printf 't16\t...' : python3 -I -B $E/round52_thick_certify.py t16.tsv v16 --bin $B --passes 5
#   python3 -I -B $E/round52_thick_charvar.py KEY 0 > t13.sing ; Singular -q < t13.sing > t13.out ;
#   python3 -I -B $E/round52_thick_charvar.py --primes t13.out 1000        # candidates 419 571 683

# ---------------------------------------------------------------- section 3: Lemma T data
python3 -I -B $E/round52_thick_forcedcheck.py                                  # 1,709 multisets, 0 mismatches
# shapes: input lines KEY<TAB>VERDICT
python3 -I -B $E/round52_thick_shapes.py --cap 3000 < $W/lemma/in29.tsv > $W/lemma/shapes_dfail29.txt
# (same for the m <= 16 verdicts, the Round 50 D_FAIL list, the Round 51 D_FAIL and PRE_D_OK lists)
# diagram-level check of Lemma T: per-diagram dtest lists of 400 D_OK orbits (m <= 16) that have a forced-loop member
awk -F'\t' '$2=="D_OK" && $0 ~ /\tL /{print $1}' $W/lemma/shapes_m16.txt | head -400 > $W/lemma/lkeys.txt
heavy $B/dm52 --dtest --list $W/lemma/l.list < $W/lemma/lkeys.txt > $W/lemma/l.dtest
python3 -I -B $E/round52_thick_ltcheck.py $W/lemma/l.list          # 1,500 forced-loop readings, all WAVE

# ---------------------------------------------------------------- section 4: S3 members of the PRE_D_OK orbits m = 27, 28
cd $W/q3
# pre2728.tsv: the 1,551 PRE_D_OK orbits (key<TAB>m) of results/round51_thick_dmorb_m27_28.tsv.gz
zcat $R/round51_thick_dmorb_m27_28.tsv.gz | awk -F'\t' '!/^#/ && $7=="PRE_D_OK"{print $1"\t"$2}' > pre2728.tsv
heavy $B/pslq 13 7 --trace < pre2728.tsv > ps13.txt                            # 1,051 QUOT, 500 NONE
grep -P '\tNONE' ps13.txt | cut -f1 > none.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' none.keys pre2728.tsv > none.tsv
python3 -I -B $E/round52_thick_trivial.py < none.tsv > none.triv                # 17 TRIVIAL, 483 STUCK
grep TRIVIAL none.triv | cut -f1 > s3.keys
# second check (GAP, Todd-Coxeter over the trivial subgroup): for each key
#   ct := CosetTableFromGensAndRels(fg, rels, [] : max := 2000000, silent := true);  Length(ct[1]) = 1
grep STUCK none.triv | cut -f1 > stuck.keys
awk 'NR==FNR{n[$1]=1; next} ($1 in n)' stuck.keys pre2728.tsv > stuck.tsv
heavy $B/pslq 31 11 --trace < stuck.tsv > stuck.ps31
# knots of the first DM reading of each S3 orbit
zcat $R/round51_thick_dmorb_m27_28.tsv.gz | awk -F'\t' 'NR==FNR{s[$1]=1;next} ($1 in s){n++; print "s" n "\t" $6 "\t" $1}' s3.keys - > s3first.tsv
python3 -I -B $E/round51_thick_knots.py < s3first.tsv > s3first.knots
python3 -I -B $E/round52_thick_knotid.py --match < s3first.knots > s3first.match
python3 -I -B $E/round52_thick_shapes.py --cap 3000 < <(awk '{print $1"\tS3"}' s3.keys) > s3.shapes
printf 'xY,xYYYYYZ,xxxxyXzxxxxzxxxxzy\tS3\n' | python3 -I -B $E/round51_thick_lemmas.py   # S17: U 0, S 0
echo 'xY,xYYYYYZ,xxxxyXzxxxxzxxxxzy' | heavy $B/dm52 --dtest --list s17.list                # 31 wave, 1 DM: D_OK

# ---------------------------------------------------------------- Lean
# export PATH=$HOME/.elan/bin:$PATH; cd $REPO/lean; nice -n 5 lake env lean ACResearch/Round52/ThickLoop.lean
