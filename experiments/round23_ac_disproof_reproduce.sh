#!/usr/bin/env bash
# Run at the repository root. Supply a scratch directory to resume checkpoints.
set -euo pipefail
scratch=${1:-$(mktemp -d)}
mkdir -p "$scratch"
scratch=$(cd "$scratch" && pwd)
workers=${WORKERS:-10}
[[ "$workers" =~ ^[0-9]+$ ]] && (( workers >= 1 && workers <= 30 )) || exit 2
prefix=experiments/round23_ac_disproof_
result=results/round23_ac_disproof_
run() { python3 -B experiments/round21_memory_guard.py 110 python3 -B "$@"; }
compare() { diff -u "${result}$1.json" -; }

run experiments/round22_ac_disproof_incidence.py | diff -u results/round22_ac_disproof_incidence.json -
for n in 6 7; do
  name=six
  if [[ $n == 7 ]]; then name=seven; fi
  run "${prefix}census.py" --work "$scratch" --workers "$workers" --length "$n" --depth "$n" | compare "$name"
done
run "${prefix}verify.py" "${result}six.json" --work "$scratch" --workers "$workers"
run "${prefix}audit.py" "${result}seven.json" "$scratch" --workers "$workers" --chunk 1024
run "${prefix}refine.py" "${result}seven.json" --work "$scratch/ref7" --workers "$workers" | compare seven_refined
run "${prefix}audit.py" "${result}seven_refined.json" "$scratch" --workers "$workers" --chunk 4
run "${prefix}rose.py" | compare rose
for which in primary independent; do
  method=()
  stems=5
  if [[ $which == independent ]]; then method=(--schreier); stems=6; fi
  run "${prefix}modular.py" "${result}seven.json" "$scratch" -2 --workers "$workers" "${method[@]}" | compare seven_dihedral
  run "${prefix}singletons.py" 8 "$scratch" --prefix "$stems" --workers "$workers" "${method[@]}" | compare eight
  run "${prefix}modular.py" "${result}eight.json" "$scratch" 4 --workers "$workers" --chunk 4 "${method[@]}" | compare eight_mod4
done
for name in axis donor rare block block_x; do run "${prefix}$name.py" | compare "$name"; done
for option in '' --independent; do
  run "${prefix}six_stages.py" $option | compare six_stages
done
run "${prefix}sign_audit.py" | compare signs
run "${prefix}rare_verify.py"
witness_domain=certificates/round23_ac_disproof_witness_domain.txt
run "${prefix}witnesses.py" "$witness_domain" "$scratch" 3 --workers 1 | compare nine_witnesses
run "${prefix}witnesses.py" "${result}nine_witnesses.json" "$scratch" 3 --audit-only

for n in 4 5 6 7; do
  for option in '' --independent; do
    run "${prefix}primitive.py" "$n" 2 "$scratch" --workers "$workers" $option | compare "primitive$n"
  done
done

run "${prefix}classes.py" 9 "$scratch" --prefix 7 --workers "$workers" | compare nine
run "${prefix}classes.py" 9 "$scratch" --prefix 8 --workers "$workers" --mode cover | compare nine

small=$((workers<4 ? workers : 4))
for implementation in primary independent; do
  run "${prefix}length.py" "${result}nine.json" "$scratch" 3 16 --mode "$implementation" --workers "$small" | compare nine_length16
done

for n in 1 2 3; do
  input="${result}nine.json"; passing=()
  if (( n>1 )); then input="${result}nine_initial$((n-1)).json"; passing=(--passing-budget 0); fi
  for opt in '' --independent; do
    run "${prefix}initial.py" "$input" "$scratch" "$((3-n))" 0 --literal-prefix "$n" "${passing[@]}" --workers "$small" $opt | compare "nine_initial$n"
  done
done
for b in 1 2 3; do
  input="${result}nine.json"; passing=()
  for n in 3 4 5 6 7 8; do
    name="nine_budget${b}_prefix${n}"
    [[ -f "${result}$name.json" ]] || break
    for opt in '' --independent; do
      run "${prefix}initial.py" "$input" "$scratch" 0 "$b" --literal-prefix "$n" "${passing[@]}" --workers "$small" $opt | compare "$name"
    done
    input="${result}$name.json"; passing=(--passing-budget "$b")
  done
done

run "${prefix}prefixes.py" certificates/round23_ac_disproof_prefix_ledgers.json "$scratch" | compare nine_prefixes

for spec in 'one-primitive oneprimitive 4' 'one-primitive oneprimitive 5' 'one-primitive oneprimitive 6' 'axis-tail tail 3' 'axis-tail tail 4' 'axis-tail tail 5'; do
  read -r endpoint tag n <<< "$spec"
  for opt in '' --independent; do
    run "${prefix}milestone.py" "$endpoint" "$n" 2 "$scratch" --workers "$small" $opt | compare "$tag$n"
  done
done
# Extract the all-gaps seven-letter records on the same expanded word domain.
python3 -B - "${result}seven.json" "$scratch/seven-unrestricted.json" <<'PY'
import json,sys
from pathlib import Path
raw=json.loads(Path(sys.argv[1]).read_text())
Path(sys.argv[2]).write_text(json.dumps({s:v[-1] for s,v in raw['first_excluding_depth'].items()}))
PY
for opt in '' --independent; do
  run "${prefix}placement.py" "$scratch/seven-unrestricted.json" "$scratch" 0 --workers "$small" $opt | compare seven_placement
  run "${prefix}placement.py" "${result}eight.json" "$scratch" 0 --workers "$small" $opt | compare eight_placement
done

