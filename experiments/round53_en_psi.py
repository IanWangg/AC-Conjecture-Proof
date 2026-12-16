#!/usr/bin/env python3
"""Round 53 en §2 (research/round-53-en.md): the monodromy psi of a type F frozen relator, and psi-twisted conjugacy.

For a cyclically reduced W in F(x, y) with gcd(e_x, e_y) = 1 let phi: G_W -> Z, phi(x) = e_y(W), phi(y) = -e_x(W).
(1) Basis change (Euclid by Nielsen moves): a basis (u, v) of F(x, y) with phi(u) = 1, phi(v) = 0, and x, y as words in u, v.
(2) Magnus-Moldavanskii rewriting: R = W(u, v) cyclically reduced has u-exponent sum 0; reading R with the u-height h of each
    prefix, every v^{+-1} at height h becomes v_h^{+-1} (v_h = u^h v u^-h), giving the relator R_0 in the v_h.
    If the least index m and the largest index M each occur exactly once in R_0 (Moldavanskii; for type F words this is
    Brown's criterion in the basis (u, v)), then K = ker phi is free on v_m, ..., v_{M-1} (rank r = M - m) and
    psi(k) = u k u^-1 acts by v_i -> v_{i+1} (m <= i < M - 1), v_{M-1} -> v_M = (R_0 solved for v_M).
(3) Every g in G_W with phi(g) = 1 is k u with k = g u^-1 in K; k is rewritten in the v_h and each v_h is expanded in the
    basis (v_M, v_{m-1} from R_0 and its shifts, recursively).  For g, g' with phi = 1: g ~ g' in G_W iff k ~_psi k'
    (k' = w^-1 k psi(w) for some w in K) (Round 52 en §2.3).
(4) Search: the single-letter twisted conjugations k -> a^-1 k psi(a) (a a signed basis letter; this is conjugation of
    k u by a in G_W) generate the twisted conjugacy class; a bidirectional breadth-first search under a length cap looks for
    a common word of the classes of k_s and k_t.  Not finding a hit decides nothing.
usage: round53_en_psi.py info W            (basis change, R_0, Moldavanskii check, rank, psi)
       round53_en_psi.py search W s t CAP NMAX   (twisted conjugacy search for t ~ s^{+-1} in G_W)"""
import sys
from collections import deque

# ---------------------------------------------------------------- free group words as tuples of nonzero ints
def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return tuple(out)

def inv(w): return tuple(-a for a in reversed(w))

def cycred(w):
    w = list(red(w))
    while len(w) >= 2 and w[0] == -w[-1]: w = w[1:-1]
    return tuple(w)

def s2w(s, alph='xy'):
    d = {alph[0]: 1, alph[0].upper(): -1, alph[1]: 2, alph[1].upper(): -2}
    return tuple(d[c] for c in s)

def w2s(w, alph='xy'):
    return ''.join(alph[abs(a) - 1] if a > 0 else alph[abs(a) - 1].upper() for a in w)

def subst(w, images):
    """images[g] = word for generator g (1-based); returns reduced word."""
    out = []
    for a in w:
        img = images[abs(a)] if a > 0 else inv(images[abs(a)])
        for b in img:
            if out and out[-1] == -b: out.pop()
            else: out.append(b)
    return tuple(out)

# ---------------------------------------------------------------- (1) basis change
def basis_change(W):
    """Returns (xs, ys, us, vs): x = xs(u, v), y = ys(u, v) (u = 1, v = 2), and u = us(x, y), v = vs(x, y)."""
    ex = sum(1 if a == 1 else -1 if a == -1 else 0 for a in W)
    ey = sum(1 if a == 2 else -1 if a == -2 else 0 for a in W)
    p, q = ey, -ex           # phi(x), phi(y)
    # g1, g2 as words in x, y; expressions of x, y in symbols g1 = 1, g2 = 2
    g = {1: (1,), 2: (2,)}
    X, Y = (1,), (2,)
    def move(i, j, e):       # g_i <- g_i g_j^e ; old g_i = new g_i g_j^-e
        nonlocal X, Y
        g[i] = red(g[i] + ((j,) if e > 0 else (-j,)))
        img = {i: (i, -j) if e > 0 else (i, j), j: (j,)}
        X, Y = subst(X, img), subst(Y, img)
    while p != 0 and q != 0:
        if abs(p) >= abs(q):
            e = -1 if (p > 0) == (q > 0) else 1
            move(1, 2, e); p += e * q
        else:
            e = -1 if (p > 0) == (q > 0) else 1
            move(2, 1, e); q += e * p
    if p == 0:   # swap so that g1 has phi +-1, g2 phi 0
        g[1], g[2] = g[2], g[1]; sw = {1: (2,), 2: (1,)}; X, Y = subst(X, sw), subst(Y, sw); p, q = q, p
    assert abs(p) == 1 and q == 0
    if p == -1:
        g[1] = inv(g[1]); fl = {1: (-1,), 2: (2,)}; X, Y = subst(X, fl), subst(Y, fl)
    return X, Y, g[1], g[2]

# ---------------------------------------------------------------- (2) rewriting
def rewrite_heights(w, h0=0):
    """w a word in u = 1, v = 2; returns list of (h, e) for the v-letters with h = u-height of the prefix, and final height."""
    h, out = h0, []
    for a in w:
        if a == 1: h += 1
        elif a == -1: h -= 1
        else: out.append((h, 1 if a > 0 else -1))
    return out, h

