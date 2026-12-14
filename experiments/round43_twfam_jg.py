#!/usr/bin/env python3
"""Round 43 twfam (research/round-43-twfam.md, Section 2): the one-relator groups J_g = <x, y | g T g^-1 = t>,
T = x^5 y^2, t = XYYYXyy, for all reduced g with |g| <= L.

For each g: u_g = g T g^-1 t^-1 (cyclically reduced); classes modulo conjugacy of u_g (this contains the double coset
<t> g <T>); Whitehead-minimal length, syllable count and an Aut(F2)-canonical form of u_g (all minimal words up to
rotation, inversion and the 8 letter symmetries, lexicographically least); the Alexander polynomial
Delta_g = (d u_g / d x)^f (s - 1) / (s^f(y) - 1) for f(x) = 3, f(y) = -7 (H_1(J_g) = Z); and the necessary condition of
Proposition 2.4 (Delta_w | Delta_g for a member w with u_g in <<w>>), evaluated on the known members (Round 40/41).
usage: python3 experiments/round43_twfam_jg.py [L]
"""
import sys, itertools
import sympy as sp

L = int(sys.argv[1]) if len(sys.argv) > 1 else 3
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}

def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]:
            s.pop()
        else:
            s.append(c)
    return ''.join(s)

def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w

def winv(w):
    return ''.join(INV[c] for c in reversed(w))

def sub(aut, w):
    d = {'x': aut[0], 'X': winv(aut[0]), 'y': aut[1], 'Y': winv(aut[1])}
    return red(''.join(d[c] for c in w))

def rots(w):
    return [w[i:] + w[:i] for i in range(len(w))] or ['']

def cyc_canon(w):
    w = cred(w)
    return min(rots(w) + rots(winv(w)))

# all Whitehead automorphisms of F2 of the second kind (up to inner): multiplier a, set of letters
WH = []
for a in 'xXyY':
    b = 'y' if a in 'xX' else 'x'
    B = INV[b]
    # images of b: b -> b a, b -> a^-1 b, b -> a^-1 b a
    A = INV[a]
    for img in (b + a, A + b, A + b + a):
        if b == 'y':
            WH.append(('x', img))
        else:
            WH.append((img, 'y'))
SYM = []
for perm in ((0, 1), (1, 0)):
    for sx in (1, -1):
        for sy in (1, -1):
            gx = 'x' if sx == 1 else 'X'
            gy = 'y' if sy == 1 else 'Y'
            im = (gx, gy) if perm == (0, 1) else (gy, gx)
            SYM.append(im)

def wmin_all(w):
    w = cred(w)
    while True:
        best = w
        for a in WH:
            v = cred(sub(a, w))
            if len(v) < len(best):
                best = v
        if len(best) == len(w):
            break
        w = best
    n = len(w)
    seen = {cyc_canon(w)}
    fr = [w]
    while fr:
        nf = []
        for u in fr:
            for a in WH + SYM:
                v = cred(sub(a, u))
                assert len(v) >= n
                if len(v) == n:
                    k = cyc_canon(v)
                    if k not in seen:
                        seen.add(k); nf.append(k)
        fr = nf
        if len(seen) > 20000:
            break
    return n, min(seen), len(seen)

def syllables(w):
    w = cred(w)
    if not w:
        return 0
    k = sum(1 for i in range(len(w)) if (w[i] in 'xX') != (w[i - 1] in 'xX'))
    return k if k else 1

s = sp.symbols('s')
FX, FY = 3, -7

def fox_x(w):
    """(d w / d x)^f as a Laurent polynomial in s."""
    res = 0
    pref = 0  # f-degree of the prefix
    for c in w:
        if c == 'x':
            res += s ** pref
            pref += FX
        elif c == 'X':
            pref -= FX
            res -= s ** pref
        elif c == 'y':
            pref += FY
        else:
            pref -= FY
    return sp.expand(res)

