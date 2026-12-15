#!/usr/bin/env python3
"""Round 43, track en: independent check of a chart certificate written by round43_en_c1chart.py (own parser, own
arithmetic; no Singular).  research/round-43-en.md, section 1.

A certificate file holds the generators f_1..f_m of the chart ideal (as Singular printed them) and the cofactors T_1..T_m with
1 = sum T_i f_i over Q(zeta_77).  This script
  (a) re-derives the chart equations independently (numpy-free modular linear algebra over F_p: C = diag(gamma), S0 = 2UW - 1,
      h = C^-4 S0 C^-1 S0 C^-1, the 16 entries of h^2 - nu, the characteristic-polynomial equations) and checks, at random
      points of F_p^vars and for every primitive 77th root of unity w mod p, that the parsed f_i are exactly these polynomials
      (as a multiset of values: each f_i equals one of them);
  (b) checks the identity sum T_i f_i = 1 modulo p at every primitive 77th root mod p (so the identity holds modulo p in
      Z[z]/(Phi_77) after clearing denominators), exactly as polynomials (dictionaries of monomials), for each prime given;
  (c) prints the lcm D of the rational denominators of the T_i (the identity reduces modulo every prime l not dividing D).
usage: python3 -B experiments/round43_en_c1verify.py CERTFILE P1 [P2 ...]
   CERTFILE = <dir>/cert_ORBIT_CHART_VARIANT.txt; the variable list is read from <dir>/lift_ORBIT_CHART_VARIANT.sing
   CERTFILE = <dir>/certe_ORBIT_CHART_VARIANT.txt (written by round43_en_c1lift7.py lifte; ring line in
   <dir>/lifte_ORBIT_CHART_VARIANT.sing): the (nu, tau)-eliminated system; (a) then compares with the 19 values
   (h^2)_ij (i != j), (h^2)_jj - (h^2)_11 (j = 2, 3, 4), e1^2 E2(sc) - e2 tr(sc)^2, e1^3 E3(sc) - e3 tr(sc)^3,
   e1^4 - e4 det(C) tr(sc)^4, trace(h), re-derived here in the same way (e_k = e_k(alpha), E_k = sum of principal k-minors)
usage: python3 -B experiments/round43_en_c1verify.py --two <dir>/cert2a_I_CHART_TAG.txt <dir>/cert2b_I_CHART_TAG.txt P1 [P2 ...]
   two-stage certificate of round43_en_c1lift7.py lift2 (ring lines from <dir>/lift2a_*.sing, <dir>/lift2b_*.sing):
   part 1 (w = zeta_11): J (16 generators), G (standard basis), T1 with G_k = sum_i J_i T1[i,k];
   part 2 (w = zeta_77): generators G' (= G with zeta_11 -> zeta_77^7) and E (3), cofactors with sum = 1.  Checks, for each P:
   (a1) J = the h-generators re-derived here ((h^2)_ij, (h^2)_jj - (h^2)_11, tr h) at 2 random points for each of the 60
   primitive 77th roots omega (zeta_11 -> omega^7); (b1) G_k = sum_i J_i T1[i,k] at 3 random points for each of the 10
   primitive 11th roots (Schwartz-Zippel; T1 is large); (a2) E = the re-derived char-poly generators, and G'(omega) = G(omega^7)
   as polynomials, for all 60 roots; (b2) sum = 1 as polynomials modulo P at all 60 roots; prints the lcm of the denominators
   of each part.
usage: python3 -B experiments/round43_en_c1verify.py --gcd <dir1>/cert2b_I_CHART_TAG1.txt <dir2>/cert2b_I_CHART_TAG2.txt [...]
   (section 1.7) for part-2 files of the same orbit in different monomial orders: the lcm D2 of all rational denominators of
   each file (this parser; ring line from the lift2b_*.sing next to it), and gcd(D2, D2', ...) with its prime factors found
   by trial division up to 10^6 (a remaining cofactor < 10^12 is then prime and printed).  A characteristic l in which the orbit has a point in
   the chart divides 154 * D2 for every one of these certificates (part 1 has no denominators), hence divides 154 * gcd.
"""
import math
import random
import re
import sys
from fractions import Fraction

N = 77


def split_top(s, seps):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if depth == 0 and ch in seps and cur.strip() != '':
            out.append(cur)
            cur = ch if ch in '+-' else ''
            continue
        cur += ch
    if cur.strip():
        out.append(cur)
    return out


