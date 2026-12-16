#!/usr/bin/env python3
"""Round 53 twfam: family separation.  Every word of the form  w = B * prod_i g_i A_{k_i}^{+-1} g_i^-1  (B the base d2''tau,
A_1, A_2 the two steering atoms of round53_twfam_build.py, g_i arbitrary) is killed by a representation rho with rho(B), rho(A_1),
rho(A_2) in {+-I}; if moreover tr rho(u) != +-tr rho(v), rho separates u from v^{+-1} in G_w for EVERY such w at once (in
particular for every triple member the construction can output with these atoms).  Search: one pair (A, B) per trace triple
(experiments/round52_twfam_sep_np.py), p prime in [PMIN, PMAX].
usage: python3 experiments/round53_twfam_famsep.py PMIN PMAX [g]"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round53_twfam_lib as L
from round53_twfam_build import ingredients
sys.argv, _a = [sys.argv[0]], sys.argv
import importlib.util
spec = importlib.util.spec_from_file_location('sepnp', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round52_twfam_sep_np.py'))
src = open(spec.origin).read().replace('\nmain()\n', '\n')
sepnp = {}; exec(compile(src, spec.origin, 'exec'), sepnp)
sys.argv = _a
pmin, pmax = int(sys.argv[1]), int(sys.argv[2]); g = sys.argv[3] if len(sys.argv) > 3 else 'XYXYX'
A1, A2 = ingredients(log=lambda *a: None)
B0 = L.cred(L.D2PP + L.red(g + L.inv(L.T2PP) + L.inv(g)))
PAIRS = [('T2PP', L.T2PP, 'T', L.T), ('T2PP', L.T2PP, 't', L.t), ('t', L.t, 'T', L.T)]
for p in sepnp['primes'](pmin, pmax):
    A, B = sepnp['pairs'](p)
    def pm(word, A, B):
        r = sepnp['evalw'](word, A, B, p)
        isI = (r[0] == 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == 1)
        ismI = (r[0] == p - 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == p - 1)
        return isI, ismI
    i0, m0 = pm(B0, A, B)
    sel = np.nonzero(i0 | m0)[0]
    if len(sel) == 0:
        print(f'# p = {p}: base killed by 0 pairs'); continue
    A_, B_ = A[sel], B[sel]
    i1, m1 = pm(A1, A_, B_); i2, m2 = pm(A2, A_, B_)
    ok = np.nonzero((i1 | m1) & (i2 | m2))[0]
    print(f'# p = {p}: {len(A)} pairs, base +-I: {len(sel)}, also A1, A2 +-I: {len(ok)}', flush=True)
    for k in ok:
        Ak, Bk = A_[k:k + 1], B_[k:k + 1]
        tr = {}
        for nm, wd in (('T', L.T), ('t', L.t), ('T2PP', L.T2PP)):
            r = sepnp['evalw'](wd, Ak, Bk, p); tr[nm] = int((r[0][0] + r[3][0]) % p)
        allI = bool(i0[sel[k]]) and bool(i1[k]) and bool(i2[k])
        seps = []
        for (n1, _, n2, _) in PAIRS:
            if allI and tr[n1] != tr[n2]: seps.append(f'{n1}/{n2}:S')
            elif tr[n1] != tr[n2] and tr[n1] != (-tr[n2]) % p: seps.append(f'{n1}/{n2}:P')
        print(f'FAMREP p={p} A={",".join(map(str, Ak[0]))} B={",".join(map(str, Bk[0]))} kind={"S" if allI else "P"} traces={tr} separates={seps}', flush=True)
