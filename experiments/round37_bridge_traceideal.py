# Round 37, track bridge: trace polynomials of W2 = xxxxyXXXYYYXYYYXYxyyyxyyyxyyy and the Singular script w2trace.sing (written to the current directory).
# Usage: python3 experiments/round37_bridge_traceideal.py && Singular -q w2trace.sing ; python3 experiments/round37_bridge_checktrace.py (sanity check)
# Trace polynomials of W2, W2*a, W2*b, W2*a*b in Q[X,Y,Z] (X = tr a, Y = tr b, Z = tr ab) via the parametrisation
# a = [[X, 1], [-1, 0]], b = [[0, s], [-1/s, Y]]  (tr ab = -(s + 1/s)); writes a Singular script testing f = X - (Y-1) Z.
import sympy as sp
X, Y, Z, s = sp.symbols('X Y Z s')
a = sp.Matrix([[X, 1], [-1, 0]]); ai = sp.Matrix([[0, -1], [1, X]])
b = sp.Matrix([[0, s], [-1/s, Y]]); bi = sp.Matrix([[Y, -s], [1/s, 0]])
assert sp.simplify(a * ai) == sp.eye(2) and sp.simplify(b * bi) == sp.eye(2)
M = {'x': a, 'X': ai, 'y': b, 'Y': bi}
def ev(w):
    R = sp.eye(2)
    for c in w: R = (R * M[c]).applyfunc(sp.expand)
    return R
def to_Z(expr):
    # expr: Laurent polynomial in s, symmetric under s <-> 1/s; express via u = s + 1/s = -Z
    expr = sp.expand(expr); p = sp.Poly(sp.expand(expr * s**200), s)
    res = 0; u = sp.Symbol('u')
    d = dict()
    for (k,), c in p.terms(): d[k - 200] = d.get(k - 200, 0) + c
    while d:
        k = max(d); c = d[k]
        if k < 0: raise ValueError('not symmetric')
        if k == 0: res += c; del d[0]; continue
        # subtract c * u^k, expanded as Laurent polynomial
        res += c * u**k
        for j in range(k + 1):
            e = k - 2 * j; d[e] = sp.expand(d.get(e, 0) - c * sp.binomial(k, j))
            if d[e] == 0: del d[e]
    return sp.expand(res.subs(u, -Z))
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
W = ev(W2)
polys = {}
for nm, P in [('t0', W), ('ta', W * a), ('tb', W * b), ('tab', W * a * b)]:
    polys[nm] = to_Z(sp.expand(P.trace()))
f = X - (Y - 1) * Z
lines = ['ring R = 0, (X, Y, Z), dp;']
lines.append('poly t0 = %s;' % str(polys['t0']).replace('**', '^'))
lines.append('poly ta = %s;' % str(polys['ta']).replace('**', '^'))
lines.append('poly tb = %s;' % str(polys['tb']).replace('**', '^'))
lines.append('poly tab = %s;' % str(polys['tab']).replace('**', '^'))
lines.append('ideal I = t0 - 2, ta - X, tb - Y, tab - Z;')
lines.append('poly f = X - (Y - 1)*Z;')
lines.append('ideal G = std(I);')
lines.append('"dim of the trace ideal:"; dim(G);')
lines.append('"f mod I (0: f in I):"; reduce(f, G);')
lines.append('ring R2 = 0, (T, X, Y, Z), dp;')
lines.append('ideal I = imap(R, I); poly f = imap(R, f);')
lines.append('ideal H = std(I + ideal(1 - T*f));')
lines.append('"Rabinowitsch: 1 in I + (1 - T f) (so f in radical(I))?"; reduce(1, H) == 0;')
lines.append('quit;')
open('w2trace.sing', 'w').write('\n'.join(lines) + '\n')
print({k: len(sp.Poly(v, X, Y, Z).terms()) for k, v in polys.items()}, 'degrees', {k: sp.Poly(v, X, Y, Z).total_degree() for k, v in polys.items()})
