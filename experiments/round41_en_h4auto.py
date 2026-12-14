#!/usr/bin/env python3
"""Round 41, track en: automatic version of the subquotient-determinant method for H4 (research/round-41-en.md, section 3).

H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>.  For a non-semisimple, non-unipotent Jordan type of Q = rho(q) = J (dimension n),
with P = rho(p), T = P^2 (T J = J^2 T) and X = P^-1 J (X^4 = 1):
 * T maps the generalised mu-eigenspace of J to the generalised sqrt(mu)-eigenspace (odd-order square root); within
   that block T N = (2 sqrt(mu) N' + N'^2) T.  The family is solved symbolically and then VERIFIED: it satisfies
   T J = J^2 T exactly in Q(z) (z = exp(2 pi i/M), reduction mod Phi_M), and the coefficient matrix of T -> TJ - J^2 T on
   all n^2 entries has rank n^2 - #params modulo a prime p = 1 mod M (rank can only drop under reduction).
 * Candidate subspaces: coordinate subspaces S invariant under J and under every T of the family.  S is P-invariant
   when Res(charpoly T|S, charpoly T|V/S) != 0 (then S is a sum of generalised eigenspaces of T, and P commutes with T);
   then (det T|S)^2 = 1 and (det T|V/S)^2 = 1 (det J = 1 on T-invariant subquotients, X^4 = 1).
 * Case split (DPLL) on the irreducible factors ("atoms") of the resultants: zero or non-zero.  A branch is closed when
   the ideal (zero atoms, Phi_M(z), determinant equations of the subspaces known to be P-invariant,
   1 - t * det T * prod(non-zero atoms)) is the unit ideal (Groebner basis [1]).  PASS = every branch closed, i.e. no
   representation with this Jordan type (relative to the facts above, proved in the report).
Usage: python3 -B experiments/round41_en_h4auto.py N [N ...] [--normal] [--per-type-timeout=SECONDS]
       (dimension(s); 4 and 5 re-derive the hand proofs; --normal applies the C(J)-normal forms of NORMAL, needed for four
        types of dimension 6)
"""
import itertools
import signal
import sys
from fractions import Fraction
from math import gcd

import sympy as sp

x, t, z = sp.symbols('x t z')


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def orbits_upto(n):
    ms = set()
    for k in range(1, n + 1):
        Mk = 2**k - 1
        ms.update(m for m in range(1, Mk + 1) if Mk % m == 0)
    orbs, seen = [], set()
    for m in sorted(ms):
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
    return orbs


def types(n):
    orbs = orbits_upto(n)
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

    for a in rec(0, n, []):
        if not any(pi and max(pi) >= 2 for pi in a):
            continue
        if not any(pi for (m, o), pi in zip(orbs, a) if m != 1):
            continue
        yield [(m, o, pi) for (m, o), pi in zip(orbs, a) if pi]


def is_prime(p):
    return p > 1 and all(p % q for q in range(2, int(p**0.5) + 1))


