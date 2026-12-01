#!/usr/bin/env bash
# Run from the repository root. Each subcommand resumes in its own scratch directory.
set -euo pipefail
stage=${1:?choose build, restore-five, restore, five, build-five, six, or resume}
work=${2:?supply a scratch directory}
mkdir -p "$work"
work=$(cd "$work" && pwd)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
export R23_GRAPH_AUDIT="$work/graph-audit.so"
guard() { python3 experiments/round21_memory_guard.py 24 /usr/bin/time -p "$@"; }
py() { guard python3 -B "experiments/round23_ak3_$1.py" "${@:2}"; }
names=(ABAB-07-02 ABAB-07-05)
# Parse and execute the selected stage as one block, including its final exit.
{
case "$stage" in
build)
 for m in area:area disk:disk firstclasses:first_classes twocomp:two_components dual:dual atlasbin:atlas sewcheck:sew_check orbitcheck:orbit_check; do
   guard c++ -O3 -std=c++17 -pthread "experiments/round22_ak3_${m#*:}.cpp" -o "$work/${m%%:*}"
 done
 for m in ports:ports sectors:sectors traffic:traffic borders-check:borders_check leaf:leaf whole:shorter restart:restart root-pair:root_pair feedback:feedback splitroot:splitroot genus:genus unoriented:unoriented power-check:power_check marker-check:marker_check first-atlas-check:first_atlas_check prefix-atlas-check:prefix_atlas_check switch-ports:switch_ports switch-border-check:switch_border_check switch-sweep:switch_sweep switch-fork:parallel; do
   guard c++ -O3 -std=c++17 -pthread "experiments/round23_ak3_${m#*:}.cpp" -o "$work/${m%%:*}"
 done
 guard c++ -O3 -std=c++17 experiments/round18_ak3_two_products.cpp -o "$work/two-products"
 cp "$work/switch-sweep" "$work/switch-period"
 cp "$work/switch-sweep" "$work/switch-select"
 guard rustc --edition=2021 -O --cfg extended_audit --cfg switch_audit --cfg parallel_audit experiments/round23_ak3_parallel_check.rs -o "$work/switch-parallel-check"
 guard rustc --edition=2021 -O --cfg extended_audit --cfg switch_audit experiments/round23_ak3_switch_sweep_check.rs -o "$work/switch-sweep-check"
 for m in sectors-check:sectors_check tracks-check:tracks_check switch-port-check:switch_port_check; do guard rustc --edition=2021 -O "experiments/round23_ak3_${m#*:}.rs" -o "$work/${m%%:*}"; done
 guard rustc --edition=2021 -O --cfg extended_audit --crate-type cdylib experiments/round23_ak3_graph_ffi.rs -o "$work/graph-audit.so"
 guard rustc --edition=2021 -O --cfg extended_audit experiments/round23_ak3_tripod_check.rs -o "$work/tripod-audit"
 ;;
restore-five|restore)
 guard python3 -B experiments/round22_ak3_subgroups.py "$work" --restore
 py archive restore "$work" trees prefix controls
 if [[ $stage == restore ]]; then py archive restore "$work" six fixed_six atlas switch endpoints extra; fi
 ;;
build-five)
 # Use a scratch directory containing only binaries and the restored Round 22 charts
 # to regenerate the native side from its first ports. Completed layers are checkpoints.
 guard python3 -B experiments/round22_ak3_subgroups.py "$work" --restore
 py ports "$work" "$work"
 for name in "${names[@]}"; do for mid in -1 0 1 2; do
   guard "$work/sectors" "$work/$name.ports.$mid" "$mid" < "$work/$name.in" > "$work/$name.live.$mid"
 done; done
 py layers "$work" --workers 1 --depth 3 --middle 0 1 2
 for name in "${names[@]}"; do for mid in 0 1 2; do py deepen "$work" "$work" "$name" "$mid" 6; done; done
 for mid in 0 1 2; do depth=14; if [[ $mid == 0 ]]; then depth=16; fi
   py pair_layers "$work" "$work" ABAB-07-02 "$mid" "$depth"
 done
 py star_layers "$work" "$work" ABAB-07-05 5
 for i in {0..5}; do py tripod_layers "$work" "$work" ABAB-07-02 "$i" 6 --depth 12 --strategy sat; done
 ;;
