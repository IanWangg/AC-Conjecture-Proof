#!/usr/bin/env python3
"""Round 43, track en: attempts at chart A1 of C1 type (4,4,8) over a number field (research/round-43-en.md, section 1.6).
Needs Singular 4.  Work files in $EN43 (default ./c1chart_work).
  * lifte (used in the report): the chart system over Q(zeta_77) exactly as in round43_en_c1chart.py, with trace(h) = 0, after
    eliminating nu and tau (19 generators in the W-variables and x; see the mode description below).
  * lift / liftp (tried, slower than Q(zeta_77) on charts A2 and B12g of orbit 4, not used for any claim): Galois descent
    to a field of degree 20, with s as a ring variable over Q(zeta_11) (lift) or in a primitive element (liftp).

Galois descent of the 7-part.  If the alpha-set of the orbit representative (exponents a of zeta_7) is stable under
multiplication by the quadratic residues {1, 2, 4} mod 7, then e_k(alpha) lies in Q(sqrt(-7)) = Q(s), where
    s = zeta_7^3 + zeta_7^5 + zeta_7^6   (the non-residue period; the residue period is eta = -1 - s; s^2 + s + 2 = 0),
and the chart system of experiments/round43_en_c1chart.py (C = diag(zeta_11^c), the same chart normal forms, the same
substitution for W U = I_2, optionally trace(h) = 0) is defined over Q(zeta_11)(s): degree 20 instead of 60.  Here s is
kept as a ring VARIABLE and s^2 + s + 2 is the first generator, so the coefficient field is Q(zeta_11) (degree 10; the
Singular parameter is called w and means zeta_11 in this file).
Certificate: 1 = sum T_i f_i in Q(zeta_11)[s, vars] with f_1 = s^2 + s + 2.  For a prime l not dividing 154 * D (D = lcm of
the rational denominators of the T_i), reduce modulo l, send zeta_11 to any primitive 11th root and s to either root of
s^2 + s + 2 in F_l-bar: no common zero.  These choices run through all 60 Galois conjugates of the representative
(sigma_j fixes s if j is a square mod 7 and exchanges s and eta otherwise; it moves zeta_11 to zeta_11^j), i.e. through
the whole Galois orbit.  Orbit 4 (alpha = zeta_7^{0,1,2,4}, gamma = zeta_11^{0,1,2,3}) qualifies.
modes:
    fp P I CHART [--trace] [--order=V1.V2...]           over F_P (P = 1 mod 11), certificate size and time only
    lift I CHART [--trace] [--order=V1.V2...] [--timeout=S]
                                                        over Q(zeta_11): lift(I, 1) (no separate std), Singular checks
                                                        matrix(I)*T == 1, certificate written to $EN43/cert7_I_CHART_TAG.txt
    verify CERTFILE P [P ...]                           independent check (own parser and own derivation of the equations,
                                                        experiments/round43_en_c1verify.py): P = 1 mod 77; the parsed
                                                        generators equal the derived chart equations at random points
                                                        (s set to its value) for all 60 primitive 77th roots, and
                                                        sum T_i f_i = 1 holds as polynomials in (s, vars) over F_P at all
                                                        10 primitive 11th roots
    dens CERTFILE                                       lcm of the denominators, factored
    liftp I CHART [--trace] [--order=V1.V2...] [--timeout=S]
                                                        the same chart system over K = Q(zeta_77)^H, H = {1, 23, 67}
                                                        (the residues mod 7 that are 1 mod 11), degree 20, written in a
                                                        primitive element theta = zeta + zeta^23 + zeta^67 (Singular
                                                        parameter w = theta, minpoly = its minimal polynomial, computed
                                                        here); zeta_11 and s are polynomials in theta with denominators
                                                        2^7 * 23 (printed); certificate $EN43/certp_I_CHART_TAG.txt.
                                                        For l not dividing 2*7*11*23*D: reduce, send theta to a root of
                                                        its minimal polynomial mod l (separable: disc = 2^90 7^10 11^18
                                                        23^18) -- the 20 roots give all 20 pairs (zeta_11, s), i.e. the
                                                        whole Galois orbit.  Characteristics 2, 7, 11, 23 are excluded
                                                        separately (Round 42).
    verifyp CERTFILE P [P ...]                          independent check of a liftp certificate (as verify, at the 20
                                                        values theta(omega) for the 60 primitive 77th roots omega mod P)
    lifte I CHART [--order=V1.V2...] [--Dp] [--timeout=S]
                                                        over Q(zeta_77) (minpoly Phi_77, the encoding of round43_en_c1chart.py
                                                        with trace(h) = 0) after eliminating nu and tau: the 19 generators
                                                        are the 12 off-diagonal entries of h^2, the 3 differences
                                                        (h^2)_jj - (h^2)_11, e1^2 E2(sc) - e2 tr(sc)^2, e1^3 E3(sc) - e3 tr(sc)^3,
                                                        e1^4 - e4 det(C) tr(sc)^4 (e_k = e_k(alpha), E_k = sum of principal
                                                        k-minors) and trace(h).  Each lies in the ideal of the chart system
                                                        (e1^k E_k(sc) - e_k tr(sc)^k = tr(sc)^k (tau^k E_k(sc) - e_k)
                                                        + E_k(sc) (e1^k - (tau tr(sc))^k) for k = 2, 3, and
                                                        e1^4 - e4 det(C) tr(sc)^4 = (e1^4 - (tau tr(sc))^4)
                                                        + tr(sc)^4 (tau^4 - e4 det(C)), with e1^k - (tau tr(sc))^k a multiple
                                                        of tau tr(sc) - e1), so 1 in this ideal excludes the chart as before.  lift only; certificate $EN43/certe_I_CHART_TAG.txt;
                                                        check: experiments/round43_en_c1verify.py CERTFILE P ...
    lift2 I CHART [--order=V1.V2...] [--Dp] [--timeout=S]
                                                        two-stage certificate for the lifte system (used for chart A1):
                                                        part 1 over Q(zeta_11) (the 16 generators J that involve only C:
                                                        (h^2)_ij, (h^2)_jj - (h^2)_11, tr h): a standard basis G = J * T1
                                                        (liftstd), file $EN43/cert2a_I_CHART_TAG.txt (J, GB, G, T1, the
                                                        entries T1[i,k] row by row); part 2 over Q(zeta_77) with G mapped by
                                                        zeta_11 -> zeta_77^7: 1 = sum a_k G_k + sum b_j E_j (E = the three
                                                        char-poly generators), file $EN43/cert2b_I_CHART_TAG.txt (G, E, then
                                                        CERTIFICATE, then a, b).  Singular checks both identities exactly.
                                                        For l not dividing 154 * D1 * D2 (lcm of all denominators of part 1
                                                        resp. part 2) a common zero over F_l-bar of the 19 generators (for a
                                                        datum of the orbit, zeta_77 -> omega) makes G vanish (part 1 at
                                                        zeta_11 -> omega^7) and then part 2 gives 1 = 0.
                                                        check: experiments/round43_en_c1verify.py --two CERT2A CERT2B P ...
    det2 I[,I...] CHART [--order=V1.V2...] [--Dp] [--timeout=S]
                                                        two-stage certificate with determinants (used for chart A1): part 1
                                                        as in lift2 (G = J * T1 over Q(zeta_11)); then V(G) is finite with
                                                        k-basis K (vdim 4 for A1), and for each char-poly generator E_j
                                                        (j = 2, 3, 4) the matrix M_j of multiplication by E_j on Q(zeta_77)[K]
                                                        = Q(zeta_77)[vars]/(G) (division by G, exact), mu_j = det M_j,
                                                        a_j = sum_m adj(M_j)[m, 1-position] K[m], and the certificate
                                                        mu_j = a_j E_j - sum_k q_jk G_k (quotients of division(a_j E_j, G)),
                                                        file $EN43/cert2d_I_CHART_TAG_Ej.txt (generators G, E_j; CERTIFICATE;
                                                        cofactors; MU; mu_j); Singular checks each identity exactly; PARI/GP
                                                        computes N_j = norm of mu_j from Q(zeta_77) to Q.  A prime l (not 2,
                                                        7, 11) with a solution in the chart for a datum of the orbit divides
                                                        D1 * D_j * numerator(N_j) for every j (D = lcm of the denominators):
                                                        mod a prime above l, G and E_j vanish at the point, so mu_j = 0 there.
                                                        Printed: the norms and their gcd (factored by PARI); the cofactor
                                                        denominators contain the content of G as in lift2 (so this mode is
                                                        evidence about the alpha-equations only, not a certificate that
                                                        removes that content).
                                                        (no independent check of this mode; Singular checks each identity)
    fpe P I CHART [--order=V1.V2...] [--Dp] [--allorders]
                                                        the lifte system over F_P (P = 1 mod 77, w = a primitive 77th root):
                                                        number of terms and maximal degree of the certificate; --allorders:
                                                        all variable orders with dp and Dp, sorted by size (choice of order)
usage: python3 -B experiments/round43_en_c1lift7.py MODE ARGS
"""
import itertools
import math
import os
import random
import re
import subprocess
import sys
import time

