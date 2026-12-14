#!/usr/bin/env python3
"""Round 38 twinf: irreducible SL(2,C)-characters of G_{W2}.  Trace polynomials by the Fricke recursion on reduced words
(own code, independent of round37_bridge_traceideal.py's matrix parametrisation):
  tr(w) for w a word in a, b:  tr(UV) = tr(U)tr(V) - tr(U V^-1)  implemented on the polynomial level via 2x2 generic matrices
  over Q[X,Y,Z] with a = [[X,-1],[1,0]] ... (a different normal form: a = [[0,1],[-1,X]], b = [[Y-q, r],[s, q]]), see below.
Writes w2irr.sing: I = (tr W2 - 2, tr W2a - X, tr W2b - Y, tr W2ab - Z), J = sat(I, kappa - 2) (irreducible part),
dim/vdim of J, f = X - (Y-1)Z mod J, and whether tr r0 = +-2 or tr(r0) = tr(tau r0) on J."""
import sympy as sp
X, Y, Z, q = sp.symbols('X Y Z q')
# generic SL2 pair with prescribed traces: a = [[0, 1], [-1, X]], b = [[Y - q, c], [d, q]] with tr(ab) = Z, det b = 1
# tr(ab) = -c ... solve: ab = [[d, q],[-(Y-q) + X d, -c + X q]] -> tr = d - c + Xq = Z
c, d = sp.symbols('c d')
a = sp.Matrix([[0, 1], [-1, X]])
# choose q free, c = 1 (generic), then d = Z + c - X q, det b = (Y-q) q - c d = 1 gives q quadratic: keep q symbolic and reduce
cc = sp.Integer(1); dd = Z + cc - X * q
b = sp.Matrix([[Y - q, cc], [dd, q]])
detb = sp.expand(b.det())            # must equal 1:  rel(q) = detb - 1 = 0  (quadratic in q)
rel = sp.Poly(sp.expand(detb - 1), q)
ai = sp.Matrix([[X, -1], [1, 0]]); bi = sp.Matrix([[q, -cc], [-dd, Y - q]])
M = {'x': a, 'X': ai, 'y': b, 'Y': bi}
def redq(e):
    # reduce a polynomial in q modulo rel (degree 2 in q, leading coeff -1)
    return sp.rem(sp.Poly(sp.expand(e), q), rel).as_expr()
def ev(w):
    R = sp.eye(2)
    for ch in w: R = (R * M[ch]).applyfunc(lambda e: redq(e))
    return R
def tr(w):
    t = sp.expand(redq(ev(w).trace()))
    # the trace must not depend on q (trace functions are invariant): check degree in q
    assert sp.Poly(t, q).degree() <= 0, w
    return t
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'; r0 = 'xxxxyXXXy'; tr0 = 'XYYYXYYYXYYYXyxyyyxyyyxy'
assert sp.expand(tr('xy') - Z) == 0 and sp.expand(tr('x') - X) == 0 and sp.expand(tr('y') - Y) == 0
P = {nm: tr(w) for nm, w in [('t0', W2), ('ta', W2 + 'x'), ('tb', W2 + 'y'), ('tab', W2 + 'xy'), ('tr0', r0), ('ttr0', tr0)]}
S = lambda e: str(sp.expand(e)).replace('**', '^')
L = ['ring R = 0, (X, Y, Z), dp;', 'option(redSB);']
for k, v in P.items(): L.append('poly %s = %s;' % (k, S(v)))
L += ['ideal I = t0 - 2, ta - X, tb - Y, tab - Z;',
      'poly kap = X^2 + Y^2 + Z^2 - X*Y*Z - 2;',
      'poly f = X - (Y - 1)*Z;',
      'LIB "elim.lib";',
      'ideal J = sat(I, kap - 2)[1];',
      'ideal GJ = std(J);',
      '"irreducible part: dim, vdim:"; dim(GJ); vdim(GJ);',
      '"f mod J (0: every irreducible character is tau*-fixed):"; reduce(f, GJ);',
      '"tr r0 - tr(tau r0) mod J:"; reduce(tr0 - ttr0, GJ);',
      '"J + (tr r0 - 2), J + (tr r0 + 2): (1 = no irreducible character with r0 -> +-parabolic or +-I)";',
      'std(J + ideal(tr0 - 2)); std(J + ideal(tr0 + 2));',
      '"abelian curve inside I: f vanishes on (l^3+l^-3, l^2+l^-2, l+l^-1) [checked in python]";',
      'quit;']
open(sys.argv[1] if len(sys.argv) > 1 else 'round38_twinf_w2irr.sing', 'w').write('\n'.join(L) + '\n')
# second check of the trace polynomials: numeric evaluation on random SL2(Z) pairs
import random
def mat(w, A, B):
    Ai = A.inv(); Bi = B.inv(); R = sp.eye(2)
    for ch in w: R = R * {'x': A, 'X': Ai, 'y': B, 'Y': Bi}[ch]
    return R
random.seed(7)
for _ in range(3):
    A = sp.Matrix([[1, random.randint(-3, 3)], [0, 1]]) * sp.Matrix([[1, 0], [random.randint(-3, 3), 1]])
    B = sp.Matrix([[1, 0], [random.randint(-3, 3), 1]]) * sp.Matrix([[1, random.randint(-3, 3)], [0, 1]])
    sub = {X: A.trace(), Y: B.trace(), Z: (A * B).trace()}
    for nm, w in [('t0', W2), ('tr0', r0), ('ttr0', tr0)]:
        assert P[nm].subs(sub) == mat(w, A, B).trace(), nm
print('trace polynomials checked numerically; degrees', {k: sp.Poly(v, X, Y, Z).total_degree() for k, v in P.items()})
# abelian curve check: x -> l^3, y -> l^-2
l = sp.symbols('l')
fab = sp.simplify((X - (Y - 1) * Z).subs({X: l**3 + l**-3, Y: l**2 + l**-2, Z: l + l**-1}))
print('f on the abelian curve:', fab)
