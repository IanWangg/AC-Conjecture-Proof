#!/usr/bin/env bash
# Round 48, track thick: reproduction of research/round-48-thick.md.  Heavy steps: one at a time, under nice/ulimit.
# Usage: bash experiments/round48_thick_runs.sh SCRATCH_DIR     (run from the repository root)
set -euo pipefail
R=$(pwd); O=${1:?scratch dir}; mkdir -p "$O"; cd "$O"
H="nice -n 10 bash -c"
g++ -O2 -std=c++17 -o g3w "$R/experiments/round48_thick_g3w.cpp"
g++ -O2 -std=c++17 -DGG=3 -o g4w3 "$R/experiments/round48_thick_g4w.cpp"
g++ -O2 -std=c++17 -DGG=4 -o g4w4 "$R/experiments/round48_thick_g4w.cpp"
g++ -O2 -std=c++17 -o lowidx "$R/experiments/round48_thick_lowidx.cpp"
g++ -O2 -std=c++17 -o pslq "$R/experiments/round48_thick_pslq.cpp"
./g3w --selftest

# 1. genus-3 enumeration with waves (sections 2-4); m <= 18 must equal Round 47; ~200 s for L = 22
$H "ulimit -v 3000000; ./g3w --enum 18 L18 > L18.out 2> L18.log"
$H "ulimit -v 3000000; ./g3w --enum 22 L22 > L22.out 2> L22.log"
# second implementation (genus-generic code), must reproduce L18 exactly (orbit keys, embeddings, wave-type masks)
$H "ulimit -v 3000000; ./g4w3 --enum 18 G3_L18 > G3_L18.out 2> G3_L18.log"
python3 -I -B "$R/experiments/round48_thick_cmp.py" L18.orbits.tsv G3_L18.orbits.tsv   # must report 0 differences

# 2. validation of the wave analysis: Round 47's 13,100 embeddings (needs Round 47's wavelist, see round47_thick_runs.sh
#    step "wavefree --wavelist"): ./g3w --wavewit < emb47.tsv  vs  round47_thick_wavecheck.py; every wave move:
$H "./g3w --wavechk < L18.wave_samples.tsv > wavechk18.txt"
$H "./g3w --wavechk < L22.wave_samples.tsv > wavechk22.txt"

# 3. non-triviality certificates for the wave-free-only orbits with m = 19..22 (section 4.2)
awk -F'\t' '!/^#/ && $2>=19' L22.wavefree_orbits.tsv | cut -f1,2 > wf19_22.tsv
$H "ulimit -v 3000000; ./lowidx 8 2000000 < wf19_22.tsv > li8.txt"
grep -P '\t(NONE|BUDGET)' li8.txt | cut -f1 > r1.keys; awk -F'\t' 'NR==FNR{k[$1]=1;next} ($1 in k)' r1.keys wf19_22.tsv > r1.tsv
$H "ulimit -v 3000000; ./pslq 31 11 < r1.tsv > ps31.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf19_22.tsv c1.json li8.txt ps31.txt
$H "ulimit -v 3000000; ./pslq 211 7 --trace < c1.missing.txt > ps211tr.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf19_22.tsv c2.json li8.txt ps31.txt ps211tr.txt
$H "ulimit -v 3000000; python3 -I -B $R/experiments/round48_thick_gaprest.py c2.missing.txt gaprest.json 240 3000000"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf19_22.tsv c3.json li8.txt ps31.txt ps211tr.txt gaprest.json
# the last one (U = xYYZyZ,xxxxxxY,yzzzzzzyZ): image in PSL(2,239); (GAP attempt: experiments/round48_thick_gap_U.g)
$H "ulimit -v 3000000; ./pslq 401 7 --trace --pmin 212 < c3.missing.txt > ps401tr.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf19_22.tsv cert_m19_22.json li8.txt ps31.txt ps211tr.txt gaprest.json ps401tr.txt
cat cert_m19_22.missing.txt     # must list only O* = xYYZY,xZZyZZy,xYzzXZXyzy (trivial group)
python3 -I -B "$R/experiments/round48_thick_permcheck.py" cert_m19_22.json "$R/certificates/round48_thick_nontrivial_m19_22.json"
# (the committed certificate file was produced with the same tools in a slightly different order: lowidx 8, lowidx 12 on
#  part, pslq 61 on part, pslq 31, GAP 60 s, pslq 211 --trace, GAP 240 s; see research/round-48-thick.md section 4.2)

