#!/usr/bin/env python3
"""Round 28, track `finiteness`: free-product toolkit for Z/P * Z/Q, written from scratch for this round
(no code imported from Rounds 26/27, so that it can serve as an independent second implementation).

Elements are reduced syllable lists [(f, e)] with f in {0 (x), 1 (y)} and 1 <= e < order[f].
"""
import math


class FP:
    def __init__(self, P, Q):
        self.P, self.Q = P, Q
        self.order = (P, Q)

    # --- basic operations -------------------------------------------------------------------------
    def _push(self, st, f, e):
        o = self.order[f]
        e %= o
        if e == 0:
            return
        if st and st[-1][0] == f:
            ne = (st[-1][1] + e) % o
            st.pop()
            if ne:
                st.append((f, ne))
        else:
            st.append((f, e))

    def mul(self, *ws):
        st = []
        for w in ws:
            for f, e in w:
                self._push(st, f, e)
        return st

    def inv(self, w):
        return [(f, (-e) % self.order[f]) for f, e in reversed(w)]

    def pw(self, w, k):
        if k < 0:
            w, k = self.inv(w), -k
        st = []
        for _ in range(k):
            for f, e in w:
                self._push(st, f, e)
        return st

    def word(self, s):
        """'xXyY' string -> reduced element."""
        st = []
        for c in s:
            if c == 'x':
                self._push(st, 0, 1)
            elif c == 'X':
                self._push(st, 0, -1)
            elif c == 'y':
                self._push(st, 1, 1)
            elif c == 'Y':
                self._push(st, 1, -1)
            else:
                raise ValueError(c)
        return st

    def cyc(self, w):
        """Return (kappa, core) with w = kappa * core * kappa^-1 and core cyclically reduced."""
        w = list(w)
        kappa = []
        while len(w) >= 2 and w[0][0] == w[-1][0]:
            f = w[0][0]
            o = self.order[f]
            s = (w[0][1] + w[-1][1]) % o
            kappa.append(w[0])
            if s == 0:
                w = w[1:-1]
            else:
                # w = a m b = a (m b a) a^-1 ; m b a has m[0] of the other factor, so it is cyclically reduced
                w = w[1:-1] + [(f, s)]
                break
        return kappa, w

    def tlen(self, w):
        """Bass-Serre translation length = cyclically reduced syllable length if >= 2, else 0."""
        _, c = self.cyc(w)
        return len(c) if len(c) >= 2 else 0

    def necklace(self, core):
        """Canonical form of a cyclic word up to rotation, inversion and iota (x->X, y->Y)."""
        o = self.order
        variants = [core,
                    [(f, (-e) % o[f]) for f, e in reversed(core)],   # inverse
                    [(f, (-e) % o[f]) for f, e in core],             # iota
                    list(reversed(core))]                            # iota o inverse
        best = None
        for v in variants:
            n = len(v)
            for i in range(max(n, 1)):
                r = tuple(v[i:] + v[:i])
                if best is None or r < best:
                    best = r
        return best


# --- Christoffel words and Farey parents (independent of R27's Stern-Brocot code) ---------------------
def christoffel(a, b):
    """Lower Christoffel word with a x's and b y's (gcd(a,b)=1, a,b>=0): letter i (1..a+b) is y iff
    floor(i*b/(a+b)) > floor((i-1)*b/(a+b))."""
    n = a + b
    if (a, b) == (1, 0):
        return 'x'
    if (a, b) == (0, 1):
        return 'y'
    return ''.join('y' if (i * b) // n > ((i - 1) * b) // n else 'x' for i in range(1, n + 1))


def left_parent(a, b):
    """The Farey parent (c, d) of (a, b) of lower slope d/c, with a*d - b*c = -1 ... normalised so that
    christoffel(a,b) == christoffel(c,d) + christoffel(a-c, b-d)."""
    if (a, b) in ((1, 0), (0, 1)):
        raise ValueError
    # solve b*c - a*d = 1 with 0 <= c <= a, 0 <= d <= b  (det((c,d),(a,b)) = c*b - d*a = 1)
    for c in range(0, a + 1):
        if (b * c - 1) % a == 0 if a else False:
            d = (b * c - 1) // a
            if 0 <= d <= b:
                return (c, d)
    if a == 0:
        raise ValueError
    raise RuntimeError('no parent')


def basis_for_slope(u1, u2):
    """Words (p, q) in F with ab(p) = (u1, u2) (u1 >= 0) and (p, q) a basis: p = Christoffel word, q =
    Christoffel word of the left Farey parent; fourth quadrant via y -> Y."""
    a, b = abs(u1), abs(u2)
    if (a, b) == (1, 0):
        p, q = 'x', 'y'
    elif (a, b) == (0, 1):
        p, q = 'y', 'X'   # (y, X) is a basis
    else:
        c, d = left_parent(a, b)
        p, q = christoffel(a, b), christoffel(c, d)
        assert p == q + christoffel(a - c, b - d), (a, b)
    if u2 < 0:
        tr = str.maketrans('yY', 'Yy')
        p, q = p.translate(tr), q.translate(tr)
    return p, q


def ab(s):
    return (s.count('x') - s.count('X'), s.count('y') - s.count('Y'))
