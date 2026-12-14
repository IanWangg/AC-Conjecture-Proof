#!/bin/bash
# Round 36, track fthree: run every independent check of the track's certificates (from the repository root).
#   nice -n 10 bash -c 'ulimit -S -v 3000000; bash experiments/round36_fthree_checkall.sh' > results/round36_fthree_checks.txt 2>&1
# Needs: python3, GAP 4.12 (gap on PATH); Lean (elan) for the last step.  The GAP part takes a few minutes (1,361 certificates + controls).
set -u
cd "$(dirname "$0")/.."
C=certificates
echo "# Round 36, track fthree: independent checks (experiments/round36_fthree_checkall.sh), $(date -u +%F)"
echo
echo "## 1. Case questions: every FAMOPEN line asks u ~ v^{+-1} in G_W with u = tau(s1), tau in Stab(W) (round36_fthree_taucheck.py)"
echo "# Round 36 runs (F3 run Z, F3 L 28, F3 bwl 20, V20c, E(5)-E(7), F3 with re-entry, F3 bwl 21):"
python3 experiments/round36_fthree_taucheck.py results/round36_fthree_runs.txt
echo "# Round 35 FAMOPEN lines (F3 + V22, V20a, V20b, U18a):"
python3 experiments/round36_fthree_taucheck.py results/round35_closure_famsep.txt
echo
echo "## 1b. Coverage: every FAMOPEN question is answered by a CASE line carrying a SEP/SL2SEP certificate (round36_fthree_coverage.py)"
echo "# Round 36 runs:"
python3 experiments/round36_fthree_coverage.py results/round36_fthree_runs.txt -- $C/round36_fthree_{f3,f3b20,f3re,f3b21,v20c}_famsep.txt
echo "# Round 35 FAMOPEN lines:"
python3 experiments/round36_fthree_coverage.py results/round35_closure_famsep.txt -- $C/round36_fthree_{f3,r35}_famsep.txt
echo
echo "## 2. Permutation certificates (cycle types differ), Round 31 checker (independent code, written in Round 31)"
for f in f3 f3b20 f3re f3b21 r35 v20c; do
  echo "# $C/round36_fthree_${f}_permsep.txt"
  python3 experiments/round31_bridge2_check.py sep $C/round36_fthree_${f}_permsep.txt | tail -n 1
done
echo "# $C/round36_fthree_recpair_base.txt (base cases of the residue-class certificates)"
python3 experiments/round31_bridge2_check.py sep $C/round36_fthree_recpair_base.txt | tail -n 1
echo
echo "## 3. All certificates (perm and cover), GAP checker round36_fthree_covercheck.g, MODE quotient"
echo "#    (cover lines: H = Stab(1), H^ab by GAP's MaximalAbelianQuotient; and conjugacy test in the finite quotient G/core(H_1))"
for f in f3 f3b20 f3re f3b21 r35 v20c; do
  echo "# $C/round36_fthree_${f}_famsep.txt"
  gap -q -o 2g -c "CERTFILE := \"$C/round36_fthree_${f}_famsep.txt\"; MODE := \"quotient\";" experiments/round36_fthree_covercheck.g < /dev/null 2>&1 \
    | grep -E '^[a-z0-9_]+: |^   finite quotient|^covercheck'