class Psi:
    def __init__(self, W):
        self.W = W
        self.X, self.Y, self.us, self.vs = basis_change(W)
        R = cycred(subst(W, {1: self.X, 2: self.Y}))
        self.R = R
        R0, hfin = rewrite_heights(R)
        assert hfin == 0
        self.R0 = R0
        idx = [h for h, e in R0]
        self.m, self.M = min(idx), max(idx)
        self.ok = idx.count(self.m) == 1 and idx.count(self.M) == 1
        self.r = self.M - self.m
        if not self.ok: return
        # v_M from R0: rotate so that v_M^eps is first: v_M^eps C = 1 -> v_M = C^-eps  (C in v_m..v_{M-1})
        k = idx.index(self.M); rot = R0[k:] + R0[:k]; eps = rot[0][1]; C = rot[1:]
        self.topC = (C, eps)
        k = idx.index(self.m); rot = R0[k:] + R0[:k]; dl = rot[0][1]; D = rot[1:]
        self.botD = (D, dl)
        self.memo = {}

    def gen(self, h):        # basis letter index of v_h (1..r) for m <= h < M
        return h - self.m + 1

    def E(self, h):
        """v_h as a reduced word in the basis v_m..v_{M-1} (letters 1..r)."""
        if self.m <= h < self.M: return (self.gen(h),)
        if h in self.memo: return self.memo[h]
        if h >= self.M:
            C, eps = self.topC; sh = h - self.M
            word = []
            for (hh, e) in C: word.append((hh + sh, e))
            # v_h = (C shifted)^(-eps)
            res = self.expand(word)
            res = inv(res) if eps == 1 else res
        else:
            D, dl = self.botD; sh = h - self.m
            word = [(hh + sh, e) for (hh, e) in D]
            res = self.expand(word)
            res = inv(res) if dl == 1 else res
        self.memo[h] = res
        return res

    def expand(self, hw):
        out = []
        for (h, e) in hw:
            img = self.E(h)
            if e < 0: img = inv(img)
            for b in img:
                if out and out[-1] == -b: out.pop()
                else: out.append(b)
        return tuple(out)

    def psi_letter(self, a):     # psi of a basis letter (signed)
        i = abs(a) - 1 + self.m
        img = self.E(i + 1)
        return img if a > 0 else inv(img)

    def psiinv_letter(self, a):
        i = abs(a) - 1 + self.m
        img = self.E(i - 1)
        return img if a > 0 else inv(img)

    def kpart(self, gxy):
        """g in F(x, y) with phi(g) = +1 -> k = g u^-1 in K as a basis word; phi(g) = -1 -> uses g^-1 (flag returned)."""
        g = subst(gxy, {1: self.X, 2: self.Y})
        hw, hf = rewrite_heights(g)
        sign = 1
        if hf == -1:
            g = inv(g); hw, hf = rewrite_heights(g); sign = -1
        assert hf == 1, hf
        # k = g u^-1 : the v-letters of g at their heights (appending u^-1 adds no v-letter)
        return self.expand(hw), sign

    def twisted_neighbours(self, k):
        """all single-letter twisted conjugates a^-1 k psi(a), a a signed basis letter (conjugation of k u by a in G_W)."""
        out = []
        for g in range(1, self.r + 1):
            for a in (g, -g):
                out.append(red(((-a),) + k + self.psi_letter(a)))
        return out

def twisted_class_search(P, k1, k2, cap, nmax):
    """bidirectional BFS over twisted rotations; words longer than cap are not stored.  Returns ('HIT', word) or
    ('NOHIT', sizes, capped)."""
    seen = [{k1: None}, {k2: None}]
    fr = [deque([k1]), deque([k2])]
    capped = [0, 0]
    if k1 == k2: return ('HIT', k1)
    side = 0
    while (fr[0] or fr[1]) and len(seen[0]) + len(seen[1]) < nmax:
        if not fr[side]: side ^= 1
        k = fr[side].popleft()
        for n in P.twisted_neighbours(k):
            if len(n) > cap: capped[side] += 1; continue
            if n in seen[side]: continue
            seen[side][n] = k
            if n in seen[side ^ 1]: return ('HIT', n, len(seen[0]), len(seen[1]))
            fr[side].append(n)
        side ^= 1
    return ('NOHIT', len(seen[0]), len(seen[1]), capped, bool(fr[0]) or bool(fr[1]))

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'info':
        W = s2w(sys.argv[2]); P = Psi(W)
        print('x =', w2s(P.X, 'uv'), ' y =', w2s(P.Y, 'uv'), ' u =', w2s(P.us), ' v =', w2s(P.vs))
        print('R =', w2s(P.R, 'uv'), 'len', len(P.R))
        print('R0 indices', [h * e for h, e in P.R0])
        print('m, M =', P.m, P.M, 'Moldavanskii', P.ok, 'rank', P.r)
        if P.ok:
            print('|psi(v_{M-1})| =', len(P.E(P.M)), ' |psi^-1(v_m)| =', len(P.E(P.m - 1)))
    elif cmd == 'search':
        W, s, t = (s2w(a) for a in sys.argv[2:5]); cap, nmax = int(sys.argv[5]), int(sys.argv[6])
        P = Psi(W)
        if not P.ok: print('NOT-MOLDAVANSKII'); sys.exit(0)
        ks, es = P.kpart(s); kt, et = P.kpart(t)
        print('rank', P.r, '|k_s|', len(ks), '|k_t|', len(kt), 'signs', es, et)
        print(twisted_class_search(P, ks, kt, cap, nmax))
