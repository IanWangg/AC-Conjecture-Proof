#!/usr/bin/env python3
"""Round 41 twfam: run the depth-2 layer separator (round41_twfam_kadj.g) on the 45 open (K_adj) pairs of
Round 40 (results/round40_twcase_kadj_open.txt), one GAP process per base relator W, with a per-W timeout.
Writes PERM lines (round36_coord_sepcheck.py format) to OUT and the remaining open pairs to OPENOUT.

usage: python3 experiments/round41_twfam_kadj_run.py SCRATCHDIR OUT OPENOUT [NI DEPTH MAXSUB DMAX TIMEOUT [PRIMES [INPUT]]]
  PRIMES comma-separated (default 2,3,5,7); INPUT a file of "OPEN W t' t" lines (default results/round40_twcase_kadj_open.txt)
"""
import os, subprocess, sys, collections
here = os.path.dirname(os.path.abspath(__file__))
repo = os.path.dirname(here)
scr, out, openout = sys.argv[1], sys.argv[2], sys.argv[3]
NI, DEPTH, MAXSUB, DMAX, TO = (list(map(int, sys.argv[4:9])) + [6, 2, 30, 3000, 150][len(sys.argv[4:9]):])
PRIMES = sys.argv[9] if len(sys.argv) > 9 else '2,3,5,7'
INPUT = sys.argv[10] if len(sys.argv) > 10 else os.path.join(repo, 'results', 'round40_twcase_kadj_open.txt')
pairs = collections.OrderedDict()
for l in open(INPUT):
    if l.startswith('OPEN'):
        _, W, u, t = l.split()
        pairs.setdefault(W, []).append((u, t))
if os.path.exists(out): os.remove(out)
for W, P in pairs.items():
    inp = os.path.join(scr, 'kadj_in_%s.g' % W)
    with open(inp, 'w') as f:
        f.write('WW := "%s";\nPAIRS := [%s];\n' % (W, ', '.join('["%s", "%s"]' % p for p in P)))
        f.write('NI := %d; PL := [%s]; MAXSUB := %d; DMAX := %d; DEPTH := %d; OUT := "%s"; BUDGET := %d;\n'
                % (NI, PRIMES.replace(',', ', '), MAXSUB, DMAX, DEPTH, os.path.abspath(out), 1000 * (TO - 15)))
    try:
        r = subprocess.run(['gap', '-q', '-o', '2g', inp, os.path.join(here, 'round41_twfam_kadj.g')],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=TO)
        tail = [l for l in r.stdout.splitlines() if l.startswith('DONE')]
        print(W, len(P), tail[-1] if tail else 'no DONE line', flush=True)
    except subprocess.TimeoutExpired:
        print(W, len(P), 'TIMEOUT', TO, flush=True)
sep = set()
if os.path.exists(out):
    for l in open(out):
        f = l.split()
        if f and f[0] == 'PERM': sep.add((f[2], f[3], f[4]))
with open(openout, 'w') as f:
    f.write('# Round 41 twfam: (K_adj) pairs of round40_twcase_kadj_open.txt not separated by the depth-2 layer run '
            '(NI=%d DEPTH=%d MAXSUB=%d DMAX=%d TIMEOUT=%d PRIMES=%s); W t\' t\n' % (NI, DEPTH, MAXSUB, DMAX, TO, PRIMES))
    n = 0
    for W, P in pairs.items():
        for (u, t) in P:
            if (W, u, t) not in sep:
                f.write('OPEN %s %s %s\n' % (W, u, t)); n += 1
print('separated', len(sep), 'open', n)
