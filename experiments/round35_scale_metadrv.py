#!/usr/bin/env python3
"""Round 35, track scale: robust driver for the Round 34 metabelian-cover searcher (experiments/round34_twisted_meta.py,
used unchanged).  For every half "W u t" (first three words of a line):
  fibred W (Magnus-Moldavanskii extreme heights unique)  -> test_half (full system, as mode `scan`);
  ascending W or W^-1 (one extreme height unique)        -> test_half on the ascending orientation (as mode `asc`);
  otherwise                                               -> METANOTFIB.
Exceptions are caught per half (METAERR).  Output lines are those of round34_twisted_meta.py (METASEP certificate
lines, checked by round34_twisted_metacheck.py and round34_twisted_metacheck.g).
Usage: round35_scale_metadrv.py FILE [QMAX] [AMAX] [ELLS]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round34_twisted_meta as M
from round33_collins_fbc import FBC, inv as winv
import sympy

def _ab_height_lazy(self, h):
    # as round34_twisted_meta.Fibre.ab_height, but the inverse of Phi is formed only for negative heights, so that
    # ascending relators with singular Phi (det 0) work; values are identical where both are defined
    if not hasattr(self, '_abh'):
        self._abh = {}
        self._P = sympy.Matrix(self.r, self.r, lambda i, j: int(self.Phi[i, j]))
    if h in self._abh:
        return self._abh[h]
    if 0 <= h < self.r:
        v = tuple(1 if k == h else 0 for k in range(self.r))
    elif h >= self.r:
        v = tuple(int(z) for z in self._P * sympy.Matrix(self.ab_height(h - 1)))
    else:
        if not hasattr(self, '_Pi'):
            self._Pi = self._P.inv()
        v = tuple(int(z) for z in self._Pi * sympy.Matrix(self.ab_height(h + 1)))
    self._abh[h] = v
    return v

M.Fibre.ab_height = _ab_height_lazy

def isword(s):
    return len(s) > 0 and all(c in 'xXyY' for c in s)

def main():
    fn = sys.argv[1]
    qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 13
    amax = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    ells = tuple(int(z) for z in sys.argv[4].split(',')) if len(sys.argv) > 4 else (2, 3, 5, 7)
    qs = [p for p in sympy.primerange(2, qmax + 1)]
    cache = {}
    for line in open(fn):
        if line.startswith('#'):
            continue
        ws = [s for s in line.split() if isword(s)]
        if len(ws) < 3:
            continue
        W, u, t = ws[:3]
        try:
            if W not in cache:
                G0 = FBC(W)
                if G0.ok:
                    cache[W] = (W, M.Fibre(W), False)
                elif G0.asc_up or G0.asc_dn:
                    W2 = W if G0.asc_up else winv(W)
                    cache[W] = (W2, M.Fibre(W2), True)
                else:
                    cache[W] = (W, None, False)
            W2, F, asc = cache[W]
            if F is None:
                print('METANOTFIB', W, u, t, flush=True); continue
            if asc:
                st, info = M.test_half(W2, u, t, qs=qs, amax=amax, ells=ells, F=F, maxunk=4000)
            else:
                st, info = M.test_half(W2, u, t, qs=qs, amax=amax, ells=ells, F=F)
            tail = (' asc orig=' + W) if asc else ''
            if st == 'SEP':
                print(M.cert_line(W2, u, t, info) + tail, flush=True)
            else:
                print('META' + st, W2, u, t, info, tail, flush=True)
        except Exception as e:
            print('METAERR', W, u, t, repr(e)[:80], flush=True)

if __name__ == '__main__':
    main()
