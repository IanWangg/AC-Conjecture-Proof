# Lambda = <g> * <j | j^2>, F2 = <x,y> embedded as x = g^-3 j, y = g^2 (index 2: kernel of g,j -> 1 mod 2)
def nf(seq):
    """seq: list of ('g',e) / ('j',1); return reduced alternating normal form"""
    out = []
    for t, e in seq:
        if t == 'g':
            if e == 0: continue
            if out and out[-1][0] == 'g':
                e2 = out[-1][1] + e; out.pop()
                if e2: out.append(('g', e2))
            else: out.append(('g', e))
        else:
            if out and out[-1][0] == 'j': out.pop()
            else: out.append(('j', 1))
    return out
IMG = {'x': [('g', -3), ('j', 1)], 'X': [('j', 1), ('g', 3)], 'y': [('g', 2)], 'Y': [('g', -2)]}
def lam(w): 
    s = []
    for c in w: s += IMG[c]
    return nf(s)
def mul(a, b): return nf(a + b)
def inv(a): return nf([(t, -e if t == 'g' else 1) for t, e in reversed(a)])
def conj(h, a): return mul(mul(h, a), inv(h))
def cyc(a):
    a = list(a)
    while len(a) >= 2 and a[0][0] == a[-1][0]:
        if a[0][0] == 'j': a = a[1:-1]
        else:
            e = a[0][1] + a[-1][1]; mid = a[1:-1]
            a = nf(mid + ([('g', e)] if e else []))
    return a
def show(a): return ' '.join(('g^%d' % e if t == 'g' else 'j') for t, e in a)
W2 = 'xxxxyXXXYYYXYYYXYxyyyxyyyxyyy'
R = lam(W2); print('R =', show(R)); print('cyclic R =', show(cyc(R)), ' syllables', len(cyc(R)))
g3 = [('g', 3)]
# tau = conj by g^3 on F2:  tau(x) = x^-1 y^-3,  tau(y) = y
print('g3 x g-3 == lam(XYYY):', conj(g3, lam('x')) == lam('XYYY'), ' g3 y g-3 == y:', conj(g3, lam('y')) == lam('y'))
# g W2 g^-1 conjugate to W2^-1 ?
def cycwords(a):
    a = cyc(a); n = len(a); return {tuple(a[i:] + a[:i]) for i in range(n)}
print('g W2 g^-1 ~ W2^-1 in Lambda:', tuple(cyc(conj([('g',1)], R))) in cycwords(inv(R)))
print('R ~ R^-1 cyclically?', tuple(cyc(R)) in cycwords(inv(R)))
# exponent sequence of cyclic R as g^{e1} j g^{e2} j ...
c = cyc(R)
# rotate to start with g
while c[0][0] != 'g': c = c[1:] + c[:1]
print('exponents:', [e for t, e in c if t == 'g'])
r0 = 'xxxxyXXXy'; tr0 = 'XYYYXYYYXYYYXyxyyyxyyyxy'
print('lam r0 =', show(cyc(lam(r0))))
print('lam tau r0 =', show(cyc(lam(tr0))))
print('tau r0 == g3 r0 g-3 cyclically:', tuple(cyc(lam(tr0))) in cycwords(conj(g3, lam(r0))))
