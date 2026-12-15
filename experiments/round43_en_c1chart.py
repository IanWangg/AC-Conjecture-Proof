#!/usr/bin/env python3
"""Round 43, track en: C1 type (4,4,8) in every characteristic via chart certificates 1 = sum c_i f_i over Q(zeta_77)
(research/round-43-en.md, section 1).  Needs Singular 4.  Work files in $EN43 (default ./c1chart_work).

Set-up (proved in the report): an absolutely irreducible tuple of type (4,4,8) can be conjugated to C = diag(gamma)
(gamma: 4 distinct 11th roots), S = AC = tau (2P - 1), P = U W a rank-2 projection (U 4x2, W 2x4, W U = I_2), and the
rows u_i of U are non-zero (a zero row of P gives a C- and S-invariant hyperplane).  The group GL_2 x torus moves the
rows u_i (u_i -> t_i g^T u_i) to one of 12 normal forms (charts):
    A1: u = e1, e2, e1+e2, (1, x)      A2: u = e1, e2, e1+e2, e2
    Bijk (pair {i,j} parallel, k in {g, p, s}): u_i = u_j = e1, the third of u_1..u_3 = e2, u_4 = e1+e2 / e1 / e2
    C:  u = e1, e1, e1, e2.
In each chart W U = I is solved for 4 entries of W (a unimodular substitution, valid over every ring), so the
unknowns are the 4 free entries of W, x (chart A1 only), tau, nu; the equations are the characteristic
polynomial of A = tau (2P - 1) C^-1 (tau^k e_k(S0 C^-1) = e_k(alpha), tau^4 = prod(alpha) det C) and the relation
(C^-4 S0 C^-1 S0 C^-1)^2 = nu (equivalent to (c^-4 a^2)^2 scalar).  For the representative datum of each Galois orbit,
Singular's lift gives 1 = sum T_i f_i over Q(zeta_77); every rational denominator of the T_i is printed; a prime l not
dividing any of them (and l not in {2, 7, 11}) carries no tuple of the orbit in this chart in characteristic l (reduce the
identity modulo a prime above l; substituting the other primitive 77th roots covers the whole Galois orbit).
modes:
    fp P [P ...]          all 150 data, all 12 charts over F_p (p = 1 mod 77): UNIT expected everywhere
    lift I [CHART ...] [--variants=dp,rdp,Dp] [--timeout=S]
                          orbit I over Q(zeta_77) (minpoly Phi_77): std + lift for each variant (dp: degrevlex; rdp: degrevlex
                          with the variables reversed; Dp: deglex), certificate written to $EN43/cert_I_CHART_VAR.txt, lcm D of
                          its rational denominators; Singular checks matrix(I)*T == 1.  A prime l (not 2, 7, 11) can carry a
                          tuple of the orbit in this chart only if l divides gcd(D over the variants); printed per chart
    dens I CHART VAR      re-read a written certificate and print the lcm of its denominators
    fq L I [CHART ...] [--trace]
                          the chart systems of orbit I over F_L(zeta_77) for every datum of the orbit up to the Frobenius
                          (Groebner basis; UNIT = no tuple of the orbit in that chart in characteristic L)
    --trace (with lift)   add the equation trace(h) = 0, i.e. h = C^-4 S0 C^-1 S0 C^-1 has two 2-dimensional eigenspaces (the
                          doubly non-rigid subcase dim C(g) = 8; the rigid subcase dim C(g) = 10 is excluded over every field,
                          R42 section 2.3; valid for char != 2); file tags get a suffix T.  Used for chart A1.
usage: python3 -B experiments/round43_en_c1chart.py MODE ARGS
"""
import math
import os
import re
import subprocess
import sys
import time

import sympy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round42_en_c1gb as g  # noqa: E402  (data, orbits, minor sums)

N = 77
WORK = os.environ.get('EN43', os.path.join(os.getcwd(), 'c1chart_work'))


def charts():
    e1, e2, e12 = ('1', '0'), ('0', '1'), ('1', '1')
    out = [('A1', [e1, e2, e12, ('1', 'x')]), ('A2', [e1, e2, e12, e2])]
    for pair, single in (((0, 1), 2), ((0, 2), 1), ((1, 2), 0)):
        for nm, u4 in (('g', e12), ('p', e1), ('s', e2)):
            rows = [None] * 4
            rows[pair[0]] = e1
            rows[pair[1]] = e1
            rows[single] = e2
            rows[3] = u4
            out.append(('B%d%d%s' % (pair[0] + 1, pair[1] + 1, nm), rows))
    out.append(('C', [e1, e1, e1, e2]))
    return out


