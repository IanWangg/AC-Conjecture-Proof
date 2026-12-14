#!/usr/bin/env python3
"""Round 41, track en: H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>, representations of dimension <= 4.

Exact checks for the proof (research/round-41-en.md, section 3) that rho(q) is semisimple whenever
rho : H4 -> GL_n(C), n <= 4.  Notation: Q = rho(q) = J in Jordan form, P = rho(p), T = P^2 (so T J = J^2 T),
X = rho(p^-1 q) = P^-1 J (so X^4 = 1).  P commutes with T, hence preserves every sum of generalised
eigenspaces of T; a subspace invariant under J and P is invariant under X.

 (0) enumerate the Jordan types of Q compatible with Q ~ Q^2 in dimension <= 4 (eigenvalues: odd-order roots
     of unity; Jordan partition constant on squaring orbits): the non-semisimple, non-unipotent ones are
     A = J2(1) + (w) + (w^2) and B = J2(w) + J2(w^2) only;
 (1) the solution space of T J = J^2 T over Q(w) (exact nullspace) for A and B: the 4-parameter families used;
 (2) the invariant subspaces, induced actions and determinants used in the proof;
 (3) the polynomial systems of the cases have Groebner basis [1] (no solution);
 (4) for the record, the non-semisimple non-unipotent Jordan types in dimensions 5 and 6 (open cases),
     written as ord<order of the eigenvalue>:<partition on each eigenvalue of that squaring orbit>.
Usage: python3 -B experiments/round41_en_h4dim4.py
"""
from fractions import Fraction
from itertools import product
from math import gcd

import sympy as sp

ok = True


def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)


# ---------------------------------------------------------------- (0) Jordan types
def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


orbits = []          # squaring orbits of odd-order roots of unity whose orbit size is <= 4
seen = set()
for m in (1, 3, 5, 7, 15):           # m | 2^k - 1 for some k <= 4
    for k in range(m):
        if gcd(k, m) != 1 and not (m == 1 and k == 0):
            continue
        x = Fraction(k, m)
        if x in seen:
            continue
        orb = []
        y = x
        while y not in orb:
            orb.append(y)
            y = (2 * y) % 1
        seen.update(orb)
        orbits.append(tuple(orb))
# every odd-order root of unity with squaring orbit of size <= 4 has order dividing 3, 7 or 15
check(all(len(o) <= 4 for o in orbits) and sum(len(o) for o in orbits) == 1 + 2 + 4 + 6 + 8,
      'squaring orbits of roots of unity of order 1, 3, 5, 7, 15: %d orbits' % len(orbits))

types = {n: [] for n in range(1, 5)}
choices = []
for o in orbits:
    opts = [()]
    for s in range(1, 5):
        if s * len(o) <= 4:
            opts += list(partitions(s))
    choices.append(opts)
for assign in product(*choices):
    dim = sum(len(o) * sum(pi) for o, pi in zip(orbits, assign))
    if 1 <= dim <= 4:
        types[dim].append(assign)
for n in range(1, 5):
    nonss = [a for a in types[n] if any(pi and max(pi) >= 2 for pi in a)]
    nonunip = [a for a in nonss if any(pi for o, pi in zip(orbits, a) if o != (Fraction(0),))]
    desc = []
    for a in nonunip:
        desc.append(' + '.join('%s:%s' % ('/'.join(str(v) for v in o), pi) for o, pi in zip(orbits, a) if pi))
    print('dim %d: %d types closed under squaring, %d non-semisimple, %d of them not unipotent: %s'
          % (n, len(types[n]), len(nonss), len(nonunip), desc))
    if n <= 3:
        check(len(nonunip) == 0, 'dim %d: every non-semisimple type is unipotent' % n)
    else:
        check(sorted(desc) == sorted(['0:(2,) + 1/3/2/3:(1,)', '1/3/2/3:(2,)']),
              'dim 4: the non-semisimple non-unipotent types are exactly A and B')

# ---------------------------------------------------------------- (1)-(3) exact linear algebra over Q(w)
w = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2          # primitive cube root of unity
check(sp.expand(w**2 + w + 1) == 0, 'w^2 + w + 1 = 0')


def ex(M):
    return M.applyfunc(sp.expand)


