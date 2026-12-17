#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.3): the level-3 test by Fox calculus, without coset enumeration.
For G = <x, y | W>, a finite quotient M of G (given by permutations m_x, m_y; any finite M, not only metabelian ones),
N = ker(F -> M) and a prime l, the group Q = G / K'K^l (K = ker(G -> M)) is computed through the Magnus embedding
    mu : F -> R^2 x| M,  R = F_l[M],  mu(w) = (m_w, (dw/dx, dw/dy)),  (m, v)(m', v') = (m m', v + m.v'),
whose kernel is N'N^l (Magnus; exactness of 0 -> N_ab (x) F_l -> R^2 -> R).  The normal closure of mu(W) is (1, R.gradW),
so Q = mu(F) / (1, R.gradW).  With Z = {z in R^2 : z_1 (m_x - 1) + z_2 (m_y - 1) = 0} = grad(N), conjugation gives:
t ~ s' in Q  iff  for some g in M with g m_t g^-1 = m_s':
    v_s' - g.v_t - (1 - m_s').u_g  lies in  (1 - m_s').Z + R.gradW      (u_g = grad of any word representing g).
Output per base: 'FOX3 base l dimA sep n STRING' with 'K' = t conjugate to neither s nor s^-1 in Q, '-' otherwise,
'M' = m_t not conjugate to m_s^{+-1} in M already.  dim A = dim of K/K'K^l = 2|M| - dim(R gradW + ...) is printed as the
F_l-dimension of Z / (Z cap R.gradW).
usage: round55_en_foxlevel3.py W s t1,t2,... BASES primes [maxM]
  BASES: file with lines 'x [p0, p1, ...] y [q0, ...]' (0-based right-action images; e.g. ACT records of round55_en_lowidx.py)"""
import sys, re

def compose(p, q): return tuple(q[i] for i in p)          # apply p then q (right action)
def pinv(p):
    r = [0] * len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)

def closure(a, b):
    e = tuple(range(len(a))); elts = [e]; idx = {e: 0}; word = {e: ''}
    i = 0
    while i < len(elts):
        g = elts[i]
        for l, h in (('x', a), ('y', b), ('X', pinv(a)), ('Y', pinv(b))):
            gh = compose(g, h)
            if gh not in idx:
                idx[gh] = len(elts); elts.append(gh); word[gh] = word[g] + l
        i += 1
        if len(elts) > MAXM: return None
    return elts, idx, word

class Ring:
    def __init__(self, elts, idx, l):
        self.n = len(elts); self.l = l; self.elts = elts; self.idx = idx
        self.mul = [[idx[compose(g, h)] for h in elts] for g in elts]
    def lmul(self, gi, v):      # left multiplication of a group-ring vector by group element gi
        r = [0] * self.n
        for h, c in enumerate(v):
            if c: r[self.mul[gi][h]] = (r[self.mul[gi][h]] + c) % self.l
        return r
    def rmul(self, v, gi):
        r = [0] * self.n
        for h, c in enumerate(v):
            if c: r[self.mul[h][gi]] = (r[self.mul[h][gi]] + c) % self.l
        return r

def mu(w, Rg, gx, gy):
    """(index of m_w, grad w as two group-ring vectors)"""
    n, l = Rg.n, Rg.l
    m = Rg.idx[tuple(range(len(Rg.elts[0])))]; v1 = [0] * n; v2 = [0] * n
    gxi, gyi = Rg.idx[gx], Rg.idx[gy]
    gXi, gYi = Rg.idx[pinv(gx)], Rg.idx[pinv(gy)]
    for c in w:
        if c == 'x': v1[m] = (v1[m] + 1) % l; m = Rg.mul[m][gxi]
        elif c == 'y': v2[m] = (v2[m] + 1) % l; m = Rg.mul[m][gyi]
        elif c == 'X': m = Rg.mul[m][gXi]; v1[m] = (v1[m] - 1) % l
        else: m = Rg.mul[m][gYi]; v2[m] = (v2[m] - 1) % l
    return m, v1 + v2

def rowreduce(vecs, l):
    """echelon basis (list of (pivot, vector)) of the span"""
    basis = []
    for v in vecs:
        v = list(v)
        for p, b in basis:
            if v[p]:
                f = v[p]; v = [(x - f * y) % l for x, y in zip(v, b)]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = pow(v[piv], l - 2, l); v = [x * inv % l for x in v]
        nb = []
        for p, b in basis:
            if b[piv]:
                f = b[piv]; b = [(x - f * y) % l for x, y in zip(b, v)]
            nb.append((p, b))
        basis = nb + [(piv, v)]
    return basis

def inspan(basis, v, l):
    v = list(v)
    for p, b in basis:
        if v[p]:
            f = v[p]; v = [(x - f * y) % l for x, y in zip(v, b)]
    return not any(v)

def nullspace_Z(Rg, gx, gy):
    """basis of Z = {(z1, z2) : z1 (m_x - 1) + z2 (m_y - 1) = 0}"""
    n, l = Rg.n, Rg.l
    gxi, gyi = Rg.idx[gx], Rg.idx[gy]
    # matrix of the linear map R^2 -> R, columns = images of basis vectors
    cols = []
    for k in range(2 * n):
        h = k % n; gi = gxi if k < n else gyi
        col = [0] * n
        col[Rg.mul[h][gi]] = (col[Rg.mul[h][gi]] + 1) % l; col[h] = (col[h] - 1) % l
        cols.append(col)
    # solve sum_k c_k col_k = 0 : Gaussian elimination on the n x 2n matrix
    A = [[cols[k][r] for k in range(2 * n)] for r in range(n)]
    piv_cols = []; row = 0
    for c in range(2 * n):
        pr = next((r for r in range(row, n) if A[r][c]), None)
        if pr is None: continue
        A[row], A[pr] = A[pr], A[row]
        inv = pow(A[row][c], l - 2, l); A[row] = [x * inv % l for x in A[row]]
        for r in range(n):
            if r != row and A[r][c]:
                f = A[r][c]; A[r] = [(x - f * y) % l for x, y in zip(A[r], A[row])]
        piv_cols.append(c); row += 1
        if row == n: break
    free = [c for c in range(2 * n) if c not in piv_cols]
    Z = []
    for fc in free:
        z = [0] * (2 * n); z[fc] = 1
        for r, pc in enumerate(piv_cols): z[pc] = (-A[r][fc]) % l
        Z.append(z)
    return Z

def level3(W, s, ts, gx, gy, l):
    cl = closure(gx, gy)
    if cl is None: return None
    elts, idx, word = cl
    Rg = Ring(elts, idx, l); n = Rg.n
    mW, gW = mu(W, Rg, gx, gy)
    assert mW == idx[tuple(range(len(gx)))], 'W does not die in M'
    RW = [Rg.lmul(g, gW[:n]) + Rg.lmul(g, gW[n:]) for g in range(n)]
    Z = nullspace_Z(Rg, gx, gy)
    bRW = rowreduce(RW, l); dimA = len(rowreduce(Z + RW, l)) - len(bRW)
    ug = {g: mu(word[elts[g]], Rg, gx, gy)[1] for g in range(n)}
    res = ''
    sinv = ''.join(c.swapcase() for c in reversed(s))
    data_s = [mu(s, Rg, gx, gy), mu(sinv, Rg, gx, gy)]
    for t in ts:
        mt, vt = mu(t, Rg, gx, gy)
        conj_any = False; inM = False
        for ms, vs in data_s:
            gs = [g for g in range(n) if Rg.mul[Rg.mul[g][mt]][idx[pinv(elts[g])]] == ms]
            if not gs: continue
            inM = True
            one_minus = lambda v: [(a - b) % l for a, b in zip(v, Rg.lmul(ms, v[:n]) + Rg.lmul(ms, v[n:]))]
            basis = rowreduce([one_minus(z) for z in Z] + RW, l)
            for g in gs:
                gv = Rg.lmul(g, vt[:n]) + Rg.lmul(g, vt[n:])
                D = [(a - b - c) % l for a, b, c in zip(vs, gv, one_minus(ug[g]))]
                if inspan(basis, D, l): conj_any = True; break
            if conj_any: break
        res += 'M' if not inM else ('-' if conj_any else 'K')
    return n, dimA, res

if __name__ == '__main__':
    W, s, ts = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
    txt = open(sys.argv[4]).read().replace('\\\n', '').replace('\n', ' ')
    primes = [int(p) for p in sys.argv[5].split(',')]
    MAXM = int(sys.argv[6]) if len(sys.argv) > 6 else 200
    bases = re.findall(r'\bx\s*\[([^\]]*)\]\s*y\s*\[([^\]]*)\]', txt)
    for bi, (xs, ys) in enumerate(bases):
        gx = tuple(int(v) for v in xs.split(',')); gy = tuple(int(v) for v in ys.split(','))
        for l in primes:
            r = level3(W, s, ts, gx, gy, l)
            if r is None: print('FOX3 base', bi, 'deg', len(gx), '|M| >', MAXM, 'skipped'); break
            n, dimA, res = r
            print('FOX3 base', bi, 'deg', len(gx), '|M|', n, 'l', l, 'dimA', dimA, 'sep', sum(c in 'KM' for c in res), res, flush=True)
