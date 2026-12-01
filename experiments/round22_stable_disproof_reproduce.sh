#!/usr/bin/env bash
# Run from the repository root. Each heavy native or Python job has an RSS guard.
set -euo pipefail
stage=${1:-all}
scratch=${2:-"$HOME/r22-stable-disproof/work/replay"}
mkdir -p "$scratch/bin"
work=$(realpath "$scratch")
bin="$work/bin"
prefix=experiments/round22_stable_disproof_
result=results/round22_stable_disproof_
workers=${AC_WORKERS:-4}
if ! [[ "$workers" =~ ^[1-6]$ ]]; then echo 'AC_WORKERS must be between 1 and 6' >&2; exit 2; fi
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
guard() { /usr/bin/time -f '%e %M' python3 experiments/round21_memory_guard.py "$@"; }
build() {
    c++ -O3 -std=c++17 "experiments/$1.cpp" -o "$bin/$2"
}
native() { build "round22_stable_disproof_$1" "$2"; }
py() { python3 -B "${prefix}$1.py" "${@:2}"; }
baseline() {
    build round21_stable_disproof_nested_blocks nested
    for deg in 3 8; do
        guard 32 "$bin/nested" "$deg" >"$work/d$deg.json" 2>"$work/d$deg.log"
        c++ -O3 -std=c++17 -DAC_CUT_DEGREE="$deg" "${prefix}check_baseline.cpp" -o "$bin/check-baseline-$deg"
        guard 24 "$bin/check-baseline-$deg" >"$work/indbase$deg.json" 2>"$work/indbase$deg.log"
    done
    guard 2 python3 -B experiments/round21_stable_disproof_nested_language.py >"$work/language.json"
    py receipts baseline "$work"
    py words >"${result}words.json"
}
local_stage() {
    native quotient quotient
    native check_local checklocal
    native direct_caps direct
    native check_caps checkcaps
    if [[ ! -f "$work/local.json" ]]; then
        guard 4 python3 -B "${prefix}local.py" >"$work/local.tmp" 2>"$work/local.log"
        mv "$work/local.tmp" "$work/local.json"
    fi
    if [[ ! -f "$work/norm.json" ]]; then
        guard 4 python3 -B "${prefix}normalize.py" "$work/local.json" >"$work/norm.tmp" 2>"$work/norm.log"
        mv "$work/norm.tmp" "$work/norm.json"
    fi
    py local_receipt prepare "$work"
    guard 5 "$bin/checklocal" "$work/relations" >"$work/checklocal.json" 2>"$work/checklocal.log"
    guard 4 "$bin/quotient" <"$work/relations" >"$work/remaining" 2>"$work/quotient.log"
    guard 4 "$bin/checkcaps" generic <"$work/relations" >"$work/checkgeneric.json" 2>"$work/checkgeneric.err"
    # This program emits uncovered input lines on stderr. Remove the guard/time footer.
    sed -E '/^Job [0-9]+ sampled peak RSS/d; /^[0-9.]+ [0-9]+$/d' "$work/checkgeneric.err" >"$work/checkgeneric.left"
    cmp "$work/remaining" "$work/checkgeneric.left"
    gzip -dc certificates/round22_stable_disproof_width5_templates.txt.gz | cmp - "$work/remaining"
    for collar in 0 1; do
        guard 4 python3 -B "${prefix}caps.py" "$work/remaining" "$collar" >"$work/cap$collar"
        guard 4 "$bin/quotient" "$collar" <"$work/cap$collar" >"$work/cap$collar.left" 2>"$work/cap$collar.log"
        guard 5 "$bin/direct" "$collar" >"$work/dcap$collar" 2>"$work/dcap$collar.log"
        guard 4 "$bin/quotient" "$collar" <"$work/dcap$collar" >"$work/dcap$collar.left" 2>"$work/dcap$collar.verify"
        guard 4 "$bin/checkcaps" "$collar" <"$work/dcap$collar" >"$work/checkcap$collar.json" 2>"$work/checkcap$collar.log"
    done
    py local_receipt collect "$work" >"${result}local.json"
}
two() {
    native bridge bridge
    native audit_cut audit
    # Use the published gap for like-for-like boundary counts when a receipt is installed.
    py bridges "$bin/bridge" "$work/bridges" --workers "$workers" --gib 12 --cap 150000000 \
        --reference "${result}two_padding.json"
    py bridges "$bin/bridge" "$work/bridges" --workers "$workers" --gib 12 --cap 150000000 --gap 3
    py bridges "$bin/audit" "$work/bridgeaudit" --workers "$workers" --gib 16 --cap 150000000 --audit "$work/bridges"
    py receipts two "$work"
}
one() {
    export AC_INTERVAL_WIDTH=$1
    local d="$work/width$1" label=nine
    if [[ $1 == 10 ]]; then label=ten; fi
    mkdir -p "$d"
    native matrix matrix
    native rules rules
    native check_nine check-nine
    native specialize spec
    native check_queries checkqueries
    native outside outside
    native check_outside outaudit
    py shards "$bin/matrix" "$d/raw" --workers "$workers"
    if [[ $1 == 9 ]]; then
        py reduce_shards "$bin/rules" "$d/raw" "$d/rules" --workers "$workers"
    else
        py chunk_rules "$bin/rules" "$d/raw" "$d/rules" --workers "$workers"
    fi
    py shards "$bin/matrix" "$d/systems" --lift "$d/rules" --workers "$workers"
    py audit_shards "$bin/check-nine" "$d/raw" "$d/rules" "$d/systems" "$d/audit" --gib 12 --workers "$workers"
    guard 4 sort --parallel=1 -S 1G -u "$d/systems/"*.txt >"$d/systems-all.txt"
    guard 8 "$bin/spec" <"$d/systems-all.txt" >"$d/spec-all.txt" 2>"$d/spec-all.log"
    guard 8 python3 -B "${prefix}queries.py" "$d/spec-all.txt" "$d/queries" >"$d/queries.json"
    guard 8 "$bin/checkqueries" "$d/checkqueries" <"$d/systems-all.txt" >"$d/checkqueries.json" 2>"$d/checkqueries.log"
    for side in ak basis; do
        local a=x b=y
        if [[ $side == ak ]]; then a=xxxYYYY; b=xyxYXY; fi
        cmp "$d/queries-$side.txt" "$d/checkqueries-$side.txt"
        for group in free d10; do
            guard 8 "$bin/outside" "$group" "$a" "$b" "$d/queries-$side.txt" >"$d/out-$side-$group.json" 2>"$d/out-$side-$group.log"
        done
        guard 8 "$bin/outaudit" "$a" "$b" "$d/queries-$side.txt" >"$d/ind-$side.json" 2>"$d/ind-$side.log"
    done
    gzip -dc "certificates/round22_stable_disproof_width${1}_ak_queries.txt.gz" | cmp - "$d/queries-ak.txt"
    py receipts "$label" "$d"
    unset AC_INTERVAL_WIDTH
}
skeletons() {
    local maximum=${AC_MAX_NIELSEN:-10}
    native skeletons skeletons
    native skeleton_lift sklift
    native check_skeleton skaudit
    guard 4 "$bin/sklift" --control >"$work/skcontrol.json" 2>"$work/skcontrol.log"
    guard 4 "$bin/skaudit" --control >"$work/skindcontrol.json" 2>"$work/skindcontrol.log"
    for ((n=0;n<=maximum;n++)); do
        guard 8 "$bin/skeletons" "$n" emit >"$work/all$n.txt" 2>"$work/all$n.log"
        guard 4 python3 -B "${prefix}class_filter.py" <"$work/all$n.txt" >"$work/cl$n.txt" 2>"$work/cl$n.log"
        guard 8 python3 -B "${prefix}check_skeletons.py" "$n" "$work/all$n.txt" "$work/cl$n.txt" >"$work/indsk$n.json" 2>"$work/indsk$n.log"
        py skeleton_batch "$work/cl$n.txt" "$work/ns$n" "$bin/sklift" "$n" --workers "$workers" --cap 3000000
        py skeleton_batch "$work/cl$n.txt" "$work/ns${n}audit" "$bin/skaudit" "$n" --audit "$work/ns$n" --workers "$workers" --cap 3000000
    done
    py skeleton_receipt "$work" "$maximum" >"${result}nielsen.json"
}
eleven() {
    native skeletons skeletons
    native skeleton_lift sklift
    native check_skeleton skaudit
    if [[ ! -f "$work/indsk11.json" ]]; then
        guard 12 "$bin/skeletons" 11 emit >"$work/all11.txt" 2>"$work/all11.log"
        guard 6 python3 -B "${prefix}class_filter.py" <"$work/all11.txt" >"$work/cl11.txt" 2>"$work/cl11.log"
        guard 14 python3 -B "${prefix}check_skeletons.py" 11 "$work/all11.txt" "$work/cl11.txt" >"$work/indsk11.tmp" 2>"$work/indsk11.log"
        mv "$work/indsk11.tmp" "$work/indsk11.json"
    fi
    local group_workers=${AC_GROUP_WORKERS:-$workers}
    if ! [[ "$group_workers" =~ ^([1-9]|1[0-9]|20)$ ]]; then echo 'AC_GROUP_WORKERS must be between 1 and 20' >&2; exit 2; fi
    py grouped "$work/cl11.txt" "$work/group11" "$bin/sklift" "$bin/skaudit" --workers "$group_workers" --cap 3000000
    guard 4 python3 -B "${prefix}grouped_receipt.py" "$work" >"${result}nielsen11.json"
}
conjugations() {
    guard 4 python3 -B "${prefix}conjugations.py" >"$work/conjprimary.json" 2>"$work/conjprimary.log"
    guard 4 python3 -B "${prefix}check_conjugations.py" "$work/conjprimary.json" >"$work/conjaudit.json" 2>"$work/conjaudit.log"
    py receipts conjugations "$work"
}
four() {
    native completion completion
    guard 6 python3 -B "${prefix}four_schedules.py" "$bin/completion" >"$work/four-schedules.json" 2>"$work/four-schedules.log"
    guard 6 python3 -B "${prefix}check_four.py" "$work/four-schedules.json" >"$work/four-checked.json" 2>"$work/four-checked.log"
    py receipts four "$work"
}
controls() {
    build round06_stable_proof_strict_verify strict
    native outside outside
    native check_outside outaudit
    native check_caps checkcaps
    native quotient quotient
    native matrix matrix
    native check_nine check-nine
    native bridge bridge
    native audit_cut audit
    guard 4 python3 -B "${prefix}controls.py" "$bin" >"${result}controls.json"
}
case "$stage" in
    remaining) py receipts remaining "$work";;
    local) local_stage;;
    baseline|two|controls|conjugations|skeletons|eleven|four) "$stage";;
    nine) one 9;;
    ten) one 10;;
    all) baseline; conjugations; four; local_stage; two; one 9; one 10; skeletons; eleven; controls; py receipts remaining "$work";;
    *) echo 'Choose all, baseline, local, two, nine, ten, skeletons, eleven, conjugations, four, remaining or controls.' >&2; exit 2;;
esac
