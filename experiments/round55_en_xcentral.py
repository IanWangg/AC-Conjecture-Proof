#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1.5): the "central power" mechanism behind R-in-D survivors.
For a pair (W, s, t): every cyclic factorisation W = A * B (cyclically) with B a cyclic rotation of s or of s^-1 gives
A ~ s^-1 resp. A ~ s in G_W.  If moreover t^{+-1} becomes equal to A (cyclically) after changing the exponents of the
g-syllables (g = x or y) by multiples of n, with the same syllable pattern otherwise, then t ~ s^{+-1} in EVERY quotient
of G_W in which g^n is central (the changed exponents can be moved out as central factors; equal phi forces their sum
to vanish).  The script prints, per pair, every such (g, n, sign) found (n = gcd of the exponent differences; then t ~ s^sign
in every quotient in which g^d is central for some d dividing n; n = 0 means t ~ s^sign in G_W itself) or NONE.
usage: round55_en_xcentral.py PAIRS   (lines 'W s t1 t2 ...')"""
import sys
from math import gcd

def inv(w): return ''.join(c.swapcase() for c in reversed(w))

def reduce_cyc(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase(): st.pop()
        else: st.append(c)
    w = ''.join(st)
    while len(w) >= 2 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w

def rotations(w): return [w[i:] + w[:i] for i in range(len(w))]

def syll(w, g):
    """cyclic word -> list of (g-exponent, other-block) starting at a g-run; None if no g letter or no other letter"""
    G = (g, g.upper())
    if not any(c in G for c in w) or all(c in G for c in w): return None
    i = next(i for i in range(len(w)) if w[i] in G and w[i - 1] not in G)
    w = w[i:] + w[:i]
    out = []; j = 0
    while j < len(w):
        e = 0
        while j < len(w) and w[j] in G: e += 1 if w[j] == g else -1; j += 1
        k = j
        while j < len(w) and w[j] not in G: j += 1
        out.append((e, w[k:j]))
    return out

def match(t, A, g):
    """set of n such that t and A agree cyclically up to multiples of n in the g-exponents (n = gcd of the differences,
    0 if t = A cyclically), same syllable pattern, differences summing to 0"""
    st, sa = syll(t, g), syll(A, g)
    out = set()
    if st is None or sa is None or len(st) != len(sa): return out
    for r in range(len(sa)):
        sr = sa[r:] + sa[:r]
        if any(p[1] != q[1] for p, q in zip(st, sr)): continue
        d = [p[0] - q[0] for p, q in zip(st, sr)]
        if sum(d) != 0: continue
        n = 0
        for v in d: n = gcd(n, abs(v))
        out.add(n)
    return out

def free_reduce(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase(): st.pop()
        else: st.append(c)
    return ''.join(st)

def analyse(W, s, t):
    """W = A * B with B a cyclic rotation of s^{-+1} (A = W_rot * B^-1, freely reduced): A ~ s^{+-1} in G_W"""
    W = reduce_cyc(W); res = set()
    for sgn, ss in ((-1, s), (1, inv(s))):   # B ~ s (then A ~ s^-1) or B ~ s^-1 (then A ~ s)
        for B in set(rotations(reduce_cyc(ss))):
            for Wr in rotations(W):
                A = reduce_cyc(free_reduce(Wr + inv(B)))
                if not A or len(A) > len(W): continue
                for tsgn, tt in ((1, t), (-1, inv(t))):
                    for g in 'xy':
                        for n in match(reduce_cyc(tt), A, g):
                            res.add((g, n, sgn * tsgn, A))
    return res

if __name__ == '__main__':
    for line in open(sys.argv[1]):
        f = line.split()
        if len(f) < 3 or line.startswith('#'): continue
        W, s = f[0], f[1]
        for t in f[2:]:
            r = analyse(W, s, t)
            if not r: print(W, s, t, 'NONE'); continue
            ns = sorted(set((g, n, e) for g, n, e, A in r))
            print(W, s, t, ' '.join('%s^%d:%s' % (g, n, 's' if e == 1 else 's^-1') for g, n, e in ns),
                  'A=' + min((A for g, n, e, A in r), key=len))
