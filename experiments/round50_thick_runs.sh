#!/usr/bin/env bash
# Round 50, track thick: reproduction of research/round-50-thick.md.  Heavy steps one at a time, under nice/ulimit.
# Usage: bash experiments/round50_thick_runs.sh SCRATCH_DIR     (run from the repository root)
# Needs Round 49's classification table class24_final.txt (= zcat results/round49_thick_classify_L24.txt.gz) for the
# M3-step transport, and Round 49's walk checkpoints for section 5 (regenerate with experiments/round49_thick_runs.sh).
set -euo pipefail
R=$(pwd); O=${1:?scratch dir}; mkdir -p "$O"; cd "$O"
H="nice -n 10 bash -c"
g++ -O2 -std=c++17 -o g3w "$R/experiments/round48_thick_g3w.cpp"
g++ -O2 -std=c++17 -o merid "$R/experiments/round50_thick_merid.cpp"          # g3w + --dtest, --merid, --stest
g++ -O2 -std=c++17 -o m3s "$R/experiments/round49_thick_m3s.cpp"
g++ -O2 -std=c++17 -o lowidx "$R/experiments/round48_thick_lowidx.cpp"
g++ -O2 -std=c++17 -o pslq "$R/experiments/round48_thick_pslq.cpp"
g++ -O2 -std=c++17 -o pslqroot "$R/experiments/round50_thick_pslqroot.cpp"

# 1. enumeration to m = 26 (section 2.1; 1,823 s, about 1 GB); the m <= 24 rows must equal Round 49's L24 table
$H "ulimit -v 3000000; ./g3w --enum 26 L26 > L26.out 2> L26.log"
zcat "$R/results/round49_thick_enum_L24_orbits.tsv.gz" | grep -v '^#' | sort > r49_L24.sorted
grep -v '^#' L26.orbits.tsv | awk -F'\t' '$2<=24' | sort > l26_le24.sorted
cmp r49_L24.sorted l26_le24.sorted && echo "m <= 24 identical to Round 49"
zcat "$R/results/round50_thick_enum_L26_m25_26_orbits.tsv.gz" | grep -v '^#' | sort > r50_m2526.sorted
grep -v '^#' L26.orbits.tsv | awk -F'\t' '$2>=25' | sort | cmp - r50_m2526.sorted && echo "m = 25, 26 identical to the stored table"

# 2. certificates for the 11,304 wave-free-only orbits with m = 25, 26 (section 2.2)
awk -F'\t' '!/^#/ && ($2==25 || $2==26)' L26.wavefree_orbits.tsv | cut -f1,2 > wf2526.tsv
$H "ulimit -v 3000000; ./pslq 61 11 --trace < wf2526.tsv > ps61tr.txt"                       # 10,747 certified
grep -P '\tNONE' ps61tr.txt | cut -f1 | awk '{print "u"NR"\t"$1}' > unk557.txt
zcat "$R/results/round49_thick_classify_L24.txt.gz" > class24_final.txt
./m3s --steps class24_final.txt --show 2 < unk557.txt > m3s_557.txt                      # NONS3 targets for 501
#   for each orbit the first STEP line with target class NONS3 -> "name key target_key move" rows (as in Round 49):
awk -F'\t' '$1=="STEP" && $4=="NONS3"' m3s_557.txt | awk -F'\t' '!seen[$2]++' > nons3_steps.txt
awk -F'\t' 'NR==FNR{src[$1]=$2; next} {print $2"\t"src[$2]"\t"$7"\t"$9"\t"$5}' unk557.txt nons3_steps.txt > tr_in.tsv
python3 -I -B "$R/experiments/round49_thick_transport.py" tr_in.tsv transported.json "$R"/certificates/round4[789]_thick_nontrivial_*.json
#   rest68.tsv / rest27.tsv / rest12.txt = the rows still without certificate after the previous step (li2json's
#   OUT.missing.txt); a second m3s pass with two-conjugate steps on 40 of the 68 and a transport retry (transported6.json)
#   are part of the 501.  The 68 orbits without NONS3 step: low index, then pslq with larger primes on the rest
$H "ulimit -v 3000000; ./lowidx 8 2000000 < rest68.tsv > li8_68.txt"                       # 28 certified
$H "ulimit -v 3000000; ./pslq 211 13 --trace --pmin 62 < rest27.tsv > ps211.txt"            # 15 certified
#   first classification with the certificates so far (NONTRIV_a.txt = keys of all certificate files so far), then M3 steps of the 12 left into certified m = 25, 26 orbits
$H "ulimit -v 3000000; ./g3w --classify L26.orbits.tsv L26.wave_samples.tsv NONTRIV_a.txt TRIV.txt > class26a.txt"
./m3s --steps class26a.txt --show 2 < rest12.txt > m3s_12.txt                           # 7 orbits -> transported12.json
#   the last five: root-solving PSL(2,p) search (new)
printf 'xYYZxzz,xyXzxyzz,xxzYxzYxzY\t25\nxYYYxZZ,xyxyzzzy,xzxzxzyyyyz\t26\nxYYYxZZ,xzxzyyyyz,xyxyxyzzzy\t26\nxYYZxzz,xyXzyyyXz,xxzYxzYxzY\t26\nxYxZZXy,xYZXyxZZ,xYZZyzzXZZy\t26\n' > rest5.tsv
./pslqroot 61 < rest5.tsv > psroot5.txt                                                  # PSL(2,19) x4, PSL(2,17) x1
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf2526.tsv cfinal.json ps61tr.txt li8_68.txt ps211.txt psroot5.txt transported.json transported6.json transported12.json
python3 -I -B "$R/experiments/round48_thick_permcheck.py" "$R/certificates/round50_thick_nontrivial_m25_26.json"   # 11303/11303

