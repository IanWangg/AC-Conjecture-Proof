# Round 37, track bridge: check the trace polynomials in w2trace.sing against direct evaluation on random SL(2,Z) pairs.
# sanity check: the trace polynomials written to w2trace.sing agree with direct evaluation on random SL(2,Z) pairs
import random, re, sympy as sp
X, Y, Z = sp.symbols('X Y Z')
src = open('w2trace.sing').read()
P = {}
for nm in ['t0', 'ta', 'tb', 'tab']:
    m = re.search(r'poly %s = (.*?);' % nm, src); P[nm] = sp.sympify(m.group(1).replace('^', '**'))
def mul(p, q): return [[sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def inv(p): return [[p[1][1], -p[0][1]], [-p[1][0], p[0][0]]]
def rnd():
    while True:
        a, b, c = [random.randint(-4, 4) for _ in range(3)]
        if a != 0 and (1 + b * c) % a == 0: return [[a, b], [c, (1 + b * c) // a]]
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
ok = True
for _ in range(20):
    A, B = rnd(), rnd(); M = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
    R = [[1, 0], [0, 1]]
    for c in W2: R = mul(R, M[c])
    tr = lambda m: m[0][0] + m[1][1]
    sub = {X: tr(A), Y: tr(B), Z: tr(mul(A, B))}
    for nm, Mx in [('t0', R), ('ta', mul(R, A)), ('tb', mul(R, B)), ('tab', mul(mul(R, A), B))]:
        if P[nm].subs(sub) != tr(Mx): ok = False; print('MISMATCH', nm)
print('trace polynomials agree on 20 random SL(2,Z) pairs:', ok)
