#!/usr/bin/env python3
"""round52_thick_torusq_subst.py -- Round 52, track thick.  Written for this round.

Nielsen-transvection front end for round52_thick_torusq.py: for each orbit key R (lines "key<TAB>m"), the
automorphisms phi = single transvections g -> g h^k / h^k g (|k| <= 6) and products of two transvections with |k| <= 3
are applied; every phi(R) whose one-generator elimination has a torus relator a^p b^r is a candidate (shortest
first, 6 per orbit); round52_thick_torusq.search_q looks for a PSL(2,q) image (q <= 1200) and the image of phi(R) is
pulled back to R (g -> rho'(phi(g)), right action; round52_thick_certify.pull_back).  Every output certificate is
re-checked by round48_thick_permcheck.py.
Usage: python3 -I -B round52_thick_torusq_subst.py ROWS.tsv SECONDS_PER_ORBIT > OUT.txt
       (run from any directory; imports the two modules from this file's directory)
"""
import os
import sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round52_thick_torusq as T
import round52_thick_certify as C
plist = T.primes(5, 1200)
def transv(kmax):
    out = []
    for g in 'xyz':
        for h in 'xyz':
            if h == g: continue
            for k in range(-kmax, kmax + 1):
                if k == 0: continue
                hk = h * k if k > 0 else h.upper() * (-k)
                for s in (g + hk, hk + g):
                    phi = {c: c for c in 'xyz'}; phi[g] = s
                    out.append(phi)
    return out
T1 = transv(3)
TR = [ {c: T.red(C.apply_map(p1, p2[c])) for c in "xyz"} for p1 in T1 for p2 in T1 ] + transv(6)
for line in open(sys.argv[1]):
    key, m = line.rstrip('\n').split('\t')
    t0 = time.time(); got = None
    cands = []
    for phi in TR:
        R2 = [T.cyc(C.apply_map(phi, r)) for r in key.split(',')]
        k2 = ','.join(R2)
        for g, gw, (s1, s2) in T.reductions(k2):
            a, b = [h for h in 'xyz' if h != g]
            for s, s_ in ((s1, s2), (s2, s1)):
                sh = T.torus_shape(s, a, b)
                if sh: cands.append((len(s) + len(s_), phi, k2, g, gw, a, b, s, s_, sh))
    cands.sort(key=lambda c: c[0])
    for c in cands[:6]:
        _, phi, k2, g, gw, a, b, s, s_, (p, r) = c
        for q in plist:
            if time.time() - t0 > float(sys.argv[2]): break
            res = T.search_q(a, b, s, s_, p, r, q)
            if res:
                X, Y, Z, u, flip = res
                A = (X % q, 1, q - 1, 0); Ai = (0, q - 1, 1, X % q)
                Bm = ((Y - u) % q, 1, ((Y - u) * u - 1) % q, u % q); Bi = (Bm[3], (-Bm[1]) % q, (-Bm[2]) % q, Bm[0])
                if flip: Bm, Bi = Bi, Bm
                mats = {a: A, a.upper(): Ai, b: Bm, b.upper(): Bi}
                G = T.mat_scalar(gw, mats, q)
                img = {a: A, b: Bm, g: G}
                det = 'PSL(2,%d) IMG %s' % (q, ' ; '.join(T.perm_cycles(img[h], q) for h in 'xyz'))
                got = C.pull_back(det, phi)
                break
        if got: break
    print('%s\t%s' % (key, 'QUOT ' + got if got else 'NONE (%d torus candidates)' % len(cands)))
    sys.stdout.flush()