done
echo "# results/round36_fthree_fam2.txt (second recurring relator family, k = 1..12; evidence only)"
gap -q -o 2g -c "CERTFILE := \"results/round36_fthree_fam2.txt\";" experiments/round36_fthree_covercheck.g < /dev/null 2>&1 | grep -E '^covercheck'
echo
echo "## 4. Structure of the quotients separating the resistant F3 cases 10 (= 15) and 8 (round36_fthree_q2struct.g)"
gap -q -o 2g experiments/round36_fthree_q2struct.g < /dev/null 2>&1
echo
echo "## 4b. Structural second certificates: exact SL(2,p) traces (Round 32 checker) and the binary icosahedral representation"
python3 experiments/round32_conj_sl2check.py $C/round36_fthree_sl2sep.txt | tail -n 1
echo "# all 733 cases of the first five files (second certificate type, p <= 61 and two at p = 79; 726 have one):"
python3 experiments/round32_conj_sl2check.py $C/round36_fthree_all_sl2sep.txt | tail -n 1
echo "# the 628 bwl 21 cases (613 have one; for f3b21_383 it is the only certificate: no transitive action of degree <= 10 separates it):"
python3 experiments/round32_conj_sl2check.py $C/round36_fthree_f3b21_sl2sep.txt | tail -n 1
python3 experiments/round36_fthree_exact2I.py
echo
echo "## 5. Positive controls: true conjugates r u^{+-1} r^-1 (with inserted relator conjugates) must give NOSEP"
TMP=$(mktemp -d)
for f in f3 f3b20 f3re f3b21; do
  python3 - "$C/round36_fthree_${f}_famsep.txt" "$TMP/${f}_cases.g" << 'EOF'
import sys
cases = [l.split()[1:] for l in open(sys.argv[1]) if l.startswith('CASE ')]
open(sys.argv[2], 'w').write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % tuple(c) for c in cases) + '\n];;\n')
EOF
  # representations: exactly those named in the certificates (one per case), so the control uses the separating rep itself
  python3 - "$C/round36_fthree_${f}_famsep.txt" "$TMP/${f}.lis" << 'EOF'
import sys
W = {}; out = []
for l in open(sys.argv[1]):
    p = l.split()
    if p and p[0] == 'CASE': W[p[1]] = p[2]
    if p and p[0] == 'SEP' and len(p) > 5 and p[1] in W:
        n = int(p[3]); out.append('%s %d %s\n' % (W[p[1]], n, ' '.join(p[5:5 + 2 * n])))
open(sys.argv[2], 'w').write(''.join(out))
EOF
  python3 experiments/round36_fthree_calib.py "$TMP/${f}_cases.g" "$TMP/${f}_calib.g" 3 36 > /dev/null
  echo "# $f: results on the controls (expected: all NOSEP):"
  python3 experiments/round36_fthree_coversep.py "$TMP/${f}_calib.g" "$TMP/${f}.lis" 2,3 | awk '{print $1}' | sort | uniq -c
done
rm -rf "$TMP"
echo
echo "## 6. Recurring pair: residue-class certificates and Lemma R (numeric, independent of Lean)"
python3 experiments/round36_fthree_recpair.py check $C/round36_fthree_recpair.txt 400
python3 experiments/round36_fthree_recpair.py lemmaR 300
echo "# cases of all certificate files closed for every k by the uniform Lean lemmas (Lemma R / R')"
python3 experiments/round36_fthree_recpair.py uniform $C/round36_fthree_*famsep.txt
echo
echo "## 7. Hub partner tests left open by the program (HUBOPEN): each covered by a Lean theorem (round36_fthree_hubcheck.py)"
python3 experiments/round36_fthree_hubcheck.py results/round36_fthree_runs.txt | tail -n 1
echo
echo "## 8. Lean (no sorry, no native_decide)"
if command -v lake > /dev/null 2>&1 || [ -x "$HOME/.elan/bin/lake" ]; then
  export PATH=$HOME/.elan/bin:$PATH
  # Lean needs more virtual memory than the 3 GB limit used for the other jobs (raise a soft limit if one is set)
  (ulimit -S -v unlimited 2>/dev/null; cd lean && lake env lean ACResearch/Round36/FThreeHub.lean 2>&1; lake env lean ACResearch/Round36/FThreeRecPair.lean 2>&1)
  grep -c 'sorry\|native_decide' lean/ACResearch/Round36/FThreeHub.lean lean/ACResearch/Round36/FThreeRecPair.lean | sed 's/^/# lines mentioning sorry|native_decide (docstrings only): /'
else
  echo "lake not found"
fi
