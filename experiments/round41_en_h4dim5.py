#!/usr/bin/env python3
"""Round 41, track en: H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>, representations of dimension 5 (research/round-41-en.md,
section 3): machine check of the case analysis showing that rho(q) is semisimple (the two dimension-4 types are re-checked
the same way first).

Setting (as in round41_en_h4dim4.py): Q = rho(q) = J in Jordan form, P = rho(p), T = P^2, X = P^-1 J, so T J = J^2 T and
X^4 = 1.  (a) P commutes with T, so a T-invariant subspace S with gcd(charpoly T|S, charpoly T|V/S) = 1 (a sum of
generalised eigenspaces of T) is P-invariant.  (b) On a subquotient Y invariant under J and P: (det T_Y)^2 = (det J_Y)^4.
For each of the five non-semisimple, non-unipotent Jordan types of dimension 5 (round41_en_h4dim4.py, part (4)) and each
case of the proof the script checks, exactly:
 (1) the family T(params) satisfies T J = J^2 T identically in Q(z), z = exp(2 pi i/21) (reduction modulo Phi_21), and the
     coefficient matrix of T -> T J - J^2 T has rank 25 - #params modulo the prime (43, z - r) of Z[z] (the rank can only
     drop under reduction, so the family is the whole intertwiner space);
 (2) each subspace used is spanned by basis vectors and is J- and T-invariant;
 (3) P-invariance in the case: the ideal (case equations, Res(charpoly T|S, charpoly T|V/S), 1 - t*prod(non-zero
     quantities of the case)) is the unit ideal;
 (4) contradiction: the ideal (case equations, the equations (b), 1 - t*prod(non-zero quantities)) is the unit ideal.
Usage: python3 -B experiments/round41_en_h4dim5.py      (about 10 s)
"""
import sympy as sp

z, x, t = sp.symbols('z x t')
PHI = sp.cyclotomic_poly(21, z)
W = z**7            # primitive cube root of unity
Z7 = z**3           # primitive 7th root of unity
P_MOD = 43          # 43 = 2*21 + 1
ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)


def red(e):
    return sp.expand(sp.rem(sp.expand(e), PHI, z))


