#!/usr/bin/env python3
"""Round 48, track exact: independent Python re-implementation (on round47_exact_wordlib.py, not on the C++) of the weak C3 set
used for lambda3 = L - 3(n - P3) > 0 (research/round-48-exact.md 1.2-1.3): canonical cyclic words v, |v| <= L, cyclically reduced,
Dehn-reduced, phi(v) = +-phi(u), containing three disjoint 3-site arcs (prefixes r[0, l) of r in R with r[l, n) a product of <= 3
pieces, n - P3 <= l <= min(n // 2, L - 2(n - P3))) in cyclic order with arbitrary gap words between them; a decomposition with all
three gaps empty must have at least two compatible junctions.  Enumeration: all rotations are represented by starting with an arc;
words are built letter by letter with free-reduction and relator-window pruning (a window of length n // 2 + 1 that is a subword of
an element of R makes the word not Dehn-reduced).  Compares the count with the C3 field of round48_exact_dr3 certify3 output and
checks NEW3 subset of the own set.
Usage: python3 round48_exact_c3check36.py CERT3FILE SAMPLE SEED
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel, inv, canon


def phi_fn(W):
    ex = W.count('x') - W.count('X'); ey = W.count('y') - W.count('Y')
    val = {'x': ey, 'X': -ey, 'y': -ex, 'Y': ex}
    return lambda w: sum(val[c] for c in w)


def c3weak(W, u, L):
    R = Rel(W); n = R.n; lo = n - R.P[3]; h = n // 2 + 1
    lmax = min(n // 2, L - 2 * lo)
    arcs = {}
    for r in R.R:
        for l in range(lo, min(lmax, n - 1) + 1):
            if R.cover(r, l, 3):
                nx, pv = arcs.setdefault(r[:l], (set(), set())); nx.add(r[l]); pv.add(r[-1])
    A = sorted(arcs)
    win = {r[i:i + h] for r in R.R for i in range(n - h + 1)}
    phi = phi_fn(R.W); fu = abs(phi(u)); out = set()

    def bad_tail(z, k):          # a relator window among the windows ending in the last k letters
        for e in range(max(h, len(z) - k + 1), len(z) + 1):
            if z[e - h:e] in win: return True
        return False

    def comp(a, b): return any(inv(c) in arcs[b][1] for c in arcs[a][0])

    def rec(z, used, gaps):
        k = len(used)
        if k == 3:
            N = len(z)
            ok = True
            if gaps == 0 and comp(used[0], used[1]) + comp(used[1], used[2]) + comp(used[2], used[0]) < 2: ok = False
            if ok and z[0] != inv(z[-1]) and abs(phi(z)) == fu and R.dehn_reduced(z): out.add(canon(z))
        if k < 3:
            for a in A:
                if len(z) + len(a) + (2 - k) * lo > L or z[-1] == inv(a[0]): continue
                y = z + a
                if not bad_tail(y, len(a)): rec(y, used + [a], gaps)
        if len(z) + 1 + (3 - k) * lo <= L:
            for c in 'xXyY':
                if z[-1] == inv(c): continue
                y = z + c
                if not bad_tail(y, 1): rec(y, used, gaps + 1)

    for a in A:
        if len(a) + 2 * lo <= L and not bad_tail(a, len(a)): rec(a, [a], 0)
    return out


rows = [ln for ln in open(sys.argv[1]) if ln.startswith('CERT3') and ' lam3 ' in ln and 'SKIP-BUDGET' not in ln]
rows = random.Random(int(sys.argv[3])).sample(rows, min(int(sys.argv[2]), len(rows)))
agree = dis = 0
for ln in rows:
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; L = int(f[f.index('L') + 1]); lam = f[f.index('lam3') + 1]
    nc3 = int(f[f.index('C3') + 1]); new = {t[5:] for t in f if t.startswith('NEW3:')}
    mine = c3weak(W, u, L)
    ok = len(mine) == nc3 and new <= mine
    if ok: agree += 1
    else: dis += 1; print('DIFF', W, u, 'lam3', lam, 'py', len(mine), 'cpp', nc3, sorted(new - mine)[:3])
    sys.stdout.flush()
print(f'# c3check36: {agree} agree, {dis} differ')
