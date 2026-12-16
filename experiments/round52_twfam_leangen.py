"""Round 52 twfam: words for lean/ACResearch/Round52/TwFamWeights.lean"""
IV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    s = []
    for ch in w:
        if s and s[-1] == IV[ch]: s.pop()
        else: s.append(ch)
    return ''.join(s)
def winv(w): return ''.join(IV[ch] for ch in reversed(w))
def app(m, w):
    img = {'x': m[0], 'y': m[1], 'X': winv(m[0]), 'Y': winv(m[1])}
    return red(''.join(img[ch] for ch in w))
def comp(m1, m2):  # m1 o m2
    return (app(m1, m2[0]), app(m1, m2[1]))
def conjfind(u, v):
    """find k, e with u = k v^e k^-1 (u, v reduced; searches rotations of cyclic reductions)"""
    def cr(w):
        k = ''
        w = red(w)
        while len(w) > 1 and w[0] == IV[w[-1]]:
            k += w[0]; w = w[1:-1]
        return k, w
    ku, cu = cr(u)
    for e in (1, -1):
        kv, cv = cr(v if e == 1 else winv(v))
        for i in range(len(cv)):
            rot = cv[i:] + cv[:i]
            if rot == cu:
                # cv = p q, rot = q p = p^-1 cv p ; u = ku cu ku^-1 = ku p^-1 cv p ku^-1 ; v^e = kv cv kv^-1 -> cv = kv^-1 v^e kv
                p = cv[:i]
                k = red(ku + winv(p) + winv(kv))
                assert red(k + (v if e == 1 else winv(v)) + winv(k)) == red(u)
                return k, e
    return None
def lean(w):
    if not w: return '1'
    t = {'x': 'gx', 'X': 'gx⁻¹', 'y': 'gy', 'Y': 'gy⁻¹'}
    return ' * '.join(t[c] for c in w)
th1 = ('XXYXXXYXXXY', 'yxxx'); th1i = (red('x' + 'yyy'), red('y' + winv('xyyy') * 3))
assert comp(th1, th1i) == ('x', 'y') and comp(th1i, th1) == ('x', 'y'), (comp(th1, th1i), comp(th1i, th1))
phi = ('yxx', 'x'); phii = ('y', 'xYY')
assert comp(phi, phii) == ('x', 'y') and comp(phii, phi) == ('x', 'y')
r0, s0, T, t = 'xxxxyXXXy', 'xyXYYYXYYYXyxyyy', 'xxxxxyy', 'XYYYXyy'
c5 = app(th1, r0)
k1 = conjfind(app(th1, s0), T)
d = app(phii, c5)
k2 = conjfind(app(phii, T), t)
print('th1i', th1i); print('c5', len(c5), c5); print('theta1(s0) = k T^e k^-1', k1, app(th1, s0)); print('d', len(d), d); print('phi^-1(T) = k t^e k^-1', k2)
for nm, w in (('th1a', th1[0]), ('th1b', th1[1]), ('th1ia', th1i[0]), ('th1ib', th1i[1]), ('c5', c5), ('k1', k1[0]), ('d', d), ('k2', k2[0])):
    print(f'-- {nm} = {w}\n{lean(w)}')
