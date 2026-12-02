#!/usr/bin/env bash
set -euo pipefail
stage=${1:-core}
scratch=${2:-../work/round23-replay}
workers=${3:-12}
if ((workers < 1 || workers > 30)); then exit 2; fi
mkdir -p "$scratch"
scratch=$(cd "$scratch" && pwd)
py=${PYTHON:-python3}
tools=experiments/round23_ac_proof_
receipts=results/round23_ac_proof_
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export OMP_NUM_THREADS="$workers" PYTHONDONTWRITEBYTECODE=1
run() { python3 experiments/round21_memory_guard.py 64 "$@"; }
compare() {
  "$py" - "$scratch/$1.json" "$receipts$1.json" <<'PY'
import json,sys
with open(sys.argv[1]) as f, open(sys.argv[2]) as g:
    assert json.load(f)==json.load(g),sys.argv[2]
PY
}
receipt() { local name=$1; shift; run "$@" > "$scratch/$name.json"; compare "$name"; }
script() { local name=$1; shift; receipt "$name" "$py" -B "$tools$name.py" "$@"; }
build() { local name=$1; run g++ -std=c++17 -O3 -fopenmp "$tools$name.cpp" -o "$scratch/$name"; }
case "$stage" in
 branch)
   for name in long short verify_branch; do script "$name"; done
   ;;
 core)
   run bash "${tools}replay22.sh" > "$scratch/round22.sha256"
   sha256sum -c "$scratch/round22.sha256"
   "$py" - "$scratch/round22.sha256" "${receipts}replay22.json" <<'PYREPLAY'
import json,sys
from pathlib import Path
pairs = (line.split() for line in Path(sys.argv[1]).read_text().splitlines())
digests = {name: sha for sha, name in pairs}
receipt = json.loads(Path(sys.argv[2]).read_text())
assert receipt["sha256"] == digests and receipt["byte_identical"] == len(digests)
PYREPLAY
   for name in long short verify_branch; do script "$name"; done
   script wings 8
   build box; build verify_fox; build verify_double
   receipt box20 "$scratch/box" 20
   receipt verify_fox "$scratch/verify_fox" 20
   receipt verify_double "$scratch/verify_double" 20
   for name in finite verify_finite exact verify_exact power torsion monomial verify_power axis verify_axis; do script "$name"; done
   ;;
 families)
   export OMP_NUM_THREADS=1
   for name in skeleton verify_skeleton periods verify_periods flow square; do build "$name"; done
   for name in skeleton verify_skeleton periods verify_periods square; do run "$scratch/$name" --control; done
   for name in periods verify_periods; do
     run "$scratch/$name" --compressed > "$scratch/compressed_$name.json"
   done
   cmp "$scratch/compressed_periods.json" "$scratch/compressed_verify_periods.json"
   for size in two three four; do
     receipt "${size}_primary" "$py" -B "${tools}families.py" "$size" "$scratch/skeleton" "$scratch/families" "$workers"
     receipt "${size}_independent" "$py" -B "${tools}families.py" "$size" "$scratch/verify_skeleton" "$scratch/families" "$workers" --independent
   done
   script projection "$scratch/flow"
   script verify_projection "$scratch/verify_skeleton"
   for name in residual verify_residual square_donor verify_donor verify_square; do script "$name"; done
   script controls "$scratch/flow" "$scratch/verify_skeleton"
   receipt six_stages "$py" -B "${tools}six.py" "$scratch/skeleton" "$scratch/verify_skeleton" "$scratch/flow" "$scratch/six" "$workers"
   "$py" - "$scratch/six/primary/2" "${receipts}six_primary.json" <<'PYSIX'
import json,sys
from pathlib import Path
sys.path.insert(0,"experiments")
from round23_ac_proof_families import cases,summarize
folder=Path(sys.argv[1])
rows=[json.loads((folder/f"{s}_{z}_{o}.json").read_text()) for s,z,o in cases(6,2)]
assert summarize(rows)==json.loads(Path(sys.argv[2]).read_text())["base"]
PYSIX
   ;;
 six)
   export OMP_NUM_THREADS=1
   for name in skeleton verify_skeleton flow square mixed; do build "$name"; done
   script low "$scratch/skeleton" "$scratch/verify_skeleton" "$scratch/flow" "$scratch/low" "$workers"
   script images "$scratch/square" "$scratch/mixed" "$scratch/images" "$workers"
   for name in verify_phases periodic verify_periodic; do script "$name"; done
   ;;
 radius)
   build periods; build verify_periods
   receipt radius "$py" -B "${tools}radius.py" "$scratch/periods" "$scratch/verify_periods" "$scratch/radii" "$workers" 10 12 13 14
   receipt radius15 "$py" -B "${tools}radius.py" "$scratch/periods" "$scratch/verify_periods" "$scratch/radii" "$workers" 15
   ;;
 lengths)
   export OMP_NUM_THREADS="$workers"
   for name in cyclic cyclic_cover; do build "$name"; run "$scratch/$name" --control; done
   for n in $(seq 8 2 34); do
     if ((n<=24)); then run "$scratch/cyclic" "$n" "$scratch/literal-$n.words" > "$scratch/literal-$n.json"; fi
     run "$scratch/cyclic_cover" "$n" "$scratch/cover-$n.words" > "$scratch/cover-$n.json"
   done
   "$py" - "$scratch" "$receipts" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1]);wanted=json.load(open(sys.argv[2]+'lengths.json'))
for key in wanted:
    for r in wanted[key]:
        assert json.loads((p/f"{key}-{r['length']}.json").read_text())==r
PY
   ;;
 eight)
   export OMP_NUM_THREADS=1
   for name in skeleton verify_skeleton flow; do build "$name"; done
   for who in primary independent; do
     opts=();name=skeleton
     if [[ $who == independent ]]; then opts=(--independent);name=verify_skeleton;fi
     for mode in three four; do
       receipt "eight_${mode}_$who" "$py" -B "${tools}eight.py" "$scratch/$name" "$scratch/flow" "$scratch/eight-$who" "$workers" --mode "$mode" "${opts[@]}"
     done
     receipt "eight_refine_$who" "$py" -B "${tools}eight_refine.py" "$scratch/$name" "$scratch/eight_four_$who.json" "$scratch/eight-refine-$who" "$workers" "${opts[@]}"
     receipt "eight_$who" "$py" -B "${tools}eight.py" "$scratch/$name" "$scratch/flow" "$scratch/eight-$who" "$workers" "${opts[@]}"
   done
   ;;
 gaps)
   export OMP_NUM_THREADS=1
   for name in skeleton verify_skeleton; do build "$name"; done
   for who in primary independent; do
     opts=();name=skeleton
     if [[ $who == independent ]];then opts=(--independent);name=verify_skeleton;fi
     receipt "odd_$who" "$py" -B "${tools}odd.py" "$scratch/$name" "$scratch/odd-$who" "$workers" "${opts[@]}"
     receipt "gap_$who" "$py" -B "${tools}gap.py" "$scratch/$name" "$scratch/gaps-$who" "$workers" "${opts[@]}"
     receipt "gap_large_$who" "$py" -B "${tools}gap.py" "$scratch/$name" "$scratch/gaps-$who" "$workers" --large "${opts[@]}"
     receipt "gap_charge_$who" "$py" -B "${tools}gap_charge.py" "$scratch/$name"
   done
   script gap_summary
   ;;
 *) echo "Choose branch, core, families, six, radius, lengths, eight or gaps." >&2;exit 2;;
esac
