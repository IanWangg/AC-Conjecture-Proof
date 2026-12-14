#!/usr/bin/env python3
"""Round 40, track en: C1 in PGL(4), rigid types (4,6,8) and (6,4,8) in CHARACTERISTIC 0 (research/round-40-en.md, section 3.3).

Type (4,6,8): a regular (4 distinct 7th roots of unity alpha), c with eigenvalues mu*(w^j1, w^j1, w^j2, w^j3) (w = zeta_11,
double eigenvalue semisimple), s = ac with eigenvalues (1, 1, -1, -1) (lifts normalised: a^7 = 1, s^2 = 1; mu^4 fixed by
det(s) = 1, 4 choices).  Type (6,4,8): the roles of the double eigenvalue swapped (a with eigenvalues (al_d, al_d, al_2, al_3)).
Construction (Katz's algorithm, Dettweiler-Reiter's algebraic middle convolution MC): twisting a, c by the inverses of their
eigenvalues of maximal multiplicity and convolving with lambda = (twist of s)^-1 lowers the rank by 1+2+2-4 = 1; the rank-3 data
(111, 111, 21) is hypergeometric, so it is given by Levelt companion matrices: A1' = -comp(p)^-1, A2' = comp(q).  The rank-4
tuple is recovered as (ta * B1, tc * B2), (B1, B2) = MC_{1/lambda}(A1', A2') on V^2/(K + L).  If the first reduction is
degenerate (lambda = 1, intersecting rank-3 eigenvalues, wrong dimension or wrong local data), the other eigenvalue of s
(-1 instead of 1) is removed instead.  Every tuple is checked: eigenvalues of a, c, s, s^2 = 1, a^7 = 1, the double eigenvalue
semisimple (rank 2).  Then the fourth relation of T1, (c^-4 a^2)^2 = scalar, is tested (relative defect of g^2 from a scalar).
Double precision: a char-0 search, not a statement about characteristic l > 0.
usage: python3 -B experiments/round40_en_pgl4rigid.py 468|648
"""
import cmath
import itertools
import sys
import time

import numpy as np

N = 616
z = cmath.exp(2j * cmath.pi / N)
W7 = [z ** (88 * i) for i in range(7)]
W11 = [z ** (56 * j) for j in range(11)]


def comp(r):
    co = np.array([1.0 + 0j])
    for x in r:
        co = np.convolve(co, np.array([1.0, -x]))
    n = len(r)
    M = np.zeros((n, n), dtype=complex)
    for i in range(1, n):
        M[i, i - 1] = 1
    for i in range(n):
        M[i, n - 1] = -co[n - i]
    return M


def null(M, tol=1e-9):
    u, s, vh = np.linalg.svd(M)
    rank = int((s > tol * max(1, s[0])).sum())
    return vh[rank:].conj().T


def MC(As, lam):
    """Dettweiler-Reiter middle convolution of (A_1, ..., A_r) with parameter lam: action on V^r / (K + L)"""
    n, r = As[0].shape[0], len(As)
    I = np.eye(n)
    Bs = []
    for k in range(r):
        B = np.eye(n * r, dtype=complex)
        for j in range(r):
            B[k * n:(k + 1) * n, j * n:(j + 1) * n] = (As[j] - I) if j < k else (lam * As[k] if j == k else lam * (As[j] - I))
        Bs.append(B)
    cols = []
    for k in range(r):
        ns = null(As[k] - I)
        for c in range(ns.shape[1]):
            v = np.zeros(n * r, dtype=complex)
            v[k * n:(k + 1) * n] = ns[:, c]
            cols.append(v)
    Lb = null(np.vstack([B - np.eye(n * r) for B in Bs]))
    cols += [Lb[:, c] for c in range(Lb.shape[1])]
    Wm = np.array(cols).T
    U = null(Wm.conj().T)
    out = []
    for B in Bs:
        BW = B @ Wm
        if np.abs(BW - Wm @ np.linalg.lstsq(Wm, BW, rcond=None)[0]).max() > 1e-8:
            raise ValueError('K + L not invariant')
        out.append(U.conj().T @ B @ U)
    return out


