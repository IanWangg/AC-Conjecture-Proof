#!/bin/bash
# Round 46, track exact: build open43 with a separate ball budget for the --capcls re-explorations (--capbudget N; default: the BFS
# budget), so that a checkpoint written with --budget 20000 can be resumed and its listed classes re-explored with larger balls.
# The patch touches three lines of experiments/round43_exact_open.cpp (option parsing, the extracap ffam call); the checkpoint option
# signature is unchanged (--capbudget is not part of it).  Usage: bash experiments/round46_exact_capbudget.sh OUTBINARY
set -e
E=$(cd "$(dirname "$0")" && pwd)
OUT=${1:?output binary}
T=$(mktemp -d)
sed -e 's|^  size_t BUDGET2 = 0;   // Round 37 diagnostic|  size_t CAPBUDGET = 0;   // Round 46: --capbudget N = ball budget of the --capcls re-explorations (0: the BFS budget)\n  size_t BUDGET2 = 0;   // Round 37 diagnostic|' \
    -e 's|^    else if (a == "--budget") BUDGET = stoull(nx());|    else if (a == "--budget") BUDGET = stoull(nx());\n    else if (a == "--capbudget") CAPBUDGET = stoull(nx());|' \
    -e 's|vector<W> f2 = ffam(K.w, nd.s, max(capc, L), BUDGET); bfull = f2.size() >= BUDGET;|size_t CB = CAPBUDGET ? CAPBUDGET : BUDGET; vector<W> f2 = ffam(K.w, nd.s, max(capc, L), CB); bfull = f2.size() >= CB;|' \
    "$E/round43_exact_open.cpp" > "$T/open46.cpp"
test "$(grep -c 'CAPBUDGET' "$T/open46.cpp")" -eq 3 || { echo "patch failed"; exit 1; }
g++ -O2 -march=native -std=c++17 -o "$OUT" "$T/open46.cpp"
rm -rf "$T"
