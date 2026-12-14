#!/usr/bin/env python3
"""Round 37, track exact: collect the states that round37_exact_coverage.py reports as missing from a closure, with frames, as
start states (--nodes file) for a follow-up closure run (research/round-37-exact.md §2.3).
For every NODE line with "not in the closure: k" (k > 0) the node is reprocessed (same command as in round37_exact_coverage.py) and
every child state (class, double coset) absent from the closure signature is written as "W,s,a,b,c,d" (s = a word of its component,
frame = its D-coset representative).
Usage: python3 round37_exact_coverage_new.py OPEN SIG REF L EXTRA BWL COVERAGE_OUTPUT > NODES
"""
import sys, subprocess, os, tempfile
OPEN, SIG, REF = sys.argv[1], sys.argv[2], sys.argv[3]
L, EXTRA, BWL = map(int, sys.argv[4:7]); covf = sys.argv[7]
known = set()
for l in open(SIG):
    if l.startswith('C '):
        f = l.split(); known.add((f[2], f[f.index('dcoset2') + 1]))
tmp = tempfile.mkdtemp(); sig = os.path.join(tmp, 'node.sig'); seen = set()
for l in open(covf):
    if not l.startswith('NODE ') or 'not in the closure: 0' in l: continue
    f = l.split(); W, s, frame = f[2], f[4], f[6].rstrip(':')
    subprocess.run([OPEN, '--ref', REF, '--wl', '99', '--bwl', str(BWL), '--L', str(L + EXTRA), '--budget', '3000000', '--budget2', '1',
                    '--depth', '2', '--node', f'{W},{s},{frame}', '--sig', sig], capture_output=True, text=True, timeout=1200)
    for t in (x.split() for x in open(sig) if x.startswith('C ')):
        k = (t[2], t[t.index('dcoset2') + 1])
        if k in known or k in seen: continue
        seen.add(k); print(f'{t[2]},{t[3]},{t[t.index("coset") + 1]}', flush=True)