def nullity_family(J, Tfam, params):
    """exact nullspace of T -> T J - J^2 T (16 unknowns) and comparison with the family Tfam"""
    t = sp.symbols('t0:16')
    Tg = sp.Matrix(4, 4, t)
    eqs = list(ex(Tg * J - J * J * Tg))
    A, _ = sp.linear_eq_to_matrix(eqs, t)
    A = ex(A)
    rank = A.rank(iszerofunc=lambda e: sp.expand(e) == 0)
    fam_ok = all(sp.expand(e) == 0 for e in ex(Tfam * J - J * J * Tfam))
    # the family is 4-dimensional: its coefficient vectors are independent
    vecs = sp.Matrix([[sp.diff(e, prm) for e in Tfam] for prm in params])
    famrank = vecs.rank(iszerofunc=lambda e: sp.expand(e) == 0)
    return 16 - rank, fam_ok, famrank


x = sp.symbols('x')

# ---- type A: J = J2(1) + (w) + (w^2), basis e1, e2 (J e2 = e1 + e2), e3, e4
d, b, f, g, h = sp.symbols('d b f g h')
JA = sp.Matrix([[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, w, 0], [0, 0, 0, w**2]])
TA = sp.Matrix([[2 * d, b, 0, 0], [0, d, 0, 0], [0, 0, 0, f], [0, 0, g, 0]])
nul, fam_ok, famrank = nullity_family(JA, TA, (d, b, f, g))
check(nul == 4 and fam_ok and famrank == 4,
      'A: {T : T J = J^2 T} = {[[2d,b],[0,d]] + [[0,f],[g,0]]} (nullity %d)' % nul)
check(sp.factor(sp.expand((x * sp.eye(4) - TA).det())) == sp.factor((x - 2 * d) * (x - d) * (x**2 - f * g)),
      'A: char poly of T = (x - 2d)(x - d)(x^2 - fg)')
U = [0, 2, 3]                                                   # U = span(e1, e3, e4)
check(all(sp.expand(M[1, j]) == 0 for M in (JA, TA) for j in U), 'A: U = <e1,e3,e4> is J- and T-invariant')
check(sp.expand(JA[1, 1]) == 1 and sp.expand(TA[1, 1] - d) == 0, 'A: on V/U, J acts by 1 and T by d')
check(sp.expand(JA.extract(U, U).det()) == 1 and sp.expand(TA.extract(U, U).det() + 2 * d * f * g) == 0,
      'A: det J|U = 1, det T|U = -2dfg')
check(JA[:, 0] == sp.Matrix([1, 0, 0, 0]) and ex(TA[:, 0]) == sp.Matrix([2 * d, 0, 0, 0]),
      'A: J e1 = e1, T e1 = 2d e1')
R = [1, 2, 3]
check(sp.expand(JA.extract(R, R).det()) == 1 and sp.expand(TA.extract(R, R).det() + d * f * g) == 0,
      'A: on V/<e1>, det J = 1 and det T = -dfg')
# case equations (h = fg):  (i) [V/U, needs h != d^2]: d^2 = 1;  (ii) [<e1>, needs h != 4d^2]: (2d)^2 = 1;
# (iii) [V/<e1>]: (d h)^2 = 1;  (iv) [U]: (2 d h)^2 = 1
cases_A = {
    'generic (h != d^2, 4d^2): (i)+(ii)': [d**2 - 1, 4 * d**2 - 1],
    'h = d^2: (ii)+(iii)': [h - d**2, 4 * d**2 - 1, d**2 * h**2 - 1],
    'h = 4d^2: (i)+(iv)': [h - 4 * d**2, d**2 - 1, 4 * d**2 * h**2 - 1],
}
for name, eqs in cases_A.items():
    G = sp.groebner(eqs, d, h, order='lex')
    check(list(G.exprs) == [1], 'A, case %s: Groebner basis %s' % (name, list(G.exprs)))

