#!/usr/bin/env python3
"""Round 53 twfam: the pairwise-coincidence condition for a candidate third partner t2 (P' = 5) with frame beta.
If a member w of W_t had t2 as a T(2,5)-partner with frame beta, then in Q_{t,t2} = <x, y | t, t2> the image of w is
conjugate to d^{+-1} (d = phi^-1(c5)) and to d2^{+-1} (d2 = beta^-1(c5)); so d ~ d2^{+-1} in Q_{t,t2}.  A representation
rho: Q_{t,t2} -> PSL(2,p) (t, t2 -> +-I) with tr rho(d) != +-tr rho(d2) disproves this coincidence, hence excludes (t2, beta).
Search: one pair (A, B) per trace triple (round52_twfam_sep_np.py), p prime in [PMIN, PMAX].
usage: python3 experiments/round53_twfam_coinc.py PMIN PMAX t2:X:Y:IX:IY[:P'] [...]   (beta = (X, Y), beta^-1 = (IX, IY);
P' = 5 (default, d2 = beta^-1(c5)) or 7 (d2 = beta^-1(c7)))"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round52_twfam_sep_np.py')).read().replace('\nmain()\n', '\n')
S = {}; exec(compile(src, 'sep_np', 'exec'), S)
pmin, pmax = int(sys.argv[1]), int(sys.argv[2])
d = L.red(L.apply(('y', 'xYY'), L.C5))                  # phi^-1 = (x -> y, y -> xYY)
assert L.cred(L.apply(L.PHI, d)) == L.cred(L.C5)
specs = []
for sp in sys.argv[3:]:
    f = sp.split(':'); t2, X, Y, IX, IY = f[:5]; cP = L.C7 if len(f) > 5 and f[5] == '7' else L.C5
    assert L.red(L.apply((X, Y), IX)) == 'x' and L.red(L.apply((X, Y), IY)) == 'y'
    d2 = L.red(L.apply((IX, IY), cP))
    assert L.cred(L.apply((X, Y), d2)) == L.cred(cP)
    specs.append((t2, X, Y, d2))
for (t2, X, Y, d2) in specs:
    found = None
    for p in S['primes'](pmin, pmax):
        A, B = S['pairs'](p)
        def pmI(word, A, B):
            r = S['evalw'](word, A, B, p)
            return ((r[0] == 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == 1)) | ((r[0] == p - 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == p - 1))
        sel = np.nonzero(pmI(L.t, A, B))[0]
        A, B = A[sel], B[sel]
        sel = np.nonzero(pmI(t2, A, B))[0]
        A, B = A[sel], B[sel]
        if len(A) == 0: continue
        rd = S['evalw'](d, A, B, p); rd2 = S['evalw'](d2, A, B, p)
        td = (rd[0] + rd[3]) % p; td2 = (rd2[0] + rd2[3]) % p
        bad = np.nonzero((td != td2) & (td != (-td2) % p))[0]
        # non-abelian reps only matter; count them
        print(f'# {t2} ({X}, {Y}) p = {p}: {len(A)} reps of Q_(t,t2), separating d from d2^+-1: {len(bad)}', flush=True)
        if len(bad):
            k = bad[0]
            found = f'COINC-SEP {t2} {X} {Y} p={p} A={",".join(map(str, A[k]))} B={",".join(map(str, B[k]))} tr d={td[k]} tr d2={td2[k]}'
            print(found, flush=True); break
    if not found: print(f'# {t2} ({X}, {Y}): no separating representation for p <= {pmax}')
