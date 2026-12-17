#!/usr/bin/env python3
"""Round 56 twfam: SL(2,p) / PSL(2,p) separation for LATE members at larger primes, with a census of the representations.
Same pair enumeration as round55_twfam_sepfast.py (one (A, B) per trace triple), but the word is evaluated with a bounded
memory budget (no block table), so primes up to ~110 fit in 3 GB.  For every prime it reports the number of representations
(W -> +-I), how many are irreducible (tr[A,B] != 2), how many of those are of dihedral type (tr A = tr B = 0: binary dihedral
image, metabelian, never separating by Lemma M), and the separating ones; it stops when every pair is separated and writes
MAT lines (format of round55_twfam_sepfast.py; checker experiments/round36_coord_sepcheck.py).
usage: python3 experiments/round56_twfam_escalate.py WORDFILE CLS PMIN PMAX u1:v1 [u2:v2 ...]"""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round55_twfam_sepfast import pairs, evalw_fast, evalw_slow, primes

def main():
    path, cls, pmin, pmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    prs = [tuple(a.split(':')) for a in sys.argv[5:]]
    W = None
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'): W = ln.split()[-1]; break
    done = set()
    for p in primes(pmin, pmax):
        t0 = time.time()
        A, B = pairs(p)
        M = evalw_fast(W, A, B, p, budget=1 << 21).T
        isI = (M[0] == 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == 1)
        ismI = (M[0] == p - 1) & (M[1] == 0) & (M[2] == 0) & (M[3] == p - 1)
        idx = np.nonzero(isI | ismI)[0]
        tr = lambda wd: (lambda q: (q[0] + q[3]) % p)(evalw_slow(wd, A[idx], B[idx], p).T)
        kap, tx, ty = tr('xyXY'), tr('x'), tr('y')
        irr = kap != 2; dih = irr & (tx == 0) & (ty == 0)
        cnt = []
        for (u, v) in prs:
            tu, tv = tr(u), tr(v)
            sS = isI[idx] & (tu != tv); sP = (tu != tv) & (tu != (p - tv) % p)
            hit = np.nonzero(sS | sP)[0]
            cnt.append(len(hit))
            if len(hit) and (u, v) not in done:
                done.add((u, v)); k = hit[0]; j = idx[k]
                print(f'MAT {cls} {W} {u} {v} {"S" if sS[k] else "P"} {p} {",".join(map(str, A[j]))} {",".join(map(str, B[j]))}'
                      f'  # tr u = {tu[k]}, tr v = {tv[k]}', flush=True)
        print(f'# p = {p}: reps {len(idx)}, irreducible {int(irr.sum())} (dihedral type {int(dih.sum())}, other '
              f'{int((irr & ~dih).sum())}); separating ' + ', '.join(f'{u}/{v} {c}' for (u, v), c in zip(prs, cnt)) +
              f' ({time.time() - t0:.0f}s)', flush=True)
        if len(done) == len(prs): break

if __name__ == '__main__':
    main()
