#!/usr/bin/env python3
r"""Round 41, track kfree: shape 7 decided for every K by Bass-Serre theory (Collins + Britton), no SL(2).

Shape 7: G_K = <x, y | W>, W = x^K (y^-2 x^-1 y^2) x^(1-K) (y^-2 x^-1 y^2)  (tokens zTTXttZxTTXtt).
Structure (proved in research/round-41-kfree.md section 2):
  * W is a word in x and w = y^2, so G_K = G' *_{w = y^2} <y>  (amalgam over C = <w> = <y^2>);
  * G' = <x, w | W(x, w)> is the HNN extension of H = <c, b | c^K b^-1 c^(1-K) b^-1> (c = x, b = w^-1 x w) with stable
    letter w, w^-1 c w = b;
  * H = <s, c | s^2 = c^(2K-1)> (s = b c^(K-1)) is the torus-knot group T(2, 2K-1); its centre is <z0>, z0 = c^(2K-1),
    and H -> (Z/2 * Z/(2K-1)) x Z  (s -> sigma, c -> gamma; abelianisation s -> 2K-1, c -> 2, b -> 1) is injective.
Every root of a shape-7 question is, cyclically, g y^e with g in H, e = +-1 (one odd y-syllable).  For g1, h1 in H \ 1:
  g1 y^e ~ h1 y^e in G_K  <=>  h1 = w^k g1 w^-k in G' for some k (Collins, length 2)
                          <=>  h1 = g1, or (g1 = b^j and h1 = c^j), or (g1 = c^j and h1 = b^j)   (Britton; <b> ^ <c> = 1).
This script evaluates these conditions (i) at every K in [2, KMAX] with exact integers, and (ii) symbolically for
generic K (gamma-exponents a + bK are represented by r = a + b/2, since K = 1/2 mod 2K-1), recording every zero test
2r and every linear equation in K, so that all K above the exceptional bound give the generic answer.
Usage: python3 experiments/round41_kfree_s7bs.py QUESTIONS.json [--kmax 80] [--q 76,85]
"""
import sys, json
from fractions import Fraction as Fr

# ---------------------------------------------------------------- parsing
def syllables(tok):
    """cyclic token word -> list of ('x', (a, b)) [x^(a+bK)] and ('y', n), merged cyclically"""
    seq = []
    for ch in tok:
        if ch in 'xXzZ':
            v = {'x': (1, 0), 'X': (-1, 0), 'z': (0, 1), 'Z': (0, -1)}[ch]
            if seq and seq[-1][0] == 'x':
                a, b = seq[-1][1]; seq[-1] = ('x', (a + v[0], b + v[1]))
            else:
                seq.append(('x', v))
        else:
            v = 1 if ch == 't' else -1
            if seq and seq[-1][0] == 'y':
                seq[-1] = ('y', seq[-1][1] + v)
            else:
                seq.append(('y', v))
    seq = [s for s in seq if s[1] not in ((0, 0), 0)]
    # cyclic merge
    while len(seq) > 1 and seq[0][0] == seq[-1][0]:
        if seq[0][0] == 'x':
            seq[0] = ('x', (seq[0][1][0] + seq[-1][1][0], seq[0][1][1] + seq[-1][1][1]))
        else:
            seq[0] = ('y', seq[0][1] + seq[-1][1])
        seq.pop()
    return seq


