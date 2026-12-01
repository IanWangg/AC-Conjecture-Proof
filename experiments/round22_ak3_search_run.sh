#!/usr/bin/env bash
# Run from the repository root. Put the verified pure archive at WORK/pure.zip.
set -euo pipefail
w=$(realpath -m "${1:?supply scratch directory}")
mkdir -p "$w"
export w
run() { python3 -B experiments/round21_memory_guard.py 100 /usr/bin/time -f 'elapsed %e, maximum single-process RSS %M KiB' "$@"; }
build() { run c++ -std=c++17 -O3 -pthread "experiments/$1.cpp" -o "$w/$2"; }
build round06_stable_proof_strict_verify strict
build round17_ak3_ambient_join ambient
build round13_stable_proof_projection_index index
build round01_ak3_all_tails tails
build round12_ak3_primitive_step step
build round22_ak3_search_product brute
run python3 -B experiments/round22_ak3_search_inputs.py "$w"
run python3 -B experiments/round22_ak3_search_controls.py > "$w/control.json"
run python3 -B experiments/round22_ak3_search_witness.py "$w" > results/round22_ak3_search_calibration.json
run bash -ec 'seq 0 23 | xargs -P 24 -I@ sh -ec '\''python3 -B experiments/round22_ak3_search_walk.py "$w" @ > "$w/stats@.json"'\'''
run python3 -B experiments/round22_ak3_search_audit.py "$w" > results/round22_ak3_search_batch.json
run python3 -B experiments/round22_ak3_search_subgroups.py "$w" > results/round22_ak3_search_subgroups.json
run python3 -B experiments/round22_ak3_search_compile.py "$w"
run python3 -B experiments/round22_ak3_search_reverse.py "$w"
run python3 -B experiments/round22_ak3_search_seventh.py "$w" > "$w/seventh-info.json"
printf 'yyyXX\tyxYXyyX\n' > "$w/step-control.tsv"
for side in step-control forward seventh; do
    run "$w/step" "$w/$side.tsv" 12 > "$w/$side-native.json"
    run "$w/brute" "$w/$side.tsv" > "$w/$side-brute.json"
done
run python3 -B experiments/round22_ak3_search_archive_check.py "$w" > results/round22_ak3_search_archive.json
run python3 -B experiments/round22_ak3_search_first.py > "$w/first-independent.json"
run python3 -B experiments/round22_ak3_search_receipts.py "$w"
run python3 -B experiments/round22_ak3_search_near_join.py "$w" > results/round22_ak3_search_near_join.json
