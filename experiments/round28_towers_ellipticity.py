#!/usr/bin/env python3
"""Round 28 (towers).  Usage: python3 -B experiments/round28_towers_ellipticity.py [--depth D] [--maxlen L] [--coords "k,j,p,q;..."] WORD ...
Ellipticity test for generalized Baumslag-type coordinates of AK(3):
   s = c^-1 x^p c x^-q,  c = y^k x^j y^-k   (coprime p < q, q = p + 1),
so that with x_i = y^-i x y^i the cokernel G = <x,y | s> satisfies x_{i-k}^-j x_i^p x_{i-k}^j = x_i^q.

k = 1:  G = HNN(V, y),  V = <x0, x1 | x0^-j x1^p x0^j = x1^q> = BS(p,q)<a = x1, w = x0^j> *_{w = x0^j} <x0>,
        y^-1 x0 y = x1 (associated subgroups <x0>, <x1> of V).
k = 2:  ker(y-exponent) = E * O, each factor isomorphic to ker(G_1 -> Z) (G_1 = the k = 1 group with
        the same j, p, q) via x_{2n+e} -> y^-n x y^n.

A word R (y-exponent 0) is called ELLIPTIC if it is conjugate in G to a nontrivial element h of V such
that one of: (i) h ~ x0^e (e != 0); (ii) h in BS(p,q) with nonzero w-exponent; (iii) h ~ a^e (e != 0)
in BS(p,q).  Then finite order of R in a quotient M of G forces x to have finite order in M
(modulus lemma for (ii)), hence x = 1 by Lemma B'' (c is conjugate to x^j), M is cyclic and TH05
applies.  Every step of the test is an equality or a conjugation in G (no injectivity used).
"""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('bg', __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'round27_cokernel_bg.py'))
BG = importlib.util.module_from_spec(spec); spec.loader.exec_module(BG)

