#!/usr/bin/env python3
"""Round 42, track en: C1 type (4,4,8) by Groebner bases (research/round-42-en.md, section 2.4).  Needs Singular.

Formulation (proved equivalent in the report): lifts A (A^7 = 1), C (C^11 = 1), S = AC = tau (2P - 1) with P a rank-2
projection (characteristic != 2), resp. S = tau (1 + N), N^2 = 0 (characteristic 2).  Unknowns: the 16 entries of P (or N),
nu, tau.  Equations:
    P^2 = P, tr P = 2          (resp. N^2 = 0)
    tau^k e_k(A^-1 S0) = e_k(gamma)  (k = 1, 2, 3; S0 = S / tau; e_k by principal minors, no division), tau^4 = det(A) prod(gamma)
    A^2 (S0 A)^4 A^2 = nu (A^-1 S0)^4          (<=> (C^-4 A^2)^2 scalar)
A = diag(alpha) (alpha 4 distinct 7th roots), gamma = 4 distinct 11th roots (all 1 in characteristic 11, with ANY Jordan type
of C allowed; in characteristic 7, C = diag(gamma) and A = S C^-1 has characteristic polynomial (x-1)^4, ANY Jordan type).  No gauge is fixed and irreducibility is not imposed, so the unit ideal
excludes every 4-dimensional tuple (reducible or not) with these characteristic polynomials.  Data: 150 classes of (alpha-set,
gamma-set) modulo the twists alpha -> zeta7 alpha, gamma -> zeta11 gamma; 8 Galois orbits under (Z/77)^x.
modes:
    char0 I [TIMEOUT] [--cdiag|--newton]   exact Groebner basis over Q(zeta_77) (Singular minpoly = Phi_77) for the
                        representative of Galois orbit I (--cdiag: C diagonal and A = S C^-1 with prescribed characteristic
                        polynomial instead; --newton: A diagonal, characteristic polynomial of C by Newton power sums)
    fp P [P ...]        all 150 data over F_p (p = 1 mod 77), one Singular session per prime
    small L             characteristic L in {2, 3, 7, 11} (and any other prime, e.g. 'small 23'), representatives of Frobenius orbits
                        over F_{L^f} (minpoly = an irreducible factor of Phi_77, Phi_11 or Phi_7 mod L)
    sanity P            encoding checks over F_p (first 6 data): without the g-relation (expected: not (1), dimension 6 =
                        2 moduli + 3 (torus centralising A, no gauge) + 1 (nu)); with only the diagonal entries of the
                        g-relation (observed at p = 1000231: (1) for 5 of the 6 data, dimension 3 for the first)
    zgb I [--diag]      Groebner basis over Z with zeta as a variable (Phi_77 in the ideal): prints the integer d with
                        I cap Z = (d), if Singular finishes (prepared, not run in Round 42)
Each line printed is 'UNIT' (no solution) or 'NONUNIT dim=...'.
usage: python3 -B experiments/round42_en_c1gb.py MODE ARGS   (work files in $EN42 or ./c1gb_work)
"""
import itertools
import math
import os
import subprocess
import sys
import time

import sympy

N = 77
WORK = os.environ.get('EN42', os.path.join(os.getcwd(), 'c1gb_work'))
VARS = 'P00,P01,P02,P03,P10,P11,P12,P13,P20,P21,P22,P23,P30,P31,P32,P33,nu,tau'


def canon(d):
    A, C = d
    best = None
    for s in range(7):
        for t in range(11):
            x = (tuple(sorted((e + 11 * s) % N for e in A)), tuple(sorted((e + 7 * t) % N for e in C)))
            if best is None or x < best:
                best = x
    return best


def all_data():
    out = set()
    for A in itertools.combinations(range(7), 4):
        for C in itertools.combinations(range(11), 4):
            out.add(canon((tuple(sorted(11 * i % N for i in A)), tuple(sorted(7 * j % N for j in C)))))
    return sorted(out)


DATA = all_data()
UNITS = [u for u in range(1, N) if math.gcd(u, N) == 1]


def orbits(mults):
    seen, reps = set(), []
    for d in DATA:
        if d in seen:
            continue
        orb, todo = set(), [d]
        while todo:
            x = todo.pop()
            if x in orb:
                continue
            orb.add(x)
            for u in mults:
                todo.append(canon((tuple(sorted(u * e % N for e in x[0])), tuple(sorted(u * e % N for e in x[1])))))
        seen |= orb
        reps.append((d, len(orb)))
    return reps


