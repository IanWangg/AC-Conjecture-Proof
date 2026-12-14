#!/usr/bin/env python3
"""Round 38 twinf: independent check of the W2 separations found by the GAP low-index search on
Lam = <g, j | j^2, R> (x = g^-3 j, y = g^2).  Input: lamlow_sep.txt (GAP ListPerm, 1-based, right actions).
For each record: x, y as permutations of 0..15 (i -> i^x), W2(x,y) = 1, transitivity of <x,y>, |<x,y>|,
|<g,j>|, and conjugacy of r0 with tau(r0) and with tau(r0)^-1 in H = <x,y> (brute force over H)."""
import re, sys, ast
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
R0 = 'xxxxyXXXy'
TR0 = 'XYYYXYYYXYYYXyxyyyxyyyxy'
S0 = 'xyXYYYXYYYXyxyyy'
T2 = 'xxxyXXy'
def comp(f, g):  # first f then g (right action)
    return tuple(g[f[i]] for i in range(len(f)))
def pinv(f):
    r = [0]*len(f)
    for i, v in enumerate(f): r[v] = i
    return tuple(r)
def ppow(f, k):
    n = len(f); r = tuple(range(n))
    b = f if k >= 0 else pinv(f)
    for _ in range(abs(k)): r = comp(r, b)
    return r
def ev(w, X, Y):
    d = {'x': X, 'X': pinv(X), 'y': Y, 'Y': pinv(Y)}
    r = tuple(range(len(X)))
    for c in w: r = comp(r, d[c])
    return r
def closure(gens):
    n = len(gens[0]); e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        nf = []
        for f in fr:
            for g in gens:
                h = comp(f, g)
                if h not in G: G.add(h); nf.append(h)
        fr = nf
    return G
def ctype(q):
    n, seen, c = len(q), set(), []
    for i in range(n):
        if i in seen: continue
        j, k = i, 0
        while j not in seen: seen.add(j); j = q[j]; k += 1
        c.append(k)
    return sorted(c)
def conj_in(G, U, V):
    for g in G:
        if comp(comp(pinv(g), U), g) == V: return True
    return False
def orbit0(gens):
    seen = {0}; fr = [0]
    while fr:
        i = fr.pop()
        for g in gens:
            for j in (g[i], pinv(g)[i]):
                if j not in seen: seen.add(j); fr.append(j)
    return seen
txt = open(sys.argv[1] if len(sys.argv) > 1 else 'lamlow_sep.txt').read()
nums = [list(map(int, m.split(','))) for m in re.findall(r'\[\s*([0-9,\s]+)\]', txt)]
recs = [(nums[k], nums[k+1]) for k in range(0, len(nums), 2)]
for idx, (pg, pj) in enumerate(recs):
    n = 16
    pg = pg + list(range(len(pg)+1, n+1)); pj = pj + list(range(len(pj)+1, n+1))
    g = tuple(v-1 for v in pg); j = tuple(v-1 for v in pj)
    X = comp(ppow(g, -3), j); Y = ppow(g, 2)
    ok_w = ev(W2, X, Y) == tuple(range(n))
    tr = len(orbit0([X, Y])) == n
    H = closure([X, Y]); Q = closure([g, j])
    U, V = ev(R0, X, Y), ev(TR0, X, Y)
    c1 = conj_in(H, U, V); c1i = conj_in(H, U, pinv(V))
    S, T = ev(S0, X, Y), ev(T2, X, Y)
    c2 = conj_in(H, S, T) or conj_in(H, S, pinv(T))
    print(idx, 'W2=1:', ok_w, 'transitive:', tr, '|H| =', len(H), '|Q| =', len(Q), 'j^2=1:', comp(j, j) == tuple(range(n)),
          'ctype r0', ctype(U), 'ctype tr0', ctype(V), 'r0~tr0:', c1, 'r0~tr0^-1:', c1i, 's0~t2^+-1:', c2)
    print('   x =', ','.join(map(str, X)), ' y =', ','.join(map(str, Y)))