def parse_coef(s):
    """'2/3*w^2-1' -> {power: Fraction}"""
    out = {}
    for t in split_top(s.replace(' ', ''), '+-'):
        sign = -1 if t.startswith('-') else 1
        t = t.lstrip('+-')
        k, num = 0, Fraction(1)
        for f in t.split('*'):
            if f.startswith('w'):
                k = int(f[2:]) if f.startswith('w^') else 1
            else:
                num *= Fraction(f)
        out[k] = out.get(k, 0) + sign * num
    return out


def parse_poly(s, var):
    """Singular polynomial string -> {exponent tuple: {w-power: Fraction}}"""
    idx = {v: i for i, v in enumerate(var)}
    poly = {}
    for t in split_top(s.strip(), '+-'):
        t = t.strip()
        sign = -1 if t.startswith('-') else 1
        t = t[1:] if t[0] in '+-' else t
        if t.startswith('('):
            depth = 0
            for j, ch in enumerate(t):
                depth += (ch == '(') - (ch == ')')
                if depth == 0:
                    break
            coef = parse_coef(t[1:j])
            rest = t[j + 1:].lstrip('*')
        else:
            coef, rest = {0: Fraction(1)}, t
        exps = [0] * len(var)
        for f in [f for f in rest.split('*') if f]:
            if f in idx or (f.split('^')[0] in idx):
                v, e = (f.split('^') + ['1'])[:2]
                exps[idx[v]] += int(e)
            else:
                c = Fraction(f)
                coef = {k: c * x for k, x in coef.items()}
        key = tuple(exps)
        cur = poly.setdefault(key, {})
        for k, x in coef.items():
            cur[k] = cur.get(k, 0) + sign * x
    return poly


def red(poly, p, w):
    out = {}
    for m, c in poly.items():
        v = 0
        for k, x in c.items():
            v = (v + x.numerator * pow(x.denominator, -1, p) * pow(w, k, p)) % p
        if v:
            out[m] = (out.get(m, 0) + v) % p
    return out


def mul(a, b, p):
    out = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            out[m] = (out.get(m, 0) + c1 * c2) % p
    return {m: c for m, c in out.items() if c}


def evalp(poly, pt, p):
    s = 0
    for m, c in poly.items():
        t = c
        for x, e in zip(pt, m):
            t = t * pow(x, e, p) % p
        s = (s + t) % p
    return s


# ---- independent re-derivation of the chart equations at a point (modular linear algebra) ----
def mm(A, B, p):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % p for j in range(len(B[0]))] for i in range(len(A))]


def det(M, p):
    M = [r[:] for r in M]
    n, d = len(M), 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c] % p
        inv = pow(M[c][c], -1, p)
        for r in range(c + 1, n):
            f = M[r][c] * inv % p
            for k in range(c, n):
                M[r][k] = (M[r][k] - f * M[c][k]) % p
    return d % p


def esym_minor(M, k, p):
    import itertools
    return sum(det([[M[i][j] for j in S] for i in S], p) for S in itertools.combinations(range(4), k)) % p


CHARTS = {}


def charts():
    e1, e2, e12 = (1, 0), (0, 1), (1, 1)
    out = {'A1': [e1, e2, e12, (1, 'x')], 'A2': [e1, e2, e12, e2]}
    for pair, single in (((0, 1), 2), ((0, 2), 1), ((1, 2), 0)):
        for nm, u4 in (('g', e12), ('p', e1), ('s', e2)):
            rows = [None] * 4
            rows[pair[0]] = e1
            rows[pair[1]] = e1
            rows[single] = e2
            rows[3] = u4
            out['B%d%d%s' % (pair[0] + 1, pair[1] + 1, nm)] = rows
    out['C'] = [e1, e1, e1, e2]
    return out