import sympy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round43_en_c1chart as cc  # noqa: E402
g = cc.g
N = 77
WORK = os.environ.get('EN43', os.path.join(os.getcwd(), 'c1chart_work'))
QR, QNR = {1, 2, 4}, {3, 5, 6}


def rep_data(i):
    (A, C), sz = g.orbits(g.UNITS)[i]
    assert all(a % 11 == 0 for a in A) and all(c % 7 == 0 for c in C)
    a7 = [a // 11 % 7 for a in A]
    c11 = [c // 7 % 11 for c in C]
    if set(2 * a % 7 for a in a7) != set(a7):
        raise SystemExit('orbit %d: alpha-set %s is not stable under the quadratic residues mod 7' % (i, a7))
    return a7, c11, (A, C)


def esym_s(a7):
    """e_k(alpha), k = 1..4, as strings in s (s = non-residue period, residue period = -1 - s)"""
    out = []
    for k in (1, 2, 3, 4):
        cnt = {}
        for S in itertools.combinations(a7, k):
            m = sum(S) % 7
            cnt[m] = cnt.get(m, 0) + 1
        nq = [cnt.get(m, 0) for m in sorted(QR)]
        nn = [cnt.get(m, 0) for m in sorted(QNR)]
        assert len(set(nq)) == 1 and len(set(nn)) == 1, (k, cnt)
        n0, a, b = cnt.get(0, 0), nq[0], nn[0]
        # n0 + a*eta + b*s = (n0 - a) + (b - a) s
        out.append('(%d)+(%d)*s' % (n0 - a, b - a))
    return out


def body7(rows, c11, es, trace):
    went = cc.wsolve(rows)[0]
    Cent = g.diag_entries(['w^%d' % c for c in c11])
    Cinv = g.diag_entries(['w^%d' % ((11 - c) % 11) for c in c11])
    return ['matrix U[4][2]=%s;' % ','.join('%s,%s' % r for r in rows),
            'matrix Wm[2][4]=%s;' % ','.join(went),
            'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
            'matrix E2[2][2]=1,0,0,1;',
            'matrix c[4][4]=%s;' % ','.join(Cent), 'matrix ci[4][4]=%s;' % ','.join(Cinv),
            'if (ci*c!=E) {print("BAD INVERSE");}',
            'matrix P=U*Wm; matrix S0=2*P-E; matrix WU=Wm*U-E2;',
            'matrix ci4=ci*ci*ci*ci; matrix h=ci4*S0*ci*S0*ci; matrix Lm=h*h-nu*E; matrix sc=S0*ci;',
            'if (size(ideal(WU))!=0) {print("BAD SUBST");}',
            'ideal I=s^2+s+2,ideal(Lm),tau*trace(sc)-(%s),tau^2*(%s)-(%s),tau^3*(%s)-(%s),tau^4-(%s)*det(c);'
            % (es[0], g.minor_sum('sc', 2), es[1], g.minor_sum('sc', 3), es[2], es[3]),
            'I=I,trace(h);' if trace else '']


def setup(i, chart, args):
    a7, c11, data = rep_data(i)
    rows = dict(cc.charts())[chart]
    vl = ['s'] + cc.varlist(chart == 'A1', rows).split(',')
    order = next((a[8:].split('.') for a in args if a.startswith('--order=')), None)
    if order:
        assert sorted(order) == sorted(vl), (order, vl)
        vl = order
    trace = '--trace' in args
    tag = ('o' + ''.join(v if not v.startswith('W') else v[1:] for v in vl) if order else 'dp') + ('T' if trace else '')
    return a7, c11, rows, vl, trace, tag


def run_singular(text, tag, timeout=None):
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, tag + '.sing')
    with open(fn, 'w') as f:
        f.write(text + '\nquit;\n')
    r = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=timeout)
    return [l.strip() for l in r.stdout.split('\n') if l.strip() and not l.startswith('// ** redefining')]