# ---- type B: J = J2(w) + J2(w^2), basis e1, e2 (J e2 = e1 + w e2), e3, e4 (J e4 = e3 + w^2 e4)
dp, bp = sp.symbols('dp bp')
JB = sp.Matrix([[w, 1, 0, 0], [0, w, 0, 0], [0, 0, w**2, 1], [0, 0, 0, w**2]])
TB = sp.zeros(4, 4)
TB[2, 0] = 2 * w**2 * d          # T e1 = 2 w^2 d e3
TB[2, 1] = b                     # T e2 = b e3 + d e4
TB[3, 1] = d
TB[0, 2] = 2 * w * dp            # T e3 = 2 w d' e1
TB[0, 3] = bp                    # T e4 = b' e1 + d' e2
TB[1, 3] = dp
nul, fam_ok, famrank = nullity_family(JB, TB, (d, b, dp, bp))
check(nul == 4 and fam_ok and famrank == 4, 'B: {T : T J = J^2 T} is the 4-parameter family (d, b, d\', b\') (nullity %d)' % nul)
U = [0, 2]                                                      # U = span(e1, e3)
check(all(sp.expand(M[i, j]) == 0 for M in (JB, TB) for i in (1, 3) for j in U), 'B: U = <e1,e3> is J- and T-invariant')
TU = ex(TB.extract(U, U))
TQ = ex(TB.extract([1, 3], [1, 3]))                             # action on V/U in the basis (e2, e4)
JQ = ex(JB.extract([1, 3], [1, 3]))
pU = sp.expand((x * sp.eye(2) - TU).det())
pQ = sp.expand((x * sp.eye(2) - TQ).det())
check(sp.expand(pU - (x**2 - 4 * d * dp)) == 0 and sp.expand(pQ - (x**2 - d * dp)) == 0,
      'B: char poly of T|U = x^2 - 4dd\', of T on V/U = x^2 - dd\'')
check(sp.factor(sp.resultant(pU, pQ, x)) == 9 * d**2 * dp**2, 'B: resultant = 9 (dd\')^2 != 0, so U is a sum of T-eigenspaces')
check(sp.expand(JB.extract(U, U).det()) == 1 and sp.expand(JQ.det()) == 1, 'B: det J|U = det J on V/U = 1')
check(sp.expand(TU.det() + 4 * d * dp) == 0 and sp.expand(TQ.det() + d * dp) == 0, 'B: det T|U = -4dd\', det T on V/U = -dd\'')
G = sp.groebner([16 * h**2 - 1, h**2 - 1], h, order='lex')       # h = dd'
check(list(G.exprs) == [1], 'B: (4h)^2 = 1 and h^2 = 1 inconsistent: Groebner basis %s' % list(G.exprs))

# ---------------------------------------------------------------- (4) what remains: types in dimensions 5 and 6
def odd_orders(n):
    ms = set()
    for k in range(1, n + 1):
        M = 2**k - 1
        ms.update(m for m in range(1, M + 1) if M % m == 0)
    return sorted(ms)


for n in (5, 6):
    orbs, seen = [], set()
    for m in odd_orders(n):
        for k in range(m):
            if gcd(k, m) != 1 and not (m == 1 and k == 0):
                continue
            x0 = Fraction(k, m)
            if x0 in seen:
                continue
            orb, y = [], x0
            while y not in orb:
                orb.append(y)
                y = (2 * y) % 1
            seen.update(orb)
            orbs.append((m, tuple(orb)))
    shapes = {}
    opts = []
    for m, o in orbs:
        op = [()]
        for s_ in range(1, n + 1):
            if s_ * len(o) <= n:
                op += list(partitions(s_))
        opts.append(op)

    def rec(i, left, cur):
        if i == len(orbs):
            if left == 0:
                yield list(cur)
            return
        for pi in opts[i]:
            c = len(orbs[i][1]) * sum(pi)
            if c <= left:
                cur.append(pi)
                yield from rec(i + 1, left - c, cur)
                cur.pop()

    count = 0
    for a in rec(0, n, []):
        if not any(pi and max(pi) >= 2 for pi in a):
            continue
        if not any(pi for (m, o), pi in zip(orbs, a) if m != 1):
            continue
        count += 1
        key = ' + '.join(sorted('ord%d:%s' % (m, ''.join(map(str, pi))) for (m, o), pi in zip(orbs, a) if pi))
        shapes[key] = shapes.get(key, 0) + 1
    print('dim %d: %d non-semisimple non-unipotent Jordan types (%d up to Galois conjugation):' % (n, count, len(shapes)))
    for k_ in sorted(shapes):
        print('    %s   (%d)' % (k_, shapes[k_]))

print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
