#!/usr/bin/env python3
"""Round 26 nilpotent: consistency check of Lemma H* (the zero-6j locus V(W) is open and closed).

For each decomposition JSON written by round26_nilpotent_decomp.py, count the minimal primes that
contain every kept W-variable (the prime (W)) and check that every other prime P satisfies
P + (W) = (1) (std(P + (W)) = 1).  Lemma H* predicts: exactly one (W)-prime, all others comaximal.

  python3 -B round26_nilpotent_hstarcheck.py <decomp.json> [...]
"""
import json, subprocess, sys, os
files = sys.argv[1:]
import tempfile
TMP = os.path.join(tempfile.mkdtemp(), 'hstar.sing')
for f in files:
    d = json.load(open(f))
    kept = d['kept_variables']
    if isinstance(kept, str): kept = kept.split(',')
    Ws = [v for v in kept if v.startswith('W')]
    L = ['ring r = 0, (%s), dp;' % ','.join(kept), 'int nW = 0; int ncomax = 0; int nbad = 0; ideal P; ideal Q;']
    if Ws:
        L.append('ideal WW = %s;' % ','.join(Ws))
    else:
        L.append('ideal WW = 0;')
    for p in d['primes']:
        L.append('P = std(ideal(%s));' % p['generators'])
        L.append('if (size(reduce(WW, P)) == 0) { nW++; } else { Q = std(P + WW); if (deg(Q[1]) == 0) { ncomax++; } else { nbad++; } }')
    L.append('print("@@ " + string(nW) + " (W)-primes, " + string(ncomax) + " comaximal with (W), " + string(nbad) + " NOT comaximal");')
    L.append('quit;')
    open(TMP, 'w').write('\n'.join(L) + '\n')
    out = subprocess.run(['Singular', '-q', '--no-warn', TMP], capture_output=True, text=True, timeout=600).stdout
    res = [l for l in out.splitlines() if l.startswith('@@')]
    print(os.path.basename(f), len(d['primes']), res, '[error]' if '? error' in out else '')
