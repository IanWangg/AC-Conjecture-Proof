"""Round 55 twfam: independent checker (no import of the generating programs) for
  s3  certificates/round55_twfam_s3_identities.txt : survivor 3 side-2 identities in Gbar5 (Theorem C (ii) for every row);
  sep certificates/round55_twfam_noP5_gl2.txt      : GL(2,q) separations in Gt2 for t2 = XXXXYXXXXYxyxxxxyxY (every row).
Own implementations: free-group words, automorphisms, E562's key c5 = theta1(R0), the maps rho5 (x->a, y->b) and
rho5phi (x->ba^2, y->a) into Gbar5 = Z/5 * Z/2 (normal forms as syllable lists), 2x2 matrices mod q, the frame checks
(beta o beta^-1 = id, beta(t2) cyclically = T^{+-1}, T = x^5 y^2) and the complete list of data rows (eps3, k) solved exactly.
usage: python3 experiments/round55_twfam_check.py s3 FILE | sep FILE"""
import sys
INV = str.maketrans('xXyY', 'XxYy')
def fred(w):
    o = []
    for c in w:
        if o and o[-1] == c.translate(INV): o.pop()
        else: o.append(c)
    return ''.join(o)
def finv(w): return w[::-1].translate(INV)
def fcred(w):
    w = fred(w)
    while len(w) >= 2 and w[0] == w[-1].translate(INV): w = w[1:-1]
    return w
def fapply(m, w): return fred(''.join({'x': m[0], 'X': finv(m[0]), 'y': m[1], 'Y': finv(m[1])}[c] for c in w))
def fab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def cyc_eq(u, v):
    u, v = fcred(u), fcred(v)
    return len(u) == len(v) and (u in v + v)
R0 = 'xxxxyXXXy'; TH1 = ('XXYXXXYXXXY', 'yxxx'); T5 = 'xxxxxyy'; PHI = ('yxx', 'x')
C5W = fcred(fapply(TH1, R0))
# Gbar5: element = list of syllables ('a', k) (k in 1..4) / ('b',), reduced
def gred(s):
    o = []
    for it in s:
        if it[0] == 'a':
            k = it[1] % 5
            if k == 0: continue
            if o and o[-1][0] == 'a':
                k2 = (o[-1][1] + k) % 5; o.pop()
                if k2: o.append(('a', k2))
            else: o.append(('a', k))
        else:
            if o and o[-1][0] == 'b': o.pop()
            else: o.append(('b',))
    return o
def gmul(*xs):
    o = []
    for x in xs:
        o = gred(o + list(x))
    return o
def ginv(x): return [('a', (-it[1]) % 5) if it[0] == 'a' else it for it in reversed(x)]
def gpow(x, n):
    o = []
    for _ in range(abs(n)): o = gmul(o, x if n > 0 else ginv(x))
    return o
def from_nf(s):
    ks = [int(t) for t in s.split('.')]
    o = []
    for i, k in enumerate(ks):
        if i: o.append(('b',))
        o.append(('a', k))
    return gred(o)
MAPS = {'rho5': {'x': [('a', 1)], 'X': [('a', 4)], 'y': [('b',)], 'Y': [('b',)]},
        'rho5phi': {'x': [('b',), ('a', 2)], 'X': [('a', 3), ('b',)], 'y': [('a', 1)], 'Y': [('a', 4)]}}
def img(w, name): return gred([s for c in w for s in MAPS[name][c]])
def det(u, v): return u[0] * v[1] - u[1] * v[0]
def frame_check(spec):
    t2, X, Y, IX, IY, Pp = spec.split(':')
    assert Pp == '5'
    beta, binv = (X, Y), (IX, IY)
    assert fapply(beta, fapply(binv, 'x')) == 'x' and fapply(beta, fapply(binv, 'y')) == 'y', 'beta o beta^-1'
    assert fapply(binv, fapply(beta, 'x')) == 'x' and fapply(binv, fapply(beta, 'y')) == 'y', 'beta^-1 o beta'
    bt = fapply(beta, t2)
    assert cyc_eq(bt, T5) or cyc_eq(bt, finv(T5)), 'beta(t2) ~ T^{+-1}'
    return t2, fred(fapply(binv, C5W))
