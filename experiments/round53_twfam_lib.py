"""Round 53 twfam: small library (written for this round).
Words over x, X, y, Y (capital = inverse).  Gbar_P = Z/P * Z/2 = <a> * <b>; an element is a list [k0, k1, ..., kn] meaning
a^k0 b a^k1 b ... b a^kn (n b's, inner exponents non-zero mod P).
Maps used for the type B t2''-member construction (Round 53, Section 1):
  rho5    : x -> a, y -> b                       (P = 5; kernel of F2 -> G_T -> Gbar_5 contains N_T)
  rho5phi : x -> b a^2, y -> a                   (P = 5; rho5 o phi, phi = (x -> yxx, y -> x); kills N_t since phi(t) ~ T^-1)
  sig2b   : x -> a^2 b, y -> b a^-1 b a^-2       (P = 7; rho7 o alpha'', alpha'' = (x -> xxy, y -> YXYXX); kills N_{t2''})
Membership (R38 Lemma K, R52 check_keys): u is conjugate to c^{+-1} modulo <<x^P y^2>> iff for some e = +-1
det(ab u, (P, 2)) = e det(ab c, (P, 2)) and the image of u in Gbar_P is conjugate to the image of c^e."""
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]: out.pop()
        else: out.append(c)
    return ''.join(out)
def cred(w):
    w = red(w); i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]: i += 1; j -= 1
    return w[i:j]
def inv(w): return ''.join(INV[c] for c in reversed(w))
def apply(m, w):
    d = {'x': m[0], 'X': inv(m[0]), 'y': m[1], 'Y': inv(m[1])}
    return red(''.join(d[c] for c in w))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def det(u, v): return u[0] * v[1] - u[1] * v[0]
def comm(a, b): return red(a + b + inv(a) + inv(b))
T = 'xxxxxyy'; t = 'XYYYXyy'
T2 = 'XYYYYXyyy'; T2P = 'XXYXXYXXYXXYXXYXyXY'; T2PP = 'XXYXXYXXYXXYXyxxyXY'
PHI = ('yxx', 'x'); ALPHA2 = ('xxy', 'YXYXX'); ALPHA2INV = ('xyx', 'XYXXY')
THETA0 = ('x', 'yxxx'); THETA1 = ('XXYXXXYXXXY', 'yxxx')
R0, S0 = 'xxxxyXXXy', 'xyXYYYXYYYXyxyyy'
C7 = cred(apply(THETA0, S0)); C5 = cred(apply(THETA1, R0))
D2PP = red(apply(ALPHA2INV, C7))
MAPS = {'rho5': (5, {'x': [1], 'X': [4], 'y': [0, 0], 'Y': [0, 0]}),
        'rho5phi': (5, {'x': [0, 2], 'X': [3, 0], 'y': [1], 'Y': [4]}),
        'sig2b': (7, {'x': [2, 0], 'X': [0, 5], 'y': [0, 6, 5], 'Y': [2, 1, 0]}),
        'rho7': (7, {'x': [1], 'X': [6], 'y': [0, 0], 'Y': [0, 0]})}
def gmul(g, h, P):
    """product in Gbar_P of normal forms g, h (lists)"""
    g = list(g)
    for i, k in enumerate(h):
        if i == 0: g[-1] = (g[-1] + k) % P
        else:
            if g[-1] == 0 and len(g) >= 2: g.pop(); g[-1] = (g[-1] + k) % P
            else: g.append(k % P)
    return g
def ginv(g, P): return [(-k) % P for k in reversed(g)]
def image(w, name):
    P, im = MAPS[name]
    st = [0]
    for c in w:
        for i, k in enumerate(im[c]):
            if i == 0: st[-1] = (st[-1] + k) % P
            else:
                if st[-1] == 0 and len(st) >= 2: st.pop(); st[-1] = (st[-1] + k) % P
                else: st.append(k % P)
    return st
def cyc_exps(g, P):
    """cyclic exponent sequence of the conjugacy class of g (list of exponents between consecutive b's), and the a-power if no b"""
    n = len(g) - 1
    if n == 0: return [], g[0] % P
    e = [(g[-1] + g[0]) % P] + list(g[1:-1])
    # cyclic reduction: a zero exponent cancels its two b's and merges its neighbours
    while len(e) >= 2:
        z = next((i for i, v in enumerate(e) if v == 0), None)
        if z is None: break
        m = len(e)
        if m == 2: return [], e[(z + 1) % 2]
        j1, j2 = (z - 1) % m, (z + 1) % m
        s = (e[j1] + e[j2]) % P
        e = [s] + [e[(j2 + 1 + r) % m] for r in range(m - 3)]
    if len(e) == 1 and e[0] == 0: return [], 0   # b a^0 = b is a single b with exponent 0 ... (cannot happen for reduced input)
    return e, None
def necklace(e): return min(tuple(e[i:] + e[:i]) for i in range(len(e))) if e else ()
def nb(w, name):
    P = MAPS[name][0]
    e, a = cyc_exps(image(w, name), P)
    return len(e)
def conj_key(w, name):
    P = MAPS[name][0]
    e, a = cyc_exps(image(w, name), P)
    return (necklace(e), a)
def member(u, c, name, frame=None):
    """u (after frame) conjugate to c^{+-1} modulo <<x^P y^2>>, with the Gbar_P map 'rho5' or 'rho7' applied after the frame"""
    if frame is not None: u = apply(frame, u)
    P = MAPS[name][0]
    du = det(ab(u), (P, 2)); dc = det(ab(c), (P, 2))
    for e, cc in ((1, c), (-1, inv(c))):
        if du == e * dc and conj_key(u, name) == conj_key(cc, name): return True
    return False
def in_normal(u, P):
    """u in <<x^P y^2>>: trivial image in Gbar_P and ab(u) in Z (P, 2)"""
    a = ab(u)
    return a[0] * 2 - a[1] * P == 0 and image(u, 'rho5' if P == 5 else 'rho7') == [0]
def in_NT(u): return in_normal(u, 5)
def in_Nt(u): return in_normal(apply(PHI, u), 5)
def in_N3(u): return in_normal(apply(ALPHA2, u), 7)      # N_{t2''}: alpha''(t2'') ~ x^7 y^2 ^{+-1}
def keys(w):
    """(w in C5, phi(w) in C5, alpha''(w) in C7)"""
    return member(w, C5, 'rho5'), member(apply(PHI, w), C5, 'rho5'), member(apply(ALPHA2, w), C7, 'rho7')
