#!/usr/bin/env python3
"""Round 52 en §2.4: what would an undecided candidate partner give if it were in the family?
For every line '  t OPEN' (or all lines with --all) of a round52_en_permsep.cpp output for the classes of a closure signature,
the candidate state (W, t) is treated exactly like an end state by Round 51's Whitehead test (experiments/round51_en_whitehead.py):
for every certified alpha with alpha(S) ~ t^{+-1} (S = W_E or R_n) the transported partner V = alpha^{-1}(W) is tested with the
exact invariants of round50_en_torusfam.py (f1: V ~ R_n^{+-1} in G_{W_E}; f0: V ~ W_E^{+-1} in G_{R_n}) and the transported frame
F mu(alpha^{-1})^{-1} (F = the frame coset of W's components, C lines) is reduced to its D-coset.  A candidate with partner in
f1/f0 and transported frame in D would be a consistent end state if it were in Fam(W, [s]); a candidate with a transported frame
outside D (or a partner outside f1/f0) would be decisive: its membership in Fam(W, [s]) would give an element of S^(E(n)) outside D
(resp. a new torus family).
usage: round52_en_candframe.py n SIG PERMSEP_OUT [--all]"""
import sys, os
from collections import Counter, defaultdict
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round51_en_whitehead.py')).read().split("if __name__ == '__main__':")[0]
exec(src)
n = int(sys.argv[1]); sig = sys.argv[2]; out = sys.argv[3]; ALL = '--all' in sys.argv
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
kE, kR = orbit_key(WE)[0], orbit_key(Rn)[0]
f1 = inv25(Rn); f0 = invP(WE, n)
coset = {}
for l in open(sig):
    if l.startswith('C '):
        f = l.split(); c = f[f.index('coset') + 1].split(',')
        coset.setdefault(f[2], set()).add(((int(c[0]), int(c[1])), (int(c[2]), int(c[3]))))
DCOS_E = None
cache = {}; cnt = Counter(); cosets = Counter(); dangerous = []
W = None
for line in open(out):
    f = line.split()
    if not f: continue
    if not line.startswith(' '): W = f[0]; continue
    t, st = f[0], f[1]
    if st != 'OPEN' and not ALL: continue
    key = 'open' if st == 'OPEN' else 'separated'
    if t not in cache:
        k = orbit_key(t)[0]
        S = WE if k == kE else (Rn if k == kR else None)
        cache[t] = ('Aut.W_E' if S == WE else ('Aut.R_n' if S == Rn else 'other'), alphas(S, t) if S else [])
    typ, al = cache[t]
    cnt[(key, typ)] += 1
    if not al: cnt[(key, 'no alpha')] += 1; continue
    res = set()
    for a, ai in al:
        V = app(ai, W, True)
        inf = (inv25(V) == f1) if typ == 'Aut.W_E' else (invP(V, n) == f0)
        M = tuple(zip(*[ab(ai[0]), ab(ai[1])]))
        for F in coset[W]:
            dc = dcos(mm(F, minv(M))); res.add((inf, dc)); cosets[(key, inf, dc)] += 1
    infam = any(r[0] for r in res)
    cnt[(key, 'transported partner in f1/f0 for some alpha' if infam else 'transported partner in f1/f0 for NO alpha')] += 1
    dcs = {r[1] for r in res if r[0]}
    cnt[(key, 'transported frame in D for some alpha and component' if any(r[1] == ((-2, 1), (-3, 1)) for r in res) else 'transported frame in D for NO alpha and component')] += 1
    if infam and len(dangerous) < 20 and any(d != ((-2, 1), (-3, 1)) for d in dcs): dangerous.append((W, t, sorted(dcs)))
print(f'{out}: n={n}; ' + '; '.join(f'{k}: {v}' for k, v in sorted(cnt.items(), key=str)))
print('# (candidate kind, partner in f1/f0, transported frame D-coset): count over (candidate, alpha, component frame)')
for k, v in sorted(cosets.items(), key=str): print('  ', k, v)
for d in dangerous: print('   partner in f1/f0 with a transported frame outside the D-coset of the end states:', d)
