#!/usr/bin/env python3
"""Round 36 coordinator: check results/round36_coord_torus_undecided.txt line by line (self-contained).

Every line proves that u is conjugate neither to v nor to v^-1 in G_W = <x, y | W> (capitals are inverses), by a
finite quotient of G_W:
  MAT cls W u v K p a b   K = S: a, b in SL(2,p), W(a,b) = I, U = u(a,b) not conjugate in SL(2,p) to V or V^-1.
                          K = P: a, b in SL(2,p), W(a,b) = +-I, U not conjugate in SL(2,p) to +-V, +-V^-1 (so not in PSL(2,p)).
                          K = G: a, b in GL(2,p), W(a,b) = I, U not conjugate in GL(2,p) to V or V^-1.
                          Conjugacy is decided exactly: equal (trace, det) is necessary; then a brute-force search over the group.
  PERM cls W u v n ximg yimg   images of x, y on 0..n-1 (i -> i^g, words read left to right): W acts trivially, the action is
                          transitive, and U is not conjugate to V or V^-1 in <ximg, yimg> (cycle types, else brute force).
  FTHREE cls W u v FILE   the case has the same canonical keys (W up to rotation and inversion; {u, v} up to rotation and
                          inversion) as a SEP line of certificates/FILE; that SEP line is checked here too
                          (permutation lines: W trivial and cycle types of u, v differ; SL(2,p) lines: det 1, W -> I, tr u != tr v).
Usage: python3 experiments/round36_coord_sepcheck.py results/round36_coord_torus_undecided.txt
"""
import sys, os, re, itertools
from collections import Counter

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]:
            s.pop()
        else:
            s.append(c)
    return ''.join(s)