class Setup:
    def __init__(self, typ):
        self.typ = typ
        M = 1
        for m, o, pi in typ:
            M = M * m // gcd(M, m)
        self.M = M
        self.PHI = sp.cyclotomic_poly(M, z) if M > 1 else z - 1
        p = 1000003
        while not (is_prime(p) and (p - 1) % M == 0):
            p += 1
        self.p = p
        for g in range(2, p):
            if all(pow(g, (p - 1) // q, p) != 1 for q in sp.factorint(p - 1)):
                break
        self.r = pow(g, (p - 1) // M, p)
        # basis: blocks (eigenvalue exponent a mod M, block size); eigenvalue z^a
        blocks = []
        for m, o, pi in typ:
            for fr in o:
                a = int(fr * M) % M
                for part in pi:
                    blocks.append((a, part))
        self.blocks = blocks
        n = sum(s for a, s in blocks)
        self.n = n
        J = sp.zeros(n, n)
        eig = []
        pos = 0
        for a, s in blocks:
            for k in range(s):
                J[pos + k, pos + k] = z**a
                if k + 1 < s:
                    J[pos + k, pos + k + 1] = 1
                eig.append(a)
            pos += s
        self.J, self.eig = J, eig

    def red(self, e):
        return sp.expand(sp.rem(sp.expand(e), self.PHI, z)) if self.M > 1 else sp.expand(sp.expand(e).subs(z, 1))

    def modp(self, e):
        e = sp.expand(e).subs(z, self.r)
        num, den = sp.fraction(sp.together(e))
        return int(num) * pow(int(den), -1, self.p) % self.p

    def family(self, normal=()):
        """normal: list of (r, c, value) imposed on T (a C(J)-normal form, justified in the report); with a normal form
        only the exact equation T J = J^2 T is verified (the family is then a slice, not the whole intertwiner space)"""
        n, M, J = self.n, self.M, self.J
        unknowns, T = [], sp.zeros(n, n)
        for r in range(n):
            for c in range(n):
                if (2 * self.eig[r] - self.eig[c]) % M == 0:     # eig(r)^2 = eig(c): T maps e_c into V_{eig r}
                    v = sp.Symbol('T%d_%d' % (r, c))
                    T[r, c] = v
                    unknowns.append(v)
        J2 = (J * J).applyfunc(self.red)
        eqs = [self.red(e) for e in (T * J - J2 * T)]
        eqs = [e for e in eqs if e != 0] + [T[r, c] - T[r2, c2] if r2 is not None else T[r, c] - v for r, c, v, r2, c2 in
                                            [(a + (None, None) if len(a) == 3 else a[:2] + (0,) + a[2:]) for a in normal]]
        sol = sp.solve(eqs, unknowns, dict=True) if eqs else [{}]
        assert len(sol) == 1
        Tf = T.subs(sol[0]).applyfunc(sp.expand)
        params = sorted(Tf.free_symbols - {z}, key=lambda s_: (int(str(s_)[1:].split('_')[0]), int(str(s_).split('_')[1])))
        # exact verification and completeness (rank mod p)
        fam_ok = all(self.red(e) == 0 for e in (Tf * J - J * J * Tf))
        Jp, J2p = J.applyfunc(self.modp), (J * J).applyfunc(self.modp)
        cols = []
        for i in range(n):
            for j in range(n):
                E = sp.zeros(n, n)
                E[i, j] = 1
                cols.append([int(v) % self.p for v in (E * Jp - J2p * E)])
        rk = rank_modp([list(r_) for r_ in zip(*cols)], self.p)
        frk = rank_modp([[self.modp(sp.diff(e, q)) for e in Tf] for q in params], self.p)
        if normal:
            # the slice {T : TJ = J^2 T, normal-form conditions} has dimension n^2 - rank of the linear parts (mod p: an
            # upper bound), and contains the family: equality shows the family is the whole slice
            extra = []
            for a in normal:
                row = [0] * (n * n)
                row[a[0] * n + a[1]] = 1
                if len(a) == 4:
                    row[a[2] * n + a[3]] = -1
                extra.append(row)
            rk2 = rank_modp([list(r_) for r_ in zip(*cols)] + extra, self.p)
            return Tf, params, fam_ok and n * n - rk2 == len(params) and frk == len(params)
        return Tf, params, fam_ok and n * n - rk == len(params) and frk == len(params)


def rank_modp(rows, p):
    rows = [[v % p for v in r] for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], -1, p)
        rows[rk] = [v * inv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def unit_ideal(polys):
    polys = [sp.expand(q) for q in polys if sp.expand(q) != 0]
    gens = sorted(set().union(*[q.free_symbols for q in polys]), key=str)
    if not gens:
        return any(q != 0 for q in polys)
    G = sp.groebner(polys, *gens, order='grevlex')
    return list(G.exprs) == [1]


# C(J)-normal forms for the types in which an eigenvalue carries two Jordan blocks of the same size (dimension 6);
# indices refer to the basis built by Setup (blocks in the order of the type, exps as printed).  A 2x2 matrix M attached to T
# is conjugated by a GL_2 inside C(J) to diagonal form (NF1) or to a Jordan block (NF2); every T is C(J)-conjugate to one of
# the two families (justification in the report).  Entries: (r, c, value) means T[r,c] = value, (r, c, r2, c2) means
# T[r,c] = T[r2,c2].
#  ord1:11 + ord3:2  : M = T on V_1 = <e0, e0'>                         (indices 0, 1)
#  ord1:2 + ord3:11  : T: V_w -> V_w^2 made the identity A = 1, M = B = T: V_w^2 -> V_w   (V_w = 2,3; V_w^2 = 4,5)
#  ord1:22 + ord3:1  : M = Z = T on V_1/ker N, basis e2, e2' (indices 1, 3); conjugation by diag(A, A)
#  ord1:211 + ord3:1 : M = K = T on ker N/<e1>, basis e0, e0' (indices 2, 3)
def nf(rows, cols):
    """Jordan normal forms of the k x k matrix M[i][j] = T[rows[i], cols[j]] (k = 2: diagonal, J2; k = 3: diagonal,
    J2 + J1, J3), as lists of constraints"""
    E = lambda i, j: (rows[i], cols[j])
    if len(rows) == 2:
        return [[E(1, 0) + (0,), E(0, 1) + (0,)], [E(1, 0) + (0,), E(0, 1) + (1,), E(0, 0) + E(1, 1)]]
    low = [E(1, 0) + (0,), E(2, 0) + (0,), E(2, 1) + (0,)]
    return [low + [E(0, 1) + (0,), E(0, 2) + (0,), E(1, 2) + (0,)],
            low + [E(0, 1) + (1,), E(0, 2) + (0,), E(1, 2) + (0,), E(0, 0) + E(1, 1)],
            low + [E(0, 1) + (1,), E(1, 2) + (1,), E(0, 2) + (0,), E(0, 0) + E(1, 1), E(1, 1) + E(2, 2)]]


A7 = [(5, 3, 1), (6, 4, 1), (5, 4, 0), (6, 3, 0)]          # T: V_w -> V_w^2 is the identity (V_w = 3,4; V_w^2 = 5,6)
NORMAL7 = {
    # dimension 7 (same justifications: GL(V_w) x GL(V_w^2); GL(V_1) or GL(<e0,e0',...>) on 1-blocks; diag(A, A) on two J2(1))
    'ord1:3 + ord3:11': [A7 + x_ for x_ in nf([3, 4], [5, 6])],
    'ord1:21 + ord3:11': [A7 + x_ for x_ in nf([3, 4], [5, 6])],
    'ord1:111 + ord3:2': nf([0, 1, 2], [0, 1, 2]),
    'ord1:22 + ord7:1': nf([1, 3], [1, 3]),
    'ord1:211 + ord7:1': nf([2, 3], [2, 3]),
    'ord1:311 + ord3:1': nf([3, 4], [3, 4]),
    'ord1:221 + ord3:1': nf([1, 3], [1, 3]),
    'ord1:2111 + ord3:1': nf([2, 3, 4], [2, 3, 4]),
}
NORMAL = {
    'ord1:11 + ord3:2': [[(1, 0, 0), (0, 1, 0)], [(1, 0, 0), (0, 1, 1), (0, 0, 1, 1)]],
    'ord1:2 + ord3:11': [[(4, 2, 1), (5, 3, 1), (4, 3, 0), (5, 2, 0), (3, 4, 0), (2, 5, 0)],
                         [(4, 2, 1), (5, 3, 1), (4, 3, 0), (5, 2, 0), (3, 4, 0), (2, 5, 1), (2, 4, 3, 5)]],
    'ord1:22 + ord3:1': [[(3, 1, 0), (1, 3, 0)], [(3, 1, 0), (1, 3, 1), (1, 1, 3, 3)]],
    'ord1:211 + ord3:1': [[(3, 2, 0), (2, 3, 0)], [(3, 2, 0), (2, 3, 1), (2, 2, 3, 3)]],
}
NORMAL.update(NORMAL7)


class TypeTimeout(Exception):
    pass


def _alarm(signum, frame):
    raise TypeTimeout()


def analyse(typ, verbose=True):
    key = ' + '.join('ord%d:%s' % (m, ''.join(map(str, pi))) for m, o, pi in typ)
    forms = NORMAL.get(key, [()]) if '--normal' in sys.argv else [()]
    limit = [int(a.split('=')[1]) for a in sys.argv if a.startswith('--per-type-timeout=')]
    results = []
    for normal in forms:
        if limit:
            signal.signal(signal.SIGALRM, _alarm)
            signal.alarm(limit[0])
        try:
            results.append(analyse1(typ, key, normal))
        except TypeTimeout:
            print('OPEN %s (normal form %s): not finished within %d s' % (key, list(normal), limit[0]), flush=True)
            results.append(False)
        finally:
            if limit:
                signal.alarm(0)
    return all(results)


def analyse1(typ, key, normal):
    S_ = Setup(typ)
    n = S_.n
    Tf, params, fam_ok = S_.family(normal)
    name = key + ' [exps %s]' % [a for a, s in S_.blocks] + (' (normal form %s)' % normal if normal else '')
    if not fam_ok:
        print('FAIL %s: intertwiner family not verified' % name)
        return False
    detT = S_.red(Tf.det())
    subs = []
    for k in range(1, n):
        for S in itertools.combinations(range(n), k):
            C = [i for i in range(n) if i not in S]
            if any(S_.J[r, c] != 0 or Tf[r, c] != 0 for r in C for c in S):
                continue
            chi_s = S_.red((x * sp.eye(k) - Tf.extract(list(S), list(S))).det())
            chi_q = S_.red((x * sp.eye(n - k) - Tf.extract(C, C)).det())
            res = S_.red(sp.resultant(chi_s, chi_q, x))
            if res == 0:                     # never a sum of generalised eigenspaces of T: not used
                continue
            dS = S_.red(Tf.extract(list(S), list(S)).det())
            # det J = 1 on S and on V/S (whole squaring orbits); checked, not assumed
            assert S_.red(S_.J.extract(list(S), list(S)).det()) == 1 and S_.red(S_.J.extract(C, C).det()) == 1
            dQ = S_.red(Tf.extract(C, C).det())
            atoms = []
            for fac, _ in sp.factor_list(res)[1]:
                if fac.free_symbols - {z}:
                    atoms.append(sp.expand(fac))
            subs.append(dict(S=S, atoms=atoms, eqs=[sp.expand(dS**2 - 1), sp.expand(dQ**2 - 1)]))
    base = [S_.PHI] if S_.M > 1 else []
    base_eqs = [sp.expand(detT**2 - 1)]                                     # S = V
    nonzero0 = [detT]
    all_atoms = []
    for s in sorted(subs, key=lambda s_: min(len(s_['S']), n - len(s_['S']))):
        for a in s['atoms']:
            if not any(sp.expand(a - b) == 0 or sp.expand(a + b) == 0 for b in all_atoms):
                all_atoms.append(a)
    stats = dict(nodes=0)

    def known_eqs(nz_atoms):
        out = []
        for s in subs:
            if all(any(sp.expand(a - b) == 0 or sp.expand(a + b) == 0 for b in nz_atoms) for a in s['atoms']):
                out += s['eqs']
        return out

    def dpll(zero, nz, rest):
        stats['nodes'] += 1
        eqs = base + base_eqs + zero + known_eqs(nz)
        if unit_ideal(eqs + [1 - t * sp.Mul(*(nonzero0 + nz))]):
            return True
        if not rest:
            print('    open branch: zero atoms %s, non-zero atoms %s' % (zero, nz))
            return False
        a, rest2 = rest[0], rest[1:]
        return dpll(zero, nz + [a], rest2) and dpll(zero + [a], nz, rest2)

    ok = dpll([], [], all_atoms)
    print('%s %s: n = %d, M = %d, %d parameters, %d invariant coordinate subspaces, %d atoms, %d DPLL nodes'
          % ('PASS' if ok else 'FAIL', name, n, S_.M, len(params), len(subs), len(all_atoms), stats['nodes']), flush=True)
    return ok


if __name__ == '__main__':
    allok = True
    for n in map(int, [a for a in sys.argv[1:] if not a.startswith('--')]):
        print('==== dimension %d' % n, flush=True)
        for typ in types(n):
            allok = analyse(typ) and allok
    print('ALL TYPES PASSED' if allok else 'SOME TYPE NOT CLOSED (an open branch is a gap of the method, not a representation)')
