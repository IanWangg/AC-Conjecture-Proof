#!/usr/bin/env python3
"""Round 50 en §2.2 (experiments/round50_en_torusfam_other.py): the end states (W, t) of a closure signature whose torus
word t is not W_E or R_n under a signed letter permutation.  The greedy Nielsen reduction of round50_en_whred.py gives
automorphisms A_t, A_E of F(x, y) with A_t(t) ~ redT and A_E(W_E) ~ redE; for every signed letter permutation pi with
pi(redE) ~ redT^{+-1}, alpha = A_t^{-1} pi A_E satisfies alpha(W_E) ~ t^{+-1} (checked), so alpha: G_{W_E} -> G_t is an
isomorphism.  The partner is transported to V = alpha^{-1}(W) and tested with the exact f1 invariant of
round50_en_torusfam.py (V ~ R_n^{+-1} in G_{W_E}); the frame F of W (the engine's 'C' lines) is transported to
F mu(alpha^{-1})^{-1} (mu = abelianisation, columns = images of x, y; as mu(p) in round50_en_torusfam.py) and its D-coset
is compared with the D-coset of the run's ordinary f1 entries.
usage: round50_en_torusfam_other.py SIG n [control]   (control: apply the same transport to the ordinary T(2,5)-type end
states, as a check of the machinery)"""
import sys, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here, 'round50_en_torusfam.py')).read().split('def main():')[0])   # canon, PERMS, mu, mm, minv, dcos, inv25
exec(open(os.path.join(here, 'round50_en_whred.py')).read().split('PERMS = ')[0].replace('import sys', ''))  # fred, apply, AUTS, reduce
STEP = {name: m for m, name in AUTS}
def inverse_step(m):
    out = {}
    for a, img in m.items():
        if img == a: out[a] = a
        elif len(img) == 2 and img[0] == a: out[a] = a + INV[img[1]]      # a -> a e      <-> a -> a e^-1
        elif len(img) == 2 and img[1] == a: out[a] = INV[img[0]] + a      # a -> e a      <-> a -> e^-1 a
        else: out[a] = INV[img[0]] + a + INV[img[2]]                       # a -> e^-1 a e <-> a -> e a e^-1
    return out
def run(w, steps):
    for nm in steps: w = apply(w, STEP[nm])
    return w
def run_inv(w, steps):
    for nm in reversed(steps): w = apply(w, inverse_step(STEP[nm]))
    return w
AB = {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}
def ab(w): return (sum(AB[c][0] for c in w), sum(AB[c][1] for c in w))
def main():
    sig, n = sys.argv[1], int(sys.argv[2]); control = len(sys.argv) > 3
    WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    cWE, cRn = canon(WE), canon(Rn)
    f1 = inv25(Rn)
    redE, stE = reduce(WE)
    assert canon(run_inv(redE, stE)) == cWE
    coset = {}
    for l in open(sig):
        if l.startswith('C '):
            f = l.split(); c = f[f.index('coset') + 1].split(',')
            coset.setdefault(f[2], set()).add(((int(c[0]), int(c[1])), (int(c[2]), int(c[3]))))
    c = Counter(); ex = []; f1cos = Counter(); trcos = Counter()
    for l in open(sig):
        if not l.startswith('E '): continue
        W, t = l.split()[1].split('|')
        std = [p for p in PERMS if canon(t.translate(str.maketrans('xXyY', p))) in (cWE, cRn)]
        if std:
            for p in std:
                if canon(t.translate(str.maketrans('xXyY', p))) == cWE and inv25(W.translate(str.maketrans('xXyY', p))) == f1:
                    for F in coset[W]: f1cos[dcos(mm(F, minv(mu(p))))] += 1
            if not (control and canon(t.translate(str.maketrans('xXyY', std[0]))) == cWE): continue
            if c['control end states'] >= 300: continue
            c['control end states'] += 1
        else:
            c['other end states'] += 1
        redT, stT = reduce(t)
        ok = False
        for p in PERMS:
            if canon(redE.translate(str.maketrans('xXyY', p))) != canon(redT): continue
            pinv = str.maketrans(p, 'xXyY')
            if canon(run_inv(redE.translate(str.maketrans('xXyY', p)), stT)) != canon(fred(t)):
                c['alpha(W_E) not ~ t (skipped)'] += 1; continue
            V = run_inv(run(W, stT).translate(pinv), stE)                           # alpha^{-1}(W)
            M = tuple(zip(*[ab(run_inv(run(g, stT).translate(pinv), stE)) for g in 'xy']))   # mu(alpha^{-1})
            c['(end state, pi) pairs'] += 1
            if inv25(fred(V)) == f1:
                c['pairs with alpha^{-1}(W) ~ R_n^{+-1} in G_{W_E}'] += 1; ok = True
                for F in coset[W]: trcos[dcos(mm(F, minv(M)))] += 1
        c['end states with a transported partner in f1'] += ok
        if not ok and len(ex) < 3: ex.append(l.split()[1])
    print(f'n={n}{" (control: ordinary T(2,5)-type end states)" if control else ""}: ' + '; '.join(f'{k} {v}' for k, v in sorted(c.items())))
    print(f'   D-cosets of the ordinary f1 entries: {dict(f1cos)}; of the transported entries: {dict(trcos)}; '
          f'transported cosets within the f1 cosets: {set(trcos) <= set(f1cos)}')
    for e in ex: print('   not in the transported f1:', e)
main()
