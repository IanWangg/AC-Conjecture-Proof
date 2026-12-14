#!/usr/bin/env python3
"""Round 42, track en: sharpness examples for the H4 semisimplicity theorem (research/round-42-en.md, section 1).

H4 = <p, q | p^2 q p^-2 = q^2, (p^-1 q)^4>.  Theorem (proved in the report): for every finite-dimensional representation
rho of H4 over a field of characteristic 0, rho(q) is semisimple (of finite odd order); over any field rho(q) has finite order.
This script checks, exactly, that both hypotheses of the characteristic-0 statement are needed:
 (1) characteristic 3: P = diag(i, 1) over F_9 = F_3[i], Q = [[1,1],[0,1]] satisfies both relations of H4, and Q is not
     semisimple (a unipotent of order 3) -- so 'characteristic 0' cannot be dropped;
 (2) characteristic 0 without the relation (p^-1 q)^4: P = diag(sqrt 2, 1), Q = [[1,1],[0,1]] satisfies p^2 q p^-2 = q^2
     (a representation of BS(1,2) with Q of infinite order), and (P^-1 Q)^4 != 1 -- so the relator (p^-1 q)^4 is used;
 (3) the bound of the theorem: in characteristic 0 the order of rho(q) divides lcm(2^j - 1 : j <= n); printed for n <= 8.
usage: python3 -B experiments/round42_en_h4examples.py      (prints ALL CHECKS PASSED)
"""
from math import gcd

import sympy as sp


def f9():
    # F_9 = F_3[i]/(i^2 + 1); elements (a, b) = a + b i
    def add(x, y):
        return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)

    def mul(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)
    return add, mul


def mat_mul(A, B, add, mul, zero):
    n = len(A)
    C = [[zero] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = zero
            for k in range(n):
                s = add(s, mul(A[i][k], B[k][j]))
            C[i][j] = s
    return C


def main():
    ok = True
    add, mul = f9()
    Z, O, I = (0, 0), (1, 0), (0, 1)
    MI = (0, 2)                                  # -i
    P = [[I, Z], [Z, O]]
    Pinv = [[MI, Z], [Z, O]]                     # i^-1 = -i
    Q = [[O, O], [Z, O]]
    mm = lambda A, B: mat_mul(A, B, add, mul, Z)
    assert mm(P, Pinv) == [[O, Z], [Z, O]]
    lhs = mm(mm(mm(P, P), Q), mm(Pinv, Pinv))
    rhs = mm(Q, Q)
    X = mm(Pinv, Q)
    X4 = mm(mm(X, X), mm(X, X))
    c1 = lhs == rhs and X4 == [[O, Z], [Z, O]]
    Q3 = mm(mm(Q, Q), Q)
    nonss = Q != [[O, Z], [Z, O]] and Q3 == [[O, Z], [Z, O]]          # Q unipotent, Q != 1: not semisimple
    print('(1) characteristic 3: relations of H4 hold: %s; rho(q) unipotent of order 3, not semisimple: %s' % (c1, nonss))
    ok &= c1 and nonss
    r2 = sp.sqrt(2)
    P = sp.Matrix([[r2, 0], [0, 1]])
    Q = sp.Matrix([[1, 1], [0, 1]])
    c2 = sp.simplify(P**2 * Q * P**-2 - Q**2) == sp.zeros(2, 2)
    X4 = sp.simplify((P.inv() * Q)**4)
    c3 = X4 != sp.eye(2)
    print('(2) BS(1,2) representation: p^2 q p^-2 = q^2 holds: %s; (p^-1 q)^4 = 1 fails: %s (it is %s)' % (c2, c3, list(X4)))
    ok &= c2 and c3
    L = 1
    for n in range(1, 9):
        L = L * (2**n - 1) // gcd(L, 2**n - 1)
        print('(3) n = %d: the order of rho(q) divides lcm(2^j - 1 : j <= n) = %d' % (n, L))
    print('ALL CHECKS PASSED' if ok else 'A CHECK FAILED')


if __name__ == '__main__':
    main()