five)
 py ports_check "$work" "$work"
 py sectors_verify "$work"
 py contacts "$work" "$work"
 for name in "${names[@]}"; do for mid in 0 1 2; do
   py layer_audit "$work" "$name" "$mid"
   py deep_check "$work" "$work" "$name" "$mid"
 done; done
 for mid in 0 1 2; do depth=14; if [[ $mid == 0 ]]; then depth=16; fi
   py pair_check "$work" "$work" ABAB-07-02 "$mid" "$depth"
 done
 for i in {0..2}; do py star_check "$work" "$work" ABAB-07-05 "$i" 3; done
 for i in {0..5}; do py tripod_audit "$work" "$i" --recheck; done
 py controls "$work"
 py calibrate "$work"
 py calibration_plus "$work"
 py positive_trees "$work"
 py five_summary "$work"
 ;;
six)
 py dual_verify "$work"
 for i in {0..5} 1.3.6; do py first_atlas_audit "$work" "$i"; done
 py six_pinch "$work"
 for file in "$work"/six-atlas/G-*/verdict.json; do
   if [[ -f $(dirname "$file")/prefix-verified.json ]]; then py prefix_atlas_audit "$work" "$(basename "$(dirname "$file")")"; fi
 done
 py six_controls "$work"
 py fixed_six_audit "$work"
 py surface_audit "$work"
 for i in 0 1; do py switch_audit "$work" "$i"; done
 for i in 0 1 2; do py switch_macro "$work" "$i" 3; py switch_check "$work" "$i" 3 --recheck; done
 py switch_triple_audit "$work"
 py switch_control "$work"
 py sweep_controls "$work"
 py switch_partition_audit "$work"
 py parallel_controls "$work"
 py fork_controls "$work"
 py fourth_controls "$work"
 py extra_summary "$work"
 py corridor_sew "$work" 0 1
 py corridor_prefix "$work" 1 check 0 1
 py switch_summary "$work"
 py endpoints "$work" collect 1
 py branch_search "$work" verify
 py branch_search "$work" collect 1
 py prefix_audit "$work"
 py power_verify "$work"
 py markers "$work"
 py register "$work"
 py five_summary "$work"
 py collect "$work"
 py receipts
 ;;
register-replay)
 py extra_summary "$work"
 py register "$work"
 py receipts "$work"
 ;;
suffix-search)
 py branch_search "$work" search
 py branch_search "$work" verify
 for engine in area disk geometric collect; do py branch_search "$work" "$engine" 1; done
 for engine in area disk geometric collect; do py endpoints "$work" "$engine" 1; done
 ;;
surface-replay)
 py surface_audit "$work" --recheck
 ;;
switch-replay)
 py switch_partition_audit "$work" --recheck
 d="$work/switch-atlas/3"
 for mid in 1 2; do
   guard "$work/switch-sweep" "$d/start.$mid" 3 6 < "$d/base.in" > "$work/replay-center.$mid"
   cmp "$d/refined.$mid" "$work/replay-center.$mid"
   guard "$work/switch-sweep-check" "$d/base.audit" < "$d/start.$mid" > "$work/replay-checked.$mid"
   cmp "$d/check.$mid" "$work/replay-checked.$mid"
 done
 ;;
raw-spheres)
 py raw_replay "$work" six six-budget fixed-six corridor-prefix --workers 4
 ;;
switch-sign)
 for mid in 0 -1; do for b in 0 1; do
   py switch_positive_sign "$work" "$mid" "$b" 2 native
   py switch_positive_sign "$work" "$mid" "$b" 2
 done; done
 py switch_summary "$work"
 ;;
extra-audit)
 py switch_audit "$work" 4
 for i in 4 5; do py switch_check "$work" "$i" 3 --recheck; py extra_macro "$work" "$i" 0 1; done
 py extra_triple "$work"
 py switch_triple_audit "$work" 6
 py fourth_map "$work"
 py full_ports "$work"
 for mid in 1 2 -1; do py fourth_map "$work" "$mid"; done
 py extra_interval "$work"
 py extra_replay "$work"
 py extra_summary "$work"
 ;;
resume-extra)
 for mid in 1 2 -1 0; do
   n=1; if [[ $mid == 0 ]]; then n=2; fi
   for ((b=0;b<n;b++)); do for kind in single double; do for lang in cpp rust; do
     py extra_sweep "$work" "$mid" "$kind" "$b" "$n" "$lang" 2
   done; done; done
 done
 for b in {0..3}; do py full_layers "$work" "$b" 4 2; done
 for mid in 0 1 2 -1; do py fourth_map "$work" "$mid"; done
 py extra_interval "$work"
 py extra_summary "$work"
 py register "$work"
 ;;
resume)
 py extensions "$work" 3 600 6
 py target "$work" --modes ABABA ABABB --rows 7 --workers 8 --chart 0 --seconds 600
 py target "$work" --modes AAABB AABBB AAABA --workers 8 --chart 1 --seconds 600
 py register "$work"
 ;;
*) exit 2 ;;
esac
exit 0
}