def minor_sum(name, k):
    terms = []
    for S in itertools.combinations(range(4), k):
        ent = ','.join('%s[%d][%d]' % (name, i + 1, j + 1) for i in S for j in S)
        terms.append('det(matrix(ideal(%s),%d,%d))' % (ent, k, k))
    return '+'.join(terms)


def esym(vals, k):
    return sympy.expand(sum(sympy.Mul(*S) for S in itertools.combinations(vals, k)))


def body(Aent, Ainv, gam, mode, extra_ring=''):
    """Aent/Ainv: 16 entry strings of A and A^-1; gam: 4 sympy expressions (in W) for gamma; mode 'P' or 'N'"""
    L = ['matrix P[4][4]=%s;' % VARS.replace(',nu,tau', ''),
         'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
         'matrix a[4][4]=%s;' % ','.join(Aent), 'matrix ai[4][4]=%s;' % ','.join(Ainv),
         'if (ai*a!=E) {print("BAD INVERSE");}']
    if mode == 'P':
        L.append('matrix s=2*P-E; ideal I0=ideal(P*P-P),trace(P)-2;')
    else:
        L.append('matrix s=E+P; ideal I0=ideal(P*P);')
    L.append('matrix sa=s*a; matrix ais=ai*s; matrix sa2=sa*sa; matrix ais2=ais*ais; matrix a2=a*a;')
    L.append('matrix Lm=a2*sa2*sa2*a2 - nu*ais2*ais2;')
    es = [str(esym(gam, k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    L.append('ideal I=I0,ideal(Lm),tau*trace(ais)-(%s),tau^2*(%s)-(%s),tau^3*(%s)-(%s),tau^4-det(a)*(%s);'
             % (es[0], minor_sum('ais', 2), es[1], minor_sum('ais', 3), es[2], es[3]))
    L.append('ideal G=std(I);')
    L.append('if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT dim="+string(dim(G)));}')
    return L


def bodyc(Cent, Cinv, alpha):
    """C diagonal (C^11 = 1), S = AC = tau (2P - 1), A = S C^-1 with characteristic polynomial prod (x - alpha_i):
    tau^k e_k(S0 C^-1) = e_k(alpha) (k = 1, 2, 3), tau^4 = prod(alpha) det(C); g^2 scalar <=> (C^-4 S0 C^-1 S0 C^-1)^2 = nu"""
    es = [str(esym(alpha, k)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3, 4)]
    L = ['matrix P[4][4]=%s;' % VARS.replace(',nu,tau', ''),
         'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
         'matrix c[4][4]=%s;' % ','.join(Cent), 'matrix ci[4][4]=%s;' % ','.join(Cinv),
         'if (ci*c!=E) {print("BAD INVERSE");}',
         'matrix s=2*P-E; ideal I0=ideal(P*P-P),trace(P)-2;',
         'matrix ci4=ci*ci*ci*ci; matrix h=ci4*s*ci*s*ci; matrix Lm=h*h-nu*E; matrix sc=s*ci;',
         'ideal I=I0,ideal(Lm),tau*trace(sc)-(%s),tau^2*(%s)-(%s),tau^3*(%s)-(%s),tau^4-(%s)*det(c);'
         % (es[0], minor_sum('sc', 2), es[1], minor_sum('sc', 3), es[2], es[3]),
         'ideal G=std(I);',
         'if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT dim="+string(dim(G)));}']
    return L


def bodyn(Aent, Ainv, gam):
    """characteristic 0 only (second formulation of body(..., 'P')): the characteristic polynomial of C = tau A^-1 S0 is imposed
    by Newton power sums, tau^k tr((A^-1 S0)^k) = p_k(gamma) (k = 1, 2, 3), tau^4 = det(A) prod(gamma)"""
    ps = [str(sum(g ** k for g in gam)).replace('**', '^').replace('W', 'w') for k in (1, 2, 3)]
    pr = str(sympy.Mul(*gam)).replace('**', '^').replace('W', 'w')
    return ['matrix P[4][4]=%s;' % VARS.replace(',nu,tau', ''),
            'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
            'matrix a[4][4]=%s;' % ','.join(Aent), 'matrix ai[4][4]=%s;' % ','.join(Ainv),
            'if (ai*a!=E) {print("BAD INVERSE");}',
            'matrix s=2*P-E; matrix sa=s*a; matrix ais=ai*s; matrix sa2=sa*sa; matrix ais2=ais*ais; matrix a2=a*a;',
            'matrix Lm=a2*sa2*sa2*a2 - nu*ais2*ais2; matrix PP=P*P-P;',
            'matrix c1=ais; matrix c2=c1*c1; matrix c3=c2*c1;',
            'ideal I=ideal(PP),ideal(Lm),trace(P)-2,tau*trace(c1)-(%s),tau^2*trace(c2)-(%s),tau^3*trace(c3)-(%s),'
            'tau^4-det(a)*(%s);' % (ps[0], ps[1], ps[2], pr),
            'ideal G=std(I);',
            'if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT dim="+string(dim(G)));}']


def body7(Cent, Cinv):
    """characteristic 7: C = diag(gamma) (C^11 = 1), S = AC = tau (2P - 1), A = S C^-1 with tau^k e_k(S0 C^-1) = binom(4, k),
    tau^4 = det(C) (A unipotent, any Jordan type); g = C^-4 A^2 = tau^2 C^-4 S0 C^-1 S0 C^-1, so g^2 scalar <=>
    (C^-4 S0 C^-1 S0 C^-1)^2 = nu"""
    L = ['matrix P[4][4]=%s;' % VARS.replace(',nu,tau', ''),
         'matrix E[4][4]=1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1;',
         'matrix c[4][4]=%s;' % ','.join(Cent), 'matrix ci[4][4]=%s;' % ','.join(Cinv),
         'if (ci*c!=E) {print("BAD INVERSE");}',
         'matrix s=2*P-E; ideal I0=ideal(P*P-P),trace(P)-2;',
         'matrix ci4=ci*ci*ci*ci; matrix h=ci4*s*ci*s*ci; matrix Lm=h*h-nu*E; matrix sc=s*ci;',
         'ideal I=I0,ideal(Lm),tau*trace(sc)-4,tau^2*(%s)-6,tau^3*(%s)-4,tau^4-det(c);' % (minor_sum('sc', 2), minor_sum('sc', 3)),
         'ideal G=std(I);',
         'if (size(G)==1 && G[1]==1) {print("UNIT");} else {print("NONUNIT dim="+string(dim(G)));}']
    return L


def diag_entries(vals):
    return [(vals[i] if i == j else '0') for i in range(4) for j in range(4)]


def run_singular(text, tag, timeout=None):
    os.makedirs(WORK, exist_ok=True)
    fn = os.path.join(WORK, tag + '.sing')
    with open(fn, 'w') as f:
        f.write(text + '\nquit;\n')
    out = subprocess.run(['Singular', '-q', fn], capture_output=True, text=True, timeout=timeout).stdout
    return [l.strip() for l in out.split('\n') if l.strip()]


def W(e):
    return sympy.Symbol('W') ** (e % N)


def mode_char0(i, timeout, cdiag=False, newton=False):
    reps = orbits(UNITS)
    d, sz = reps[i]
    A, C = d
    ring = ['ring r=(0,w),(%s),dp;' % VARS,
            'minpoly=%s;' % str(sympy.cyclotomic_poly(N, sympy.Symbol('w'))).replace('**', '^'), 'option(redSB);']
    if cdiag:
        txt = '\n'.join(ring + bodyc(diag_entries(['w^%d' % e for e in C]), diag_entries(['w^%d' % ((N - e) % N) for e in C]),
                                     [W(e) for e in A]))
    elif newton:
        txt = '\n'.join(ring + bodyn(diag_entries(['w^%d' % e for e in A]), diag_entries(['w^%d' % ((N - e) % N) for e in A]),
                                     [W(e) for e in C]))
    else:
        txt = '\n'.join(ring + body(diag_entries(['w^%d' % e for e in A]), diag_entries(['w^%d' % ((N - e) % N) for e in A]),
                                    [W(e) for e in C], 'P'))
    tag = 'c' if cdiag else ('n' if newton else '')
    t0 = time.time()
    out = run_singular(txt, 'char0_%d%s' % (i, tag), timeout)
    print('char0 orbit %d (size %d) alpha-exps %s gamma-exps %s (exponents of zeta_77), %s: %s [%.1f s]'
          % (i, sz, A, C, 'c diagonal' if cdiag else ('a diagonal, Newton sums' if newton else 'a diagonal, minors'),
             ' '.join(out), time.time() - t0), flush=True)


def isprime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))


def mode_fp(primes):
    for p in primes:
        assert isprime(p) and p % N == 1
        w = next(pow(h, (p - 1) // N, p) for h in range(2, p) if pow(pow(h, (p - 1) // N, p), 7, p) != 1
                 and pow(pow(h, (p - 1) // N, p), 11, p) != 1)
        parts = []
        for k, (A, C) in enumerate(DATA):
            parts += ['ring r=%d,(%s),dp; option(redSB);' % (p, VARS)]
            parts += body(diag_entries([str(pow(w, e, p)) for e in A]), diag_entries([str(pow(w, -e % N, p)) for e in A]),
                          [sympy.Integer(pow(w, e, p)) for e in C], 'P')
            parts += ['kill r;']
        t0 = time.time()
        out = run_singular('\n'.join(parts), 'fp_%d' % p)
        print('F_%d (w = %d): %d data, UNIT %d, other %s [%.1f s]' % (p, w, len(DATA), out.count('UNIT'),
                                                                       [l for l in out if l != 'UNIT'][:3], time.time() - t0),
              flush=True)


def mode_sanity(p, ndata=6):
    """encoding checks over F_p for the first ndata data: (a) without the g-relation the ideal is not (1) (expected
    dimension 3: the two moduli and nu); (b) only the four diagonal entries of the g-relation: already (1)"""
    assert isprime(p) and p % N == 1
    w = next(pow(h, (p - 1) // N, p) for h in range(2, p) if pow(pow(h, (p - 1) // N, p), 7, p) != 1
             and pow(pow(h, (p - 1) // N, p), 11, p) != 1)
    for tag, rep in (('without g-relation', ','), ('diagonal of g-relation only', ',Lm[1][1],Lm[2][2],Lm[3][3],Lm[4][4],')):
        parts = []
        for A, C in DATA[:ndata]:
            parts += ['ring r=%d,(%s),dp; option(redSB);' % (p, VARS)]
            L = body(diag_entries([str(pow(w, e, p)) for e in A]), diag_entries([str(pow(w, -e % N, p)) for e in A]),
                     [sympy.Integer(pow(w, e, p)) for e in C], 'P')
            L = [l.replace(',ideal(Lm),', rep) for l in L]
            parts += L + ['kill r;']
        out = run_singular('\n'.join(parts), 'sanity_%d' % p)
        print('F_%d, first %d data, %s: %s' % (p, ndata, tag, ' | '.join(out)), flush=True)


def factor_mod(n, ell):
    x = sympy.Symbol('w')
    fa = sympy.Poly(sympy.cyclotomic_poly(n, x), x, modulus=ell).factor_list()[1][0][0]
    return str(fa.as_expr()).replace('**', '^'), fa.degree()


def mode_small(ell):
    J = ['1', '1', '0', '0', '0', '1', '1', '0', '0', '0', '1', '1', '0', '0', '0', '1']
    Ji = ['1', '-1', '1', '-1', '0', '1', '-1', '1', '0', '0', '1', '-1', '0', '0', '0', '1']
    mode = 'N' if ell == 2 else 'P'
    jobs = []
    if ell == 7:                         # C = diag(gamma); A = S C^-1 with charpoly (x-1)^4 (any Jordan type); see body7
        mp, deg = factor_mod(11, 7)
        Cs = sorted(set(min(tuple(sorted((j + t) % 11 for j in Jj)) for t in range(11))
                        for Jj in itertools.combinations(range(11), 4)))
        parts = []
        for Cc in Cs:
            parts += ['ring r=(%d,w),(%s),dp; minpoly=%s; option(redSB);' % (ell, VARS, mp)]
            parts += body7(diag_entries(['w^%d' % j for j in Cc]), diag_entries(['w^%d' % ((11 - j) % 11) for j in Cc]))
            parts += ['kill r;']
        t0 = time.time()
        out = run_singular('\n'.join(parts), 'small_7')
        print('characteristic 7 over F_{7^%d} (C diagonal, A unipotent of any Jordan type): %d cases, UNIT %d, other %s [%.1f s]'
              % (deg, len(Cs), out.count('UNIT'), [l for l in out if l != 'UNIT'][:3], time.time() - t0), flush=True)
        return
    elif ell == 11:                      # gamma = 1 (C unipotent, any Jordan type); alpha-sets mod mu_7 (5)
        mp, deg = factor_mod(7, 11)
        As = sorted(set(min(tuple(sorted((i + t) % 7 for i in I)) for t in range(7))
                        for I in itertools.combinations(range(7), 4)))
        for Aa in As:
            jobs.append((diag_entries(['w^%d' % i for i in Aa]), diag_entries(['w^%d' % ((7 - i) % 7) for i in Aa]),
                         [sympy.Integer(1)] * 4, 'alpha-exps(zeta7) %s' % (Aa,)))
    else:                                # representatives of the orbits of the Frobenius (multiplication by ell)
        mp, deg = factor_mod(N, ell)
        for (A, C), sz in orbits([ell % N]):
            jobs.append((diag_entries(['w^%d' % e for e in A]), diag_entries(['w^%d' % ((N - e) % N) for e in A]),
                         [W(e) for e in C], 'exps(zeta77) %s %s (Frobenius orbit %d)' % (A, C, sz)))
    parts = []
    for Aent, Ainv, gam, lab in jobs:
        parts += ['ring r=(%d,w),(%s),dp; minpoly=%s; option(redSB);' % (ell, VARS, mp)]
        parts += body(Aent, Ainv, gam, mode) + ['kill r;']
    t0 = time.time()
    out = run_singular('\n'.join(parts), 'small_%d' % ell)
    print('characteristic %d over F_{%d^%d}: %d cases, UNIT %d, other %s [%.1f s]'
          % (ell, ell, deg, len(jobs), out.count('UNIT'), [l for l in out if l != 'UNIT'][:3], time.time() - t0), flush=True)


def mode_zgb(i, diag):
    reps = orbits(UNITS)
    d, sz = reps[i]
    A, C = d
    ring = ['ring r=integer,(z,%s),dp;' % VARS, 'option(redSB);',
            'poly PHI=%s;' % str(sympy.cyclotomic_poly(N, sympy.Symbol('z'))).replace('**', '^')]
    L = body(diag_entries(['z^%d' % e for e in A]), diag_entries(['z^%d' % ((N - e) % N) for e in A]),
             [sympy.Symbol('W') ** e for e in C], 'P')
    L = [l.replace('W', 'z').replace('w', 'z') if 'ideal I=' in l else l for l in L]
    L = [l.replace('ideal I=I0,', 'ideal I=PHI,I0,') for l in L]
    if diag:
        L = [l.replace('ideal(Lm)', 'Lm[1][1],Lm[2][2],Lm[3][3],Lm[4][4]') for l in L]
    L = [l for l in L if not l.startswith('if (size(G)')]
    L.append('int k; for(k=1;k<=size(G);k++){ if(deg(G[k])==0){print("CONST "+string(G[k]));} } print("GBSIZE "+string(size(G)));')
    t0 = time.time()
    out = run_singular('\n'.join(ring + L), 'zgb_%d' % i)
    print('zgb orbit %d %s: %s [%.1f s]' % (i, 'diag' if diag else 'full', ' '.join(out)[:2000], time.time() - t0), flush=True)


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'char0':
        mode_char0(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else None,
                   '--cdiag' in sys.argv, '--newton' in sys.argv)
    elif m == 'fp':
        mode_fp([int(x) for x in sys.argv[2:]])
    elif m == 'small':
        mode_small(int(sys.argv[2]))
    elif m == 'zgb':
        mode_zgb(int(sys.argv[2]), '--diag' in sys.argv)
    elif m == 'sanity':
        mode_sanity(int(sys.argv[2]))
    elif m == 'orbits':
        reps = orbits(UNITS)
        print('%d data, %d Galois orbits:' % (len(DATA), len(reps)))
        for k, (d, sz) in enumerate(reps):
            print('  orbit %d size %d: alpha-exps %s gamma-exps %s' % (k, sz, d[0], d[1]))