# 3. final classification (section 2.3): NONTRIV = all certified keys of Rounds 47-50, TRIV = O*, U24, U26
printf 'xYYZY,xZZyZZy,xYzzXZXyzy\nxYYZY,xZZyZZy,xYzyxZZyZXZY\nxYYZXZy,xyzyyXzYz,xyxYYZXzYz\n' > TRIV.txt
$H "ulimit -v 3000000; ./g3w --classify L26.orbits.tsv L26.wave_samples.tsv NONTRIV_final.txt TRIV.txt > class26f.txt 2> class26f.log"

# 4. U26 (section 2.4) -- the whole of results/round50_thick_u26.txt
U=xYYZXZy,xyzyyXzYz,xyxYYZXzYz
echo "$U" | ./g3w --orbit
echo "U26 $U" | ./g3w --wavefree --wavelist u26_wl.tsv
cut -f1,2 u26_wl.tsv > u26_wit.tsv
python3 -I -B "$R/experiments/round47_thick_wavecheck.py" < u26_wit.tsv
./g3w --wavewit < u26_wit.tsv
echo "U26 $U" | ./merid --dtest
python3 -I -B "$R/experiments/round49_thick_dualcheck.py" --path xzYZXzy,zyyZXyZXYZx,zyyZXXzy
printf "U26\t$U\n" | ./m3s --steps class24_final.txt --one --show 5
echo "U26 $U" > u26.txt
python3 -I -B "$R/experiments/round47_thick_acpath.py" u26.txt u26_ac.json 0 200000 --verify "$R/experiments/round24_coordinator_acverify.py"
python3 -I -B "$R/experiments/round24_coordinator_acverify.py" "$R/certificates/round50_thick_ac_U26.json"
#   knots: round49_thick_alexander.py's alexander() on each pair of relators
python3 -I -B - "$R/experiments/round49_thick_alexander.py" "$U" <<'PY'
import sys
src = open(sys.argv[1]).read().split("if __name__ == '__main__':")[0]; g = {}; exec(src, g)
R = sys.argv[2].split(',')
for k in range(3):
    i, j = [m for m in range(3) if m != k]; phi, delta = g['alexander']([R[i], R[j]])
    print(f'K_{k+1}: Delta = {g["sp"].expand(delta)}')
PY

# 5. Lemma D tests (section 2.5) and meridian families (section 3)
cut -f1 rest5.tsv | ./merid --dtest
#   scan of all wave-free-only orbits, smallest level sets first (900 s limit), and of the S3 orbits with a wave-free diagram
awk -F'\t' '($2==25||$2==26)' L26.wavefree_orbits.tsv | sort -t$'\t' -k3,3n -k1,1 | cut -f1 > wf_sorted.keys
$H "ulimit -v 3000000; timeout 900 ./merid --dtest < wf_sorted.keys > wfscan.txt"
awk -F'\t' 'NR==FNR{if($3=="S3") s[$1]=1; next} !/^#/ && ($2==25||$2==26) && ($10>0) && ($1 in s) {print $1"\t"$3}' class26f.txt L26.orbits.tsv | sort -t$'\t' -k2,2n -k1,1 | cut -f1 > s3wf_sorted.keys
$H "ulimit -v 3000000; timeout 1080 ./merid --dtest < s3wf_sorted.keys > dscan.txt"
for d in xZZyz,zXXZyyzX,ZYYzYYzzX zxZyz,XZXZyzyzX,ZYZYYZYzXZ xzYZXzy,zyyZXyZXYZx,zyyZXXzy yyyx,Yz,xzzzz; do
  python3 -I -B "$R/experiments/round50_thick_family.py" $d --box 3; done
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" | $H "ulimit -v 3000000; ./merid --merid --cap 12 --maxstates 200000 --out o12.tsv"
echo "O xYYZY,xZZyZZy,xYzzXZXyzy" | $H "ulimit -v 3000000; ./merid --merid --cap 12 --maxstates 200000 --geoonly --out og12.tsv"

# 6. walks (section 5): exact test of the states not covered by the table lookup
./merid --stest C4_s5.ckpt --every 100000
./merid --stest AK3_s5.ckpt --every 100000

# 7. Lean
# export PATH=$HOME/.elan/bin:$PATH; cd lean; lake env lean ACResearch/Round50/ThickFamily.lean; lake env lean ACResearch/Round50/ThickAC26.lean
