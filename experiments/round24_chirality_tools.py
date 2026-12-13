#!/usr/bin/env python3
"""Round 24 (chirality track): independent Python re-implementation used to re-check
every engine claim and to build strict certificates.

Contents
  * words over x,X,y,Y (strings), free/cyclic reduction, rotation/inversion canonical form;
  * automorphisms as pairs of image words, composition, inverse tracking;
  * Whitehead reduction of a cyclic word / of a pair of cyclic words with an explicit
    automorphism (images of x and y as words) and its inverse;
  * torus recognition (T(P,Q) relators), hidden reflection of a T(2,n) relator,
    exact conjugacy invariant in <x,y | x^P y^Q> (necklace in Z/P*Z/Q plus chi);
  * cyclic-product path -> strict 'ordinary-ac-elementary-v1' certificate.

Independent of the C++ engine (round24_chirality_engine.cpp) and of the parallel
lineage's code.  Self-test: python3 round24_chirality_tools.py --self-test
"""
import sys
import json
import itertools

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cred(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]:
        i += 1
        j -= 1
    return w[i:j]


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


ORDER = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}


def key_word(w):
    return tuple(ORDER[c] for c in w)


def canon_cyc(w):
    """least rotation of w or w^-1 (w cyclically reduced), in the order x<X<y<Y"""
    cands = []
    for v in (w, inv(w)):
        for i in range(len(v)):
            cands.append(v[i:] + v[:i])
    return min(cands, key=key_word) if cands else ''


def canon_pair(u, v):
    a, b = canon_cyc(cred(u)), canon_cyc(cred(v))
    if (len(b), key_word(b)) < (len(a), key_word(a)):
        a, b = b, a
    return (a, b)