def root21():
    for g in range(2, P_MOD):
        r = pow(g, 2, P_MOD)                    # g^2 has order 21 iff g generates F_43^*
        if all(pow(g, 42 // q, P_MOD) != 1 for q in (2, 3, 7)):
            return r
    raise ValueError


R21 = root21()


def modp(e):
    e = sp.expand(e).subs(z, R21)
    num, den = sp.fraction(sp.together(e))
    return int(num) * pow(int(den), -1, P_MOD) % P_MOD


def rank_modp(rows):
    rows = [[v % P_MOD for v in r] for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, P_MOD)
        rows[rk] = [v * inv % P_MOD for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % P_MOD for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def intertwiner_check(name, J, T, params):
    n = J.shape[0]
    fam = all(red(e) == 0 for e in (T * J - J * J * T))
    Jp = J.applyfunc(modp)
    J2p = (J * J).applyfunc(modp)
    cols = []
    for i in range(n):
        for j in range(n):
            E = sp.zeros(n, n)
            E[i, j] = 1
            L = E * Jp - J2p * E
            cols.append([int(v) % P_MOD for v in L])
    rows = [list(r) for r in zip(*cols)]
    rk = rank_modp(rows)
    fam_rows = [[modp(sp.diff(e, p_)) for e in T] for p_ in params]
    frk = rank_modp(fam_rows)
    check(fam and n * n - rk == len(params) and frk == len(params),
          '%s: {T : TJ = J^2 T} is the %d-parameter family (rank mod %d: %d)' % (name, len(params), P_MOD, rk))


def invariant(M, S):
    return all(red(M[r, c]) == 0 for r in range(M.shape[0]) if r not in S for c in S)


def charpoly(M):
    return sp.factor(red((x * sp.eye(M.shape[0]) - M).det()))


def run_type(name, J, T, params, cases):
    print('==== type %s' % name)
    intertwiner_check(name, J, T, params)
    n = J.shape[0]
    cache = {}
    for S in sorted({tuple(u[0]) for c in cases for u in c['uses']}):
        C = [i for i in range(n) if i not in S]
        inv = invariant(J, S) and invariant(T, S)
        chi_s, chi_q = charpoly(T.extract(list(S), list(S))), charpoly(T.extract(C, C))
        dJs, dJq = red(J.extract(list(S), list(S)).det()), red(J.extract(C, C).det())
        dTs, dTq = red(T.extract(list(S), list(S)).det()), red(T.extract(C, C).det())
        res = red(sp.resultant(sp.expand(chi_s), sp.expand(chi_q), x))
        check(inv and not any(e.has(z) for e in (chi_s, chi_q, dTs, dTq, res)) and red(dJs**4) == 1 and red(dJq**4) == 1,
              '%s: S = %s invariant under J and T; charpoly T|S = %s, T|V/S = %s; (det J)^4 = 1 on S and V/S'
              % (name, list(S), chi_s, chi_q))
        cache[S] = dict(res=res, sub=sp.expand(dTs**2 - 1), quot=sp.expand(dTq**2 - 1))
    def unit_ideal(polys):
        gens = sorted(set().union(*[sp.sympify(p_).free_symbols for p_ in polys]), key=str)
        return list(sp.groebner(polys, *gens, order='grevlex').exprs) == [1]

    for c in cases:
        nz = sp.Mul(*c['nonzero'])
        derived = []
        for S, kind in c['uses']:
            S = tuple(S)
            check(unit_ideal(c['eqs'] + [cache[S]['res'], 1 - t * nz]),
                  '%s, case %s: S = %s is P-invariant (resultant non-zero)' % (name, c['name'], list(S)))
            derived.append(cache[S][kind])
        G = sp.groebner(c['eqs'] + derived + [1 - t * nz],
                        *sorted(set().union(*[sp.sympify(p_).free_symbols for p_ in c['eqs'] + derived + [t * nz]]), key=str),
                        order='grevlex')
        check(list(G.exprs) == [1], '%s, case %s: equations (b) %s on %s are inconsistent'
              % (name, c['name'], [sp.factor(e) for e in derived], [(list(S), k) for S, k in c['uses']]))


# ---------------------------------------------------------------- dimension 4 again (types A and B of round41_en_h4dim4.py)
d, b, f, g, dp, bp = sp.symbols('d b f g dp bp')
J = sp.diag(sp.Matrix([[1, 1], [0, 1]]), W, W**2)
T = sp.zeros(4, 4)
T[0, 0], T[0, 1], T[1, 1], T[3, 2], T[2, 3] = 2 * d, b, d, g, f
F = f * g
run_type('4A = J2(1) + w + w^2 [e1,e2; e3; e4]', J, T, (d, b, f, g), [
    dict(name='fg != d^2, 4d^2', eqs=[], nonzero=[d, f, g, F - d**2, F - 4 * d**2], uses=[((0,), 'sub'), ((0, 2, 3), 'quot')]),
    dict(name='fg = d^2', eqs=[F - d**2], nonzero=[d, f, g], uses=[((0,), 'sub'), ((0,), 'quot')]),
    dict(name='fg = 4d^2', eqs=[F - 4 * d**2], nonzero=[d, f, g], uses=[((0, 2, 3), 'quot'), ((0, 2, 3), 'sub')]),
])
J = sp.Matrix([[W, 1, 0, 0], [0, W, 0, 0], [0, 0, W**2, 1], [0, 0, 0, W**2]])
T = sp.zeros(4, 4)
T[2, 0], T[2, 1], T[3, 1] = 2 * W**2 * d, b, d
T[0, 2], T[0, 3], T[1, 3] = 2 * W * dp, bp, dp
run_type('4B = J2(w) + J2(w^2) [e1,e2; e3,e4]', J, T, (d, b, dp, bp), [
    dict(name='all', eqs=[], nonzero=[d, dp], uses=[((0, 2), 'sub'), ((0, 2), 'quot')]),
])

# ---------------------------------------------------------------- type 5a: 1 + J2(w) + J2(w^2)
c, d, b, dp, bp, h = sp.symbols('c d b dp bp h')
J = sp.Matrix([[1, 0, 0, 0, 0], [0, W, 1, 0, 0], [0, 0, W, 0, 0], [0, 0, 0, W**2, 1], [0, 0, 0, 0, W**2]])
T = sp.zeros(5, 5)
T[0, 0] = c
T[3, 1], T[3, 2], T[4, 2] = 2 * W**2 * d, b, d
T[1, 3], T[1, 4], T[2, 4] = 2 * W * dp, bp, dp
H = d * dp
run_type('5a = 1 + J2(w) + J2(w^2) [e0; e1,e2; e3,e4]', J, T, (c, d, b, dp, bp), [
    dict(name='c^2 != dd\', 4dd\'', eqs=[], nonzero=[c, d, dp, c**2 - H, c**2 - 4 * H], uses=[((1, 3), 'sub'), ((0, 1, 3), 'quot')]),
    dict(name='c^2 = dd\'', eqs=[c**2 - H], nonzero=[c, d, dp], uses=[((1, 3), 'sub'), ((1, 3), 'quot')]),
    dict(name='c^2 = 4dd\'', eqs=[c**2 - 4 * H], nonzero=[c, d, dp], uses=[((0, 1, 3), 'sub'), ((0, 1, 3), 'quot')]),
])

# ---------------------------------------------------------------- type 5b: J2(1) + (z7^a, z7^2a, z7^4a), two Galois classes
al, be, ga = sp.symbols('al be ga')
for expo in ((1, 2, 4), (3, 6, 5)):
    J = sp.diag(sp.Matrix([[1, 1], [0, 1]]), *[Z7**k for k in expo])
    T = sp.zeros(5, 5)
    T[0, 0], T[0, 1], T[1, 1] = 2 * d, b, d
    T[4, 2], T[3, 4], T[2, 3] = al, be, ga          # u_a -> u_{4a}... the odd square root of each eigenvalue
    K = al * be * ga
    run_type('5b = J2(1) + z7^%s [e1,e2; u%d,u%d,u%d]' % (str(expo), *expo), J, T, (d, b, al, be, ga), [
        dict(name='d^3 != k, 8d^3 != k', eqs=[], nonzero=[d, al, be, ga, K - d**3, K - 8 * d**3], uses=[((0,), 'sub'), ((0, 2, 3, 4), 'quot')]),
        dict(name='d^3 = k', eqs=[K - d**3], nonzero=[d, al, be, ga], uses=[((0,), 'sub'), ((0,), 'quot')]),
        dict(name='8d^3 = k', eqs=[K - 8 * d**3], nonzero=[d, al, be, ga], uses=[((0, 2, 3, 4), 'sub'), ((0, 2, 3, 4), 'quot')]),
    ])

# ---------------------------------------------------------------- type 5c: J2(1) + 1 + w + w^2
e, i, hh, f, g = sp.symbols('e i hh f g')
J = sp.diag(sp.Matrix([[1, 1], [0, 1]]), 1, W, W**2)          # basis e1, e2, e0, f3, f4
T = sp.zeros(5, 5)
T[0, 0], T[0, 1], T[1, 1], T[2, 1] = 2 * e, b, e, hh          # T e1 = 2e e1, T e2 = b e1 + e e2 + hh e0
T[0, 2], T[2, 2] = c, i                                       # T e0 = c e1 + i e0
T[4, 3], T[3, 4] = g, f                                       # T f3 = g f4, T f4 = f f3
F = f * g
base = [e, i, f, g]
E1, E10, E1F, U = (0,), (0, 2), (0, 3, 4), (0, 2, 3, 4)
run_type('5c = J2(1) + 1 + w + w^2 [e1,e2; e0; f3; f4]', J, T, (e, b, hh, c, i, f, g), [
    dict(name='generic', eqs=[], nonzero=base + [i - 2 * e, F - 4 * e**2, i - e, F - e**2], uses=[(E1, 'sub'), (U, 'quot')]),
    dict(name='1a i=2e, fg != e^2,4e^2', eqs=[i - 2 * e], nonzero=base + [F - e**2, F - 4 * e**2], uses=[(U, 'quot'), (E10, 'sub')]),
    dict(name='1b i=2e, fg = e^2', eqs=[i - 2 * e, F - e**2], nonzero=base, uses=[(E10, 'sub'), (E10, 'quot')]),
    dict(name='1c i=2e, fg = 4e^2', eqs=[i - 2 * e, F - 4 * e**2], nonzero=base, uses=[(U, 'quot'), (U, 'sub')]),
    dict(name='2a i=e, fg != e^2,4e^2', eqs=[i - e], nonzero=base + [F - e**2, F - 4 * e**2], uses=[(E1, 'sub'), (E1F, 'quot')]),
    dict(name='2b i=e, fg = e^2', eqs=[i - e, F - e**2], nonzero=base, uses=[(E1, 'sub'), (E1, 'quot')]),
    dict(name='2c i=e, fg = 4e^2', eqs=[i - e, F - 4 * e**2], nonzero=base, uses=[(E1F, 'quot'), (E1F, 'sub')]),
    dict(name='3a fg = 4e^2, i != 2e,e,-2e', eqs=[F - 4 * e**2], nonzero=base + [i - 2 * e, i - e, i + 2 * e], uses=[(U, 'quot'), (E1F, 'sub')]),
    dict(name='3b fg = 4e^2, i = -2e', eqs=[F - 4 * e**2, i + 2 * e], nonzero=base, uses=[(U, 'quot'), (U, 'sub')]),
    dict(name='4a fg = e^2, i != 2e,e,-e', eqs=[F - e**2], nonzero=base + [i - 2 * e, i - e, i + e], uses=[(E1, 'sub'), (E10, 'quot')]),
    dict(name='4b fg = e^2, i = -e', eqs=[F - e**2, i + e], nonzero=base, uses=[(E1, 'sub'), (E1, 'quot')]),
])

# ---------------------------------------------------------------- type 5d: J3(1) + w + w^2
y, zz = sp.symbols('y zz')
J = sp.diag(sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]]), W, W**2)   # basis e1, e2, e3, f3, f4
T = sp.zeros(5, 5)
T[0, 0], T[0, 1], T[0, 2], T[1, 1], T[1, 2], T[2, 2] = 4 * e, 2 * zz + e, y, 2 * e, zz, e
T[4, 3], T[3, 4] = g, f
run_type('5d = J3(1) + w + w^2 [e1,e2,e3; f3; f4]', J, T, (e, y, zz, f, g), [
    dict(name='fg != 16e^2, e^2', eqs=[], nonzero=[e, f, g, F - 16 * e**2, F - e**2], uses=[((0,), 'sub'), ((0, 1, 3, 4), 'quot')]),
    dict(name='fg = 16e^2', eqs=[F - 16 * e**2], nonzero=[e, f, g], uses=[((0, 1, 3, 4), 'quot'), ((0, 3, 4), 'sub')]),
    dict(name='fg = e^2', eqs=[F - e**2], nonzero=[e, f, g], uses=[((0,), 'sub'), ((0,), 'quot')]),
])

print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