# 4. the W3 counterexample O* (section 4.3)
echo "Ostar xYYZY,xZZyZZy,xYzzXZXyzy" > ostar.txt
./g3w --orbit < ostar.txt
./g3w --wavefree --wavelist ostar_emb.tsv < ostar.txt
cut -f1,2 ostar_emb.tsv | python3 -I -B "$R/experiments/round47_thick_wavecheck.py"
./g3w --wavewit < ostar_emb.tsv
python3 -I -B "$R/experiments/round47_thick_acpath.py" ostar.txt ostar_ac.json 0 100000 --verify "$R/experiments/round24_coordinator_acverify.py"
python3 -I -B "$R/experiments/round24_coordinator_acverify.py" "$R/certificates/round48_thick_ac_W3_counterexample.json"

# 5. classification of all orbits by wave descent (section 4.4)
python3 -I -B -c "import json,sys; a=json.load(open('$R/certificates/round47_thick_nontrivial_L18.json'))['orbits']; b=json.load(open('$R/certificates/round48_thick_nontrivial_m19_22.json'))['orbits']; print('\n'.join(sorted(set(k for k,v in a.items() if v['method'] in ('QUOT','LOWINDEX'))|set(b))))" > nontriv_all.txt
echo "xYYZY,xZZyZZy,xYzzXZXyzy" > trivial_keys.txt
$H "./g3w --classify L22.orbits.tsv L22.wave_samples.tsv nontriv_all.txt trivial_keys.txt > class22.txt 2> class22.log"

# 6. genus 4 (section 5); Ochiai's example
./g4w4 --skeleta 12
$H "ulimit -v 3000000; ./g4w4 --enum 13 G4_L13 --nodedup > G4_L13.out 2> G4_L13.log"
echo "Ochiai yyz,xYZwZY,yw,zWxW" | ./g4w4 --orbit

# 7. stabilised walk (section 7)
$H "ulimit -v 3000000; ./g3w --walk xxxxyXy,xyyyyxYYY 5 --fast --timelimit 1500 --out F3_s5.pos --ckpt F3_s5.ckpt > F3_s5.out"   # stopped after 7 min in Round 48
# second implementation at L = 22 (genus-generic code; compare orbit keys, wave-free-only sets, masks with L22)
$H "ulimit -v 3000000; ./g4w3 --enum 22 G3_L22 > G3_L22.out 2> G3_L22.log"
python3 -I -B "$R/experiments/round48_thick_cmp.py" L22.orbits.tsv G3_L22.orbits.tsv   # must report 0 differences

# 8. m = 23 (partial, section 4.6)
$H "ulimit -v 3000000; ./g3w --enum 23 L23 > L23.out 2> L23.log"
awk -F'\t' '!/^#/ && $2==23' L23.wavefree_orbits.tsv | cut -f1,2 > wf23.tsv
$H "ulimit -v 3000000; ./pslq 61 7 --trace < wf23.tsv > ps61tr23.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf23.tsv c23a.json ps61tr23.txt
awk -F'\t' '{print "t"NR" "$1}' c23a.missing.txt > miss23.txt
python3 -I -B "$R/experiments/round47_thick_acpath.py" miss23.txt miss23_s0.json 0 3000 --verify "$R/experiments/round24_coordinator_acverify.py"
$H "ulimit -v 3000000; ./lowidx 8 2000000 < c23a.missing.txt > li8_23.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf23.tsv c23b.json ps61tr23.txt li8_23.txt
$H "ulimit -v 3000000; ./pslq 211 7 --trace --pmin 62 < c23b.missing.txt > ps211tr23.txt"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf23.tsv c23c.json ps61tr23.txt li8_23.txt ps211tr23.txt
$H "ulimit -v 3000000; python3 -I -B $R/experiments/round48_thick_gaprest.py c23c.missing.txt gaprest23.json 30 300000"
python3 -I -B "$R/experiments/round48_thick_li2json.py" wf23.tsv cert_m23.json ps61tr23.txt li8_23.txt ps211tr23.txt gaprest23.json
python3 -I -B "$R/experiments/round48_thick_permcheck.py" cert_m23.json

# Lean
# export PATH=$HOME/.elan/bin:$PATH; cd $R/lean; nice -n 5 lake env lean ACResearch/Round48/ThickW.lean