def alex(w):
    """Delta = (d w/d x)^f (s - 1) / (s^f(y) - 1), normalised (Laurent unit +-s^k removed)."""
    num = sp.expand(fox_x(w) * s ** 400)                     # polynomial
    den = sp.expand((s ** FY - 1) * s ** 7)                  # = 1 - s^7
    q, r = sp.div(sp.expand(num * (s - 1)), den, s)
    assert r == 0, ('Fox derivative not divisible', w)
    pq = sp.Poly(q, s)
    coeffs = pq.all_coeffs()
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    if coeffs and coeffs[0] < 0:
        coeffs = [-c for c in coeffs]
    return sp.factor(sp.Poly(coeffs, s).as_expr()) if coeffs else 0


def brown(w):
    """Brown's criterion for the epimorphism f = (3, -7): J' = ker f is finitely generated iff the maximum and the
    minimum of f along the closed path of the cyclic word w are each attained at exactly one vertex."""
    vals = []
    v = 0
    for c in w:
        vals.append(v)
        v += {'x': FX, 'X': -FX, 'y': FY, 'Y': -FY}[c]
    assert v == 0
    return vals.count(max(vals)) == 1 and vals.count(min(vals)) == 1

def factor_info(D):
    """factors of Delta over Z; 'closed' iff no factor product of degree strictly between 0 and deg Delta is monic
    with value +-1 at s = 1 (Theorem 2.3)."""
    P = sp.Poly(D, s)
    n = P.degree()
    c, fl = sp.factor_list(D, s)
    facs = []
    for f, e in fl:
        facs += [sp.Poly(f, s)] * e
    proper = []
    for mask in range(1, 2 ** len(facs) - 1):
        prod = sp.Poly(1, s)
        for i, f in enumerate(facs):
            if mask >> i & 1:
                prod = prod * f
        d = prod.degree()
        if 0 < d < n and abs(prod.LC()) == 1 and abs(prod.TC()) == 1 and abs(prod.eval(1)) == 1:
            proper.append(prod.as_expr())
    return n, len(facs), proper

T = 'xxxxxyy'
t = 'XYYYXyy'

def main():
    words = ['']
    for n in range(1, L + 1):
        words += [''.join(p) for p in itertools.product('xXyY', repeat=n) if red(''.join(p)) == ''.join(p)]
    classes = {}
    for g in words:
        u = cred(g + T + winv(g) + winv(t))
        k = cyc_canon(u)
        classes.setdefault(k, []).append(g)
    print('# Round 43 twfam: python3 experiments/round43_twfam_jg.py %d' % L)
    print('# %d reduced g with |g| <= %d, %d conjugacy classes of u_g' % (len(words), L, len(classes)))
    autclasses = {}
    rows = []
    for k, gs in sorted(classes.items(), key=lambda kv: (len(kv[0]), kv[0])):
        n, canon, nmin = wmin_all(k)
        D = alex(k)
        autclasses.setdefault(canon, []).append(gs[0])
        fib = brown(k)
        deg, nf, proper = factor_info(D)
        monic = abs(sp.Poly(D, s).LC()) == 1 and abs(sp.Poly(D, s).TC()) == 1
        closed = fib and not proper
        rows.append((gs, k, n, canon, nmin, D, fib, closed))
        print('g=%-4s |u_g|=%2d u_g=%s  wmin=%2d syl=%2d  fibred=%d monic=%d deg=%2d factors=%d proper_monic_divisors=%d  %s  Delta=%s' %
              (gs[0] or '1', len(k), k, n, syllables(canon), fib, monic, deg, nf, len(proper),
               'CLOSED' if closed else ('fibred-open' if fib else 'not-fibred'), D))
    print('# summary: %d classes of u_g; fibred %d; CLOSED (fibred, no proper monic divisor of Delta with |Delta(1)| = 1) %d'
          % (len(rows), sum(r[6] for r in rows), sum(r[7] for r in rows)))
    print('# %d Aut-classes of relators (J_g up to isomorphism by Aut-equivalence)' % len(autclasses))
    for c, gs in sorted(autclasses.items(), key=lambda kv: (len(kv[0]), kv[0])):
        print('AUTCLASS %s  syl=%d  g: %s' % (c, syllables(c), ' '.join(g or '1' for g in gs)))

if __name__ == '__main__':
    main()