def mode_fp(p, i, chart, args):
    assert sympy.isprime(p) and p % 11 == 1
    a7, c11, rows, vl, trace, tag = setup(i, chart, args)
    z = next(pow(h, (p - 1) // 11, p) for h in range(2, p) if pow(h, (p - 1) // 11, p) != 1)
    es = esym_s(a7)
    L = ['ring r=%d,(%s),dp; option(redSB);' % (p, ','.join(vl)), 'number w=%d;' % z]
    L += body7(rows, c11, es, trace)
    L += ['int t0=timer; matrix T=lift(I,ideal(1)); int t1=timer;',
          'matrix Ch=matrix(I)*T; if (Ch[1,1]==1) {print("IDENTITY OK");} else {print("IDENTITY FAILED");}',
          'int k; int nt=0; int md=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]); if(deg(T[k,1])>md){md=deg(T[k,1]);}}',
          'print("lift "+string(t1-t0)+" s, generators "+string(size(I))+", terms "+string(nt)+", maxdeg "+string(md));']
    out = run_singular('\n'.join(L), 'fp7_%d_%d_%s_%s' % (p, i, chart, tag))
    print('F_%d orbit %d chart %s order %s%s: %s' % (p, i, chart, ','.join(vl), ' +trace' if trace else '', ' | '.join(out)),
          flush=True)


def mode_lift(i, chart, args):
    a7, c11, rows, vl, trace, tag = setup(i, chart, args)
    timeout = next((int(a[10:]) for a in args if a.startswith('--timeout=')), None)
    es = esym_s(a7)
    mp = str(sympy.cyclotomic_poly(11, sympy.Symbol('w'))).replace('**', '^')
    cert = os.path.join(WORK, 'cert7_%d_%s_%s.txt' % (i, chart, tag))
    L = ['ring r=(0,w),(%s),dp; minpoly=%s; option(redSB);' % (','.join(vl), mp)]
    L += body7(rows, c11, es, trace)
    L += ['int t0=timer; matrix T=lift(I,ideal(1)); int t1=timer; print("lift "+string(t1-t0)+" s");',
          'matrix Ch=matrix(I)*T; if (Ch[1,1]==1) {print("IDENTITY OK");} else {print("IDENTITY FAILED");}',
          'int k; int nt=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]);} print("generators "+string(size(I))+" terms "+string(nt));',
          'link l=":w %s"; write(l, string(I)); write(l, "CERTIFICATE"); write(l, string(T)); close(l);' % cert]
    t0 = time.time()
    print('orbit %d chart %s over Q(zeta_11)[s]: alpha exponents %s, gamma exponents %s, e_k = %s, order %s%s; start %s'
          % (i, chart, a7, c11, es, ','.join(vl), ' +trace' if trace else '', time.strftime('%H:%M:%S')), flush=True)
    try:
        out = run_singular('\n'.join(L), 'lift7_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    ok = os.path.exists(cert) and 'IDENTITY OK' in out and 'BAD SUBST' not in out and 'BAD INVERSE' not in out
    print('orbit %d chart %s: %s [%.1f s]' % (i, chart, ' | '.join(out), time.time() - t0), flush=True)
    if ok:
        mode_dens(cert)


def mode_dens(cert):
    txt = open(cert).read().split('CERTIFICATE')[1]
    D = cc.lcm_list(cc.denominators(txt))
    fac, cof = cc.small_factor(D)
    print('%s: lcm of denominators (%d digits) = %s' % (os.path.basename(cert), len(str(D)), cc.fmt_fac(fac, cof)), flush=True)


def mode_verify(cert, primes):
    import round43_en_c1verify as V
    base = os.path.basename(cert)
    m = re.match(r'cert7_(\d+)_(\w+?)_(\w+)\.txt$', base)
    i, chart, tag = int(m.group(1)), m.group(2), m.group(3)
    sing = os.path.join(os.path.dirname(cert), 'lift7_%d_%s_%s.sing' % (i, chart, tag))
    var = re.match(r'ring r=\(0,w\),\(([^)]*)\)', open(sing).readline()).group(1).split(',')
    a7, c11, data = rep_data(i)
    V.TRACE = tag.endswith('T')
    Itxt, Ttxt = open(cert).read().split('CERTIFICATE')
    fs = [V.parse_poly(t, var) for t in V.split_top(Itxt.strip(), ',')]
    Ts = [V.parse_poly(t, var) for t in V.split_top(Ttxt.strip(), ',')]
    assert len(fs) == len(Ts)
    D = 1
    for T in Ts:
        for c in T.values():
            for x in c.values():
                D = D * x.denominator // math.gcd(D, x.denominator)
    print('%s: %d generators, lcm of denominators has %d digits' % (base, len(fs), len(str(D))))
    others = [v for v in var if v != 's']
    si = var.index('s')
    ok_all = True
    for p in primes:
        assert sympy.isprime(p) and p % N == 1 and D % p
        roots77 = [r for r in (pow(h, (p - 1) // N, p) for h in range(2, 4000)) if pow(r, 7, p) != 1 and pow(r, 11, p) != 1]
        roots77 = sorted(set(pow(roots77[0], u, p) for u in g.UNITS))
        assert len(roots77) == 60
        rng = random.Random(p)
        enc_ok = 0
        for w77 in roots77:                                      # (a) encoding, all 60 embeddings
            z7 = pow(w77, 11, p)
            sval = (pow(z7, 3, p) + pow(z7, 5, p) + pow(z7, 6, p)) % p
            wv = pow(w77, 7, p)                                  # zeta_11 = w77^7, consistent with C = diag(w77^(7c))
            good = True
            for _ in range(2):
                pt = [rng.randrange(1, p) for _ in others]
                own = V.chart_values(data, chart, others, pt, p, w77) + [0]
                full = list(pt)
                full.insert(si, sval)
                vals = [V.evalp(V.red(f, p, wv), full, p) for f in fs]
                if sorted(vals) != sorted(x % p for x in own):
                    good = False
            enc_ok += good
        id_ok = 0
        roots11 = sorted(set(pow(r, 7, p) for r in roots77))
        for wv in roots11:                                       # (b) identity, all 10 embeddings of Q(zeta_11)
            tot = {}
            for f, T in zip(fs, Ts):
                for mon, c in V.mul(V.red(f, p, wv), V.red(T, p, wv), p).items():
                    tot[mon] = (tot.get(mon, 0) + c) % p
            tot = {mon: c for mon, c in tot.items() if c}
            id_ok += tot == {tuple([0] * len(var)): 1}
        ok = enc_ok == 60 and id_ok == len(roots11) == 10
        ok_all = ok_all and ok
        print('  p = %d: encoding matches at %d/60 roots of unity of order 77; identity holds at %d/%d roots of order 11%s'
              % (p, enc_ok, id_ok, len(roots11), '' if ok else '  FAILED'))
    print('  ALL OK' if ok_all else '  NOT OK')


H7 = [1, 23, 67]


def primitive():
    """minimal polynomial of theta = sum_{h in H7} zeta_77^h and zeta_11 = zeta_77^7, s = zeta_77^33 + zeta_77^55 + zeta_77^66
    as polynomials in theta (exact linear algebra in Q[w]/Phi_77)"""
    from fractions import Fraction
    w = sympy.Symbol('w')
    PHI = sympy.Poly(sympy.cyclotomic_poly(N, w), w, domain='QQ')

    def red(e):
        return sympy.Poly(e, w, domain='QQ').rem(PHI)

    theta = red(sum(w ** h for h in H7))
    pows = [sympy.Poly(1, w, domain='QQ')]
    for k in range(1, 21):
        pows.append((pows[-1] * theta).rem(PHI))

    def vec(P):
        c = P.all_coeffs()[::-1]
        return [Fraction(int(sympy.numer(x)), int(sympy.denom(x))) for x in c] + [Fraction(0)] * (60 - len(c))

    M = [vec(P) for P in pows[:20]]

    def solve(target):
        rows = [[M[k][i] for k in range(20)] + [target[i]] for i in range(60)]
        r = 0
        for c in range(20):
            pr = next(i for i in range(r, 60) if rows[i][c] != 0)
            rows[r], rows[pr] = rows[pr], rows[r]
            inv = 1 / rows[r][c]
            rows[r] = [x * inv for x in rows[r]]
            for i in range(60):
                if i != r and rows[i][c] != 0:
                    f = rows[i][c]
                    rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
            r += 1
        assert all(all(x == 0 for x in rows[i]) for i in range(20, 60))
        return [rows[k][20] for k in range(20)]

    c20 = solve(vec(pows[20]))
    mp = 'w^20' + ''.join('%s%s*w^%d' % ('-' if c > 0 else '+', abs(c), k) for k, c in enumerate(c20) if c != 0)
    zr = solve(vec(red(w ** 7)))
    sr = solve(vec(red(w ** 33 + w ** 55 + w ** 66)))

    def pstr(c):
        return '+'.join('(%s)*w^%d' % (x, k) for k, x in enumerate(c) if x != 0)

    return mp, pstr(zr), pstr(sr)


def mode_liftp(i, chart, args):
    a7, c11, rows, vl, trace, tag = setup(i, chart, args)
    assert set(a7) in ({0, 1, 2, 4}, {0, 3, 5, 6}), 'liftp is written for alpha = zeta_7^{0, QR} or zeta_7^{0, QNR}'
    vl = [v for v in vl if v != 's']
    timeout = next((int(a[10:]) for a in args if a.startswith('--timeout=')), None)
    es = [e.replace('*s', '*sv') for e in esym_s(a7)]
    mp, zr, sr = primitive()
    cert = os.path.join(WORK, 'certp_%d_%s_%s.txt' % (i, chart, tag))
    L = ['ring r=(0,w),(%s),dp; minpoly=%s; option(redSB);' % (','.join(vl), mp),
         'number z=%s; number sv=%s;' % (zr, sr),
         'if (z^11!=1 || z==1 || sv^2+sv+2!=0) {print("BAD REPRESENTATION");}']
    b = body7(rows, c11, es, trace)
    b = [l.replace('w^', 'z^') if l.startswith('matrix c[') or l.startswith('matrix ci[') else l for l in b]
    b = [l.replace('ideal I=s^2+s+2,', 'ideal I=') for l in b]
    L += b
    L += ['int t0=timer; matrix T=lift(I,ideal(1)); int t1=timer; print("lift "+string(t1-t0)+" s");',
          'matrix Ch=matrix(I)*T; if (Ch[1,1]==1) {print("IDENTITY OK");} else {print("IDENTITY FAILED");}',
          'int k; int nt=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]);} print("generators "+string(size(I))+" terms "+string(nt));',
          'link l=":w %s"; write(l, string(I)); write(l, "CERTIFICATE"); write(l, string(T)); close(l);' % cert]
    t0 = time.time()
    print('orbit %d chart %s over K = Q(theta), [K:Q] = 20: alpha exponents %s, gamma exponents %s, order %s%s; start %s'
          % (i, chart, a7, c11, ','.join(vl), ' +trace' if trace else '', time.strftime('%H:%M:%S')), flush=True)
    try:
        out = run_singular('\n'.join(L), 'liftp_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    ok = os.path.exists(cert) and 'IDENTITY OK' in out and not any(x in ' '.join(out) for x in ('BAD',))
    print('orbit %d chart %s: %s [%.1f s]' % (i, chart, ' | '.join(out), time.time() - t0), flush=True)
    if ok:
        mode_dens(cert)


def mode_verifyp(cert, primes):
    import round43_en_c1verify as V
    base = os.path.basename(cert)
    m = re.match(r'certp_(\d+)_(\w+?)_(\w+)\.txt$', base)
    i, chart, tag = int(m.group(1)), m.group(2), m.group(3)
    sing = os.path.join(os.path.dirname(cert), 'liftp_%d_%s_%s.sing' % (i, chart, tag))
    var = re.match(r'ring r=\(0,w\),\(([^)]*)\)', open(sing).readline()).group(1).split(',')
    a7, c11, data = rep_data(i)
    V.TRACE = tag.endswith('T')
    Itxt, Ttxt = open(cert).read().split('CERTIFICATE')
    fs = [V.parse_poly(t, var) for t in V.split_top(Itxt.strip(), ',')]
    Ts = [V.parse_poly(t, var) for t in V.split_top(Ttxt.strip(), ',')]
    assert len(fs) == len(Ts)
    D = 1
    for T in Ts + fs:
        for c in T.values():
            for x in c.values():
                D = D * x.denominator // math.gcd(D, x.denominator)
    print('%s: %d generators, lcm of all denominators (generators and cofactors) has %d digits' % (base, len(fs), len(str(D))))
    ok_all = True
    for p in primes:
        assert sympy.isprime(p) and p % N == 1 and D % p
        r0 = next(r for r in (pow(h, (p - 1) // N, p) for h in range(2, 4000)) if pow(r, 7, p) != 1 and pow(r, 11, p) != 1)
        roots77 = sorted(set(pow(r0, u, p) for u in g.UNITS))
        assert len(roots77) == 60
        rng = random.Random(p)
        enc_ok = 0
        for om in roots77:
            th = sum(pow(om, h, p) for h in H7) % p
            good = True
            for _ in range(2):
                pt = [rng.randrange(1, p) for _ in var]
                own = V.chart_values(data, chart, var, pt, p, om)
                vals = [V.evalp(V.red(f, p, th), pt, p) for f in fs]
                if sorted(vals) != sorted(x % p for x in own):
                    good = False
            enc_ok += good
        ths = sorted(set(sum(pow(om, h, p) for h in H7) % p for om in roots77))
        id_ok = 0
        for th in ths:
            tot = {}
            for f, T in zip(fs, Ts):
                for mon, c in V.mul(V.red(f, p, th), V.red(T, p, th), p).items():
                    tot[mon] = (tot.get(mon, 0) + c) % p
            tot = {mon: c for mon, c in tot.items() if c}
            id_ok += tot == {tuple([0] * len(var)): 1}
        ok = enc_ok == 60 and id_ok == len(ths) == 20
        ok_all = ok_all and ok
        print('  p = %d: encoding matches at %d/60 roots of order 77; identity holds at %d/%d values of theta%s'
              % (p, enc_ok, id_ok, len(ths), '' if ok else '  FAILED'))
    print('  ALL OK' if ok_all else '  NOT OK')


def mode_lifte(i, chart, args):
    """(nu, tau)-eliminated chart system over Q(zeta_77) with trace(h) = 0; see the module docstring"""
    (A, C), sz = g.orbits(g.UNITS)[i]
    rows = dict(cc.charts())[chart]
    vl = [v for v in cc.varlist(chart == 'A1', rows).split(',') if v not in ('nu', 'tau')]
    order = next((a[8:].split('.') for a in args if a.startswith('--order=')), None)
    if order:
        assert sorted(order) == sorted(vl), (order, vl)
        vl = order
    mord = 'Dp' if '--Dp' in args else 'dp'
    tag = mord + ('o' + ''.join(v if not v.startswith('W') else v[1:] for v in vl) if order else '') + 'T'
    timeout = next((int(a[10:]) for a in args if a.startswith('--timeout=')), None)
    mp = str(sympy.cyclotomic_poly(N, sympy.Symbol('w'))).replace('**', '^')
    es = [str(g.esym([g.W(e) for e in A], k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    body = cc.chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                         [g.W(e) for e in A])
    offd = ','.join('H2[%d,%d]' % (a, b) for a in range(1, 5) for b in range(1, 5) if a != b)
    dif = ','.join('H2[%d,%d]-H2[1,1]' % (a, a) for a in range(2, 5))
    cert = os.path.join(WORK, 'certe_%d_%s_%s.txt' % (i, chart, tag))
    L = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), mord, mp), 'poly nu=0;']
    L += [l for l in body if l and not l.startswith('ideal I=') and not l.startswith('I=I')]
    L += ['number e1=%s; number e2=%s; number e3=%s; number e4=%s;' % tuple(es),
          'matrix H2=h*h; poly trs=trace(sc);',
          'ideal I=%s,%s,e1^2*(%s)-e2*trs^2,e1^3*(%s)-e3*trs^3,e1^4-e4*det(c)*trs^4,trace(h);'
          % (offd, dif, g.minor_sum('sc', 2), g.minor_sum('sc', 3)),
          'int t0=timer; matrix T=lift(I,ideal(1)); int t1=timer; print("lift "+string(t1-t0)+" s");',
          'matrix Ch=matrix(I)*T; if (Ch[1,1]==1) {print("IDENTITY OK");} else {print("IDENTITY FAILED");}',
          'int k; int nt=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]);} print("generators "+string(size(I))+" terms "+string(nt));',
          'link l=":w %s"; write(l, string(I)); write(l, "CERTIFICATE"); write(l, string(T)); close(l);' % cert]
    t0 = time.time()
    print('orbit %d chart %s over Q(zeta_77), nu and tau eliminated, trace(h) = 0: e_1(alpha) = %s; order %s(%s); start %s'
          % (i, chart, es[0], mord, ','.join(vl), time.strftime('%H:%M:%S')), flush=True)
    try:
        out = run_singular('\n'.join(L), 'lifte_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    ok = os.path.exists(cert) and 'IDENTITY OK' in out and not any('BAD' in x for x in out)
    print('orbit %d chart %s: %s [%.1f s]' % (i, chart, ' | '.join(out), time.time() - t0), flush=True)
    if ok:
        mode_dens(cert)


def elim_lines(i, chart, C, A, wsub=None):
    """Singular lines defining the (nu, tau)-eliminated ideal I (after the ring line)"""
    rows = dict(cc.charts())[chart]
    if wsub is None:
        es = [str(g.esym([g.W(e) for e in A], k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    else:
        es = [str(sum(math.prod(S) for S in itertools.combinations([pow(wsub[0], e, wsub[1]) for e in A], k)) % wsub[1])
              for k in (1, 2, 3, 4)]
    body = cc.chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                         [g.W(e) for e in A])
    offd = ','.join('H2[%d,%d]' % (a, b) for a in range(1, 5) for b in range(1, 5) if a != b)
    dif = ','.join('H2[%d,%d]-H2[1,1]' % (a, a) for a in range(2, 5))
    L = ['poly nu=0;'] + [l for l in body if l and not l.startswith('ideal I=') and not l.startswith('I=I')]
    L += ['number e1=%s; number e2=%s; number e3=%s; number e4=%s;' % tuple(es),
          'matrix H2=h*h; poly trs=trace(sc);',
          'ideal I=%s,%s,e1^2*(%s)-e2*trs^2,e1^3*(%s)-e3*trs^3,e1^4-e4*det(c)*trs^4,trace(h);'
          % (offd, dif, g.minor_sum('sc', 2), g.minor_sum('sc', 3))]
    return L


def mode_fpe(p, i, chart, args):
    assert sympy.isprime(p) and p % N == 1
    (A, C), sz = g.orbits(g.UNITS)[i]
    rows = dict(cc.charts())[chart]
    vl = [v for v in cc.varlist(chart == 'A1', rows).split(',') if v not in ('nu', 'tau')]
    om = next(r for r in (pow(h, (p - 1) // N, p) for h in range(2, 4000)) if pow(r, 7, p) != 1 and pow(r, 11, p) != 1)
    if '--allorders' in args:
        cases = [(o, list(v)) for v in itertools.permutations(vl) for o in ('dp', 'Dp')]
    else:
        order = next((a[8:].split('.') for a in args if a.startswith('--order=')), None)
        cases = [('Dp' if '--Dp' in args else 'dp', order or vl)]
    parts = []
    for o, v in cases:
        parts += ['ring r=%d,(%s),%s; option(redSB); number w=%d;' % (p, ','.join(v), o, om)]
        parts += elim_lines(i, chart, C, A, (om, p))
        parts += ['int t0=timer; matrix T=lift(I,ideal(1)); int t1=timer; int k; int nt=0; int md=0;',
                  'for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]); if(deg(T[k,1])>md){md=deg(T[k,1]);}}',
                  'matrix Ch=matrix(I)*T; string ok="IDENTITY FAILED"; if (Ch[1,1]==1) {ok="IDENTITY OK";}',
                  'print("RES "+string(nt)+" "+string(md)+" %s %s "+ok+" "+string(t1-t0));' % (o, '.'.join(v)),
                  'kill r; kill t0; kill t1; kill k; kill nt; kill md; kill ok;']
    t0 = time.time()
    out = run_singular('\n'.join(parts), 'fpe_%d_%d_%s' % (p, i, chart))
    res = sorted((int(l.split()[1]), int(l.split()[2]), l.split()[3], l.split()[4], l.split()[6]) for l in out if l.startswith('RES'))
    bad = [r for r in res if r[4] != 'OK'] + [l for l in out if not l.startswith('RES')]
    print('F_%d orbit %d chart %s, nu and tau eliminated, trace(h) = 0: %d orders; (terms, maxdeg, ordering, variables) '
          'smallest %s, largest %s; failures %s [%.1f s]' % (p, i, chart, len(res), [r[:4] for r in res[:4]], [r[:4] for r in res[-1:]],
                                                             bad[:3], time.time() - t0), flush=True)


def mode_lift2(i, chart, args):
    """two-stage certificate, see the module docstring"""
    (A, C), sz = g.orbits(g.UNITS)[i]
    assert all(c % 7 == 0 for c in C)
    c11 = [c // 7 % 11 for c in C]
    rows = dict(cc.charts())[chart]
    vl = [v for v in cc.varlist(chart == 'A1', rows).split(',') if v not in ('nu', 'tau')]
    order = next((a[8:].split('.') for a in args if a.startswith('--order=')), None)
    if order:
        assert sorted(order) == sorted(vl), (order, vl)
        vl = order
    mord = 'Dp' if '--Dp' in args else 'dp'
    tag = mord + ('o' + ''.join(v if not v.startswith('W') else v[1:] for v in vl) if order else '') + 'T'
    timeout = next((int(a[10:]) for a in args if a.startswith('--timeout=')), None)
    wsym = sympy.Symbol('w')
    phi11 = str(sympy.cyclotomic_poly(11, wsym)).replace('**', '^')
    phi77 = str(sympy.cyclotomic_poly(N, wsym)).replace('**', '^')
    offd = ','.join('H2[%d,%d]' % (a, b) for a in range(1, 5) for b in range(1, 5) if a != b)
    dif = ','.join('H2[%d,%d]-H2[1,1]' % (a, a) for a in range(2, 5))

    def body(cent, cinv):
        b = cc.chart_body(rows, cent, cinv, [g.W(e) for e in A])
        return ['poly nu=0;'] + [l for l in b if l and not l.startswith('ideal I=') and not l.startswith('I=I')]

    cert1 = os.path.join(WORK, 'cert2a_%d_%s_%s.txt' % (i, chart, tag))
    cert2 = os.path.join(WORK, 'cert2b_%d_%s_%s.txt' % (i, chart, tag))
    L1 = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), mord, phi11)]
    L1 += body(g.diag_entries(['w^%d' % c for c in c11]), g.diag_entries(['w^%d' % ((11 - c) % 11) for c in c11]))
    L1 += ['matrix H2=h*h;', 'ideal J=%s,%s,trace(h);' % (offd, dif),
           'int t0=timer; matrix T1; ideal G=liftstd(J,T1); int t1=timer;',
           'if (matrix(J)*T1==matrix(G)) {print("PART 1 IDENTITY OK");} else {print("PART 1 IDENTITY FAILED");}',
           'print("part 1: liftstd "+string(t1-t0)+" s, standard basis of "+string(ncols(G))+" elements, vdim "+string(vdim(G))+", T1 "+string(nrows(T1))+"x"+string(ncols(T1)));',
           'link l=":w %s"; write(l, string(J)); write(l, "GB"); write(l, string(G)); write(l, "T1"); write(l, string(T1)); close(l);' % cert1]
    t0 = time.time()
    print('orbit %d chart %s, nu and tau eliminated, trace(h) = 0, two stages; gamma exponents (mod 11) %s; order %s(%s); start %s'
          % (i, chart, c11, mord, ','.join(vl), time.strftime('%H:%M:%S')), flush=True)
    try:
        out1 = run_singular('\n'.join(L1), 'lift2a_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: part 1 TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    print('  ' + ' | '.join(out1) + ' [%.1f s]' % (time.time() - t0), flush=True)
    if 'PART 1 IDENTITY OK' not in out1 or any('BAD' in x for x in out1):
        return
    sG = open(cert1).read().split('GB')[1].split('T1')[0].strip()
    es = [str(g.esym([g.W(e) for e in A], k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    L2 = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), mord, phi77)]
    L2 += body(g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]))
    L2 += ['number e1=%s; number e2=%s; number e3=%s; number e4=%s;' % tuple(es),
           'matrix H2=h*h; poly trs=trace(sc);',
           'ideal EE=e1^2*(%s)-e2*trs^2,e1^3*(%s)-e3*trs^3,e1^4-e4*det(c)*trs^4;' % (g.minor_sum('sc', 2), g.minor_sum('sc', 3)),
           'ideal G=%s;' % sG.replace('w', '(w^7)'),
           'ideal GE=G,EE;',
           'int t0=timer; matrix T2=lift(GE,ideal(1)); int t1=timer;',
           'matrix Ch=matrix(GE)*T2; if (Ch[1,1]==1) {print("PART 2 IDENTITY OK");} else {print("PART 2 IDENTITY FAILED");}',
           'int k; int nt=0; for(k=1;k<=nrows(T2);k++){nt=nt+size(T2[k,1]);}',
           'print("part 2: lift "+string(t1-t0)+" s, generators "+string(ncols(GE))+", terms "+string(nt));',
           'link l=":w %s"; write(l, string(GE)); write(l, "CERTIFICATE"); write(l, string(T2)); close(l);' % cert2]
    t1 = time.time()
    try:
        out2 = run_singular('\n'.join(L2), 'lift2b_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: part 2 TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    print('  ' + ' | '.join(out2) + ' [%.1f s]' % (time.time() - t1), flush=True)
    if 'PART 2 IDENTITY OK' in out2 and not any('BAD' in x for x in out2):
        for nm, cert in (('D1', cert1), ('D2', cert2)):
            D = cc.lcm_list(cc.denominators(open(cert).read()))
            fac, cof = cc.small_factor(D)
            print('  %s = lcm of all denominators in %s (%d digits) = %s' % (nm, os.path.basename(cert), len(str(D)), cc.fmt_fac(fac, cof)),
                  flush=True)
        print('ORBIT %d CHART %s: TWO-STAGE CERTIFICATE OK [%.1f s]' % (i, chart, time.time() - t0), flush=True)


def part1_lines(i, chart, vl, mord, cert1):
    (A, C), sz = g.orbits(g.UNITS)[i]
    assert all(c % 7 == 0 for c in C)
    c11 = [c // 7 % 11 for c in C]
    rows = dict(cc.charts())[chart]
    phi11 = str(sympy.cyclotomic_poly(11, sympy.Symbol('w'))).replace('**', '^')
    offd = ','.join('H2[%d,%d]' % (a, b) for a in range(1, 5) for b in range(1, 5) if a != b)
    dif = ','.join('H2[%d,%d]-H2[1,1]' % (a, a) for a in range(2, 5))
    b = cc.chart_body(rows, g.diag_entries(['w^%d' % c for c in c11]), g.diag_entries(['w^%d' % ((11 - c) % 11) for c in c11]),
                      [g.W(e) for e in A])
    L1 = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), mord, phi11), 'poly nu=0;']
    L1 += [l for l in b if l and not l.startswith('ideal I=') and not l.startswith('I=I')]
    L1 += ['matrix H2=h*h;', 'ideal J=%s,%s,trace(h);' % (offd, dif),
           'int t0=timer; matrix T1; ideal G=liftstd(J,T1); int t1=timer;',
           'if (matrix(J)*T1==matrix(G)) {print("PART 1 IDENTITY OK");} else {print("PART 1 IDENTITY FAILED");}',
           'print("part 1: liftstd "+string(t1-t0)+" s, standard basis of "+string(ncols(G))+" elements, vdim "+string(vdim(G))+", T1 "+string(nrows(T1))+"x"+string(ncols(T1)));',
           'link l=":w %s"; write(l, string(J)); write(l, "GB"); write(l, string(G)); write(l, "T1"); write(l, string(T1)); close(l);' % cert1]
    return L1, c11


def gp_norm77(mu):
    r = subprocess.run(['gp', '-q', '--default', 'parisizemax=2000000000'],
                       input='print(norm(Mod(%s, polcyclo(77, w))));\n' % mu, capture_output=True, text=True, timeout=900)
    from fractions import Fraction
    return Fraction(r.stdout.strip())


def gp_factor(n, timeout=900):
    fac, cof = cc.small_factor(n)
    if cof > 1:
        r = subprocess.run(['gp', '-q', '--default', 'parisizemax=2000000000'], input='print(factor(%d));\n' % cof,
                           capture_output=True, text=True, timeout=timeout)
        for pr, e in re.findall(r'(\d+), (\d+)', r.stdout):
            fac[int(pr)] = fac.get(int(pr), 0) + int(e)
        assert math.prod(q ** e for q, e in fac.items()) == n
    return fac


def mode_det2(i, chart, args):
    (A, C), sz = g.orbits(g.UNITS)[i]
    rows = dict(cc.charts())[chart]
    vl = [v for v in cc.varlist(chart == 'A1', rows).split(',') if v not in ('nu', 'tau')]
    order = next((a[8:].split('.') for a in args if a.startswith('--order=')), None)
    if order:
        assert sorted(order) == sorted(vl), (order, vl)
        vl = order
    mord = 'Dp' if '--Dp' in args else 'dp'
    tag = mord + ('o' + ''.join(v if not v.startswith('W') else v[1:] for v in vl) if order else '') + 'T'
    timeout = next((int(a[10:]) for a in args if a.startswith('--timeout=')), None)
    cert1 = os.path.join(WORK, 'cert2a_%d_%s_%s.txt' % (i, chart, tag))
    L1, c11 = part1_lines(i, chart, vl, mord, cert1)
    t0 = time.time()
    print('orbit %d chart %s, nu and tau eliminated, trace(h) = 0, part 1 + determinants; gamma exponents (mod 11) %s, order %s(%s); start %s'
          % (i, chart, c11, mord, ','.join(vl), time.strftime('%H:%M:%S')), flush=True)
    try:
        out1 = run_singular('\n'.join(L1), 'lift2a_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: part 1 TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    print('  ' + ' | '.join(out1) + ' [%.1f s]' % (time.time() - t0), flush=True)
    if 'PART 1 IDENTITY OK' not in out1 or any('BAD' in x for x in out1):
        return
    D1 = cc.lcm_list(cc.denominators(open(cert1).read()))
    sG = open(cert1).read().split('GB')[1].split('T1')[0].strip()
    es = [str(g.esym([g.W(e) for e in A], k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    phi77 = str(sympy.cyclotomic_poly(N, sympy.Symbol('w'))).replace('**', '^')
    b = cc.chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                      [g.W(e) for e in A])
    certs = [os.path.join(WORK, 'cert2d_%d_%s_%s_E%d.txt' % (i, chart, tag, j)) for j in (2, 3, 4)]
    L2 = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), mord, phi77), 'LIB "linalg.lib";', 'poly nu=0;']
    L2 += [l for l in b if l and not l.startswith('ideal I=') and not l.startswith('I=I')]
    L2 += ['number e1=%s; number e2=%s; number e3=%s; number e4=%s;' % tuple(es),
           'matrix H2=h*h; poly trs=trace(sc);',
           'ideal EE=e1^2*(%s)-e2*trs^2,e1^3*(%s)-e3*trs^3,e1^4-e4*det(c)*trs^4;' % (g.minor_sum('sc', 2), g.minor_sum('sc', 3)),
           'ideal G=%s;' % sG.replace('w', '(w^7)'), 'attrib(G,"isSB",1);',
           'ideal K=kbase(G); int nb=ncols(K); int one=0; int m; int n; int j; int k;',
           'for(m=1;m<=nb;m++){if(deg(K[m])>1){print("BAD BASIS");} if(K[m]==1){one=m;}} if(one==0){print("BAD BASIS");}',
           'print("basis "+string(K));',
           'int t0=timer;',
           'for(j=1;j<=3;j++){',
           '  poly f=EE[j]; matrix M[nb][nb];',
           '  for(m=1;m<=nb;m++){',
           '    list Ld=division(f*K[m],G); poly u=Ld[3][1,1]; poly rr=Ld[2][1];',
           '    if(deg(u)!=0){print("BAD UNIT");}',
           '    if(matrix(f*K[m])*Ld[3]!=matrix(G)*Ld[1]+matrix(Ld[2])){print("BAD DIVISION");}',
           '    for(n=1;n<=nb;n++){ if(n==one){M[n,m]=jet(rr,0)/u;} else {M[n,m]=diff(rr,K[n])/u;} }',
           '    poly chk=0; for(n=1;n<=nb;n++){chk=chk+M[n,m]*K[n];} if(chk*u!=rr){print("BAD COORDINATES");}',
           '    kill Ld; kill u; kill rr; kill chk;',
           '  }',
           '  poly mu=det(M); matrix AD=adjoint(M); poly a=0; for(m=1;m<=nb;m++){a=a+AD[m,one]*K[m];}',
           '  list Lq=division(a*f,G); poly u=Lq[3][1,1];',
           '  if(deg(u)!=0 || Lq[2][1]!=mu*u){print("BAD REMAINDER");}',
           '  matrix T[ncols(G)+1][1]; for(k=1;k<=ncols(G);k++){T[k,1]=-Lq[1][k,1]/u;} T[ncols(G)+1,1]=a;',
           '  ideal GF=G,f; matrix Ch=matrix(GF)*T; if(Ch[1,1]==mu && mu!=0){print("IDENTITY OK E"+string(j+1));} else {print("IDENTITY FAILED E"+string(j+1));}',
           '  int nt=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]);} print("E"+string(j+1)+": cofactor terms "+string(nt));',
           '  if(j==1){link l=":w %s";} if(j==2){link l=":w %s";} if(j==3){link l=":w %s";}' % tuple(certs),
           '  write(l, string(GF)); write(l, "CERTIFICATE"); write(l, string(T)); write(l, "MU"); write(l, string(mu)); close(l);',
           '  kill f; kill M; kill mu; kill AD; kill a; kill Lq; kill u; kill T; kill GF; kill Ch; kill nt; kill l;',
           '}',
           'print("part 2 (determinants): "+string(timer-t0)+" s");']
    t1 = time.time()
    try:
        out2 = run_singular('\n'.join(L2), 'lift2d_%d_%s_%s' % (i, chart, tag), timeout)
    except subprocess.TimeoutExpired:
        print('orbit %d chart %s: part 2 TIMEOUT after %d s' % (i, chart, timeout), flush=True)
        return
    print('  ' + ' | '.join(out2) + ' [%.1f s]' % (time.time() - t1), flush=True)
    if any('BAD' in x or 'FAILED' in x for x in out2) or sum('IDENTITY OK' in x for x in out2) != 3:
        print('ORBIT %d CHART %s: NO CERTIFICATE' % (i, chart), flush=True)
        return
    gnorm = 0
    for j, cert in zip((2, 3, 4), certs):
        txt = open(cert).read()
        mu = txt.split('MU')[1].strip()
        Dj = cc.lcm_list(cc.denominators(txt))
        Nj = gp_norm77(mu)
        gnorm = math.gcd(gnorm, abs(Nj.numerator))
        print('  E%d: lcm of the denominators of the certificate (contains the content of G, see lift2): %s; mu_j has %s; '
              'norm N(mu_j) = %s (numerator %d digits; small factors %s)'
              % (j, cc.fmt_fac(*cc.small_factor(Dj)), 'no denominators' if '/' not in mu else 'denominators',
                 'integer' if Nj.denominator == 1 else 'fraction', len(str(abs(Nj.numerator))),
                 cc.fmt_fac(*cc.small_factor(abs(Nj.numerator)))), flush=True)
        open(cert.replace('.txt', '_norm.txt'), 'w').write('%s\n' % Nj)
    fac = gp_factor(gnorm)
    print('ORBIT %d CHART %s: gcd of the norms N(mu_2), N(mu_3), N(mu_4) = %s [%.1f s]'
          % (i, chart, ' * '.join('%d^%d' % (q, e) if e > 1 else str(q) for q, e in sorted(fac.items())) or '1', time.time() - t0),
          flush=True)


if __name__ == '__main__':
    m, rest = sys.argv[1], sys.argv[2:]
    pos = [a for a in rest if not a.startswith('--')]
    if m == 'fp':
        mode_fp(int(pos[0]), int(pos[1]), pos[2], rest)
    elif m == 'lift':
        mode_lift(int(pos[0]), pos[1], rest)
    elif m == 'verify':
        mode_verify(pos[0], [int(x) for x in pos[1:]])
    elif m == 'liftp':
        mode_liftp(int(pos[0]), pos[1], rest)
    elif m == 'verifyp':
        mode_verifyp(pos[0], [int(x) for x in pos[1:]])
    elif m == 'lifte':
        mode_lifte(int(pos[0]), pos[1], rest)
    elif m == 'fpe':
        mode_fpe(int(pos[0]), int(pos[1]), pos[2], rest)
    elif m == 'lift2':
        for I in [int(x) for x in pos[0].split(',')]:
            mode_lift2(I, pos[1], rest)
    elif m == 'det2':
        for I in [int(x) for x in pos[0].split(',')]:
            mode_det2(I, pos[1], rest)
    elif m == 'dens':
        mode_dens(pos[0])