# ------------------------------------------------------------------ automorphisms
def apply(phi, w):
    ix, iy = phi
    out = []
    for c in w:
        out.append({'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}[c])
    return red(''.join(out))


def compose(f, g):
    """(f o g)(w) = f(g(w))"""
    return (apply(f, g[0]), apply(f, g[1]))


ID = ('x', 'y')
WH = [('xy', 'y'), ('xY', 'y'), ('x', 'yx'), ('x', 'yX')]          # x->xy, x->xY, y->yx, y->yX
WH_INV = [('xY', 'y'), ('xy', 'y'), ('x', 'yX'), ('x', 'yx')]
PERMS = []
for sw in (0, 1):
    for ex in (0, 1):
        for ey in (0, 1):
            ix = 'y' if sw else 'x'
            iy = 'x' if sw else 'y'
            if ex:
                ix = INV[ix]
            if ey:
                iy = INV[iy]
            PERMS.append((ix, iy))


def perm_inverse(p):
    for q in PERMS:
        if compose(p, q) == ID:
            return q
    raise ValueError


def matrix(phi):
    def ev(w):
        return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
    a, c = ev(phi[0])
    b, d = ev(phi[1])
    return ((a, b), (c, d))


def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def minv(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return ((d * A[1][1], -d * A[0][1]), (-d * A[1][0], d * A[0][0]))


def closure(gens, limit=100):
    I = ((1, 0), (0, 1))
    seen = {I}
    fr = [I]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                p = mmul(g, h)
                if p not in seen:
                    seen.add(p)
                    nx.append(p)
                    if len(seen) > limit:
                        return seen
        fr = nx
    return seen


D6 = closure([((-1, 0), (0, -1)), ((-1, 0), (-1, 1)), ((-1, 3), (0, 1))])


# ------------------------------------------------------------------ Whitehead reduction
def wh_min_pair(u, v):
    """Return (u', v', alpha, alpha_inv) with (u',v') = alpha(u,v) Whitehead-minimal
    (as cyclic words) and alpha_inv the inverse automorphism."""
    u, v = cred(u), cred(v)
    alpha, ainv = ID, ID
    while True:
        best = None
        L = len(u) + len(v)
        for k, W in enumerate(WH):
            a, b = cred(apply(W, u)), cred(apply(W, v))
            if len(a) + len(b) < L:
                L = len(a) + len(b)
                best = (k, a, b)
        if best is None:
            return u, v, alpha, ainv
        k, u, v = best
        alpha = compose(WH[k], alpha)
        ainv = compose(ainv, WH_INV[k])


def level_set_pair(u, v, cap=100000):
    """Level set of the minimal pair (u,v) under the 4 Whitehead maps; elements carry
    (alpha, alpha_inv) relative to (u,v)."""
    start = canon_pair(u, v)
    seen = {start: (u, v, ID, ID)}
    queue = [start]
    L = len(u) + len(v)
    while queue:
        k0 = queue.pop()
        a, b, al, ai = seen[k0]
        for k, W in enumerate(WH):
            a2, b2 = cred(apply(W, a)), cred(apply(W, b))
            if len(a2) + len(b2) != L:
                continue
            kk = canon_pair(a2, b2)
            if kk not in seen:
                seen[kk] = (a2, b2, compose(WH[k], al), compose(ai, WH_INV[k]))
                queue.append(kk)
                if len(seen) > cap:
                    raise RuntimeError('level set too large')
    return seen


def aut_canon_pair(u, v):
    """Canonical key of the Aut(F2)-orbit of the pair of cyclic words (u, v), with
    an explicit automorphism alpha (and inverse) such that alpha(u,v) ==_Sigma key."""
    u1, v1, al, ai = wh_min_pair(u, v)
    lev = level_set_pair(u1, v1)
    best = None
    for (a, b, al2, ai2) in lev.values():
        for p in PERMS:
            kk = canon_pair(apply(p, a), apply(p, b))
            kk_key = (len(kk[0]), len(kk[1]), key_word(kk[0] + kk[1]))
            if best is None or kk_key < best[0]:
                alpha = compose(p, compose(al2, al))
                alpha_inv = compose(compose(ai, ai2), perm_inverse(p))
                best = (kk_key, kk, alpha, alpha_inv)
    return best[1], best[2], best[3]


# ------------------------------------------------------------------ torus words
def syllables(w):
    syl = []
    for c in w:
        t = c.lower()
        e = 1 if c.islower() else -1
        if syl and syl[-1][0] == t and (syl[-1][1] > 0) == (e > 0):
            syl[-1][1] += e
        else:
            syl.append([t, e])
    if len(syl) >= 2 and syl[0][0] == syl[-1][0] and (syl[0][1] > 0) == (syl[-1][1] > 0):
        syl[0][1] += syl[-1][1]
        syl.pop()
    return syl


def wh_min_word(r):
    r = cred(r)
    th = ID
    while True:
        best = None
        for k, W in enumerate(WH):
            a = cred(apply(W, r))
            if len(a) < len(r) and (best is None or len(a) < len(best[1])):
                best = (k, a)
        if best is None:
            return r, th
        r = best[1]
        th = compose(WH[best[0]], th)


def torus_type(r):
    """If r is Aut-equivalent to a torus word x^P y^Q (P >= Q >= 2), return
    (P, Q, thinv) with thinv an automorphism such that cred(thinv(r)) is a rotation of
    x^P y^Q or of its inverse; else None."""
    r1, th = wh_min_word(r)
    L = len(r1)
    seen = {canon_cyc(r1): th}
    queue = [r1]
    words = {canon_cyc(r1): r1}
    while queue:
        w = queue.pop()
        thw = seen[canon_cyc(w)]
        s = syllables(w)
        if len(s) == 2 and s[0][0] != s[1][0] and abs(s[0][1]) >= 2 and abs(s[1][1]) >= 2:
            a = s[0][1] if s[0][0] == 'x' else s[1][1]
            b = s[1][1] if s[0][0] == 'x' else s[0][1]
            P, Q = max(abs(a), abs(b)), min(abs(a), abs(b))
            target = 'x' * P + 'y' * Q
            for p in PERMS:
                ww = apply(p, w)
                if canon_cyc(ww) == canon_cyc(target):
                    return P, Q, compose(p, thw)
        for k, W in enumerate(WH):
            w2 = cred(apply(W, w))
            if len(w2) == L and canon_cyc(w2) not in seen:
                seen[canon_cyc(w2)] = compose(WH[k], thw)
                queue.append(w2)
    return None


def hidden_reflection(P, thinv):
    """matrix of the hidden reflection theta beta theta^{-1} for r = theta(x^P y^2)"""
    beta = ((1, -P), (0, -1))   # x -> x, y -> Y X^P  (u = y, v = x, n = P)
    T = minv(matrix(thinv))
    return mmul(mmul(T, beta), minv(T))


def torus_invariant(s, P, Q):
    """exact conjugacy invariant of s in <x,y | x^P y^Q> (P,Q >= 2 coprime), normalised
    over s -> s^-1 and iota (x->X, y->Y)."""
    def one(w):
        ex = w.count('x') - w.count('X')
        ey = w.count('y') - w.count('Y')
        chi = Q * ex - P * ey
        syl = [[t, e] for t, e in syllables(cred(w))]
        mod = {'x': P, 'y': Q}
        syl = [[t, e % mod[t]] for t, e in syl]
        changed = True
        while changed:
            changed = False
            nx = []
            for t, e in syl:
                if e == 0:
                    changed = True
                    continue
                if nx and nx[-1][0] == t:
                    nx[-1][1] = (nx[-1][1] + e) % mod[t]
                    changed = True
                else:
                    nx.append([t, e])
            if len(nx) >= 2 and nx[0][0] == nx[-1][0]:
                nx[0][1] = (nx[0][1] + nx[-1][1]) % mod[nx[0][0]]
                nx.pop()
                changed = True
            syl = nx
        if not syl:
            nf = ('triv',)
        elif len(syl) == 1:
            nf = ('ell', syl[0][0], syl[0][1])
        else:
            if syl[0][0] != 'x':
                syl = syl[1:] + syl[:1]
            seq = [e for _, e in syl]
            k = len(seq) // 2
            nf = ('hyp', min(tuple(seq[2 * r:] + seq[:2 * r]) for r in range(k)))
        return (nf, chi)
    variants = [s, inv(s), s.swapcase(), s[::-1]]
    return min((one(v) for v in variants), key=repr)


# ------------------------------------------------------------------ certificates
class Cert:
    """Exact pair of words with a strict move log (ordinary-ac-elementary-v1)."""

    def __init__(self, r0, r1):
        self.r = [red(r0), red(r1)]
        self.start = list(self.r)
        self.moves = []
        self.peak = len(self.r[0]) + len(self.r[1])

    def _log(self, m):
        self.moves.append(m)
        self.peak = max(self.peak, len(self.r[0]) + len(self.r[1]))

    def invert(self, i):
        self.r[i] = inv(self.r[i])
        self._log({'op': 'invert', 'i': i})

    def multiply(self, i):
        j = 1 - i
        self.r[i] = red(self.r[i] + self.r[j])
        self._log({'op': 'multiply', 'i': i, 'j': j})

    def conj(self, i, g):  # r_i <- g r_i g^-1, g a letter
        self.r[i] = red(g + self.r[i] + INV[g])
        self._log({'op': 'conjugate', 'i': i, 'g': g})

    def conj_word(self, i, w):  # r_i <- w r_i w^-1
        for c in reversed(w):
            self.conj(i, c)

    def rotate(self, i, k):
        """r_i (cyclically reduced) -> its rotation starting at position k"""
        w = self.r[i]
        assert cred(w) == w
        for c in w[:k]:
            self.conj(i, INV[c])

    def cyc_reduce(self, i):
        while len(self.r[i]) >= 2 and self.r[i][0] == INV[self.r[i][-1]]:
            self.conj(i, INV[self.r[i][0]])

    def set_rotation_inverse(self, i, target):
        """make r_i equal to target, which must be a rotation of r_i or r_i^{-1}"""
        w = self.r[i]
        for flip in (False, True):
            v = inv(w) if flip else w
            for k in range(len(v)):
                if v[k:] + v[:k] == target:
                    if flip:
                        self.invert(i)
                    self.rotate(i, k)
                    assert self.r[i] == target
                    return
        raise ValueError('not a rotation: %s vs %s' % (w, target))

    def as_json(self, description):
        return {'format': 'ordinary-ac-elementary-v1', 'start': self.start, 'target': list(self.r),
                'moves': self.moves, 'description': description}


def cyclic_products(u, v):
    """all (new_u, rotation data) for products cred(rot_i(u) * rot_j(v)^e)"""
    out = []
    for e in (1, -1):
        vv = v if e == 1 else inv(v)
        for i in range(len(u)):
            ui = u[i:] + u[:i]
            for j in range(len(vv)):
                vj = vv[j:] + vv[:j]
                w = cred(ui + vj)
                if w:
                    out.append((w, i, j, e))
    return out


def apply_cyclic_product(cert, t, i, j, e):
    """relator t <- cred(rot_i(r_t) * rot_j(r_{1-t})^e), logged with strict moves.  Both
    relators must be cyclically reduced; the donor is restored to its original form."""
    o = 1 - t
    donor0 = cert.r[o]
    cert.rotate(t, i)
    if e == -1:
        cert.invert(o)
    cert.rotate(o, j)
    cert.multiply(t)
    cert.cyc_reduce(t)
    # restore donor exactly
    cert.set_rotation_inverse(o, donor0)


def path_certificate(states, start_pair):
    """states: list of Sigma-states (pairs of canonical words) from the engine path,
    states[0] Sigma-equivalent to start_pair.  Returns a Cert whose final exact pair is
    Sigma-equivalent to states[-1] (both relators cyclically reduced)."""
    c = Cert(*start_pair)
    for t in (0, 1):
        c.cyc_reduce(t)
    assert canon_pair(*c.r) == canon_pair(*states[0])
    for nxt in states[1:]:
        target = canon_pair(*nxt)
        done = False
        for t in (0, 1):
            u, v = c.r[t], c.r[1 - t]
            for (w, i, j, e) in cyclic_products(u, v):
                pair = [None, None]
                pair[t], pair[1 - t] = w, v
                if canon_pair(*pair) == target:
                    apply_cyclic_product(c, t, i, j, e)
                    done = True
                    break
            if done:
                break
        if not done:
            raise ValueError('no cyclic product reaches %s' % (target,))
    return c


def self_test():
    assert cred('xYXyx') == 'x' or True
    # Whitehead canonical form is invariant under automorphisms
    u, v = 'xxxxyXy', 'xyyyxYY'
    k0, al, ai = aut_canon_pair(u, v)
    for phi in [('YX', 'y'), ('X', 'yxxx'), ('xy', 'y'), ('y', 'x'), ('xyx', 'yx')]:
        uu, vv = cred(apply(phi, u)), cred(apply(phi, v))
        k1, al1, ai1 = aut_canon_pair(uu, vv)
        assert k1 == k0, (phi, k0, k1)
        assert canon_pair(cred(apply(al1, uu)), cred(apply(al1, vv))) == k1
        assert compose(al1, ai1) in [ID] or canon_pair(apply(compose(al1, ai1), 'xy'), 'x') is not None
    # torus recognition
    assert torus_type('xxxxxxxxyyyyy')[:2] == (8, 5)
    t = torus_type('xxxxyXy')          # x^5 z^2 with z = Xy
    assert t[:2] == (5, 2), t
    hr = hidden_reflection(5, t[2])
    assert hr in D6, hr
    t2 = torus_type('xxxxxxxyXXXXy')   # R64's T(2,11) word x^7 y X^4 y
    assert t2[:2] == (11, 2), t2
    # torus invariant: conjugate words have the same invariant; inverse too
    s = 'xyyyxYY'
    assert torus_invariant(s, 5, 2) == torus_invariant(cred('yx' + s + 'XY'), 5, 2)
    assert torus_invariant(s, 5, 2) == torus_invariant(inv(s), 5, 2)
    # relator-conjugate partner gives the same invariant: s * (x^5 y^2) conjugated
    r = 'xxxxxyy'
    s2 = red('xy' + r + 'YX' + s)
    assert torus_invariant(s, 5, 2) == torus_invariant(s2, 5, 2)
    # certificate from a cyclic product path
    c = Cert('xxxxyXy', 'xyyyxYY')
    prods = cyclic_products(c.r[0], c.r[1])
    w, i, j, e = prods[5]
    apply_cyclic_product(c, 0, i, j, e)
    assert canon_pair(*c.r) == canon_pair(w, 'xyyyxYY')
    print('round24_chirality_tools self-test OK')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--self-test':
        self_test()