def all_rows(t2, d2):
    """all (eps3, k) with ab(d2^eps3 t2^k) in {+-(7,3), +-(3,1)} (exact), with e1, e2"""
    out = []
    a2, at = fab(d2), fab(t2)
    for e3 in (1, -1):
        for v in ((7, 3), (-7, -3), (3, 1), (-3, -1)):
            dx, dy = v[0] - e3 * a2[0], v[1] - e3 * a2[1]
            # k * at = (dx, dy)
            if at[0]: k, ok = divmod(dx, at[0])
            else: k, ok = divmod(dy, at[1])
            if ok or (k * at[0], k * at[1]) != (dx, dy): continue
            w0 = (d2 if e3 == 1 else finv(d2)) + (t2 * k if k >= 0 else finv(t2) * (-k))
            e1 = det(fab(w0), (5, 2)); e2 = det(fab(fapply(PHI, w0)), (5, 2))
            if abs(e1) == 1 and abs(e2) == 1: out.append((e3, k, e1, e2))
    return sorted(set(out))

def check_s3(path):
    C = img(C5W, 'rho5'); Ci = ginv(C)
    seen = {}; nok = 0
    for ln in open(path):
        if not ln.startswith('ROW'): continue
        _, spec, e3, k, e2, Q, fs = ln.split()
        e3, k, e2 = int(e3), int(k), int(e2)
        t2, d2 = frame_check(spec)
        r = img(t2, 'rho5phi'); D = img(d2, 'rho5phi')
        rows = all_rows(t2, d2)
        assert (e3, k, e2) in [(a, b, d) for (a, b, c, d) in rows], ('not a data row', spec, e3, k, e2, rows)
        seen.setdefault(spec, set()).add((e3, k, e2))
        V = gmul(gpow(D, e3), gpow(r, k))
        prod = []; rs = 0; nc = 0
        for f in fs.split(';'):
            p = f.split(':')
            if p[0] == 'C':
                assert int(p[1]) == e2; nc += 1; prod = gmul(prod, C if e2 == 1 else Ci)
            else:
                g = from_nf(p[1]); s = int(p[2]); rs += s
                prod = gmul(prod, g, gpow(r, s), ginv(g))
        assert nc == 1 and rs == -k, 'bookkeeping'
        Qg = from_nf(Q)
        assert gmul(Qg, prod, ginv(Qg)) == gmul(V, gpow(r, -k)), ('identity fails', spec, e3, k)
        nok += 1
    for spec, s in seen.items():
        t2, d2 = frame_check(spec)
        assert s == set((a, b, d) for (a, b, c, d) in all_rows(t2, d2)), ('rows missing', spec)
    print(f'{nok} identities OK; frames {len(seen)}, every data row of every frame covered')

def mm(A, B, q): return ((A[0]*B[0]+A[1]*B[2]) % q, (A[0]*B[1]+A[1]*B[3]) % q, (A[2]*B[0]+A[3]*B[2]) % q, (A[2]*B[1]+A[3]*B[3]) % q)
def gev(x, A, B, q):
    M = (1, 0, 0, 1)
    for it in x:
        if it[0] == 'a':
            for _ in range(it[1]): M = mm(M, A, q)
        else: M = mm(M, B, q)
    return M
def check_sep(path):
    C = img(C5W, 'rho5'); Ci = ginv(C)
    seen = {}; nok = 0
    for ln in open(path):
        if not ln.startswith('SEP'): continue
        _, t2w, spec, e3, k, e2, q, Ah, Bh = ln.split()
        e3, k, e2, q = int(e3), int(k), int(e2), int(q)
        assert all(q % d for d in range(2, int(q ** 0.5) + 1))
        A = tuple(int(v) % q for v in Ah.split(',')); B = tuple(int(v) % q for v in Bh.split(','))
        t2, d2 = frame_check(spec); assert t2 == t2w
        r = img(t2, 'rho5phi'); D = img(d2, 'rho5phi')
        assert (e3, k, e2) in [(a, b, d) for (a, b, c, d) in all_rows(t2, d2)]
        I = (1, 0, 0, 1)
        A5 = I
        for _ in range(5): A5 = mm(A5, A, q)
        assert A5 == I and mm(B, B, q) == I, 'a^5 = b^2 = 1'
        R = gev(r, A, B, q)
        assert R[1] == 0 and R[2] == 0 and R[0] == R[3], 'r scalar (central)'
        U = gev(gmul(gpow(D, e3), gpow(r, k)), A, B, q); W = gev(C if e2 == 1 else Ci, A, B, q)
        assert (U[0] + U[3]) % q != (W[0] + W[3]) % q, 'traces equal'
        seen.setdefault(spec, set()).add((e3, k, e2)); nok += 1
    for spec, s in seen.items():
        t2, d2 = frame_check(spec)
        assert s == set((a, b, d) for (a, b, c, d) in all_rows(t2, d2)), ('rows missing', spec)
    print(f'{nok} separations OK; frames {len(seen)}, every data row of every frame separated')

if __name__ == '__main__':
    {'s3': check_s3, 'sep': check_sep}[sys.argv[1]](sys.argv[2])
