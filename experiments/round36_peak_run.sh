#!/bin/bash
# Round 36, track peak: reproduce results/round36_peak_analysis.txt from the Round 35 grid signature files.
# Usage: SIGDIR=<dir with sig_e562_b*_L*.txt of round35_closure_open.cpp> bash experiments/round36_peak_run.sh
E=$(dirname "$0")
echo "# Round 36, track peak: analysis of the E562 grid signatures (Round 35, results/round35_closure_grid_e562.txt)"
echo "# generated $(date -u +%F' '%T) UTC"
for f in sig_e562_b22_L34 sig_e562_b24_L34 sig_e562_b26_L34 sig_e562_b28_L34 sig_e562_b30_L32 sig_hc_e562_c36; do
  echo; echo "== $f: frame rigidity re-check with own stabilisers (round36_peak_rigidity.py)"
  python3 $E/round36_peak_rigidity.py $SIGDIR/$f.txt | head -12
done
for f in sig_e562_b28_L34 sig_e562_b30_L32; do
  echo; echo "== $f: keys of torus components and of T(2,.) end states (round36_peak_keys.py, round36_peak_ekeys.py)"
  python3 $E/round36_peak_keys.py $SIGDIR/$f.txt
  python3 $E/round36_peak_ekeys.py $SIGDIR/$f.txt | grep -v "^[0-9]* (5\|^[0-9]* (7" ; python3 $E/round36_peak_ekeys.py $SIGDIR/$f.txt | tail -2
done
for f in sig_e562_b22_L34 sig_e562_b24_L34 sig_e562_b26_L34 sig_e562_b28_L34 sig_e562_b30_L32; do
  echo; echo "== $f: family graph with the torus skeleton as one vertex (round36_peak_famgraph.py)"
  python3 $E/round36_peak_famgraph.py $SIGDIR/$f.txt
done
for f in sig_e562_b26_L34 sig_e562_b28_L34; do
  echo; echo "== $f: crude incidence-graph test without identifying torus families (round36_peak_bott.py), for comparison"
  python3 $E/round36_peak_bott.py $SIGDIR/$f.txt wl lam | grep -v "worst\|    c0"
done
echo; echo "== lambda of skeleton states, bwl 30 L 32, and of the 99 Round 35 peak classes (round36_peak_lamskel.py)"
grep "min over" results/round35_closure_grid_e562.txt > /tmp/round36_peak_peaks.txt
python3 $E/round36_peak_lamskel.py $SIGDIR/sig_e562_b30_L32.txt /tmp/round36_peak_peaks.txt
