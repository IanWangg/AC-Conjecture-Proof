#!/usr/bin/env bash
# Round 49, track thick: reproduction of research/round-49-thick.md.  Heavy steps one at a time, under nice/ulimit.
# Usage: bash experiments/round49_thick_runs.sh SCRATCH_DIR     (run from the repository root)
set -euo pipefail
R=$(pwd); O=${1:?scratch dir}; mkdir -p "$O"; cd "$O"
H="nice -n 10 bash -c"
g++ -O2 -std=c++17 -o g3w "$R/experiments/round48_thick_g3w.cpp"
g++ -O2 -std=c++17 -o g3f "$R/experiments/round49_thick_g3f.cpp"
g++ -O2 -std=c++17 -o m3s "$R/experiments/round49_thick_m3s.cpp"
g++ -O2 -std=c++17 -o lowidx "$R/experiments/round48_thick_lowidx.cpp"
g++ -O2 -std=c++17 -o pslq "$R/experiments/round48_thick_pslq.cpp"
g++ -O2 -std=c++17 -DGG=3 -o g4w3 "$R/experiments/round48_thick_g4w.cpp"

# 1. enumeration to m = 24 (section 2.1); the m <= 23 rows must equal Round 48's L23 table
$H "ulimit -v 3000000; ./g3w --enum 24 L24 > L24.out 2> L24.log"
zcat "$R/results/round48_thick_enum_L23_orbits.tsv.gz" | grep -v '^#' | sort > r48_L23.sorted
grep -v '^#' L24.orbits.tsv | awk -F'\t' '$2<=23' | sort > l24_le23.sorted
cmp r48_L23.sorted l24_le23.sorted && echo "m <= 23 identical to Round 48"
# second implementation (genus-generic g4w, -DGG=3): must give the same orbit table
$H "ulimit -v 3000000; ./g4w3 --enum 24 G3_L24 > G3_L24.out 2> G3_L24.log"
python3 -I -B "$R/experiments/round48_thick_cmp.py" L24.orbits.tsv G3_L24.orbits.tsv

# 2. the 12 open m = 23 orbits of Round 48 (section 2.2)
zcat "$R/results/round48_thick_classify_L22.txt.gz" > class22.tsv
printf 'w1 xYYYxZZ,xYZYzzXY,xyXyxZYZ\nw2 xYYZXyz,xYYZZXYz,xxYYZXYz\nw3 xYYxZyZ,xxxZYZYZ,xxxZyZyy\nw4 xYYxZyZ,xxyXyxxY,xyZyxzxz\nw5 xYYxZyZ,xyXzYXZ,xyZyxzzzz\nw6 xYZXYzy,xxYZXyzY,xyZXYzzY\nw7 xYZXzXy,xYZYzxZy,xxxYZZYz\nw8 xxYXY,xyxZYzYZ,xxxZZyzyZZ\nw9 xxYXY,yzyZyZ,xxxYZZyxyxZZ\nw10 xxYXY,yzyZyZ,xxxZZyxyxyZZ\nw11 xyXyXy,xxYZYzYZ,xxZZyzyZZ\nw12 xyXyXy,yzyZyZ,xxZYzYZxxZZ\n' > open12.txt
./m3s --steps class22.tsv --show 2 < open12.txt > open12_steps.txt
awk -F'\t' '$1=="STEP" && $4=="NONS3"' open12_steps.txt | awk -F'\t' '!seen[$2]++' > open12_nons3.txt
awk -F'\t' 'NR==FNR{split($0,a," "); src[a[1]]=a[2]; next} {print $2"\t"src[$2]"\t"$7"\t"$9"\t"$5}' open12.txt open12_nons3.txt > open12_tr.tsv
python3 -I -B "$R/experiments/round49_thick_transport.py" open12_tr.tsv open12_transported.json "$R"/certificates/round47_thick_nontrivial_L18.json "$R"/certificates/round48_thick_nontrivial_m19_22.json "$R"/certificates/round48_thick_nontrivial_m23.json
# w4, w8: GAP GQuotients(G, PSL(2,11)); w11: ./pslq 13 13 (three-generator branch)
python3 -I -B "$R/experiments/round48_thick_permcheck.py" "$R/certificates/round49_thick_nontrivial_m23_rest.json"

# 3. m = 24 certificates (section 2.3)
awk -F'\t' '!/^#/ && $2==24' L24.wavefree_orbits.tsv | cut -f1,2 > wf24.tsv
$H "ulimit -v 3000000; ./pslq 61 11 --trace < wf24.tsv > ps61tr.txt"
grep -P '\tNONE' ps61tr.txt | cut -f1 > r1.keys; awk -F'\t' 'NR==FNR{k[$1]=1;next} ($1 in k)' r1.keys wf24.tsv > r1.tsv
$H "ulimit -v 3000000; ./lowidx 8 2000000 < r1.tsv > li8.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf24.tsv c24a.json ps61tr.txt li8.txt
# classification with the certified keys so far (NONTRIV = keys of all Round 47-49 certificate files, TRIV = O*)
$H "ulimit -v 3000000; ./g3w --classify L24.orbits.tsv L24.wave_samples.tsv NONTRIV.txt TRIV.txt > class24a.txt"
awk -F'\t' '$3=="UNKNOWN"{print "u"NR"\t"$1}' class24a.txt > unk24.txt
./m3s --steps class24a.txt --show 2 < unk24.txt > unk24_steps.txt      # U24: S3 targets; 68: NONS3 targets; 4: none
# transport for the 68 (as in step 2), pslq 401 13 --trace --pmin 32 and GAP GQuotients (PSL(2,17)) for the last 4
python3 -I -B "$R/experiments/round48_thick_permcheck.py" "$R/certificates/round49_thick_nontrivial_m24.json"