def match(ev, target):
    ev = list(ev)
    for x in target:
        k = min(range(len(ev)), key=lambda i: abs(ev[i] - x))
        if abs(ev[k] - x) > 1e-6:
            return False
        ev.pop(k)
    return True


def mult_max(e):
    return max(e, key=lambda x: sum(abs(y - x) < 1e-9 for y in e))


def build(ea, ec, sgn):
    """rank-4 tuple with eigenvalues ea of a, ec of c and s = ac with eigenvalues (1,1,-1,-1), removing the eigenvalue sgn of s"""
    ta, tc = mult_max(ea), sgn * mult_max(ec)          # c is replaced by sgn * c (so that sgn * s has the removed eigenvalue 1)
    ecs = [sgn * x for x in ec]
    lam = ta * tc
    if abs(lam - 1) < 1e-9:
        return 'lambda = 1'
    e1 = [lam * x / ta for x in ea if abs(x - ta) > 1e-9]
    e2 = [lam * x / tc for x in ecs if abs(x - tc) > 1e-9]
    e1 += [1] * (3 - len(e1))
    e2 += [1] * (3 - len(e2))
    pinv = [-1 / x for x in e1]
    if any(abs(p - q) < 1e-9 for p in pinv for q in e2):
        return 'reducible rank-3 data'
    A1, A2 = -np.linalg.inv(comp(pinv)), comp(e2)
    try:
        B1, B2 = MC([A1, A2], 1 / lam)
    except ValueError as e:
        return str(e)
    if B1.shape != (4, 4):
        return f'MC dimension {B1.shape[0]}'
    a, c = ta * B1, sgn * tc * B2
    s = a @ c
    if not (match(np.linalg.eigvals(a), ea) and match(np.linalg.eigvals(c), ec) and match(np.linalg.eigvals(s), [1, 1, -1, -1])
            and np.abs(s @ s - np.eye(4)).max() < 1e-8 and np.abs(np.linalg.matrix_power(a, 7) - np.eye(4)).max() < 1e-8):
        return 'local data'
    M, t = (c, mult_max(ec)) if sum(abs(y - mult_max(ec)) < 1e-9 for y in ec) == 2 else (a, mult_max(ea))
    if np.linalg.matrix_rank(M - t * np.eye(4), tol=1e-7) != 2:
        return 'double eigenvalue not semisimple'
    return a, c


def main():
    kind = sys.argv[1]
    t0 = time.time()
    if kind == '468':
        As = [[W7[i] for i in I] for I in itertools.combinations(range(7), 4)]
        Cs = [[W11[j1], W11[j1], W11[j2], W11[j3]] for j1 in range(11)
              for j2, j3 in itertools.combinations([j for j in range(11) if j != j1], 2)]
    else:
        As = [[W7[d], W7[d], W7[i2], W7[i3]] for d in range(7) for i2, i3 in itertools.combinations([i for i in range(7) if i != d], 2)]
        Cs = [[W11[j] for j in J] for J in itertools.combinations(range(11), 4)]
    built, fails, defects = 0, {}, []
    for ea in As:
        pa = np.prod(ea)
        for base in Cs:
            mu = (1 / (pa * np.prod(base))) ** 0.25
            for k in range(4):
                ec = [mu * (1j) ** k * x for x in base]
                r1 = build(ea, ec, 1)
                r = r1 if not isinstance(r1, str) else build(ea, ec, -1)
                if isinstance(r, str):
                    key = (r1, r)
                    fails[key] = fails.get(key, 0) + 1
                    continue
                a, c = r
                built += 1
                g = np.linalg.matrix_power(np.linalg.inv(c), 4) @ a @ a
                X = g @ g
                defects.append(np.abs(X - np.trace(X) / 4 * np.eye(4)).max() / np.abs(X).max())
    defects.sort()
    print(f'type ({kind[0]},{kind[1]},{kind[2]}): local data {len(As) * len(Cs) * 4}, tuples built and verified {built}, '
          f'not built {sum(fails.values())}: {fails}; time {time.time() - t0:.0f}s')
    print(f'  relative defect of (c^-4 a^2)^2 from a scalar: min {defects[0]:.3e}, max {defects[-1]:.3e}, '
          f'number below 1e-6: {sum(1 for d in defects if d < 1e-6)}')


if __name__ == '__main__':
    main()