for how in primary independent; do
  run "${prefix}length.py" "${result}nine.json" "$scratch" 3 20 --short-slopes --mode "$how" --workers "$small" | compare nine_length20
  if [[ -f "${result}nine_smallpairs20.json" ]];then
    run "${prefix}length.py" "${result}nine_length20.json" "$scratch" 3 20 --split-pairs --mode "$how" --workers "$small" | compare nine_smallpairs20
  fi
done
for opt in '' --independent; do
  run "${prefix}fibres.py" "$scratch" $opt | compare fibres
  run "${prefix}laurent.py" 3 --selected XXX --all-planes $opt | compare homogeneous_x3_planes
  for n in 3 4;do
    if [[ -f "${result}homogeneous$n.json" ]];then run "${prefix}laurent.py" "$n" $opt | compare "homogeneous$n"; fi
  done
done
run "${prefix}grading.py" | compare grading
for spec in 'axis-tail tail3 3' 'one-primitive oneprimitive6 6' 'axis-tail tail4 4' 'axis-tail tail5 5'; do
  read -r mode tag n <<< "$spec"; prior="${result}$tag.json"
  for central in 0 2 3; do
    name="${tag}_extra$central"
    [[ -f "${result}$name.json" ]] || break
    for opt in '' --independent;do
      run "${prefix}milestone.py" "$mode" "$n" 3 "$scratch" --passing "$prior" --central "$central" --sectors --chunk 1 --workers "$small" $opt | compare "$name"
    done
    prior="${result}$name.json"
  done
done

for how in primary independent; do
  run "${prefix}lifts.py" certificates/round23_ac_disproof_mod4_domain.txt "$scratch" 3 --mode "$how" --sectors --accept-witnesses --workers "$small" | compare nine_mod4
done
for spec in '2 central nine_central' '3 central3 nine_central3'; do
  read -r depth tag name <<< "$spec"; domain="certificates/round23_ac_disproof_${tag}_domain.txt"
  [[ -f "$domain" ]] || continue
  for how in primary independent; do
    run "${prefix}lifts.py" "$domain" "$scratch" 3 --central-prefix "$depth" --mode "$how" --sectors --fine-sectors --accept-witnesses --workers 1 | compare "$name"
  done
done
for spec in '0 placement nine_placement' '3 placement_mod4 nine_placed_mod4';do
  read -r depth tag name <<< "$spec"; domain="certificates/round23_ac_disproof_${tag}_domain.txt"
  [[ -f "$domain" ]] || continue
  for opt in '' --independent; do
    run "${prefix}placement.py" "$domain" "$scratch" "$depth" --workers "$small" $opt | compare "$name"
  done
done
if [[ -f "${result}tail6.json" ]];then
  for opt in '' --independent;do
    run "${prefix}milestone.py" axis-tail 6 2 "$scratch" --workers "$small" $opt | compare tail6
  done
fi
for how in primary independent;do
  run "${prefix}length.py" "${result}nine_smallpairs20.json" "$scratch" 3 20 --linked --workers "$small" --mode "$how" | compare nine_linked20
done
for opt in '' --independent;do
  run "${prefix}milestone.py" one-primitive 6 4 "$scratch" --passing "${result}oneprimitive6.json" --workers "$small" $opt | compare oneprimitive6_four
  run "${prefix}milestone.py" one-primitive 6 3 "$scratch" --passing "${result}oneprimitive6_four.json" --central 2 --sectors --chunk 1 --workers "$small" $opt | compare oneprimitive6_final
  if [[ -f "${result}oneprimitive7.json" ]];then
    run "${prefix}milestone.py" one-primitive 7 2 "$scratch" --workers "$workers" $opt | compare oneprimitive7
  fi
  if [[ -f "${result}root_profiles.json" ]];then
    run "${prefix}root_profiles.py" "${result}nine_prefixes.json" "$scratch" --depth 3 $opt | compare root_profiles
  fi
  for n in 4 5;do
    prior="${result}tail$n.json"
    for c in 0 2 3;do
      name="tail${n}_four$c"; [[ -f "${result}$name.json" ]] || break
      run "${prefix}milestone.py" axis-tail "$n" 4 "$scratch" --passing "$prior" --central "$c" --sectors --chunk 1 --workers "$small" $opt | compare "$name"
      prior="${result}$name.json"
    done
  done
  for k in 3 4 5 6;do
    if [[ -f "${result}nine_gaps$k.json" ]];then
      gap_opt=$opt
      if (( k>=5 )) && [[ -z "$opt" ]];then gap_opt=--native;fi
      run "${prefix}nine_gaps.py" "${result}nine_mod4.json" "$scratch" "$k" --workers "$small" $gap_opt | compare "nine_gaps$k"
    fi
  done
done
run "${prefix}central_cert.py" certificates/round23_ac_disproof_central_branch.json "$scratch" | compare central_branch
if [[ -f "${result}nine_four.json" ]];then
  for how in primary independent; do
    run "${prefix}lifts.py" certificates/round23_ac_disproof_four_domain.txt "$scratch" 4 --sectors --accept-witnesses --workers 1 --mode "$how" | compare nine_four
  done
fi
if [[ -f "${result}nine_gaps6_checked.json" ]];then
  for opt in --native --independent;do
    run "${prefix}nine_gaps.py" certificates/round23_ac_disproof_gaps6_checked_domain.txt "$scratch" 6 "$opt" --workers "$small" | compare nine_gaps6_checked
  done
fi
if [[ -f "${result}gap_voltage.json" ]];then
  for opt in '' --independent;do
    run "${prefix}gap_voltage.py" certificates/round23_ac_disproof_gap_voltage_domain.txt "$scratch" $opt | compare gap_voltage
  done
fi
run "${prefix}receipt.py" | compare incidence
run "${prefix}summary_check.py"