def solve_W(U, free_vals, free_names, p):
    """W (2x4) with W U = I and the given free entries; unknown entries solved by modular linear algebra"""
    names = ['W%d%d' % (r, i) for r in range(2) for i in range(4)]
    unk = [n for n in names if n not in free_names]
    val = dict(zip(free_names, free_vals))
    # equations: sum_i W[r][i] U[i][s] = delta_rs
    rowsM, rhs = [], []
    for r in range(2):
        for s in range(2):
            coeffs = [0] * len(unk)
            const = 0
            for i in range(4):
                n = 'W%d%d' % (r, i)
                if n in val:
                    const += val[n] * U[i][s]
                else:
                    coeffs[unk.index(n)] += U[i][s]
            rowsM.append([c % p for c in coeffs])
            rhs.append(((1 if r == s else 0) - const) % p)
    # Gauss-Jordan
    M = [rowsM[k] + [rhs[k]] for k in range(4)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if M[r][c] % p)
        M[c], M[piv] = M[piv], M[c]
        inv = pow(M[c][c], -1, p)
        M[c] = [x * inv % p for x in M[c]]
        for r in range(4):
            if r != c and M[r][c]:
                f = M[r][c]
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    for k, n in enumerate(unk):
        val[n] = M[k][4]
    return [[val['W%d%d' % (r, i)] for i in range(4)] for r in range(2)]


TRACE = False
ELIM = False


def chart_values(orbit_data, chart, var, pt, p, w):
    A, C = orbit_data
    vals = dict(zip(var, pt))
    rows = charts()[chart]
    U = [[(vals['x'] if c == 'x' else c) % p for c in r] for r in rows]
    free = [v for v in var if v.startswith('W')]
    W = solve_W(U, [vals[v] for v in free], free, p)
    P = mm(U, W, p)
    S0 = [[(2 * P[i][j] - (i == j)) % p for j in range(4)] for i in range(4)]
    gam = [pow(w, e, p) for e in C]
    ci = [[pow(gam[i], -1, p) if i == j else 0 for j in range(4)] for i in range(4)]
    ci4 = [[pow(ci[i][j], 4, p) for j in range(4)] for i in range(4)]
    h = mm(mm(mm(mm(ci4, S0, p), ci, p), S0, p), ci, p)
    h2 = mm(h, h, p)
    sc = mm(S0, ci, p)
    al = [pow(w, e, p) for e in A]
    import itertools
    e = [sum(math.prod(S) for S in itertools.combinations(al, k)) % p for k in (1, 2, 3, 4)]
    if ELIM:                                   # certe_*: nu and tau eliminated (round43_en_c1lift7.py lifte), trace(h) = 0
        tr = sum(sc[i][i] for i in range(4)) % p
        eqs = [h2[i][j] for i in range(4) for j in range(4) if i != j]
        eqs += [(h2[i][i] - h2[0][0]) % p for i in range(1, 4)]
        eqs.append((e[0] ** 2 * esym_minor(sc, 2, p) - e[1] * tr ** 2) % p)
        eqs.append((e[0] ** 3 * esym_minor(sc, 3, p) - e[2] * tr ** 3) % p)
        eqs.append((e[0] ** 4 - e[3] * math.prod(gam) * tr ** 4) % p)
        eqs.append(sum(h[i][i] for i in range(4)) % p)
        return eqs
    nu, tau = vals['nu'], vals['tau']
    eqs = [(h2[i][j] - (nu if i == j else 0)) % p for i in range(4) for j in range(4)]
    eqs.append((tau * sum(sc[i][i] for i in range(4)) - e[0]) % p)
    eqs.append((tau ** 2 * esym_minor(sc, 2, p) - e[1]) % p)
    eqs.append((tau ** 3 * esym_minor(sc, 3, p) - e[2]) % p)
    eqs.append((pow(tau, 4, p) - e[3] * math.prod(gam)) % p)
    if TRACE:                                  # variant tag ending in T: the extra equation trace(h) = 0
        eqs.append(sum(h[i][i] for i in range(4)) % p)
    return eqs