# ---------------------------------------------------------------- BS(p,q) = <a,t | t^-1 a^p t = a^q>
class BS:
    def __init__(self, p, q):
        self.p, self.q = p, q
    def nf(self, word):
        """word: list of ('a', e) / ('t', +-1). Returns (e0, tail) with tail = [(eps, r)], Britton
        normal form with coset representatives (r in [0,p) after t^-1, [0,q) after t)."""
        p, q = self.p, self.q
        e0, tail = 0, []
        for kind, v in reversed(word):
            if kind == 'a':
                e0 += v
                continue
            if v == -1:
                m, r = divmod(e0, p)
                if r == 0 and tail and tail[0][0] == 1:
                    e0 = q * m + tail[0][1]; tail = tail[1:]
                else:
                    tail = [(-1, r)] + tail; e0 = q * m
            else:
                m, r = divmod(e0, q)
                if r == 0 and tail and tail[0][0] == -1:
                    e0 = p * m + tail[0][1]; tail = tail[1:]
                else:
                    tail = [(1, r)] + tail; e0 = p * m
        return (e0, tuple(tail))
    def word_of(self, nf):
        e0, tail = nf
        w = [('a', e0)] if e0 else []
        for eps, r in tail:
            w.append(('t', eps))
            if r: w.append(('a', r))
        return w
    def texp(self, nf):
        return sum(e for e, _ in nf[1])
    def is_one(self, nf):
        return nf[0] == 0 and not nf[1]
    def in_a(self, nf):
        return None if nf[1] else nf[0]
    def in_t(self, nf):
        e0, tail = nf
        if e0 != 0 or any(r for _, r in tail): return None
        if tail and any(eps != tail[0][0] for eps, _ in tail): return None
        return sum(eps for eps, _ in tail)
    def conj_into_a(self, nf):
        """Cyclic Britton reduction; returns e if nf is conjugate to a^e, else None."""
        p, q = self.p, self.q
        w = self.word_of(nf)
        # cyclic list of (eps, exponent of a following it), with leading a merged at the end
        if not any(k == 't' for k, _ in w):
            return sum(v for _, v in w)
        # rotate so that it starts with a t
        i = next(n for n, (k, _) in enumerate(w) if k == 't')
        w = w[i:] + w[:i]
        seq = []
        for k, v in w:
            if k == 't': seq.append([v, 0])
            else: seq[-1][1] += v
        changed = True
        while changed and seq:
            changed = False
            n = len(seq)
            for i in range(n):
                j = (i + 1) % n
                if n < 2: break
                e1, e2 = seq[i][0], seq[j][0]
                g = seq[i][1]          # exponent between t^e1 and t^e2
                if e1 == -1 and e2 == 1 and g % p == 0:
                    h = q * (g // p)
                elif e1 == 1 and e2 == -1 and g % q == 0:
                    h = p * (g // q)
                else:
                    continue
                if n == 2:
                    return h + seq[j][1]
                # merge: t^e1 a^g t^e2 a^g2  ->  a^h a^g2 appended to previous
                prev = (i - 1) % n
                seq[prev][1] += h + seq[j][1]
                seq = [seq[t] for t in range(n) if t not in (i, j)]
                changed = True
                break
        return None if seq else 0

# ---------------------------------------------------------------- V = BS(p,q)<a=x1, w=x0^j> *_{w = x0^j} <x0>
class Vgrp:
    def __init__(self, p, q, j):
        self.B = BS(p, q); self.j = j
    def _amal(self, k, v):
        """n with element = w^n = x0^(j n), or None."""
        if k == 'B':
            return self.B.in_t(v)
        return v // self.j if v % self.j == 0 else None
    def _from_amal(self, k, n):
        if k == 'B':
            return self.B.nf([('t', 1 if n > 0 else -1)] * abs(n))
        return self.j * n
    def _push(self, out, k, v):
        B = self.B
        if k == 'B' and isinstance(v, list):
            v = B.nf(v)
        if (k == 'B' and B.is_one(v)) or (k == 'Z' and v == 0):
            return
        if out:
            k0, v0 = out[-1]
            if k0 != k:
                n = self._amal(k, v)
                if n is not None:
                    k, v = k0, self._from_amal(k0, n)
                else:
                    n0 = self._amal(k0, v0)
                    if n0 is not None:
                        out[-1] = (k, self._from_amal(k, n0))
            if out[-1][0] == k:
                k0, v0 = out.pop()
                comb = B.nf(B.word_of(v0) + B.word_of(v)) if k == 'B' else v0 + v
                self._push(out, k, comb)
                return
        out.append((k, v))
    def reduce(self, syl):
        out = []
        for k, v in syl:
            self._push(out, k, v)
        return out
    def mul(self, g, h):
        return self.reduce(list(g) + list(h))
    def is_one(self, g): return not g
    def in_x0(self, g):
        if not g: return 0
        if len(g) == 1:
            k, v = g[0]
            if k == 'Z': return v
            n = self.B.in_t(v)
            if n is not None: return self.j * n
        return None
    def in_x1(self, g):
        if not g: return 0
        if len(g) == 1 and g[0][0] == 'B':
            return self.B.in_a(g[0][1])
        return None
    def x0pow(self, e): return self.reduce([('Z', e)])
    def x1pow(self, e): return self.reduce([('B', [('a', e)])])
    def torsion_kind(self, g):
        """g: element of V (up to conjugacy). Returns a reason string if finite order of g forces x
        to have finite order, else None."""
        B, j = self.B, self.j
        # cyclic amalgam reduction (conjugation by the last syllable)
        syl = self.reduce(list(g))
        guard = 0
        while len(syl) >= 2 and (syl[0][0] == syl[-1][0]) and guard < 1000:
            syl = self.reduce([syl[-1]] + syl[:-1]); guard += 1
        if not syl: return None
        if len(syl) >= 2:
            return None                      # hyperbolic in V's tree
        k, v = syl[0]
        if k == 'Z':
            return 'x0^%d' % v if v else None
        n = B.texp(v)
        if n != 0:
            return 'BS element with w-exponent %d (modulus lemma)' % n
        e = B.conj_into_a(v)
        if e:
            return 'conjugate to a^%d in BS(%d,%d)' % (e, B.p, B.q)
        return None

# ---------------------------------------------------------------- G_1 = HNN(V, y): y^-1 x0 y = x1
class G1:
    def __init__(self, p, q, j):
        self.V = Vgrp(p, q, j)
    def syllables(self, w):
        """cyclically reduced word in x,y -> cyclic list of (V-element, eps) (V-element before y^eps);
        with x the generator x0 of V."""
        w = BG.cyc(w)
        if not any(c in 'yY' for c in w):
            e = w.count('x') - w.count('X')
            return None, self.V.x0pow(e)
        k = max(i for i, c in enumerate(w) if c in 'yY')
        w = w[k + 1:] + w[:k + 1]
        seq, cur = [], []
        for c in w:
            if c in 'xX':
                cur.append(('Z', 1 if c == 'x' else -1))
            else:
                seq.append((self.V.reduce(cur), 1 if c == 'y' else -1)); cur = []
        assert not cur
        return seq, None
    def cyclic_reduce(self, seq):
        V = self.V
        changed = True
        while changed and seq:
            changed = False
            n = len(seq)
            for i in range(n):
                jn = (i + 1) % n
                e1, e2 = seq[i][1], seq[jn][1]
                g = seq[jn][0]                      # element between y^e1 and y^e2
                if n >= 2 and e1 == -1 and e2 == 1:
                    e = V.in_x0(g)
                    if e is None: continue
                    h = V.x1pow(e)                  # y^-1 x0^e y = x1^e
                elif n >= 2 and e1 == 1 and e2 == -1:
                    e = V.in_x1(g)
                    if e is None: continue
                    h = V.x0pow(e)                  # y x1^e y^-1 = x0^e
                else:
                    continue
                if n == 2:
                    return [], V.mul(h, seq[i][0])
                k = (jn + 1) % n
                new_g = V.mul(V.mul(seq[i][0], h), seq[k][0])
                order = [t for t in range(n) if t not in (i, jn)]
                seq = [(new_g, seq[k][1]) if t == k else seq[t] for t in order]
                changed = True
                break
        return seq, None
    def classify(self, w):
        seq, g = self.syllables(w)
        if seq is not None:
            seq, g = self.cyclic_reduce(seq)
            if seq:
                return 'hyperbolic', len(seq)
        if not g:
            return 'trivial', None
        r = self.V.torsion_kind(g)
        return ('elliptic', r) if r else ('vertex-hyperbolic', None)
    def is_trivial(self, w):
        """word problem (non-cyclic): reduce the linear word."""
        return self.classify_linear(w)
    def classify_linear(self, w):
        # trivial iff conjugate to trivial: use cyclic reduction (conjugation preserves triviality)
        return self.classify(w)[0] == 'trivial'

# ---------------------------------------------------------------- k = 2: E * O test
def indexed(w):
    e = 0; out = []
    for ch in w:
        if ch == 'y': e += 1
        elif ch == 'Y': e -= 1
        else: out.append((-e, 1 if ch == 'x' else -1))
    assert e == 0
    return out

def run_word(run, k):
    """letters (index, sign) of one residue class mod k -> word in G_1 (x_{k n + r} -> y^-n x y^n)."""
    out = []
    for i, sgn in run:
        n = (i - (i % k)) // k
        core = 'x' if sgn > 0 else 'X'
        out.append(('Y' * n + core + 'y' * n) if n >= 0 else ('y' * (-n) + core + 'Y' * (-n)))
    return BG.fr(''.join(out))

def classify_k(G, w, k):
    """G: G1 instance (same j,p,q). k = 1: direct. k >= 2: free product of |k| chains."""
    if k == 1:
        return G.classify(w)
    w = BG.cyc(w)
    ix = indexed(w)
    if not ix:
        return 'trivial', None
    syl = []
    for i, sgn in ix:
        r = i % k
        if syl and syl[-1][0] == r: syl[-1][1].append((i, sgn))
        else: syl.append((r, [(i, sgn)]))
    changed = True
    while changed:
        changed = False
        new = []
        for r, run in syl:
            if G.classify(run_word(run, k))[0] == 'trivial':
                changed = True; continue
            if new and new[-1][0] == r:
                new[-1] = (r, new[-1][1] + run); changed = True
            else:
                new.append((r, run))
        if len(new) >= 2 and new[0][0] == new[-1][0]:
            new = [(new[0][0], new[-1][1] + new[0][1])] + new[1:-1]; changed = True
        syl = new
    if not syl:
        return 'trivial', None
    if len(syl) > 1:
        return 'hyperbolic', len(syl)
    return G.classify(run_word(syl[0][1], k))

def coord_word(k, j, p, q):
    c = BG.fr(('y' * k if k > 0 else 'Y' * (-k)) + ('x' * j if j > 0 else 'X' * (-j)) + ('Y' * k if k > 0 else 'y' * (-k)))
    return BG.cyc(BG.inv(c) + 'x' * p + c + 'X' * q)

def selftest():
    B = BS(1, 2)
    # t^-1 a t = a^2
    assert B.nf([('t', -1), ('a', 1), ('t', 1)]) == B.nf([('a', 2)])
    B34 = BS(3, 4)
    assert B34.nf([('t', -1), ('a', 3), ('t', 1), ('a', -4)]) == (0, ())
    assert B34.nf([('t', -1), ('a', 1), ('t', 1)]) != B34.nf([('a', 1)])
    assert B34.conj_into_a(B34.nf([('t', -1), ('a', 6), ('t', 1)])) == 8
    # the coordinate is trivial in its own group, and its conjugates
    for (k, j, p, q) in [(1, -1, 1, 2), (1, -2, 2, 3), (1, -1, 3, 4), (2, -1, 1, 2), (2, -1, 3, 4), (1, -3, 3, 4)]:
        G = G1(p, q, j)
        s = coord_word(k, j, p, q)
        assert classify_k(G, s, k)[0] == 'trivial', (k, j, p, q, s, classify_k(G, s, k))
        assert classify_k(G, BG.fr('xy' + s + 'YX'), k)[0] == 'trivial'
        assert classify_k(G, BG.fr('yx' + s + 'XY' + 'x'), k)[0] != 'trivial'
    # BG calibration: [x,[x,y]] elliptic (Round 27), y hyperbolic
    G = G1(1, 2, -1)
    print('BG coordinate', coord_word(1, -1, 1, 2))
    print('selftest ok')

AUTS = BG.AUTS
def search(R, test, depth, maxlen):
    start = BG.canon(R)
    seen = {start: []}; frontier = [start]; counts = {}
    for d in range(depth + 1):
        for w in frontier:
            kind, info = test(w)
            counts[kind] = counts.get(kind, 0) + 1
            if kind == 'elliptic':
                return (w, info, seen[w]), len(seen), counts
        if d == depth: break
        nf = []
        for w in frontier:
            for name, img in AUTS.items():
                u = BG.canon(BG.apply_aut(img, w))
                if len(u) > maxlen or u in seen: continue
                seen[u] = seen[w] + [name]; nf.append(u)
        frontier = nf
    return None, len(seen), counts

COORDS = [(1, -1, 1, 2), (1, -2, 1, 2), (1, -3, 1, 2), (2, -1, 1, 2), (2, -2, 1, 2), (2, -3, 1, 2),
          (1, -2, 2, 3), (2, -1, 2, 3), (2, -2, 2, 3),
          (1, -1, 3, 4), (1, -2, 3, 4), (1, -3, 3, 4), (2, -1, 3, 4)]

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--depth', type=int, default=4)
    ap.add_argument('--maxlen', type=int, default=44)
    ap.add_argument('--coords', default='all')
    ap.add_argument('words', nargs='*')
    a = ap.parse_args()
    selftest()
    coords = COORDS if a.coords == 'all' else [tuple(map(int, c.split(','))) for c in a.coords.split(';')]
    for (k, j, p, q) in coords:
        G = G1(p, q, j)
        s = coord_word(k, j, p, q)
        print('== coordinate k=%d j=%d (p,q)=(%d,%d): s = %s (canon %s)' % (k, j, p, q, s, BG.canon(s)))
        for R in a.words:
            hit, n, counts = search(R, lambda w: classify_k(G, w, k), a.depth, a.maxlen)
            if hit:
                w, info, path = hit
                print('   %-24s ELLIPTIC image %s via %s: %s (%d images)' % (R, w, '.'.join(path) or 'id', info, n))
            else:
                print('   %-24s none (%d images, depth %d; %s)' % (R, n, a.depth, counts))
        sys.stdout.flush()

if __name__ == '__main__':
    main()