WVARS = ['W%d%d' % (r, i) for r in range(2) for i in range(4)]


def wsolve(rows):
    """solve W U = I_2 (polynomially, integer coefficients) for 4 of the 8 entries of W; returns (entries of W as strings,
    free variables).  The solution is a unimodular substitution, so the reduced system is equivalent over every ring."""
    x = sympy.Symbol('x')
    Ws = sympy.Matrix(2, 4, sympy.symbols(' '.join(WVARS)))
    U = sympy.Matrix([[sympy.sympify(a), sympy.sympify(b)] for a, b in rows])
    eqs = list(Ws * U - sympy.eye(2))
    order = []
    for i in range(4):                     # prefer pivots in columns whose row u_i is e1 or e2
        if rows[i] in (('1', '0'), ('0', '1')):
            order += [Ws[0, i], Ws[1, i]]
    order += [v for v in Ws if v not in order]
    sol = sympy.solve(eqs, order[:8], dict=True)
    assert len(sol) == 1
    sol = sol[0]
    ent = []
    for v in Ws:
        e = sympy.expand(sol.get(v, v))
        assert e.is_polynomial() and all(t.is_integer for t in sympy.Poly(e, *(list(Ws) + [x])).coeffs()), (rows, e)
        ent.append(str(e).replace('**', '^'))
    free = [str(v) for v in Ws if v not in sol]
    assert len(free) == 4, (rows, free)
    chk = sympy.expand((sympy.Matrix(2, 4, [sympy.sympify(e) for e in ent]) * U) - sympy.eye(2))
    assert chk == sympy.zeros(2, 2)
    return ent, free


def varlist(withx, rows=None):
    if rows is None:
        return ('x,' if withx else '') + 'W00,W01,W02,W03,W10,W11,W12,W13,nu,tau'
    return ('x,' if withx else '') + ','.join(wsolve(rows)[1]) + ',nu,tau'


TRACE = False   # --trace: add trace(h) = 0 (the doubly non-rigid subcase; the rigid subcase is excluded over every field, R42 2.3)


def chart_body(rows, Cent, Cinv, alpha, subst=True):
    es = [str(g.esym(alpha, k)).replace('**', '^') for k in (1, 2, 3, 4)]
    went = wsolve(rows)[0] if subst else WVARS
    return ['matrix U[4][2]=%s;' % ','.join('%s,%s' % r for r in rows),
            'matrix Wm[2][4]=%s;' % ','.join(went),
            'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
            'matrix E2[2][2]=1,0,0,1;',
            'matrix c[4][4]=%s;' % ','.join(Cent), 'matrix ci[4][4]=%s;' % ','.join(Cinv),
            'if (ci*c!=E) {print("BAD INVERSE");}',
            'matrix P=U*Wm; matrix s=2*P-E; matrix WU=Wm*U-E2;',
            'matrix ci4=ci*ci*ci*ci; matrix h=ci4*s*ci*s*ci; matrix Lm=h*h-nu*E; matrix sc=s*ci;',
            'if (size(ideal(WU))!=0) {print("BAD SUBST");}' if subst else '',
            ('ideal I=ideal(Lm),' if subst else 'ideal I=ideal(WU),ideal(Lm),') +
            'tau*trace(sc)-(%s),tau^2*(%s)-(%s),tau^3*(%s)-(%s),tau^4-(%s)*det(c);'
            % (es[0], g.minor_sum('sc', 2), es[1], g.minor_sum('sc', 3), es[2], es[3]),
            'I=I,trace(h);' if TRACE else '']


def run_singular(text, tag, timeout=None):
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, tag + '.sing')
    with open(fn, 'w') as f:
        f.write(text + '\nquit;\n')
    r = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=timeout)
    return [l.strip() for l in r.stdout.split('\n') if l.strip() and not l.startswith('// ** redefining')]