def cyc(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def winv(w):
    return ''.join(INV[c] for c in reversed(w))


def ckey(w):
    w = cyc(w)
    wi = winv(w)
    return min([w[i:] + w[:i] for i in range(len(w))] + [wi[i:] + wi[:i] for i in range(len(wi))]) if w else ''


def key(W, u, v):
    return (ckey(W), frozenset([ckey(u), ckey(v)]))


# ---------- 2x2 matrices over F_p
def mat_ops(p):
    def mul(x, y):
        return ((x[0]*y[0] + x[1]*y[2]) % p, (x[0]*y[1] + x[1]*y[3]) % p, (x[2]*y[0] + x[3]*y[2]) % p, (x[2]*y[1] + x[3]*y[3]) % p)

    def det(x):
        return (x[0]*x[3] - x[1]*x[2]) % p

    def inv(x):
        di = pow(det(x), p - 2, p)
        return (x[3]*di % p, (-x[1])*di % p, (-x[2])*di % p, x[0]*di % p)

    def ev(w, A, B):
        d = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
        r = (1, 0, 0, 1)
        for c in w:
            r = mul(r, d[c])
        return r
    return mul, det, inv, ev


def isprime(p):
    return p > 1 and all(p % k for k in range(2, int(p ** 0.5) + 1))


def check_mat(W, u, v, K, p, a, b):
    if not isprime(p):
        return 'p not prime'
    mul, det, inv, ev = mat_ops(p)
    neg = lambda x: tuple((-t) % p for t in x)
    I = (1, 0, 0, 1)
    gl = K == 'G'
    psl = K == 'P'
    if det(a) == 0 or det(b) == 0:
        return 'singular'
    if not gl and (det(a) != 1 or det(b) != 1):
        return 'det != 1'
    w = ev(W, a, b)
    if not (w == I or (psl and w == neg(I))):
        return 'W not killed'
    U, V = ev(u, a, b), ev(v, a, b)
    targets = [V, inv(V)] + ([neg(V), neg(inv(V))] if psl else [])
    amb = None
    for T in targets:
        if (T[0] + T[3]) % p != (U[0] + U[3]) % p or det(T) != det(U):
            continue
        if amb is None:
            amb = [m for m in itertools.product(range(p), repeat=4) if (det(m) != 0 if gl else det(m) == 1)]
        for g in amb:
            if mul(g, U) == mul(T, g):
                return 'conjugate'
    return 'OK'


# ---------- permutations
def pev(w, X, Y):
    n = len(X)
    Xi, Yi = [0]*n, [0]*n
    for i in range(n):
        Xi[X[i]] = i
        Yi[Y[i]] = i
    d = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    r = list(range(n))
    for c in w:
        g = d[c]
        r = [g[r[i]] for i in range(n)]
    return r


def ctype(q):
    n, seen, c = len(q), set(), []
    for i in range(n):
        if i in seen:
            continue
        j, k = i, 0
        while j not in seen:
            seen.add(j)
            j = q[j]
            k += 1
        c.append(k)
    return sorted(c)


def check_perm(W, u, v, X, Y, need_ctype=False):
    n = len(X)
    if sorted(X) != list(range(n)) or sorted(Y) != list(range(n)):
        return 'not permutations'
    if pev(W, X, Y) != list(range(n)):
        return 'W not trivial'
    seen, fr = {0}, [0]
    while fr:
        i = fr.pop()
        for g in (X, Y):
            for j in (g[i], g.index(i)):
                if j not in seen:
                    seen.add(j)
                    fr.append(j)
    if len(seen) != n:
        return 'not transitive'
    U, V = pev(u, X, Y), pev(v, X, Y)
    if ctype(U) != ctype(V):
        return 'OK'
    if need_ctype:
        return 'same cycle type'
    # brute force conjugacy in the generated group (small groups only)
    e = tuple(range(n))
    comp = lambda f, g: tuple(g[f[i]] for i in range(n))
    G, fr = {e}, [e]
    while fr:
        nf = []
        for f in fr:
            for g in (tuple(X), tuple(Y)):
                h = comp(f, g)
                if h not in G:
                    G.add(h)
                    nf.append(h)
        fr = nf
    Vi = [0]*n
    for i in range(n):
        Vi[V[i]] = i
    for g in G:
        gi = [0]*n
        for i in range(n):
            gi[g[i]] = i
        conjU = tuple(g[U[gi[i]]] for i in range(n))  # g^-1 U g in left-to-right convention: i -> g(U(g^-1 i))
        if conjU == tuple(V) or conjU == tuple(Vi):
            return 'conjugate'
    return 'OK'


def fthree_lines(path):
    out = {}
    for l in open(path):
        if not l.startswith('SEP '):
            continue
        t = l.split()
        out.setdefault(key(t[1], t[2], t[3]), []).append(t)
    return out


def check_fthree_line(t):
    W, u, v = t[1], t[2], t[3]
    if t[4].startswith('p='):
        p = int(t[4][2:])
        a = tuple(int(z) for z in t[5][2:].split(','))
        b = tuple(int(z) for z in t[6][2:].split(','))
        if not isprime(p):
            return 'p not prime'
        mul, det, inv, ev = mat_ops(p)
        if det(a) != 1 or det(b) != 1 or ev(W, a, b) != (1, 0, 0, 1):
            return 'bad SL2 line'
        U, V = ev(u, a, b), ev(v, a, b)
        return 'OK' if (U[0] + U[3]) % p != (V[0] + V[3]) % p else 'equal traces'
    n = int(t[4])
    X = [int(z) for z in t[5:5 + n]]
    Y = [int(z) for z in t[5 + n:5 + 2 * n]]
    return check_perm(W, u, v, X, Y, need_ctype=True)


def main():
    path = sys.argv[1]
    root = os.path.dirname(os.path.dirname(os.path.abspath(path)))
    cache = {}
    res = Counter()
    bad = []
    for l in open(path):
        if not l.strip() or l.startswith('#'):
            continue
        t = l.split('#')[0].split()
        kind, cls, W, u, v = t[:5]
        if kind == 'MAT':
            K, p = t[5], int(t[6])
            a = tuple(int(z) for z in t[7].split(','))
            b = tuple(int(z) for z in t[8].split(','))
            r = check_mat(W, u, v, K, p, a, b)
        elif kind == 'PERM':
            n = int(t[5])
            X = [int(z) for z in t[6].split(',')]
            Y = [int(z) for z in t[7].split(',')]
            r = 'wrong degree' if len(X) != n or len(Y) != n else check_perm(W, u, v, X, Y)
        elif kind == 'FTHREE':
            f = t[5]
            if f not in cache:
                cache[f] = fthree_lines(os.path.join(root, 'certificates', f))
            cands = cache[f].get(key(W, u, v), [])
            r = 'no matching line'
            for c in cands:
                r = check_fthree_line(c)
                if r == 'OK':
                    break
        else:
            r = 'unknown/open'
        res[(kind, r)] += 1
        if r != 'OK':
            bad.append((kind, cls, W, u, v, r))
    for k, n in sorted(res.items()):
        print(n, *k)
    for b in bad:
        print('FAIL', *b)
    print('ALL OK' if not bad else 'FAILURES: %d' % len(bad))


if __name__ == '__main__':
    main()
