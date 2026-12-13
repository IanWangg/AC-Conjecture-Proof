#!/usr/bin/env python3
"""Round 32, track mech2: anatomy of escape certificates (frozen-family runs, relator classes, Alexander
polynomials, and the hidden reflection of every T(2,n) relator compared with the certified matrix h).

For each certificate (round24 coordinator format: start, moves, automorphism.matrix) the script
1. replays the moves and splits the path into maximal runs in which one relator is unchanged (cyclically);
2. prints, per run, the Whitehead class of the frozen relator (T(p,q) or oN = non-torus of minimal length N),
   its length in the certificate, and for non-torus relators whether the Alexander polynomial (Fox calculus,
   Delta = phi(dw/dx)(t-1)/(phi(y)-1)) equals that of a torus knot ("fake torus");
3. for the first occurrence of every T(2,n) relator, computes the matrix of its hidden reflection
   psi beta_n psi^-1 (beta_n : x -> x, y -> y^-1 x^-n; psi(x^n y^2) ~ t, found by Whitehead reduction) in the
   certificate's coordinates, and reports whether it equals +h or -h.
The GAP re-check of the key identities is experiments/round32_mech2_reflverify.py.
Usage: python3 round32_mech2_anatomy.py CERT.json [CERT.json ...]
"""
import sys, json
from math import gcd
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round28_finiteness_bridgecheck import red, cycred, canon, subst, mk, classify, apply_move
import round32_mech2_reflverify as RV
import sympy as sp
T = sp.symbols('t')

def load_states(fn):
    c = json.load(open(fn)); t = [red(w) for w in c['start']]; st = [tuple(t)]
    for m in c['moves']:
        apply_move(t, m); st.append(tuple(t))
    return c, st

def runs_of(states):
    keys = [tuple(canon(cycred(w)) for w in s) for s in states]
    runs, i, n = [], 0, len(states)
    while i < n - 1:
        if keys[i] == keys[i + 1]: i += 1; continue
        if keys[i][0] == keys[i + 1][0]: j = 0
        elif keys[i][1] == keys[i + 1][1]: j = 1
        else: i += 1; continue
        k = i
        while k < n - 1 and keys[k + 1][j] == keys[i][j]: k += 1
        runs.append((j, i, k)); i = k
    return runs

def _norm(expr):
    n, d = sp.fraction(sp.cancel(sp.together(expr)))
    d = sp.Poly(sp.expand(d), T).all_coeffs()
    while d and d[-1] == 0: d.pop()
    if len(d) != 1: return None
    co = sp.Poly(sp.expand(n), T).all_coeffs()
    while co and co[-1] == 0: co.pop()
    while co and co[0] == 0: co.pop(0)
    if co and co[0] < 0: co = [-c for c in co]
    return tuple(co)

def alexander(w):
    """Alexander polynomial of <x,y | w> (abelianisation Z): phi(x) = t^(ey), phi(y) = t^(-ex);
    Delta = phi(dw/dx)(t-1)/(phi(y)-1), or phi(dw/dy)(t-1)/(phi(x)-1) when phi(y) = 1."""
    w = cycred(w)
    ex = w.count('x') - w.count('X'); ey = w.count('y') - w.count('Y')
    if gcd(ex, ey) != 1: return None
    px, py = ey, -ex
    use_x = py != 0
    cur = 0; d = 0
    for c in w:
        if c == 'x':
            if use_x: d += T ** cur
            cur += px
        elif c == 'X':
            cur -= px
            if use_x: d -= T ** cur
        elif c == 'y':
            if not use_x: d += T ** cur
            cur += py
        else:
            cur -= py
            if not use_x: d -= T ** cur
    return _norm(d * (T - 1) / ((T ** py - 1) if use_x else (T ** px - 1)))

TOR = {}
for p in range(2, 30):
    for q in range(p + 1, 80):
        if gcd(p, q) == 1 and (p - 1) * (q - 1) <= 160:
            TOR.setdefault(_norm((T ** (p * q) - 1) * (T - 1) / ((T ** p - 1) * (T ** q - 1))), (p, q))

def refl_matrix(rel):
    n = int(classify(rel)[4:-1])
    w1, m, mi = RV.minimise_with_inverse(rel)
    lam, lami = RV.level_find('x' * n + 'yy', canon(w1))
    psi, psii = RV.compose(lam, mi), RV.compose(m, lami)
    rho = RV.compose(RV.compose(psii, mk('x', 'Y' + 'X' * n)), psi)
    ev = lambda w: (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
    (a, c), (b, d) = ev(rho['x']), ev(rho['y'])
    return [[a, b], [c, d]], n

def main():
    for fn in sys.argv[1:]:
        c, st = load_states(fn)
        h = c['automorphism']['matrix']
        print('==', fn.split('/')[-1], len(st) - 1, 'moves; start', c['start'], '; h =', h)
        for (j, a, b) in runs_of(st):
            w = cycred(st[a][j]); cl = classify(w)
            tag = cl if cl.startswith('T(') else 'o' + cl.split()[1]
            extra = ''
            if not cl.startswith('T('):
                al = alexander(w)
                if al in TOR: extra = '  Alexander polynomial = that of T%s (fake torus?)' % (TOR[al],)
            print('   states %3d-%3d  frozen %-7s length %3d%s' % (a, b, tag, len(w), extra))
        seen = set()
        for i, s in enumerate(st):
            for k in (0, 1):
                w = cycred(s[k]); key = canon(w)
                if key in seen or not classify(w).startswith('T(2,'): continue
                seen.add(key)
                M, n = refl_matrix(w)
                neg = [[-M[0][0], -M[0][1]], [-M[1][0], -M[1][1]]]
                print('   first at state %3d: T(2,%d) relator of length %3d, hidden reflection %s %s'
                      % (i, n, len(w), M, '= +h' if M == h else ('= -h' if neg == h else '')))

if __name__ == '__main__':
    main()
