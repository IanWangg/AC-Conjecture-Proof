#!/usr/bin/env python3
"""Round 44 twfam (research/round-44-twfam.md, Section 2): the J_g table of Round 43 extended to |g| <= L (default 7).

J_g = <x, y | g T g^-1 t^-1>, T = x^5 y^2 = xxxxxyy, t = XYYYXyy.  For every reduced g with |g| <= L the cyclic word
u_g = g T g^-1 t^-1 is reduced and canonicalised (least rotation of u or u^-1); the classes of u_g are listed once.
Per class: Brown's test for f = (3, -7) (unique max and unique min of f along the cyclic path), the Alexander polynomial
Delta = (d u/d x)^phi (s - 1)/(s^-7 - 1) (phi(x) = s^3, phi(y) = s^-7) computed with integer coefficient lists (no
sympy), its factorisation over Z (sympy.factor_list), and the verdict of Theorem 2 (Round 43):
  CLOSED       fibred and no proper factor of Delta that is monic with value +-1 at s = 1,
  fibred-open  fibred with such a factor,
  not-fibred   Brown's test fails.
This re-implements the Round 43 script (round43_twfam_jg.py) without the Whitehead canonical forms (too slow at L = 7);
for L <= 5 the verdicts must agree with results/round43_twfam_jg5.txt (checked in --compare mode).
usage: python3 experiments/round44_twfam_jg7.py L OUT.txt [UG.g]
  writes the table to OUT.txt and (optionally) the GAP input UG := [...] for experiments/round43_twfam_jgcheck.g
"""
import sys, itertools
import sympy as sp

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
T = 'xxxxxyy'
t = 'XYYYXyy'
FX, FY = 3, -7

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

def cyc_canon(w):
    w = cred(w)
    v = winv(w)
    return min(min(w[i:] + w[:i] for i in range(len(w))), min(v[i:] + v[:i] for i in range(len(v))))

def heights(w):
    vals = []
    e = 0
    for c in w:
        vals.append(e)
        e += {'x': FX, 'X': -FX, 'y': FY, 'Y': -FY}[c]
    assert e == 0
    return vals

def brown(w):
    v = heights(w)
    return v.count(max(v)) == 1 and v.count(min(v)) == 1

def alex_coeffs(w):
    """Delta as an integer coefficient list (lowest degree first), normalised: shift to start at s^0, leading
    coefficient positive."""
    # Fox derivative in x: sum over x-letters of +s^{h} (x at height h), X-letters of -s^{h-3}
    v = heights(w)
    terms = {}
    for c, h in zip(w, v):
        if c == 'x':
            terms[h] = terms.get(h, 0) + 1
        elif c == 'X':
            terms[h - 3] = terms.get(h - 3, 0) - 1
    lo = min(terms)
    hi = max(terms)
    p = [terms.get(i, 0) for i in range(lo, hi + 1)]      # Fox derivative times s^-lo
    # multiply by (s - 1)
    q = [0] * (len(p) + 1)
    for i, a in enumerate(p):
        q[i + 1] += a
        q[i] -= a
    # divide by (s^-7 - 1) = -s^-7 (s^7 - 1): divide q by (s^7 - 1) exactly (units dropped)
    # long division by s^7 - 1, from the top
    q = q[:]
    n = len(q) - 1
    quo = [0] * max(n - 7 + 1, 1)
    for i in range(n, 6, -1):
        a = q[i]
        if a:
            quo[i - 7] += a
            q[i] -= a
            q[i - 7] += a
    assert all(c == 0 for c in q), ('not divisible', w)
    while quo and quo[-1] == 0:
        quo.pop()
    while quo and quo[0] == 0:
        quo.pop(0)
    if quo and quo[-1] < 0:
        quo = [-c for c in quo]
    return quo

s = sp.symbols('s')

