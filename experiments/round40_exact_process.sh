#!/bin/bash
# Round 40, track exact: post-processing of one closure run of experiments/round39_undirected_run.sh (research/round-40-exact.md); copy of experiments/round39_undirected_process.sh with the certificate written to certificates/round40_exact_TAG_sep.txt.
# Run in the working directory WD of the run (with ./sepsearch, ./lowindex, ./open37d as in experiments/round37_exact_sep_pipeline.sh and
# experiments/round37_exact_infstab_pipeline.sh, and directories runs/ and sep/).
#   1. FAMOPEN cases -> separation certificate certificates/round40_exact_TAG_sep.txt (reuse of Round 36 F3 certificates and of the
#      files given as PREV, sepsearch over PSL/SL/GL(2,p), transitive permutation representations of degree <= 8), checked with
#      experiments/round36_coord_sepcheck.py;
#   2. INFSTAB blocks -> decision procedure of Round 37 (experiments/round37_exact_infstab_pipeline.sh);
#   3. HUBOPEN lines -> experiments/round36_fthree_hubcheck.py.
# usage: round40_exact_process.sh TAG RUNTAG [PREV certificate files...]   (RUNTAG: runs/run_RUNTAG.txt, runs/inf_RUNTAG.txt)
E=$(cd "$(dirname "$0")" && pwd); ROOT=$(dirname "$E")
cd "${WD:-.}"
TAG=$1; RT=$2; shift 2
echo "== $TAG ($RT)"
grep -E "^# (nodes|signature|family test \(|T\(2,P\)|Round 37: states not|Round 38|Round 39)" runs/run_$RT.txt | cut -c1-400
grep -c '^FAMOPEN' runs/run_$RT.txt | sed 's/^/FAMOPEN lines: /'; grep -c '^FAMESC' runs/run_$RT.txt | sed 's/^/FAMESC lines: /'
grep -c -E '^(ESCAPE|HUBESC|COINCIDENCE)' runs/run_$RT.txt | sed 's/^/ESCAPE, HUBESC or COINCIDENCE lines: /'
if grep -q '^FAMOPEN' runs/run_$RT.txt; then
  WD=. bash $E/round37_exact_sep_pipeline.sh $TAG runs/run_$RT.txt "$@"
  { echo "# Round 40, track exact: separation certificates for the FAMOPEN cases of closure run $RT (research/round-40-exact.md)."
    echo "# Produced by experiments/round40_exact_process.sh (experiments/round37_exact_sep_pipeline.sh); check: python3 experiments/round36_coord_sepcheck.py certificates/round40_exact_${TAG}_sep.txt"
    cat sep/$TAG.cert; } > $ROOT/certificates/round40_exact_${TAG}_sep.txt
  (cd $ROOT && python3 experiments/round36_coord_sepcheck.py certificates/round40_exact_${TAG}_sep.txt | tail -4)
fi
WD=. bash $E/round37_exact_infstab_pipeline.sh $RT
grep '^HUBOPEN' runs/run_$RT.txt > runs/$RT.hubopen
if [ -s runs/$RT.hubopen ]; then python3 $E/round36_fthree_hubcheck.py runs/$RT.hubopen | tail -1; else echo "HUBOPEN lines 0"; fi
