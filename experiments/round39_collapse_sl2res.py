#!/usr/bin/env python3
"""Round 39, track collapse: drive round39_collapse_sl2res.c over primes for K-uniform template questions and combine
the covered residues of K.

A line COV p a n r B means: x -> A (trace a, order n), y -> B kills W_K and separates u_K from v_K^{+-1} by traces for
every K = r (mod n).  For each modulus n the covered residues are united over primes and representatives; a modulus
with all residues covered proves the separation for every K (computed; each COV line is an explicit certificate).
Usage: python3 experiments/round39_collapse_sl2res.py IDS.json SHAPE:CA:CB[,...] PRIMES [--kmax N]
"""
import sys, os, json, subprocess
from collections import defaultdict
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = '/tmp/claude-0/s/481689775154/scratchpad/collapse39/sl2res'


def reps(S, c):
    m = sorted((len(v['h']), v['h']) for t, v in S['templates'].items() if v['comp'] == c)
    return m[0][1]


def main():
    data = json.load(open(sys.argv[1]))
    qs = [q.split(':') for q in sys.argv[2].split(',')]
    primes = [int(p) for p in sys.argv[3].split(',')]
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 3000
    info = {S['shape']: S for S in data['shapes']}
    for si, ca, cb in qs:
        S = info[int(si)]
        W, u, v = S['W'], reps(S, ca), reps(S, cb)
        cov = defaultdict(set)
        lines = []
        for p in primes:
            out = subprocess.run([EXE], input='%d %s %s %s\n' % (p, W, u, v), capture_output=True, text=True).stdout
            for l in out.splitlines():
                t = l.split()
                n, r = int(t[3]), int(t[4])
                cov[n].add(r)
                lines.append(l)
        full = [n for n in sorted(cov) if len(cov[n]) == n]
        # K coverage
        unc = [K for K in range(3, kmax + 1) if not any(K % n in rs for n, rs in cov.items())]
        print('QUESTION shape %s %s vs %s: W=%s u=%s v=%s primes %s' % (si, ca, cb, W, u, v, primes))
        print('  moduli: %s' % ', '.join('%d:%d/%d' % (n, len(cov[n]), n) for n in sorted(cov)))
        print('  moduli with every residue covered: %s' % full)
        print('  uncovered K in [3, %d]: %d %s' % (kmax, len(unc), unc[:30]))
        sys.stdout.flush()
        if '--cert' in sys.argv:
            fn = sys.argv[sys.argv.index('--cert') + 1]
            with open(fn, 'a') as f:
                for l in lines:
                    f.write('%s %s %s %s %s\n' % (l, si, W, u, v))


main()
