#!/usr/bin/env python3
"""Round 42, track exact: independent second check of MAT and PERM separation lines (written from scratch; the coordinator checker is
experiments/round36_coord_sepcheck.py).  MAT name W u v K p a b (K = G: GL(2,p), relation W(a,b) = I; S: SL(2,p), W(a,b) = I;
P: PSL(2,p), W(a,b) = +-I): u(a,b) must not be conjugate to v(a,b)^{+-1} (up to sign for P).  Conjugacy in GL(2,p) is decided by
(trace, det, scalar or not); for S and P lines whose images are GL-conjugate, an explicit search over SL(2,p) decides.  PERM name W u v d
a b: W(a,b) = id and u, v have different cycle types.  FTHREE lines (references to Round 36 certificates) are counted, not checked.
usage: sepcheck2.py CERT"""
import sys
from collections import Counter
def mm(x, y, p): return ((x[0]*y[0]+x[1]*y[2]) % p, (x[0]*y[1]+x[1]*y[3]) % p, (x[2]*y[0]+x[3]*y[2]) % p, (x[2]*y[1]+x[3]*y[3]) % p)
def minv(x, p):
    d = (x[0]*x[3]-x[1]*x[2]) % p; di = pow(d, p-2, p)
    return (x[3]*di % p, (-x[1])*di % p, (-x[2])*di % p, x[0]*di % p)
def ev(w, a, b, p):
    ai, bi = minv(a, p), minv(b, p); r = (1, 0, 0, 1)
    for c in w: r = mm(r, {'x': a, 'X': ai, 'y': b, 'Y': bi}[c], p)
    return r
def neg(x, p): return tuple((-t) % p for t in x)
def glinv(x, p): return ((x[0]+x[3]) % p, (x[0]*x[3]-x[1]*x[2]) % p, x[1] == 0 and x[2] == 0 and x[0] == x[3])
_SL = {}
def sl(p):
    if p not in _SL: _SL[p] = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a*d-b*c) % p == 1]
    return _SL[p]
def conj_in(U, V, p, G):
    if glinv(U, p) != glinv(V, p): return False
    return any(mm(g, U, p) == mm(V, g, p) for g in G)
def perm_ev(w, a, b):
    n = len(a); ai = [0]*n; bi = [0]*n
    for i in range(n): ai[a[i]] = i; bi[b[i]] = i
    g = {'x': a, 'X': ai, 'y': b, 'Y': bi}; r = list(range(n))
    for c in w: r = [g[c][r[i]] for i in range(n)]   # right action, the cycle type does not depend on the convention
    return r
def ctype(pm):
    n = len(pm); seen = [False]*n; t = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = pm[j]; l += 1
            t.append(l)
    return tuple(sorted(t))
def main():
    cnt = Counter()
    for ln in open(sys.argv[1]):
        f = ln.split()
        if not f or f[0].startswith('#'): continue
        if f[0] == 'FTHREE': cnt['FTHREE (not checked here)'] += 1; continue
        if f[0] == 'PERM':
            W, u, v, d = f[2], f[3], f[4], int(f[5]); a = [int(t) for t in f[6].split(',')]; b = [int(t) for t in f[7].split(',')]
            ok = perm_ev(W, a, b) == list(range(d)) and ctype(perm_ev(u, a, b)) != ctype(perm_ev(v, a, b))
            cnt['PERM ' + ('OK' if ok else 'FAIL')] += 1
            if not ok: print('FAIL', ln.strip()[:200])
            continue
        if f[0] == 'MAT':
            W, u, v, K, p = f[2], f[3], f[4], f[5], int(f[6]); a = tuple(int(t) for t in f[7].split(',')); b = tuple(int(t) for t in f[8].split(','))
            da, db = (a[0]*a[3]-a[1]*a[2]) % p, (b[0]*b[3]-b[1]*b[2]) % p
            okg = da != 0 and db != 0 and (K == 'G' or (da == 1 and db == 1))
            I = (1, 0, 0, 1); w = ev(W, a, b, p)
            okr = w == I or (K == 'P' and w == neg(I, p))
            U, V = ev(u, a, b, p), ev(v, a, b, p); Vi = minv(V, p)
            cands = [V, Vi] + ([neg(V, p), neg(Vi, p)] if K == 'P' else [])
            if all(glinv(U, p) != glinv(Z, p) for Z in cands): sep, how = True, 'GL invariants'
            elif K == 'G': sep, how = False, 'GL-conjugate'
            else: sep, how = not any(conj_in(U, Z, p, sl(p)) for Z in cands), 'SL search'
            ok = okg and okr and sep
            cnt['MAT %s (%s)' % ('OK' if ok else 'FAIL', how)] += 1
            if not ok: print('FAIL', ln.strip()[:200], okg, okr, sep, how)
            continue
        cnt['other ' + f[0]] += 1
    print('# sepcheck2:', dict(cnt))
main()
