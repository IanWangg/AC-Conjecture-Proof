#!/usr/bin/env python3
"""Round 43 twfam: run R41's depth-2 layer separator (experiments/round41_twfam_kadj.g) on given members w of W_t,
trying to separate T from t^{+-1} in G_w = <x, y | w> by a finite permutation quotient.  Same as
round41_twfam_kadj_run.py, but GAP input files are named by index (long members overflow file-name limits).
Writes PERM lines (round36_coord_sepcheck.py format) to OUT.

usage: python3 experiments/round43_twfam_memsep.py SCRATCHDIR INPUT OUT [NI DEPTH MAXSUB DMAX TIMEOUT [PRIMES]]
  INPUT: lines "OPEN w T t"
"""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
scr, inp_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
NI, DEPTH, MAXSUB, DMAX, TO = (list(map(int, sys.argv[4:9])) + [6, 2, 30, 3000, 150][len(sys.argv[4:9]):])
PRIMES = sys.argv[9] if len(sys.argv) > 9 else '2,3,5,7'
rows = [l.split()[1:] for l in open(inp_file) if l.startswith('OPEN')]
if os.path.exists(out): os.remove(out)
for i, (W, u, t) in enumerate(rows):
    inp = os.path.join(scr, 'memsep_in_%d.g' % i)
    with open(inp, 'w') as f:
        f.write('WW := "%s";\nPAIRS := [["%s", "%s"]];\n' % (W, u, t))
        f.write('NI := %d; PL := [%s]; MAXSUB := %d; DMAX := %d; DEPTH := %d; OUT := "%s"; BUDGET := %d;\n'
                % (NI, PRIMES.replace(',', ', '), MAXSUB, DMAX, DEPTH, os.path.abspath(out), 1000 * (TO - 15)))
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g', inp, os.path.join(here, 'round41_twfam_kadj.g')],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=TO)
        tail = [l for l in r.stdout.splitlines() if l.startswith('DONE')]
        print(i, len(W), tail[-1] if tail else 'no DONE line', flush=True)
    except subprocess.TimeoutExpired:
        print(i, len(W), 'TIMEOUT', TO, flush=True)
n = sum(1 for l in open(out) if l.startswith('PERM')) if os.path.exists(out) else 0
print('PERM lines', n)
