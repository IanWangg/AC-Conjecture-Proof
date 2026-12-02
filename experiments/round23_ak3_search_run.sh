#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
w=$(realpath "${1:?scratch directory}")
phase=${2:?prepare, replay, extend, or audit}
guard(){ python3 experiments/round21_memory_guard.py 108 "$@"; }
py(){ guard python3 -B "experiments/$1.py" "$w" "${@:2}"; }
build(){ guard c++ -std=c++17 -O3 -pthread "experiments/$1.cpp" -o "$w/$2"; }
case "$phase" in
prepare)
  echo "c795b469b8fcd51fa846fe8a3a01d547dd5d86e085319ec658cbbba6a5b1d493  $w/pure.zip" | sha256sum -c -
  cp certificates/round18_ak3_c33_low20.tsv "$w/seeds.tsv"
  build round17_ak3_ambient_join ambient
  build round13_stable_proof_projection_index index
  build round01_ak3_all_tails tails
  build round12_ak3_primitive_step step
  build round22_ak3_search_product brute
  build round23_ak3_search_frame frame
  build round23_ak3_search_runs runs
  build round23_ak3_search_neighbor neighbor
  build round23_ak3_search_contact contact
  build round23_ak3_search_primitive primitive
  build round23_ak3_search_descent descent
  build round23_ak3_search_three three
  build round23_ak3_search_four four
  build round23_ak3_search_two two
  build round23_ak3_search_bulk bulk
  build round23_ak3_search_target target
  build round23_ak3_search_last last
  build round23_ak3_search_merge merge-check
  build round23_ak3_search_expanded_step expanded-step
  build round18_ak3_two_products two-products
  build round22_ak3_area area
  build round22_ak3_disk disk
  build round06_stable_proof_strict_verify strict
  guard python3 -B experiments/round22_ak3_search_controls.py > "$w/cal1"
  py round22_ak3_search_witness > "$w/cal2"
  py round23_ak3_search_prepare
  py round23_ak3_search_printed > "$w/archive.json"
  py round23_ak3_search_reverse
  guard bash -ec '{ gzip -cd certificates/round22_ak3_search_backward.tsv.gz; cat "$1/r0.tsv"; } | sort -u > "$1/rplus.tsv"' _ "$w"
  ;;
replay)
  py round23_ak3_search_beam --receipt results/round23_ak3_search_coverage.json
  touch "$w/beam.done"
  ;;
extend)
  rm -f "$w/beam.done"
  py round23_ak3_search_beam --seconds "${3:-3600}"
  touch "$w/beam.done"
  # Reaudit a formerly partial final eight-pass block.
  guard python3 -c 'from pathlib import Path;import json,sys
for p in Path(sys.argv[1]).glob("group-*.json"):
 if json.loads(p.read_text())["checkpoints"]<960:
  p.unlink()
  for prefix in ("bulk-","last-"):(p.parent/(prefix+p.name)).unlink(missing_ok=True)' "$w"
  ;;
audit)
  py round23_ak3_search_controls
  py round23_ak3_search_slice
  py round23_ak3_search_groups
  py round23_ak3_search_subgroups
  py round23_ak3_search_corridor
  py round23_ak3_search_corridor_audit
  py round23_ak3_search_neighbor_audit
  py round23_ak3_search_open
  py round23_ak3_search_open_audit
  py round23_ak3_search_neighbor_audit open
  passes=$(python3 -c 'import json;print(len(json.load(open("results/round23_ak3_search_coverage.json"))["descent"]))')
  py round23_ak3_search_descent "$passes"
  py round23_ak3_search_two
  py round23_ak3_search_two expanded
  py round23_ak3_search_suffix
  py round23_ak3_search_suffix low
  py round23_ak3_search_wide
  py round23_ak3_search_counterbeam
  py round23_ak3_search_bulk
  py round23_ak3_search_rescue
  py round23_ak3_search_targeted "$(python3 -c 'import json;print(json.load(open("results/round23_ak3_search_coverage.json"))["targeted"]["batches"])')"
  py round23_ak3_search_counter_audit
  py round23_ak3_search_entries
  py round23_ak3_search_counter_join 8
  py round23_ak3_search_six_ledgers
  guard python3 -B experiments/round23_ak3_search_expand_six.py "$w/six-replay" all "$w/signed-six-ledgers.jsonl.gz" > "$w/signed-six-replay.json"
  py round23_ak3_search_rescue_suffix
  py round23_ak3_search_rescue_refine published
  py round23_ak3_search_rescue_individual published
  py round23_ak3_search_follow
  py round23_ak3_search_three_budget published
  py round23_ak3_search_near published
  py round23_ak3_search_near top
  py round23_ak3_search_routes
  py round23_ak3_search_last_audit
  py round23_ak3_search_expanded_step
  py round23_ak3_search_subwords_check
  py round23_ak3_search_four_budget published
  py round23_ak3_search_four_refine published
  py round23_ak3_search_replay_sample
  py round23_ak3_search_collect
  guard python3 -B experiments/round23_ak3_search_alignment.py "$w/receipt.json" > "$w/alignments.json"
  ;;
*) exit 2;;
esac
