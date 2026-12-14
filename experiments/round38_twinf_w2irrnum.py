#!/usr/bin/env python3
"""Round 38 twinf: numeric second check of the six irreducible SL(2,C)-characters of G_W2 (Singular: V(J) radical of degree 6;
eliminants X(X^2-3), (Y^2-Y-1)(4Y^2-4Y-7), Z(49Z^4-216Z^2+144)).  For every combination of roots, build a, b in SL(2,C) with
tr a = X, tr b = Y, tr ab = Z and test W2(a,b) = I; report the solutions, kappa = tr[a,b], and f = X - (Y-1)Z."""
import numpy as np, itertools, cmath
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
R0, TR0 = 'xxxxyXXXy', 'XYYYXYYYXYYYXyxyyyxyyyxy'
def mats(X, Y, Z):
    lam = (X + cmath.sqrt(X*X - 4)) / 2
    a = np.array([[lam, 0], [0, 1/lam]], dtype=complex)
    # p + s = Y, lam p + s/lam = Z
    M = np.array([[1, 1], [lam, 1/lam]], dtype=complex)
    p, s = np.linalg.solve(M, np.array([Y, Z], dtype=complex))
    b = np.array([[p, 1], [p*s - 1, s]], dtype=complex)
    return a, b
def ev(w, a, b):
    d = {'x': a, 'X': np.linalg.inv(a), 'y': b, 'Y': np.linalg.inv(b)}
    r = np.eye(2, dtype=complex)
    for c in w: r = r @ d[c]
    return r
Xs = [0, 3**0.5, -3**0.5]
Ys = list(np.roots([1, -1, -1])) + list(np.roots([4, -4, -7]))
Zs = [0] + list(np.roots([49, 0, -216, 0, 144]))
sols = []
for X, Y, Z in itertools.product(Xs, Ys, Zs):
    a, b = mats(X, Y, Z)
    if np.linalg.norm(ev(W2, a, b) - np.eye(2)) < 1e-8:
        kap = X*X + Y*Y + Z*Z - X*Y*Z - 2
        sols.append((X, Y, Z))
        print('solution X=%.6f Y=%.6f Z=%.6f  tr[a,b]=%.6f  f=X-(Y-1)Z=%.1e  tr r0=%.6f tr tau(r0)=%.6f' % (
            X.real if isinstance(X, complex) else X, np.real(Y), np.real(Z), np.real(kap), abs(X - (Y - 1)*Z),
            np.real(np.trace(ev(R0, a, b))), np.real(np.trace(ev(TR0, a, b)))))
print('number of solutions among', len(Xs)*len(Ys)*len(Zs), 'root combinations:', len(sols))