def factor_info(cf):
    D = sp.Poly(list(reversed(cf)), s)
    n = D.degree()
    c, fl = sp.factor_list(D.as_expr(), s)
    facs = []
    for f, e in fl:
        facs += [sp.Poly(f, s)] * e
    facs = [f for f in facs if f.degree() > 0]
    proper = []
    seen = set()
    for mask in range(1, 2 ** len(facs) - 1):
        prod = sp.Poly(1, s)
        for i, f in enumerate(facs):
            if mask >> i & 1:
                prod = prod * f
        d = prod.degree()
        if 0 < d < n and abs(prod.LC()) == 1 and abs(prod.TC()) == 1 and abs(prod.eval(1)) == 1:
            key = tuple(prod.all_coeffs())
            if key not in seen:
                seen.add(key)
                proper.append(prod)
    return n, facs, proper

def main():
    L = int(sys.argv[1])
    out = open(sys.argv[2], 'w')
    ugfile = sys.argv[3] if len(sys.argv) > 3 else None
    words = ['']
    frontier = ['']
    for n in range(1, L + 1):
        nf = []
        for w in frontier:
            for c in 'xXyY':
                if w and w[-1] == INV[c]:
                    continue
                nf.append(w + c)
        words += nf
        frontier = nf
    classes = {}
    for g in words:
        u = cred(g + T + winv(g) + winv(t))
        k = cyc_canon(u)
        classes.setdefault(k, []).append(g)
    out.write('# Round 44 twfam: python3 experiments/round44_twfam_jg7.py %d\n' % L)
    out.write('# %d reduced g with |g| <= %d, %d conjugacy classes of u_g\n' % (len(words), L, len(classes)))
    stats = {'CLOSED': 0, 'fibred-open': 0, 'not-fibred': 0}
    byshort = {}
    nmonicnf = 0
    irr_nf = 0
    order = sorted(classes.items(), key=lambda kv: (min(len(g) for g in kv[1]), len(kv[0]), kv[0]))
    ug = []
    for k, gs in order:
        gmin = min(gs, key=lambda g: (len(g), g))
        fib = brown(k)
        cf = alex_coeffs(k)
        n, facs, proper = factor_info(cf)
        monic = abs(cf[0]) == 1 and abs(cf[-1]) == 1
        if fib and not proper:
            verdict = 'CLOSED'
        elif fib:
            verdict = 'fibred-open'
        else:
            verdict = 'not-fibred'
            if monic:
                nmonicnf += 1
            if len(facs) == 1:
                irr_nf += 1
        stats[verdict] += 1
        lg = len(gmin)
        byshort.setdefault(lg, {'CLOSED': 0, 'fibred-open': 0, 'not-fibred': 0})
        byshort[lg][verdict] += 1
        ug.append(k)
        fstr = '*'.join('(' + str(f.as_expr()).replace(' ', '') + ')' for f in facs)
        pstr = ','.join(str(p.as_expr()).replace(' ', '') for p in proper)
        out.write('g=%-7s |g|=%d |u_g|=%2d u_g=%s fibred=%d monic=%d deg=%2d nfac=%d proper=%d %s Delta=%s%s\n' %
                  (gmin or '1', lg, len(k), k, fib, monic, n, len(facs), len(proper), verdict, fstr,
                   ('  proper_factors=' + pstr) if proper else ''))
    out.write('# summary: %d classes; CLOSED %d, fibred-open %d, not-fibred %d (of which monic %d, irreducible %d)\n' %
              (len(classes), stats['CLOSED'], stats['fibred-open'], stats['not-fibred'], nmonicnf, irr_nf))
    cum = {'CLOSED': 0, 'fibred-open': 0, 'not-fibred': 0}
    for lg in sorted(byshort):
        for v in cum:
            cum[v] += byshort[lg][v]
        out.write('# shortest |g| = %d: new classes CLOSED %d fibred-open %d not-fibred %d; cumulative (|g| <= %d): %d / %d / %d of %d\n' %
                  (lg, byshort[lg]['CLOSED'], byshort[lg]['fibred-open'], byshort[lg]['not-fibred'], lg,
                   cum['CLOSED'], cum['fibred-open'], cum['not-fibred'], sum(cum.values())))
    out.close()
    if ugfile:
        with open(ugfile, 'w') as f:
            f.write('UG := [' + ', '.join('"%s"' % k for k in ug) + '];\n')

if __name__ == '__main__':
    main()