def main():
    fn = sys.argv[1]
    primes = [int(x) for x in sys.argv[2:]]
    d, base = fn.rsplit('/', 1) if '/' in fn else ('.', fn)
    kind, orbit, chart, variant = base[:-4].split('_')
    global TRACE, ELIM
    TRACE = variant.endswith('T')
    ELIM = kind == 'certe'
    orbit = int(orbit)
    ring = open('%s/%s_%d_%s_%s.sing' % (d, 'lifte' if ELIM else 'lift', orbit, chart, variant)).readline()
    var = re.match(r'ring r=\(0,w\),\(([^)]*)\)', ring).group(1).split(',')
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import round42_en_c1gb as g
    reps = g.orbits(g.UNITS)
    data = reps[orbit][0]
    txt = open(fn).read()
    Itxt, Ttxt = txt.split('CERTIFICATE')
    fs = [parse_poly(s, var) for s in split_top(Itxt.strip(), ',')]
    Ts = [parse_poly(s, var) for s in split_top(Ttxt.strip(), ',')]
    assert len(fs) == len(Ts), (len(fs), len(Ts))
    dens = [x.denominator for T in Ts for c in T.values() for x in c.values()]
    D = 1
    for d in set(dens):
        D = D * d // math.gcd(D, d)
    print('%s: %d generators, %d cofactor terms, lcm of denominators has %d digits' % (fn.rsplit('/', 1)[-1], len(fs),
          sum(len(T) for T in Ts), len(str(D))))
    allok = True
    for p in primes:
        assert p % N == 1 and D % p != 0 and all(pow(x, (p - 1) // 2, p) for x in [2])
        roots = sorted({pow(h, (p - 1) // N, p) for h in range(2, 4000)} - {1})
        roots = [r for r in roots if pow(r, 7, p) != 1 and pow(r, 11, p) != 1]
        assert len(roots) == 60, len(roots)
        enc_ok = id_ok = 0
        rng = random.Random(p)
        for w in roots:
            fr = [red(f, p, w) for f in fs]
            # (a) the parsed generators are the chart equations (independent re-derivation), at 2 random points
            good = True
            for _ in range(2):
                pt = [rng.randrange(p) for _ in var]
                ref = chart_values(data, chart, var, pt, p, w)
                got = [evalp(f, pt, p) for f in fr]
                refm = sorted(v for v in ref if v)       # zero equations are dropped by Singular
                gotm = sorted(v for v in got if v)
                if not set(gotm) <= set(ref) or len(gotm) != len(refm):
                    good = False
            enc_ok += good
            # (b) the identity sum T_i f_i = 1 modulo p, as polynomials
            tot = {}
            for f, T in zip(fr, Ts):
                for m, c in mul(red(T, p, w), f, p).items():
                    tot[m] = (tot.get(m, 0) + c) % p
            tot = {m: c for m, c in tot.items() if c}
            id_ok += (tot == {tuple([0] * len(var)): 1})
        print('  p = %d: encoding matches at %d/60 roots; identity holds at %d/60 roots' % (p, enc_ok, id_ok), flush=True)
        allok &= (enc_ok == 60 and id_ok == 60)
    print('  ALL OK' if allok else '  CHECK FAILED')


def ring_vars(path):
    return re.match(r'ring r=\(0,w\),\(([^)]*)\)', open(path).readline()).group(1).split(',')


def main_two(f1, f2, primes):
    global TRACE, ELIM
    TRACE, ELIM = True, True
    d, base = f1.rsplit('/', 1) if '/' in f1 else ('.', f1)
    kind, orbit, chart, variant = base[:-4].split('_')
    assert kind == 'cert2a'
    orbit = int(orbit)
    var = ring_vars('%s/lift2a_%d_%s_%s.sing' % (d, orbit, chart, variant))
    assert ring_vars('%s/lift2b_%d_%s_%s.sing' % (d, orbit, chart, variant)) == var
    sys.path.insert(0, __file__.rsplit('/', 1)[0])
    import round42_en_c1gb as g
    data = g.orbits(g.UNITS)[orbit][0]
    t1 = open(f1).read()
    Jt, rest = t1.split('GB')
    Gt, Tt = rest.split('T1')
    J = [parse_poly(x, var) for x in split_top(Jt.strip(), ',')]
    G = [parse_poly(x, var) for x in split_top(Gt.strip(), ',')]
    T1 = [parse_poly(x, var) for x in split_top(Tt.strip(), ',')]
    ng = len(G)
    assert len(J) == 16 and len(T1) == 16 * ng, (len(J), len(T1))
    t2 = open(f2).read()
    GEt, T2t = t2.split('CERTIFICATE')
    GE = [parse_poly(x, var) for x in split_top(GEt.strip(), ',')]
    T2 = [parse_poly(x, var) for x in split_top(T2t.strip(), ',')]
    assert len(GE) == ng + 3 and len(T2) == ng + 3, (len(GE), len(T2))

    def lcmden(polys):
        D = 1
        for P in polys:
            for c in P.values():
                for x in c.values():
                    D = D * x.denominator // math.gcd(D, x.denominator)
        return D
    D1, D2 = lcmden(J + G + T1), lcmden(GE + T2)
    print('%s + %s: %d + %d generators; lcm of the denominators: part 1 %d digits, part 2 %d digits'
          % (base, f2.rsplit('/', 1)[-1], len(J), len(GE), len(str(D1)), len(str(D2))), flush=True)
    allok = True
    for p in primes:
        assert p % N == 1 and D1 % p and D2 % p
        roots = sorted({pow(h, (p - 1) // N, p) for h in range(2, 4000)} - {1})
        roots = [r for r in roots if pow(r, 7, p) != 1 and pow(r, 11, p) != 1]
        assert len(roots) == 60
        roots11 = sorted({pow(r, 7, p) for r in roots})
        assert len(roots11) == 10
        rng = random.Random(p)
        a1 = a2 = b2 = 0
        for w in roots:
            z = pow(w, 7, p)
            Jr = [red(f, p, z) for f in J]
            Er = [red(f, p, w) for f in GE[ng:]]
            g1, g2 = True, True
            for _ in range(2):
                pt = [rng.randrange(p) for _ in var]
                ref = chart_values(data, chart, var, pt, p, w)
                href, eref = ref[:15] + ref[18:], ref[15:18]
                if sorted(evalp(f, pt, p) for f in Jr) != sorted(href):
                    g1 = False
                if sorted(evalp(f, pt, p) for f in Er) != sorted(eref):
                    g2 = False
            Gw = [red(f, p, w) for f in GE[:ng]]
            Gz = [red(f, p, z) for f in G]
            if Gw != Gz:
                g2 = False
            a1 += g1
            a2 += g2
            tot = {}
            for f, T in zip(GE, T2):
                for m, c in mul(red(f, p, w), red(T, p, w), p).items():
                    tot[m] = (tot.get(m, 0) + c) % p
            tot = {m: c for m, c in tot.items() if c}
            b2 += (tot == {tuple([0] * len(var)): 1})
        b1 = 0
        for z in roots11:
            Jr = [red(f, p, z) for f in J]
            Gr = [red(f, p, z) for f in G]
            Tr = [red(f, p, z) for f in T1]
            good = True
            for _ in range(3):
                pt = [rng.randrange(p) for _ in var]
                jv = [evalp(f, pt, p) for f in Jr]
                for k in range(ng):
                    if (sum(jv[i] * evalp(Tr[i * ng + k], pt, p) for i in range(16)) - evalp(Gr[k], pt, p)) % p:
                        good = False
            b1 += good
        ok = a1 == 60 and b1 == 10 and a2 == 60 and b2 == 60
        allok &= ok
        print('  p = %d: (a1) J matches at %d/60 roots; (b1) G = J T1 at %d/10 roots of order 11 (3 random points each); '
              '(a2) E and G\' match at %d/60 roots; (b2) identity at %d/60 roots%s' % (p, a1, b1, a2, b2, '' if ok else '  FAILED'),
              flush=True)
    print('  ALL OK' if allok else '  CHECK FAILED')


def main_gcd(files):
    from math import gcd
    g = 0
    for f in files:
        d, base = f.rsplit('/', 1) if '/' in f else ('.', f)
        assert base.startswith('cert2b_')
        var = ring_vars('%s/lift2b_%s.sing' % (d, base[len('cert2b_'):-4]))
        a, b = open(f).read().split('CERTIFICATE')
        D = 1
        for part in (a, b):
            for x in split_top(part.strip(), ','):
                for coef in parse_poly(x, var).values():
                    for q in coef.values():
                        D = D * q.denominator // math.gcd(D, q.denominator)
        print('%s: lcm of the denominators D2 has %d digits' % (base, len(str(D))), flush=True)
        g = gcd(g, D)
    fac, n, q = [], g, 2
    while q < 10 ** 6 and n > 1:
        while n % q == 0:
            fac.append(q)
            n //= q
        q += 1 if q == 2 else 2
    if n == 1:
        rest = ''
    elif n < 10 ** 12:   # no prime factor below 10^6, so n is prime
        rest = ' * %d (prime)' % n
    else:
        rest = ' * [cofactor of %d digits]' % len(str(n))
    print('gcd = %s%s' % (' * '.join(map(str, fac)) or '1', rest))


if __name__ == '__main__':
    if sys.argv[1] == '--gcd':
        main_gcd(sys.argv[2:])
    elif sys.argv[1] == '--two':
        main_two(sys.argv[2], sys.argv[3], [int(x) for x in sys.argv[4:]])
    else:
        main()
