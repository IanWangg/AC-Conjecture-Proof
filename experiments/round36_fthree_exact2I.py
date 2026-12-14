#!/usr/bin/env python3
"""Round 36, track fthree: exact (sympy) check that the binary icosahedral representation of G_W, W = x^3 y x^-1 y^-3 x y x^-3 y^2
(the relator of the resistant F3 cases 10 and 15), x -> [[0,-1],[1,0]], y -> [[0,1+w],[w,phi]] (w^2+w+1 = 0, phi = golden ratio),
kills W and gives tr u = -phi, tr v = phi (case 10; swapped for case 15).  Traces are class functions and tr A^-1 = tr A
in SL(2), so u is conjugate to neither v nor v^-1 in G_W.  In PSL(2) (the A5 image) the two images coincide: the separation
is the central sign -1 of the double cover SL(2,5) = 2.A5.
Usage: python3 round36_fthree_exact2I.py"""
# exact check: the binary icosahedral representation of G_W (case 10/15 relator) separates u from v^{+-1} by trace sign
from sympy import sqrt, Matrix, simplify, eye, Rational, I, nsimplify, expand
phi = (1 + sqrt(5)) / 2
w = Rational(-1, 2) + I * sqrt(3) / 2            # c^2 + c + 1 = 0
Xm = Matrix([[0, -1], [1, 0]])
c = w; b = 1 + c
Ym = Matrix([[0, b], [c, phi]])
assert simplify(Ym.det() - 1) == 0 and simplify((Xm * Ym).trace() - 1) == 0
M = {'x': Xm, 'X': Xm.inv(), 'y': Ym, 'Y': Ym.inv()}
def ev(word):
    R = eye(2)
    for ch in word:
        R = R * M[ch]
    return R.applyfunc(lambda e: simplify(expand(e)))
W = 'xxxyXYYYxyXXXyy'
print('W(X,Y) = I:', simplify(ev(W) - eye(2)) == Matrix([[0, 0], [0, 0]]))
for name, u, v in [('10', 'xxxxYXXXY', 'xxxxyXXXy'), ('15', 'xxxxyXXXy', 'xxxyXYXyyyxYXXXY')]:
    tu = simplify(ev(u).trace()); tv = simplify(ev(v).trace())
    def which(t):
        if simplify(expand(t - phi)) == 0: return 'phi'
        if simplify(expand(t + phi)) == 0: return '-phi'
        return str(t)
    print('case', name, ': tr u =', which(tu), ', tr v =', which(tv), ', differ:', simplify(expand(tu - tv)) != 0,
          '(numerically %.6f, %.6f)' % (complex(tu).real, complex(tv).real))