def to_H(tok):
    """cyclic word -> (hword, eps) with word ~ g y^eps, g in H given as list of ('c', (a,b)) / ('b', +-1)."""
    seq = syllables(tok)
    odd = [i for i, s in enumerate(seq) if s[0] == 'y' and s[1] % 2]
    if len(odd) != 1:
        raise ValueError('not exactly one odd y-syllable: %s' % tok)
    i = odd[0]
    seq = seq[i + 1:] + seq[:i + 1]          # odd syllable last
    o = seq[-1][1]
    eps = 1 if o > 0 else -1
    m = (o - eps) // 2
    g = [('c', s[1]) if s[0] == 'x' else ('w', s[1] // 2) for s in seq[:-1]]
    if m:
        g.append(('w', m))
    # pinch reduction: w^-1 c^j w -> b^j ; w b^j w^-1 -> c^j (syntactic, single syllables)
    changed = True
    while changed:
        changed = False
        # expand w^n into unit letters
        g2 = []
        for t in g:
            if t[0] == 'w' and abs(t[1]) > 1:
                g2 += [('w', 1 if t[1] > 0 else -1)] * abs(t[1])
            elif t[0] == 'w' and t[1] == 0:
                continue
            else:
                g2.append(t)
        g = g2
        for k in range(len(g) - 2):
            A, M, B = g[k], g[k + 1], g[k + 2]
            if A == ('w', -1) and B == ('w', 1) and M[0] == 'c':
                if M[1][1] != 0:
                    raise ValueError('K-dependent pinch')
                g = g[:k] + [('b', M[1][0])] + g[k + 3:]; changed = True; break
            if A == ('w', 1) and B == ('w', -1) and M[0] == 'b':
                g = g[:k] + [('c', (M[1], 0))] + g[k + 3:]; changed = True; break
            if A == ('w', 1) and B == ('w', -1) and M[0] == 'c' and M[1] == (0, 0):
                g = g[:k] + g[k + 3:]; changed = True; break
        # merge adjacent w's
        g3 = []
        for t in g:
            if g3 and t[0] == 'w' and g3[-1][0] == 'w':
                n = g3[-1][1] + t[1]; g3.pop()
                if n: g3.append(('w', n))
            else:
                g3.append(t)
        g = g3
    if any(t[0] == 'w' for t in g):
        raise ValueError('prefix not reduced into H: %s -> %s' % (tok, g))
    return g, eps


def h_inv(g):
    out = []
    for t in reversed(g):
        if t[0] == 'c':
            out.append(('c', (-t[1][0], -t[1][1])))
        else:  # ('b', (a, b)) means b^(a + bK); only constants occur
            v = t[1]
            if isinstance(v, tuple):
                out.append(('b', (-v[0], -v[1])))
            else:
                out.append(('b', -v))
    return out


# ---------------------------------------------------------------- free product Z/2 * Z/(2K-1)
class FP:
    """normal forms in <sigma> * <gamma>; mode 'num' (fixed K) or 'sym' (generic K)."""
    def __init__(self, K=None):
        self.K = K
        self.tests = set()      # |2r| of nonzero zero-tests (sym mode)

    def gexp(self, lin):
        a, b = lin
        if self.K is not None:
            return (a + b * self.K) % (2 * self.K - 1)
        return Fr(a) + Fr(b, 2)

    def iszero(self, e):
        if self.K is not None:
            return e % (2 * self.K - 1) == 0
        if e != 0:
            self.tests.add(abs(2 * e))
        return e == 0

    def norm(self, e):
        return e % (2 * self.K - 1) if self.K is not None else e

    def mul(self, u, v):
        out = list(u)
        for t in v:
            if t == 's':
                if out and out[-1] == 's':
                    out.pop()
                else:
                    out.append('s')
            else:
                e = t[1]
                if out and out[-1] != 's':
                    e = self.norm(out[-1][1] + e); out.pop()
                if not self.iszero(e):
                    out.append(('g', self.norm(e)))
                else:
                    # removal may make two sigmas adjacent
                    if out and out[-1] == 's' and False:
                        pass
                # after removing a gamma, sigma.sigma may have become adjacent
                while len(out) >= 2 and out[-1] == 's' and out[-2] == 's':
                    out.pop(); out.pop()
        return out

    def image(self, g):
        """H word -> normal form. c^e -> gamma^e ; b -> sigma gamma^(1-K) ; b^-1 -> gamma^(K-1) sigma"""
        out = []
        for t in g:
            if t[0] == 'c':
                out = self.mul(out, [('g', self.gexp(t[1]))])
            else:
                n = t[1] if not isinstance(t[1], tuple) else None
                if n is None:
                    raise ValueError('symbolic b power')
                piece = [('s'), ('g', self.gexp((1, -1)))] if n > 0 else [('g', self.gexp((-1, 1))), 's']
                for _ in range(abs(n)):
                    out = self.mul(out, piece)
        return out

    def eq(self, u, v):
        if len(u) != len(v):
            return False
        for p, q in zip(u, v):
            if p == 's' or q == 's':
                if p != q:
                    return False
            elif not self.iszero(p[1] - q[1]):
                return False
        return True


def ab(g):
    """abelianisation of an H word as a linear form (a, b) = a + bK ; c -> 2, b -> 1"""
    a = b = 0
    for t in g:
        if t[0] == 'c':
            a += 2 * t[1][0]; b += 2 * t[1][1]
        else:
            a += t[1]
    return (a, b)


# ---------------------------------------------------------------- the decision
def decide_num(g1, h1, K):
    F = FP(K)
    ev = lambda lf: lf[0] + lf[1] * K
    I1, I2 = F.image(g1), F.image(h1)
    a1, a2 = ev(ab(g1)), ev(ab(h1))
    if (not I1 and a1 == 0) or (not I2 and a2 == 0):
        return 'TRIVIAL'
    if F.eq(I1, I2) and a1 == a2:
        return 'CONJ(k=0)'
    # g1 = b^j, h1 = c^j
    for (p, q, pa, qa, tag) in ((I1, I2, a1, a2, 'k=+1'), (I2, I1, a2, a1, 'k=-1')):
        j = pa                     # p = b^j forces ab = j
        if qa == 2 * j and j != 0:
            bj = F.image([('b', j)])
            cj = F.image([('c', (j, 0))])
            if F.eq(p, bj) and F.eq(q, cj):
                return 'CONJ(%s)' % tag
    return 'SEP'


def decide_sym(g1, h1):
    """generic K: returns (verdict, exceptional K set)"""
    F = FP(None)
    exc = set()
    I1, I2 = F.image(g1), F.image(h1)
    A1, A2 = ab(g1), ab(h1)
    def lin_root(lf):        # integer roots K >= 2 of a + bK = 0, lf != 0
        a, b = lf
        if b != 0 and (-a) % b == 0 and -a // b >= 2:
            exc.add(-a // b)
    verdict = None
    if not I1 or not I2:
        verdict = 'TRIVIAL?'
    d = (A1[0] - A2[0], A1[1] - A2[1])
    if F.eq(I1, I2) and d == (0, 0):
        verdict = verdict or 'CONJ(k=0)'
    elif d != (0, 0):
        lin_root(d)
    for (p, q, pa, qa) in ((I1, I2, A1, A2), (I2, I1, A2, A1)):
        # need qa = 2 pa
        dd = (qa[0] - 2 * pa[0], qa[1] - 2 * pa[1])
        if dd != (0, 0):
            lin_root(dd)
            continue
        if pa[1] != 0:
            # j grows with K: |b^j| = 2|j| syllables vs fixed length of p
            L = len(p)
            for s in (1, -1):
                # 2*s*(a + bK) = L
                num, den = L - 2 * s * pa[0], 2 * s * pa[1]
                if num % den == 0 and num // den >= 2:
                    exc.add(num // den)
            continue
        j = pa[0]
        if j == 0:
            continue
        if F.eq(p, F.image([('b', j)])) and F.eq(q, F.image([('c', (j, 0))])):
            verdict = verdict or 'CONJ(k=+-1)'
    # gamma zero tests: (2K-1) | 2r
    for t in F.tests:
        t = int(t)
        for d2 in range(1, t + 1):
            if t % d2 == 0 and d2 % 2 == 1 and (d2 + 1) // 2 >= 2:
                exc.add((d2 + 1) // 2)
    return (verdict or 'SEP'), exc


def question(q, kmax):
    gu, eu = to_H(q['u'])
    gv, ev = to_H(q['v'])
    if eu == ev:
        h1, mode = gv, 'u~v'
    else:
        h1, mode = h_inv(gv), 'u~v^-1'
    gen, exc = decide_sym(gu, h1)
    nums = {K: decide_num(gu, h1, K) for K in range(2, kmax + 1)}
    return gu, eu, gv, ev, mode, gen, exc, nums


def fmtH(g):
    out = []
    for t in g:
        if t[0] == 'c':
            a, b = t[1]
            e = ('%+d' % a if a else '') + ('%+dK' % b if b else '')
            out.append('c^(%s)' % (e.lstrip('+') or '0'))
        else:
            out.append('b^(%d)' % t[1])
    return ' '.join(out)


def main():
    qs = json.load(open(sys.argv[1]))
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 80
    sel = None
    if '--q' in sys.argv:
        sel = [int(t) for t in sys.argv[sys.argv.index('--q') + 1].split(',')]
    print('# shape 7 by Collins + Britton; KMAX =', kmax)
    tally = {}
    for i, q in enumerate(qs):
        if q['shape'] != 7 or (sel and i not in sel):
            continue
        gu, eu, gv, ev, mode, gen, exc, nums = question(q, kmax)
        conjK = [K for K, r in nums.items() if r.startswith('CONJ')]
        triv = [K for K, r in nums.items() if r == 'TRIVIAL']
        excbig = [K for K in exc if K > kmax]
        ok = (not excbig) and gen == 'SEP'
        status = 'ALLK' if ok and not conjK and not triv else ('ALLK_EXCEPT %s' % conjK if ok else 'CHECK')
        tally[status] = tally.get(status, 0) + 1
        print('Q%d %s/%s u=%s v=%s | g_u = %s (e=%+d) | g_v = %s (e=%+d) | test %s | generic %s | exceptional K %s | '
              'conj at K in [2,%d]: %s | %s' % (i, q['a'], q['b'], q['u'], q['v'], fmtH(gu), eu, fmtH(gv), ev, mode, gen,
                                                 sorted(exc), kmax, conjK, status))
    print('# tally', tally)


if __name__ == '__main__':
    main()
