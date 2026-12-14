#!/bin/bash
# Round 41, track exact (research/round-41-exact.md): assemble results/round41_exact_runs.txt, results/round41_exact_cert.txt.gz and
# results/round41_exact_mincap.txt from the outputs of the steps of experiments/round41_exact_runs.sh.
# usage: WD=workdir U=dir_of_round39_signatures bash experiments/round41_exact_collect.sh   (WD as for round41_exact_runs.sh; also needs
# ex3.in, ex3b.in (the excess-3 example at caps 19 and 18), mincheck_e562.txt (output of: round41_exact_dr.py mincheck mc_e562b32.out),
# b27check.txt (step b27check) and the runs/ files of step b27)
E=$(cd "$(dirname "$0")" && pwd); R=$(dirname "$E")/results
cd "${WD:-.}"
U=${U:-.}
{
echo "# Round 41, track exact: run summaries (research/round-41-exact.md).  Reproduction: experiments/round41_exact_runs.sh STEP."
echo "# source md5: $(md5sum $E/round41_exact_open.cpp | cut -c1-32) experiments/round41_exact_open.cpp; $(md5sum $E/round40_exact_open.cpp | cut -c1-32) experiments/round40_exact_open.cpp; $(md5sum $E/round41_exact_dr.py | cut -c1-32) experiments/round41_exact_dr.py"
echo
echo "## Part 1. Input signatures (Round 39 undirected runs; md5 must equal results/round39_undirected_runs.txt)"
(cd $U && md5sum f3x.sig sig_v20b_b25_L26_u.txt sig_v20b_b26_L26_u.txt sig_v22_b24_L28_u.txt sig_e562_b32_L32_u.txt)
echo
echo "## Part 2. Validation of the DR enumeration against Theorem 3 balls (round41_exact_dr.py validate on open41 --ballwords)"
for t in val_f3a val_v20a val_syn1 val_syn2 val_brick1 val_brick2 val_nontriv; do echo "$t ($(wc -l < $t.in) lines, input md5 $(md5sum < $t.in | cut -c1-32)): $(python3 $E/round41_exact_dr.py validate $t.balls | tail -1)"; done
echo "# planted brick partners (val_brick1, val_brick2): found in the ball and by the brick enumeration:"
python3 - "$E" << 'PYEOF'
import sys
sys.path.insert(0, sys.argv[1])
from round41_exact_dr import Rel, canon, read_balls
for t in ('val_brick1', 'val_brick2'):
    exp = {}
    for ln in open(t + '.in'):
        f = ln.split(); exp[(f[0], f[1])] = f[6]
    ok = bad = 0
    for W, s, cap, lmax, full, nb, words in read_balls(t + '.balls'):
        R = Rel(W); A = {canon(w) for w in words if R.is_dehn_reduced(w)}
        u, shapes, nM = R.DR(s, lmax); v = exp[(W, s)]
        if v in A and v in shapes and 'brick' in shapes[v]: ok += 1
        else: bad += 1
    print('#  %s: %d found, %d failures' % (t, ok, bad))
PYEOF
echo
echo "## Part 3. DR certificates of the closures (round41_exact_dr.py certify) and closure component sizes (round41_exact_sizecmp.py)"
for spec in "f3 f3x.sig" "v20b25 sig_v20b_b25_L26_u.txt" "v20b26 sig_v20b_b26_L26_u.txt" "v22 sig_v22_b24_L28_u.txt" "e562b32 sig_e562_b32_L32_u.txt" "v20b27s b27_sample.sig"; do
  set -- $spec; [ -f cert_$1.out ] || continue
  echo "-- $1: $(tail -1 cert_$1.out)"; echo "   $(python3 $E/round41_exact_sizecmp.py $( [ -f "$2" ] && echo "$2" || echo "$U/$2" ) cert_$1.out)"; done
echo
echo "## Part 4. Full Dehn-reduced partner sets (round41_exact_drfull.py) and least caps (open41 --mincap; round41_exact_dr.py mincheck)"
for t in f3 v20b25 e562b32 val; do echo "-- $t: $(tail -1 drfull_$t.txt)"; echo -n "   observed excess: "; grep -o "excess [0-9]*" mc_$t.out | sort | uniq -c | tr '\n' ' '; echo; done
echo "-- mincheck (independent Python, forward moves), F3 + V20b bwl 25: $(python3 $E/round41_exact_dr.py mincheck mc_real.out | tail -1)"
echo "-- mincheck, E562 bwl 32 (saved output of: round41_exact_dr.py mincheck mc_e562b32.out): $(tail -1 mincheck_e562.txt)"
echo "-- counterexample to excess 0: open41 --ballwords at caps 18 and 19:"
cat ex3b.in ex3.in | ./open41 --ballwords /dev/stdin
echo
echo "## Part 5. V20b bwl 27 L 27 undirected closure (experiments/round41_exact_runs.sh b27): did NOT complete"
echo "# command (open40 = experiments/round40_exact_open.cpp, via experiments/round39_undirected_run.sh):"; grep -v "^EXIT" runs/b27.nohup | sed 's/^/#   /'
echo "# wall clock (UTC): $(tr '\n' ' ' < runs/b27.time)(about 87 minutes); exit status 134 = abort (the EXIT line at the end of stdout below)"
echo "# stdout as written before the abort (the summary lines were still buffered and are lost):"; sed 's/^/#   /' runs/run_v20b_b27_L27_u.txt
echo "# last lines of stderr:"; tail -4 runs/run_v20b_b27_L27_u.err | sed 's/^/#   /'
echo "# files written before the abort (kept in scratch only, 521 MB / 45 MB): $(md5sum runs/sig_v20b_b27_L27_u.txt) ; $(md5sum runs/cls_v20b_b27_L27_u.txt)"
echo "# streaming check (experiments/round41_exact_sigcheck.py SIG27 SIG26):"; cat b27check.txt
} > $R/round41_exact_runs.txt 2>&1
cat cert_f3.out cert_v20b25.out cert_v20b26.out cert_v22.out $( [ -f cert_e562b32.out ] && echo cert_e562b32.out ) $( [ -f cert_v20b27s.out ] && echo cert_v20b27s.out ) | gzip -9 > $R/round41_exact_cert.txt.gz
{ echo "# Round 41, track exact: open41 --mincap lines (closure pairs with two Dehn-reduced partners: F3 bwl 21, V20b bwl 25; synthetic validation pairs) and the independent Python check"
  echo "## F3 bwl 21"; cat mc_f3.out; echo "## V20b bwl 25"; cat mc_v20b25.out; echo "## E562 bwl 32 (pairs with |DR| >= 2)"; cat mc_e562b32.out; echo "## synthetic and validation pairs"; cat mc_val.out
  echo "## mincheck (closure pairs)"; python3 $E/round41_exact_dr.py mincheck mc_real.out; echo "## mincheck (E562 bwl 32)"; cat mincheck_e562.txt; } > $R/round41_exact_mincap.txt
