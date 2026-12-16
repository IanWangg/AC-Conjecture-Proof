#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §2): Fricke trace polynomials of words in F(x, y).
tr w(A, B) for A, B in SL(2) is a polynomial in a = tr A, b = tr B, c = tr AB (Fricke-Vogt).  Recursion on the cyclic
syllable form: a syllable x^m with m != 1 is rewritten by Cayley-Hamilton, x^m = U_{m-1}(a) x - U_{m-2}(a) I (U = Chebyshev
polynomials of the second kind, extended to negative indices by U_{k-2} = a U_{k-1} - U_k); removing a syllable merges its
neighbours; words with all exponents 1 are (xy)^k with trace T_k(c).  Memoised on the canonical cyclic word (rotation and
inversion; tr w^-1 = tr w in SL(2)).  Polynomials are dicts {(i, j, k): int coefficient} for a^i b^j c^k.
Self-check (--check): compares with numerical traces of random SL(2, Q) matrices (exact Fractions).
usage: round54_en_trpoly.py WORD [WORD ...]        -> prints Singular-syntax polynomials
       round54_en_trpoly.py --check WORD ...       -> random exact check
       round54_en_trpoly.py --ideal W eps          -> Singular ideal generators tr W - 2eps, tr Wx - eps a, tr Wy - eps b, tr Wxy - eps c
"""
import sys, random
from fractions import Fraction
sys.setrecursionlimit(100000)

def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0: del r[k]
    return r
def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}
ONE = {(0, 0, 0): 1}; TWO = {(0, 0, 0): 2}
VAR = {'x': {(1, 0, 0): 1}, 'y': {(0, 1, 0): 1}, 'c': {(0, 0, 1): 1}}

_U = {}
def U(var, k):
    """Chebyshev U_k(t) for t = trace variable var, any integer k."""
    key = (var, k)
    if key in _U: return _U[key]
    t = VAR[var]
    if k == -1: r = {}
    elif k == 0: r = ONE
    elif k > 0: r = padd(pmul(t, U(var, k - 1)), U(var, k - 2), -1)
    else: r = padd(pmul(t, U(var, k + 1)), U(var, k + 2), -1)   # U_k = t U_{k+1} - U_{k+2}
    _U[key] = r; return r
def T(var, k):
    """tr g^k (= 2 T_k(t/2), Chebyshev first kind): from g^k = U_{k-1} g - U_{k-2} I."""
    k = abs(k)
    if k == 0: return TWO
    return padd(pmul(VAR[var], U(var, k - 1)), U(var, k - 2), -2)   # tr g^k = t U_{k-1} - 2 U_{k-2}

def syll(w):
    """word string over x X y Y -> list of [letter, exponent] syllables (free reduction applied)"""
    st = []
    for ch in w:
        l, e = ch.lower(), (1 if ch.islower() else -1)
        if st and st[-1][0] == l:
            st[-1][1] += e
            if st[-1][1] == 0: st.pop()
        else: st.append([l, e])
    return st
def cyc(s):
    """cyclic reduction of a syllable list"""
    s = [list(t) for t in s if t[1] != 0]
    changed = True
    while changed:
        changed = False
        # merge adjacent equal letters (linear)
        out = []
        for l, e in s:
            if out and out[-1][0] == l:
                out[-1][1] += e
                if out[-1][1] == 0: out.pop()
            else: out.append([l, e])
        s = out
        if len(s) >= 2 and s[0][0] == s[-1][0]:
            s[0][1] += s[-1][1]; s.pop()
            if s[0][1] == 0: s.pop(0)
            changed = True
    return s
def key(s):
    """canonical key of a cyclic syllable list up to rotation and inversion"""
    n = len(s)
    if n == 0: return ()
    reps = []
    inv = [(l, -e) for l, e in reversed(s)]
    for t in (s, inv):
        tt = [tuple(z) for z in t]
        for i in range(n): reps.append(tuple(tt[i:] + tt[:i]))
    return min(reps)
_memo = {}
def tr(s):
    s = cyc(s)
    k = key(s)
    if k in _memo: return _memo[k]
    n = len(s)
    if n == 0: r = TWO
    elif n == 1:
        l, m = s[0]; r = T(l, m)
    else:
        idx = next((i for i, (l, e) in enumerate(s) if e != 1), None)
        if idx is None:
            # all exponents 1, alternating x y: (xy)^(n/2)
            r = T('c', n // 2)
        else:
            l, m = s[idx]
            s1 = [list(t) for t in s]; s1[idx][1] = 1
            s0 = [list(t) for i, t in enumerate(s) if i != idx]
            r = padd(pmul(U(l, m - 1), tr(s1)), pmul(U(l, m - 2), tr(s0)), -1)
    _memo[k] = r
    return r
def trw(w): return tr(syll(w))

def sing(p):
    if not p: return '0'
    terms = []
    for (i, j, k), v in sorted(p.items(), reverse=True):
        mon = '*'.join(([f'a^{i}'] if i else []) + ([f'b^{j}'] if j else []) + ([f'c^{k}'] if k else []))
        terms.append(f'({v})' + ('*' + mon if mon else ''))
    return '+'.join(terms)

def evalp(p, a, b, c):
    return sum(v * a ** i * b ** j * c ** k for (i, j, k), v in p.items())
def mmul(m, n):
    return [[m[0][0] * n[0][0] + m[0][1] * n[1][0], m[0][0] * n[0][1] + m[0][1] * n[1][1]],
            [m[1][0] * n[0][0] + m[1][1] * n[1][0], m[1][0] * n[0][1] + m[1][1] * n[1][1]]]
def minv(m): return [[m[1][1], -m[0][1]], [-m[1][0], m[0][0]]]
def rand_sl2():
    while True:
        a, b, c = [Fraction(random.randint(-9, 9), random.randint(1, 5)) for _ in range(3)]
        if a != 0:
            d = (1 + b * c) / a
            return [[a, b], [c, d]]
def evalword(w, A, B):
    g = {'x': A, 'X': minv(A), 'y': B, 'Y': minv(B)}
    r = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    for ch in w: r = mmul(r, g[ch])
    return r

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--check':
        bad = 0
        for w in args[1:]:
            p = trw(w)
            for _ in range(5):
                A, B = rand_sl2(), rand_sl2()
                a, b = A[0][0] + A[1][1], B[0][0] + B[1][1]; AB = mmul(A, B); c = AB[0][0] + AB[1][1]
                M = evalword(w, A, B)
                if evalp(p, a, b, c) != M[0][0] + M[1][1]: bad += 1
            print(w, 'terms', len(p), 'deg', max((sum(k) for k in p), default=0), 'BAD' if bad else 'ok')
        sys.exit(1 if bad else 0)
    if args and args[0] == '--ideal':
        W, eps = args[1], int(args[2])
        gens = [padd(trw(W), {(0, 0, 0): 2 * eps}, -1), padd(trw(W + 'x'), {(1, 0, 0): eps}, -1),
                padd(trw(W + 'y'), {(0, 1, 0): eps}, -1), padd(trw(W + 'xy'), {(0, 0, 1): eps}, -1)]
        print(',\n'.join(sing(g) for g in gens))
        sys.exit(0)
    for w in args: print(sing(trw(w)))