# 4. U24 (section 2.6)
echo "U24 xYYZY,xZZyZZy,xYzyxZZyZXZY" > u24.txt
./g3w --orbit --fast < u24.txt
./g3w --wavefree --fast --wavelist u24_emb.tsv < u24.txt
cut -f1,2 u24_emb.tsv | python3 -I -B "$R/experiments/round47_thick_wavecheck.py"
./g3w --wavewit < u24_emb.tsv
python3 -I -B "$R/experiments/round47_thick_acpath.py" u24.txt u24_ac.json 0 200000 --verify "$R/experiments/round24_coordinator_acverify.py"
python3 -I -B "$R/experiments/round24_coordinator_acverify.py" "$R/certificates/round49_thick_ac_U24.json"

# 5. final classification (section 2.4): NONTRIV + all m = 23, 24 certificates; TRIV = O*, U24
$H "ulimit -v 3000000; ./g3w --classify L24.orbits.tsv L24.wave_samples.tsv NONTRIV_ALL.txt TRIV2.txt > class24.txt 2> class24.log"

# 5b. second check of every wave move at m = 23, 24
awk -F'\t' '$2>=23' L24.wave_samples.tsv > ws2324.tsv; $H "ulimit -v 3000000; ./g3w --wavechk < ws2324.tsv > wavechk2324.txt"
# 6. Lemma D on O* and U24 (sections 3-4) and the knot structure (section 4.2)
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" | ./g3w --wavefree --fast --wavelist ostar_emb.tsv
python3 -I -B "$R/experiments/round49_thick_dualcheck.py" ostar_emb.tsv
python3 -I -B "$R/experiments/round49_thick_dualcheck.py" u24_emb.tsv
for d in zyZZx,XXzXzyyZ,XzzYYzYYZ xZZyz,zXXZyyzX,ZYYzYYzzX zyZxz,XZXXzyzyZ,ZXzYZYYZYZ; do
  python3 -I -B "$R/experiments/round49_thick_dualcheck.py" --path $d; done
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" > ostar.txt; ./m3s --steps class22.tsv --show 200 < ostar.txt
./m3s --steps class24a.txt --show 200 < u24.txt
python3 -I -B "$R/experiments/round49_thick_alexander.py"          # = results/round49_thick_alexander.txt
python3 -I -B "$R/experiments/round49_thick_knotscan.py" class24.txt L24.orbits.tsv > knotscan.txt   # all S3 orbits
python3 -I -B "$R/experiments/round24_coordinator_acverify.py" "$R/certificates/round49_thick_ac_Ostar_knot.json"

# 6b. Lemma D scan of all S3 orbits with a wave-free diagram (orbits table column 10 > 0)
awk -F'\t' 'NR==FNR{if($3=="S3") s[$1]=1; next} !/^#/ && ($1 in s) && $10>0 {print "D"(++n)" "$1}' class24.txt L24.orbits.tsv > s3wf_in.txt
$H "ulimit -v 3000000; ./g3w --wavefree --fast --wavelist s3wf_emb.tsv < s3wf_in.txt > s3wf.out"
python3 -I -B "$R/experiments/round49_thick_dualcheck.py" --byorbit s3wf_emb.tsv s3wf.out
# 7. family search on the shared skeleton (section 4.4)
ROTA="0,4,2|6,10,8|1,12,14,16|3,20,7,18,13|9,22,15,19|5,17,23,11,21"; ROTB="2,4,0|6,8,10|12,1,16,14|13,18,7,20,3|19,15,22,9|21,11,23,17,5"
: > fam.in; for k in 1 2 3 4 5 6; do a=$((2+k)); for r in A B; do rot=$ROTA; [ $r = B ] && rot=$ROTB
  printf '%s%d\tpairs=1:2.2:2.4:1.6:2.7:1.8:2.9:1.10:%d.11:2.12:2.13:%d.14:3 rot=%s\n' $r $k $a $k "$rot" >> fam.in; done; done
./g3f --retwist < fam.in > fam.out
printf 'xYZ,xYxZZxzxZZy,xxZXzzXZYzXy\t26\nxYZy,xyxYXyXZxzY,xyxYYxyxzxYZ\t27\n' > k26.tsv; ./pslq 31 13 --trace < k26.tsv
python3 -I -B "$R/experiments/round48_thick_permcheck.py" "$R/certificates/round49_thick_nontrivial_K26_K27.json"
$H "ulimit -v 3000000; ./g3f --enum 24 sk24 --skelpairs 1,2,4,6,7,8,9,10,11,12,13,14 > sk24.out 2> sk24.log"

# 8. stabilised walks (section 6): BFS on orbit keys without the exact test, then lookup in the S3 table
$H "ulimit -v 3000000; ./g3w --walk xxxxyXy,xyyyxYY 5 --notest --timelimit 2400 --maxstates 6000000 --ckpt C4_s5.ckpt --out C4_s5.pos > C4_s5.out"
python3 -I -B "$R/experiments/round49_thick_walkhits.py" C4_s5.ckpt class24.txt
$H "ulimit -v 3000000; ./g3w --walk xxxYYYY,xyxYXY 5 --notest --timelimit 1500 --maxstates 6000000 --ckpt AK3_s5.ckpt --out AK3_s5.pos > AK3_s5.out"
python3 -I -B "$R/experiments/round49_thick_walkhits.py" AK3_s5.ckpt class24.txt
# (resume an incomplete walk: same command with --resume)

# Lean (U24 AC path, Tietze/knot reductions of O* and U24, Lemma D hole count; #print axioms at the end of the file)
# export PATH=$HOME/.elan/bin:$PATH; cd $R/lean; nice -n 5 lake env lean ACResearch/Round49/ThickAC24.lean