def mode_fp(primes):
    for p in primes:
        assert sympy.isprime(p) and p % N == 1
        w = next(pow(h, (p - 1) // N, p) for h in range(2, p) if pow(pow(h, (p - 1) // N, p), 7, p) != 1
                 and pow(pow(h, (p - 1) // N, p), 11, p) != 1)
        parts = []
        for A, C in g.DATA:
            for name, rows in charts():
                parts += ['ring r=%d,(%s),dp; option(redSB);' % (p, varlist(name == 'A1', rows))]
                parts += chart_body(rows, g.diag_entries([str(pow(w, e, p)) for e in C]),
                                    g.diag_entries([str(pow(w, -e % N, p)) for e in C]), [sympy.Integer(pow(w, e, p)) for e in A])
                parts += ['ideal G=std(I); if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT %s");}' % name,
                          'kill r;']
        t0 = time.time()
        out = run_singular('\n'.join(parts), 'fp_%d' % p)
        print('F_%d (w = %d): %d data x %d charts, UNIT %d, other %s [%.1f s]'
              % (p, w, len(g.DATA), len(charts()), out.count('UNIT'), [l for l in out if l != 'UNIT'][:4], time.time() - t0),
              flush=True)


def denominators(text):
    return [int(d) for d in re.findall(r'/(\d+)', text)]


def lcm_list(xs):
    out = 1
    for x in set(xs):
        out = out * x // math.gcd(out, x)
    return out


def small_factor(n, bound=10 ** 6):
    """trial division up to bound; returns (dict of small prime factors, cofactor); the cofactor is tested for primality"""
    fac = {}
    for q in sympy.primerange(2, bound):
        if n % q == 0:
            e = 0
            while n % q == 0:
                n //= q
                e += 1
            fac[q] = e
        if q * q > n:
            break
    if n > 1 and n < bound * bound:
        fac[n] = fac.get(n, 0) + 1
        n = 1
    return fac, n


def fmt_fac(fac, cof):
    s = ' * '.join('%d^%d' % (q, e) if e > 1 else str(q) for q, e in sorted(fac.items())) or '1'
    if cof > 1:
        s += ' * [cofactor of %d digits, %s]' % (len(str(cof)), 'prime' if sympy.isprime(cof) else 'composite')
    return s


VARIANTS = {'dp': (False, 'dp'), 'rdp': (True, 'dp'), 'Dp': (False, 'Dp')}


def mode_lift(i, names, timeout, variants):
    reps = g.orbits(g.UNITS)
    (A, C), sz = reps[i]
    mp = str(sympy.cyclotomic_poly(N, sympy.Symbol('w'))).replace('**', '^')
    summary = []
    for name, rows in charts():
        if names and name not in names:
            continue
        Ds = {}
        for var in variants:
            vl = varlist(name == 'A1', rows).split(',')
            if var in VARIANTS:
                rev, order = VARIANTS[var]
                if rev:
                    vl = vl[::-1]
            else:                                   # custom order 'o:VAR1.VAR2...' (dp), e.g. o:x.nu.tau.W03.W02.W12.W13
                order, cust = 'dp', var[2:].split('.')
                assert sorted(cust) == sorted(vl), (cust, vl)
                vl = cust
            vtag = var if var in VARIANTS else 'o' + ''.join(v[0] if v[0] != 'W' else v[1:] for v in var[2:].split('.'))
            vtag += 'T' if TRACE else ''
            cert = os.path.join(WORK, 'cert_%d_%s_%s.txt' % (i, name, vtag))
            L = ['ring r=(0,w),(%s),%s; minpoly=%s; option(redSB);' % (','.join(vl), order, mp)]
            L += chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                            [g.W(e) for e in A])
            L = [l.replace('W)', 'w)').replace('W^', 'w^').replace('W*', 'w*') if l.startswith('ideal I=') else l for l in L]
            L += ['int t0=timer; ideal G=std(I); int t1=timer;',
                  'if (size(G)==1 && G[1]==1) {print("UNIT std "+string(t1-t0)+" s");} else {print("NONUNIT dim="+string(dim(G)));}',
                  'matrix T=lift(I,ideal(1)); int t2=timer; print("lift "+string(t2-t1)+" s");',
                  'matrix Ch=matrix(I)*T; if (Ch[1,1]==1) {print("IDENTITY OK");} else {print("IDENTITY FAILED");}',
                  'int k; int nt=0; for(k=1;k<=nrows(T);k++){nt=nt+size(T[k,1]);} print("generators "+string(size(I))+" terms "+string(nt));',
                  'link l=":w %s"; write(l, string(I)); write(l, "CERTIFICATE"); write(l, string(T)); close(l);' % cert]
            t0 = time.time()
            try:
                out = run_singular('\n'.join(L), 'lift_%d_%s_%s' % (i, name, vtag), timeout)
            except subprocess.TimeoutExpired:
                print('orbit %d chart %s %s: TIMEOUT after %d s' % (i, name, var, timeout), flush=True)
                continue
            ok = os.path.exists(cert) and 'IDENTITY OK' in out and 'BAD SUBST' not in out and 'BAD INVERSE' not in out
            D = lcm_list(denominators(open(cert).read().split('CERTIFICATE')[1])) if ok else None
            if ok:
                Ds[var] = D
            print('orbit %d chart %s %s: %s; lcm of denominators: %s [%.1f s]' % (
                i, name, var, ' | '.join(out), ('%d digits' % len(str(D))) if D else 'n/a', time.time() - t0), flush=True)
        if Ds:
            G = 0
            for D in Ds.values():
                G = math.gcd(G, D)
            fac, cof = small_factor(G)
            print('ORBIT %d CHART %s: gcd over %d certificates (%s) = %s' % (i, name, len(Ds), ','.join(Ds), fmt_fac(fac, cof)),
                  flush=True)
            summary.append((name, G, fac, cof))
        else:
            print('ORBIT %d CHART %s: NO CERTIFICATE' % (i, name), flush=True)
    return summary


def mode_fq(ell, i, names):
    """chart systems over F_ell(w), w a primitive 77th root (minpoly an irreducible factor of Phi_77 mod ell), for every datum of
    Galois orbit i up to the Frobenius (multiplication by ell): UNIT everywhere means no tuple of the orbit in these charts in
    characteristic ell (ell not 2, 7, 11)"""
    assert sympy.isprime(ell) and ell not in (2, 7, 11)
    rep = g.orbits(g.UNITS)[i][0]
    orb = set(g.canon((tuple(sorted(u * e % N for e in rep[0])), tuple(sorted(u * e % N for e in rep[1])))) for u in g.UNITS)
    frob = [d for d, sz in g.orbits([ell % N]) if d in orb]
    mp, deg = g.factor_mod(N, ell)
    parts = []
    for A, C in frob:
        for name, rows in charts():
            if names and name not in names:
                continue
            parts += ['ring r=(%d,w),(%s),dp; minpoly=%s; option(redSB);' % (ell, varlist(name == 'A1', rows), mp)]
            body = chart_body(rows, g.diag_entries(['w^%d' % e for e in C]), g.diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                              [g.W(e) for e in A])
            parts += [l.replace('W)', 'w)').replace('W^', 'w^').replace('W*', 'w*') if l.startswith('ideal I=') else l for l in body]
            parts += ['ideal G=std(I); if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT %s dim "+string(dim(G)));}' % name,
                      'kill r;']
    t0 = time.time()
    out = run_singular('\n'.join(parts), 'fq_%d_%d' % (ell, i))
    print('characteristic %d over F_{%d^%d}, orbit %d (%d of %d data up to Frobenius), charts %s%s: UNIT %d, other %s [%.1f s]'
          % (ell, ell, deg, i, len(frob), len(orb), ','.join(names) if names else 'all', ' +trace' if TRACE else '',
             out.count('UNIT'), [l for l in out if l != 'UNIT'][:3], time.time() - t0), flush=True)


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'fp':
        mode_fp([int(x) for x in sys.argv[2:]])
    elif m == 'lift':
        TRACE = '--trace' in sys.argv
        args = [a for a in sys.argv[3:] if not a.startswith('--')]
        to = next((int(a[10:]) for a in sys.argv[3:] if a.startswith('--timeout=')), None)
        vs = next((a[11:].split(',') for a in sys.argv[3:] if a.startswith('--variants=')), ['dp', 'rdp'])
        mode_lift(int(sys.argv[2]), args, to, vs)
    elif m == 'fq':
        TRACE = '--trace' in sys.argv
        mode_fq(int(sys.argv[2]), int(sys.argv[3]), [a for a in sys.argv[4:] if not a.startswith('--')])
    elif m == 'dens':
        txt = open(os.path.join(WORK, 'cert_%s_%s_%s.txt' % tuple(sys.argv[2:5]))).read().split('CERTIFICATE')[1]
        D = lcm_list(denominators(txt))
        print('lcm of denominators:', fmt_fac(*small_factor(D)))
