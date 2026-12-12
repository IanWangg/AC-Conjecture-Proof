#!/usr/bin/env python3
"""Round 24, quotients track: build an explicit AC certificate in Q_n = <x,y | [x,y]^n>
from a cyclic-product path printed by round24_quotients_search (C++).

Move language (all moves act on an ordered pair (u0,u1) of freely reduced words):
  ["INV", i]        u_i <- u_i^{-1}
  ["RMUL", i, e]    u_i <- u_i * u_{1-i}^e          (e = +1 or -1)
  ["CONJ", i, g]    u_i <- g^{-1} u_i g             (g any word)
  ["QSUB", i, w]    u_i <- w   provided u_i^{-1} w lies in the normal closure of R
INV, RMUL, CONJ are AC moves in F (hence in every quotient); QSUB is the identity
map of Q.  A certificate is valid for Q if its replay starts at the start pair and
ends exactly at (x, y).  QSUB steps produced here are single relator substitutions
(u_old^{-1} u_new is a conjugate of R^{+-1}); the verifier checks them with an
independent generic Dehn algorithm.

Usage:
  python3 round24_quotients_cert.py --n 3 --path path.txt --out cert.json
where path.txt is the output of the C++ search (HIT line followed by states).
"""
import argparse
import json
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
F_NEXT = {'x': 'y', 'y': 'X', 'X': 'Y', 'Y': 'x'}
G_NEXT = {a: INV[F_NEXT[a]] for a in 'xXyY'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def fr(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_split(w):
    """w freely reduced; return (c, core) with w = c core c^{-1}, core cyclically reduced."""
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]:
        i += 1
        j -= 1
    return w[:i], w[i:j]


def canon(w):
    best = None
    for v in (w, inv(w)):
        for i in range(len(v)):
            r = v[i:] + v[:i]
            if best is None or r < best:
                best = r
    return best


def pattern(start, nxt, length):
    out = [start]
    for _ in range(length - 1):
        out.append(nxt[out[-1]])
    return ''.join(out)


class Builder:
    def __init__(self, n, start):
        self.n = n
        self.u = [start[0], start[1]]
        self.moves = []

    # --- primitive moves (applied and logged) ---
    def INV(self, i):
        self.u[i] = inv(self.u[i])
        self.moves.append(["INV", i])

    def RMUL(self, i, e):
        o = self.u[1 - i] if e > 0 else inv(self.u[1 - i])
        self.u[i] = fr(self.u[i] + o)
        self.moves.append(["RMUL", i, e])

    def CONJ(self, i, g):
        if not g:
            return
        self.u[i] = fr(inv(g) + self.u[i] + g)
        self.moves.append(["CONJ", i, g])

    def QSUB(self, i, w):
        self.u[i] = w
        self.moves.append(["QSUB", i, w])

    def SWAP(self):
        # (a,b) -> (ab,b) -> (ab,a^-1) -> (aba^-1, a^-1) -> (b, a^-1) -> (b,a)
        a = self.u[0]
        self.RMUL(0, 1)
        self.RMUL(1, -1)
        self.RMUL(0, 1)
        self.CONJ(0, a)
        self.INV(1)

    # --- composite helpers ---
    def rotate_to(self, i, target):
        """u_i is cyclically reduced and equal (as cyclic word, maybe inverted) to target; make u_i == target."""
        w = self.u[i]
        if w == target:
            return
        L = len(w)
        for k in range(L):
            if w[k:] + w[:k] == target:
                self.CONJ(i, w[:k])
                return
        wi = inv(w)
        for k in range(L):
            if wi[k:] + wi[:k] == target:
                self.INV(i)
                self.CONJ(i, wi[:k])
                return
        raise ValueError('rotate_to: %s is not a rotation of %s or its inverse' % (target, w))

    def cyc_reduce(self, i):
        c, core = cyc_split(self.u[i])
        if c:
            self.CONJ(i, c)  # CONJ g: u <- g^-1 u g with g = c turns c core c^-1 into core
        assert self.u[i] == core, (self.u[i], core)

    def dehn(self, i):
        """cyclic Dehn reduction of u_i for [x,y]^n with explicit CONJ + QSUB steps."""
        n = self.n
        R = 4 * n
        while True:
            self.cyc_reduce(i)
            w = self.u[i]
            L = len(w)
            if L == 0:
                return
            acted = False
            for nxt in (F_NEXT, G_NEXT):
                ok = [w[(k + 1) % L] == nxt[w[k]] for k in range(L)]
                if all(ok):
                    if L % 4 == 0:
                        k = (L // 4) % n
                        # w = p^{L/4}, p a 4-letter rotation of [x,y]^{+-1}
                        m = L // 4
                        if k == 0 or 2 * k > n:
                            # replace p^m by p^{-(n-k)} (or by 1)
                            p = w[:4]
                            if k == 0:
                                new = ''
                            else:
                                new = inv(p * (n - k))
                            self.QSUB(i, fr(new))
                            acted = True
                            break
                    continue
                s = 0
                while ok[(s - 1) % L]:
                    s = (s - 1) % L
                w2 = w[s:] + w[:s]
                ok2 = ok[s:] + ok[:s]
                k = 0
                while k < L:
                    j = k
                    while j < L - 1 and ok2[j]:
                        j += 1
                    run = j - k + 1
                    if run > 2 * n:
                        seg = w2[k:j + 1]
                        if run >= R:
                            rep = seg[R:]
                        else:
                            rep = inv(pattern(nxt[seg[-1]], nxt, R - run))
                        if s:
                            self.CONJ(i, w[:s])   # rotate: u_i becomes w2
                        assert self.u[i] == w2, (self.u[i], w2)
                        self.QSUB(i, fr(w2[:k] + rep + w2[j + 1:]))
                        acted = True
                        break
                    k = j + 1
                if acted:
                    break
            if not acted:
                return


def dehn_cyclic_plain(w, n):
    b = Builder(n, (w, 'x'))
    b.u[0] = fr(w)
    b.dehn(0)
    return b.u[0]


def find_move(state, nstate, n):
    """state, nstate: canonical tuples (A,B).  Return (which, sgn, i, j) producing nstate."""
    A, B = state
    for which in (0, 1):
        P, Qw = (A, B) if which == 0 else (B, A)
        for sgn in (0, 1):
            q0 = inv(Qw) if sgn else Qw
            for i in range(len(P)):
                p = P[i:] + P[:i]
                for j in range(len(q0)):
                    q = q0[j:] + q0[:j]
                    new = dehn_cyclic_plain(p + q, n)
                    if not new:
                        continue
                    c = canon(new)
                    st = (c, Qw) if c <= Qw else (Qw, c)
                    if st == tuple(nstate):
                        return which, sgn, i, j
    raise ValueError('no move found from %s to %s' % (state, nstate))


# ---------------- primitive finish in F ----------------
WH = [('x', 'xy'), ('x', 'xY'), ('y', 'yx'), ('y', 'yX')]


def apply_auto(w, img):
    """img: dict letter->word for x and y."""
    out = []
    for c in w:
        if c in img:
            out.append(img[c])
        else:
            out.append(inv(img[INV[c]]))
    return fr(''.join(out))


def compose(f, g):
    """(f o g)(z) = f(g(z)); automorphisms as dicts on x,y."""
    return {z: apply_auto(g[z], f) for z in 'xy'}


def auto_inverse_whitehead(k):
    a, img = WH[k]
    # x->xy inverse x->xY etc.
    flip = {'xy': 'xY', 'xY': 'xy', 'yx': 'yX', 'yX': 'yx'}[img]
    return (a, flip)


def finish_primitive(b):
    """b.u = (p, v) with p primitive (index 0).  Append explicit AC moves in F to reach (x,y)."""
    p = b.u[0]
    # Track an automorphism beta (dict) with beta(p) = current word; start identity.
    ident = {'x': 'x', 'y': 'y'}
    beta = dict(ident)
    w = p
    steps = []  # sequence of automorphisms tau (dicts) applied: beta = tau_m o ... o tau_1
    while len(w) > 1:
        best = None
        # try Whitehead type-2 automorphisms (4 basic) composed with inner conjugations by letters
        cands = []
        for (a, im) in WH:
            cands.append({a: im, ('y' if a == 'x' else 'x'): ('y' if a == 'x' else 'x')})
        for g in 'xXyY':
            cands.append({'x': fr(g + 'x' + INV[g]), 'y': fr(g + 'y' + INV[g])})
        for t in cands:
            v = apply_auto(w, t)
            if len(v) < len(w) and (best is None or len(v) < len(best[0])):
                best = (v, t)
        if best is None:
            # try two-step combos (basic auto followed by inner)
            for (a, im) in WH:
                t1 = {a: im, ('y' if a == 'x' else 'x'): ('y' if a == 'x' else 'x')}
                v1 = apply_auto(w, t1)
                for g in 'xXyY':
                    t2 = {'x': fr(g + 'x' + INV[g]), 'y': fr(g + 'y' + INV[g])}
                    v = apply_auto(v1, t2)
                    if len(v) < len(w) and (best is None or len(v) < len(best[0])):
                        best = (v, compose(t2, t1))
        if best is None:
            raise ValueError('Whitehead reduction stuck at %s' % w)
        w, t = best
        steps.append(t)
        beta = compose(t, beta)
    # now beta(p) = w, a single letter; make it x via signed permutation pi
    letter = w
    pi = {'x': {'x': 'x', 'y': 'y'}, 'X': {'x': 'X', 'y': 'y'},
          'y': {'x': 'y', 'y': 'x'}, 'Y': {'x': 'Y', 'y': 'x'}}[letter]
    # pi maps x->letter; we need pi^{-1}(letter) = x.  pi is an involution up to sign; compute inverse explicitly
    def inverse_auto(t):
        # brute force inverse for signed permutations / simple autos: solve via known inverse rules
        for cand in [{'x': 'x', 'y': 'y'}, {'x': 'X', 'y': 'y'}, {'x': 'y', 'y': 'x'}, {'x': 'Y', 'y': 'x'},
                     {'x': 'y', 'y': 'X'}, {'x': 'x', 'y': 'Y'}, {'x': 'X', 'y': 'Y'}, {'x': 'Y', 'y': 'X'}]:
            if compose(cand, t) == {'x': 'x', 'y': 'y'}:
                return cand
        raise ValueError('no inverse')
    pinv = inverse_auto(pi)
    beta = compose(pinv, beta)
    steps.append(pinv)
    assert apply_auto(p, beta) == 'x', apply_auto(p, beta)
    # beta = steps[-1] o ... o steps[0]; alpha = beta^{-1} = steps[0]^{-1} o ... o steps[-1]^{-1}
    alpha = {'x': 'x', 'y': 'y'}
    for t in steps:
        alpha = compose(alpha, invert_general(t))
    assert compose(alpha, beta) == {'x': 'x', 'y': 'y'}, (compose(alpha, beta))
    assert alpha['x'] == p, (alpha['x'], p)
    v = b.u[1]
    W = apply_auto(v, beta)  # W = alpha^{-1}(v)
    # (a) delete x-letters of W, transported by alpha
    cur = W
    while True:
        pos = None
        for k, c in enumerate(cur):
            if c in 'xX':
                pos = k
                break
        if pos is None:
            break
        eps = 1 if cur[pos] == 'x' else -1
        B = cur[pos + 1:]
        aB = apply_auto(B, alpha)
        b.CONJ(0, aB)            # u0 = alpha(B)^-1 alpha(x) alpha(B)
        b.RMUL(1, -eps)          # u1 = alpha(A x^eps B) alpha(B^-1 x^-eps B) = alpha(A B)
        b.CONJ(0, inv(aB))       # u0 back to alpha(x)
        cur = fr(cur[:pos] + B)
        assert b.u[1] == apply_auto(cur, alpha), (b.u[1], cur)
        assert b.u[0] == p
    assert cur in ('y', 'Y'), cur
    if cur == 'Y':
        b.INV(1)
    assert b.u[0] == alpha['x'] and b.u[1] == alpha['y']
    # (c) Nielsen moves pair(alpha) -> pair(alpha o tau ...) -> identity, using beta = steps[-1] o ... o steps[0]
    # pair(gamma) -> N_tau -> pair(gamma o tau); we need alpha o beta = id, beta = s_last o ... o s_0
    # so apply N_{s_last}, ..., N_{s_0}.
    for t in reversed(steps):
        apply_N(b, t)
    assert b.u == ['x', 'y'], b.u


def invert_general(t):
    """Inverse of an automorphism of F2 given as dict; supports the forms produced in finish_primitive."""
    # Try: signed permutations
    perms = [{'x': 'x', 'y': 'y'}, {'x': 'X', 'y': 'y'}, {'x': 'y', 'y': 'x'}, {'x': 'Y', 'y': 'x'},
             {'x': 'y', 'y': 'X'}, {'x': 'x', 'y': 'Y'}, {'x': 'X', 'y': 'Y'}, {'x': 'Y', 'y': 'X'},
             {'x': 'X', 'y': 'y'}, {'x': 'y', 'y': 'Y'}, {'x': 'Y', 'y': 'y'}]
    ident = {'x': 'x', 'y': 'y'}
    cands = []
    for (a, im) in WH:
        other = 'y' if a == 'x' else 'x'
        cands.append({a: im, other: other})
    inners = [{'x': fr(g + 'x' + INV[g]), 'y': fr(g + 'y' + INV[g])} for g in 'xXyY']
    pool = perms + cands + inners
    for c in pool:
        if compose(c, t) == ident and compose(t, c) == ident:
            return c
    for c1 in cands:
        for c2 in inners:
            c = compose(c1, c2)
            if compose(c, t) == ident and compose(t, c) == ident:
                return c
            c = compose(c2, c1)
            if compose(c, t) == ident and compose(t, c) == ident:
                return c
    raise ValueError('cannot invert %s' % t)


def apply_N(b, t):
    """pair (u0,u1) -> (t(x)(u0,u1), t(y)(u0,u1)) using AC moves only.  t of the forms used above."""
    u0, u1 = b.u
    ident = {'x': 'x', 'y': 'y'}
    if t == ident:
        return
    # basic Whitehead
    if t == {'x': 'xy', 'y': 'y'}:
        b.RMUL(0, 1); return
    if t == {'x': 'xY', 'y': 'y'}:
        b.RMUL(0, -1); return
    if t == {'x': 'x', 'y': 'yx'}:
        b.RMUL(1, 1); return
    if t == {'x': 'x', 'y': 'yX'}:
        b.RMUL(1, -1); return
    # inner by letter g: z -> g z g^-1 ; evaluated: h = g(u0,u1); u_i -> h u_i h^-1 = CONJ with h^-1
    for g in 'xXyY':
        if t == {'x': fr(g + 'x' + INV[g]), 'y': fr(g + 'y' + INV[g])}:
            h = {'x': u0, 'X': inv(u0), 'y': u1, 'Y': inv(u1)}[g]
            b.CONJ(0, inv(h)); b.CONJ(1, inv(h)); return
    # signed permutations
    target = (apply_word(t['x'], u0, u1), apply_word(t['y'], u0, u1))
    if len(t['x']) == 1 and len(t['y']) == 1:
        if t['x'] in 'yY':
            b.SWAP()
        if b.u[0] != target[0]:
            b.INV(0)
        if b.u[1] != target[1]:
            b.INV(1)
        assert tuple(b.u) == target, (b.u, target)
        return
    # composite inner o basic: t = c o s  =>  N_t = N_s after N_c  (pair(g o c o s))
    for (a, im) in WH:
        other = 'y' if a == 'x' else 'x'
        s = {a: im, other: other}
        for g in 'xXyY':
            c = {'x': fr(g + 'x' + INV[g]), 'y': fr(g + 'y' + INV[g])}
            if compose(c, s) == t:
                apply_N(b, c)
                apply_N(b, s)
                return
    raise ValueError('apply_N: unsupported %s' % t)


def apply_word(w, u0, u1):
    m = {'x': u0, 'X': inv(u0), 'y': u1, 'Y': inv(u1)}
    return fr(''.join(m[c] for c in w))


def is_primitive(w):
    w = cyc_split(fr(w))[1]
    if not w:
        return False
    s = set(w)
    if ('x' in s and 'X' in s) or ('y' in s and 'Y' in s):
        return False
    autos = [{'x': 'xy', 'y': 'y'}, {'x': 'xY', 'y': 'y'}, {'x': 'x', 'y': 'yx'}, {'x': 'x', 'y': 'yX'}]
    improved = True
    while improved and len(w) > 1:
        improved = False
        for a in autos:
            v = cyc_split(apply_auto(w, a))[1]
            if len(v) < len(w):
                w = v
                improved = True
                break
    return len(w) == 1


def build(n, states, start):
    b = Builder(n, start)
    # bring start to canonical state[0]
    A0, B0 = states[0]
    # identify which start coordinate matches A0
    c0, c1 = canon(dehn_cyclic_plain(start[0], n)), canon(dehn_cyclic_plain(start[1], n))
    b.dehn(0)
    b.dehn(1)
    if (c0, c1) != (A0, B0):
        if (c1, c0) == (A0, B0):
            b.SWAP()
        else:
            raise ValueError('start does not match path')
    b.rotate_to(0, A0)
    b.rotate_to(1, B0)
    for k in range(len(states) - 1):
        st, nst = tuple(states[k]), tuple(states[k + 1])
        assert tuple(b.u) == st, (b.u, st)
        which, sgn, i, j = find_move(st, nst, n)
        P = b.u[which]
        other = 1 - which
        Qw = b.u[other]
        b.CONJ(which, P[:i])
        if sgn:
            b.INV(other)
        q0 = b.u[other]
        b.CONJ(other, q0[:j])
        b.RMUL(which, 1)
        b.dehn(which)
        newc = canon(b.u[which])
        b.rotate_to(which, newc)
        # restore the other coordinate to its canonical form
        b.rotate_to(other, Qw)
        # order
        if tuple(b.u) != nst:
            b.SWAP()
            b.rotate_to(0, nst[0])
            b.rotate_to(1, nst[1])
        assert tuple(b.u) == nst, (b.u, nst)
    # finish: make primitive coordinate index 0
    if is_primitive(b.u[0]):
        pass
    elif is_primitive(b.u[1]):
        b.SWAP()
    else:
        raise ValueError('final state has no primitive coordinate')
    finish_primitive(b)
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, required=True)
    ap.add_argument('--path', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--start', nargs=2, default=['xxxYYYY', 'xyxYXY'])
    ap.add_argument('--name', default='AK(3)')
    a = ap.parse_args()
    lines = [l.split() for l in open(a.path) if l.strip() and not l.startswith(('HIT', 'NOHIT', 'depth'))]
    states = [tuple(l) for l in lines if len(l) == 2]
    b = build(a.n, states, tuple(a.start))
    cert = {
        'format': 'round24-quotient-ac-v1',
        'group': '<x,y | [x,y]^%d>' % a.n,
        'relators': [('xyXY' * a.n)],
        'name': a.name,
        'start': list(a.start),
        'target': ['x', 'y'],
        'conventions': 'INV i: u_i<-u_i^-1; RMUL i e: u_i<-u_i u_{1-i}^e; CONJ i g: u_i<-g^-1 u_i g; '
                       'QSUB i w: u_i<-w with u_i^-1 w in the normal closure of the relators (identity in Q)',
        'cyclic_path': [list(s) for s in states],
        'moves': b.moves,
        'counts': {op: sum(1 for m in b.moves if m[0] == op) for op in ('INV', 'RMUL', 'CONJ', 'QSUB')},
    }
    json.dump(cert, open(a.out, 'w'), indent=0)
    print('moves', len(b.moves), cert['counts'])


if __name__ == '__main__':
    main()
