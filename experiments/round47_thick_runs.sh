#!/bin/bash
# Round 47, track thick: reproduction commands (see research/round-47-thick.md).  Not run automatically.
# Usage: bash experiments/round47_thick_runs.sh OUTDIR      (OUTDIR: a scratch directory; nothing is written elsewhere)
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
O=${1:?give an output directory}
mkdir -p "$O"
g++ -O2 -std=c++17 -o "$O/r47g3x" "$R/experiments/round47_thick_g3x.cpp"
B="$O/r47g3x"
H="nice -n 10 bash -c"        # heavy jobs: one at a time, ulimit -v 3000000

# 0. self tests (cut formula, thickenability controls, orbit-key invariance)
$B --selftest

# 1. exhaustive enumeration of genus-3 diagrams (forward: skeleta -> weights -> twists -> traced curves), minimal
#    length <= 18; ~15 min.  Output: $O/L18.orbits.tsv, $O/L18.summary.json
$H "ulimit -v 3000000; $B --enum 18 $O/L18 --fast --monotl 4"
#    independent brute-force census over all cyclic word triples (total length <= 12), with the exact R46 test
$B --census 12 "$O/census12.txt"                   # compare with results/round47_thick_census12_orbits.txt

# 2. non-trivial-group certificates for the orbits without wave descent and without monotone trivialisation
python3 -I -B "$R/experiments/round47_thick_gap3.py" "$O/L18.orbits.tsv" "$O/L18_gap.json" 6 120
python3 -I -B "$R/experiments/round47_thick_permcheck.py" "$O/L18_gap.json"      # GAP-free check of every certificate

# 3. AC certificates (monotone: cyclic length in the moving Aut(F_3)-frame <= own minimal length) for the 140 orbits
#    where pi-reduction does not descend, and for Ochiai's examples; each checked by round24_coordinator_acverify.py
awk '{print "s"NR" "$2}' "$R/results/round47_thick_s3_stuck_orbits_L18.txt" > "$O/stuck140.txt"
python3 -I -B "$R/experiments/round47_thick_acpath.py" "$O/stuck140.txt" "$O/stuck140_certs.json" 0 200000 \
    --verify "$R/experiments/round24_coordinator_acverify.py"
printf 'H xyyXYzYzYz,yxxYXZXZXZ,zxyXY\nHp xzyyZXYZYZYZ,zyxzxzYZXXX,xzyyyZXYZYZYZYZ\nHpp xyzzXYZZZ,xyxyxzXYXYXYXZ,zxyzzXYZXYXYXYX\n' > "$O/och.txt"
python3 -I -B "$R/experiments/round47_thick_acpath.py" "$O/och.txt" "$O/och_certs.json" 0 100000 \
    --verify "$R/experiments/round24_coordinator_acverify.py"
python3 -I -B "$R/experiments/round24_coordinator_acverify.py" CERT.json    # for a single extracted certificate

# 4. descent: pi-reduction only (default), generalised pi-reduction (--genpi), two-conjugate steps (--twostep)
$B --orbit --fast --maxstates 3000 --timelimit 3 < "$R/results/round47_thick_s3_stuck_orbits_L18.txt"
$B --orbit --fast --genpi --maxstates 3000 --timelimit 3 < "$R/results/round47_thick_s3_stuck_orbits_L18.txt"
$B --orbit --fast --twostep --maxstates 10 --timelimit 1 < "$R/results/round47_thick_s3_stuck_orbits_L18.txt"
#    consistency: the 324 certified non-trivial orbits never descend (list = orbits of the certificate file)
python3 -I -B -c "import json,sys; d=json.load(open(sys.argv[1]))['orbits']; [print('m%d %s'%(v['minlen'],k)) for k,v in d.items() if v['method']!='NONE']" \
    "$R/certificates/round47_thick_nontrivial_L18.json" > "$O/nontriv324.txt"
$B --orbit --fast --twostep --maxstates 10 --timelimit 1 < "$O/nontriv324.txt"
#    independent Python check of the two-conjugate descent of the 140 (no shared code)
python3 -I -B "$R/experiments/round47_thick_m3check.py" "$R/results/round47_thick_s3_stuck_orbits_L18.txt" 20000

# 5. wave-free diagrams: all embeddings of all minimal representatives of the 3591 S^3 orbits; the domain-based
#    checker is independent of the C++ criterion (cut vertex / loop of the two Whitehead graphs)
$B --wavefree --fast --wavelist "$O/emb.tsv" < "$R/results/round47_thick_s3_orbits_L18.txt" > "$O/wavefree.txt"
cut -f1,2 "$O/emb.tsv" | python3 -I -B "$R/experiments/round47_thick_wavecheck.py" > "$O/wavecheck.txt"
paste <(cut -f3 "$O/emb.tsv") <(head -n -1 "$O/wavecheck.txt" | awk '{print $NF}') | sort | uniq -c
python3 -I -B "$R/experiments/round47_thick_wavetype.py" "$O/emb.tsv" "$O/wavefree.txt" \
    "$R/results/round47_thick_s3_stuck_orbits_L18.txt"

# 6. Ochiai's examples and the family H(n,m)
printf 'H xyyXYzYzYz,yxxYXZXZXZ,zxyXY\nHp xzyyZXYZYZYZ,zyxzxzYZXXX,xzyyyZXYZYZYZYZ\nG xyyXYYY,yxxYXXX,z\n' | $B --orbit --fast
$B --dual < "$O/och.txt"

# 7. stabilised walks (states: Aut(F_3)-orbits of minimal triples (r1, r2, z-stabilised), products at all level-set
#    members, optional z-mixing; exact genus-3 thickenability test at every state)
for P in "F3 xxxxyXy,xyyyyxYYY" "C4 xxxxyXy,xyyyxYY" "AK3 xxxYYYY,xyxYXY" "AK2 xxYYY,xyxYXY"; do set -- $P
  for SL in 2 3 4; do $H "ulimit -v 3000000; $B --walk $2 $SL --fast --timelimit 450 --out $O/$1_s$SL.pos --ckpt $O/$1_s$SL.ckpt"; done
  $H "ulimit -v 3000000; $B --walk $2 2 --fast --zmix 1 --timelimit 200 --out $O/$1_s2z1.pos"
done
