#!/usr/bin/env python3
"""Round 34 (levels): Reidemeister-Schreier shape scan of flip cokernels M_m(W, c) = <x,y | W c, c^m> for
arbitrary primitive c (basis change), and detection of the D_{8k} ("conjugation law") shape of
research/round-34-levels.md, section 1.

For a primitive c, a Whitehead/Nielsen reduction gives an automorphism psi with psi(c) = g l g^-1, l a letter;
then M_m(W, c) = <x,y | W' l, l^m> with W' = g^-1 psi(W) g (W' is in F2'' because F2'' is characteristic), and the
Reidemeister-Schreier word S of W' l in a_i = t^i l t^-i ({l, t} = {x, y} up to case) is computed by
round31_levels_rsrec.rewrite and reduced modulo a_i^m by round31_levels_rsrec.cyc_reduce.

D8k shape (Theorem 1.1 of the report): S is, cyclically and up to inversion,
    a_j^-q a_i^k a_j^q a_l^e a_i^-k    with  k = m/2 (mod m),  q, e = +-1,  2 l = i + j,  i != j.
Then M_m(W, c) = M_2(W, c) (and M_m is cyclic outright when m = 0 mod 4).

Usage:
  python3 -B round34_levels_shapescan.py pairs PAIRFILE M1,M2,...          # "W c" lines ('#' lines = sections)
  python3 -B round34_levels_shapescan.py census NAME R LMAX M1,M2,...       # all rotations W of R^{+-1}, all
                                                                            # primitive c with |c| <= LMAX
  python3 -B round34_levels_shapescan.py one W c M1,M2,...
"""
import sys, os, gzip, itertools, collections, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round31_levels_rsrec import rewrite, cyc_reduce

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def inv(w):
    return ''.join(INV[ch] for ch in reversed(w))


def cycred(w):
    """w = p core p^-1 with core cyclically reduced"""
    w = red(w)
    k = 0
    while k < len(w) // 2 and w[k] == inv(w[len(w) - 1 - k]):
        k += 1
    return w[:k], w[k:len(w) - k]


def apply(psi, w):
    """psi = (image of x, image of y)"""
    ix, iy = psi
    m = {'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}
    return red(''.join(m[ch] for ch in w))


def compose(tau, psi):
    """tau o psi"""
    return (apply(tau, psi[0]), apply(tau, psi[1]))


# Whitehead automorphisms of type II in rank 2 (transvections and partial conjugations)
WH = [('xy', 'y'), ('xY', 'y'), ('yx', 'y'), ('Yx', 'y'), ('Yxy', 'y'), ('yxY', 'y'),
      ('x', 'yx'), ('x', 'yX'), ('x', 'xy'), ('x', 'Xy'), ('x', 'Xyx'), ('x', 'xyX')]


@functools.lru_cache(maxsize=None)
def to_letter(c):
    """psi with psi(c) = g l g^-1 (l a letter); None if c is not primitive"""
    psi = ('x', 'y')
    cur = red(c)
    while True:
        p, core = cycred(cur)
        if len(core) == 1:
            return psi, p, core
        if len(core) == 0:
            return None
        best = None
        for tau in WH:
            w2 = apply(tau, cur)
            L = len(cycred(w2)[1])
            if best is None or L < best[0]:
                best = (L, tau)
        if best[0] >= len(core):
            return None
        psi = compose(best[1], psi)
        cur = apply(best[1], cur)


def rs_syllables(W, c):
    """(letter l, t, syllables of W' l) for M_m(W, c) = <x,y | W' l, l^m>"""
    r = to_letter(c)
    if r is None:
        raise ValueError('c not primitive')
    psi, g, l = r
    assert apply(psi, c) == red(g + l + inv(g))
    W2 = red(inv(g) + apply(psi, W) + g)
    t, gl, syl = rewrite(W2, l)
    return l, t, syl, W2


def d8k(S, m):
    """D8k shape test; returns (i, j, l, e) in the orientation found, or None"""
    if len(S) != 5 or m % 2:
        return None
    n = 5
    for rot in range(n):
        T = S[rot:] + S[:rot]
        for U in (T, [(i, -e) for i, e in reversed(T)]):
            (j1, e1), (i1, k1), (j2, e2), (l, e), (i2, k2) = U
            if j1 == j2 and abs(e1) == 1 and e2 == -e1 and i1 == i2 and (k1 + k2) % m == 0 and abs(e) == 1 \
                    and k1 % m == m // 2 and 2 * l == i1 + j1 and i1 != j1:
                return (i1, j1, l, e, e2)
    return None


def conjlaw(S):
    """general 5-syllable conjugation law a_j^-q a_i^p a_j^q a_l^e a_i^-p (any p, q, |e| = 1); returns tuple or None"""
    if len(S) != 5:
        return None
    for rot in range(5):
        T = S[rot:] + S[:rot]
        for U in (T, [(i, -e) for i, e in reversed(T)]):
            (j1, e1), (i1, k1), (j2, e2), (l, e), (i2, k2) = U
            if j1 == j2 and e1 == -e2 and i1 == i2 and k1 == -k2 and abs(e) == 1 and len({i1, j1, l}) == 3:
                return (i1, j1, l, k1, e1, e)
    return None


def classify(S):
    """'S1top', 'S1bot', 'mid1' (a non-extreme index occurs once with exponent +-1), or '-'"""
    if not S:
        return 'triv'
    idx = [i for i, _ in S]
    lo, hi = min(idx), max(idx)
    cnt = collections.Counter(idx)
    tags = []
    for tgt, name in ((hi, 'S1top'), (lo, 'S1bot')):
        if cnt[tgt] == 1 and abs(S[idx.index(tgt)][1]) == 1:
            tags.append(name)
    for i in set(idx):
        if lo < i < hi and cnt[i] == 1 and abs(S[idx.index(i)][1]) == 1:
            tags.append('mid1')
            break
    return '+'.join(tags) if tags else '-'


def show(S):
    return ' '.join('a%d^%d' % (i, e) for i, e in S) if S else '1'


def scan_case(W, c, ms):
    l, t, syl, W2 = rs_syllables(W, c)
    out = []
    for m in ms:
        S = cyc_reduce(syl, m)
        out.append((m, S, classify(S), d8k(S, m), conjlaw(S)))
    return l, t, syl, W2, out


def primitive_words(L):
    """freely reduced words of length 1..L whose cyclic reduction is primitive"""
    res = []
    for n in range(1, L + 1):
        for tup in itertools.product('xXyY', repeat=n):
            w = ''.join(tup)
            if red(w) != w:
                continue
            if to_letter(w) is not None:
                res.append(w)
    return res


def main():
    mode = sys.argv[1]
    if mode == 'one':
        W, c, ms = sys.argv[2], sys.argv[3], [int(v) for v in sys.argv[4].split(',')]
        l, t, syl, W2, out = scan_case(W, c, ms)
        print('W', W, 'c', c, '-> W\'', W2, 'letter', l, 't', t)
        print('raw RS', show(cyc_reduce(syl)))
        for m, S, cl, d, cj in out:
            print('m=%d  %-60s %s D8k=%s conjlaw=%s' % (m, show(S), cl, d, cj))
        return
    if mode == 'pairs':
        pf, ms = sys.argv[2], [int(v) for v in sys.argv[3].split(',')]
        op = gzip.open if pf.endswith('.gz') else open
        sec = ''
        seen = set()
        stats = collections.Counter()
        for line in op(pf, 'rt'):
            if line.startswith('##'):
                sec = line[2:].strip().split()[0]
                continue
            if line.startswith('#') or not line.strip():
                continue
            W, c = line.split()[:2]
            if (sec, W, c) in seen:
                continue
            seen.add((sec, W, c))
            try:
                l, t, syl, W2, out = scan_case(W, c, ms)
            except ValueError:
                stats[(sec, 'nonprim')] += 1
                continue
            for m, S, cl, d, cj in out:
                stats[(sec, m, 'len%d' % min(len(S), 13))] += 1
                stats[(sec, m, cl)] += 1
                if d:
                    stats[(sec, m, 'D8k')] += 1
                    print('D8K %s m=%d W=%s c=%s S=%s shape=%s' % (sec, m, W, c, show(S), d))
                if cj and not d:
                    stats[(sec, m, 'conjlaw')] += 1
                    print('CONJ %s m=%d W=%s c=%s S=%s law=%s' % (sec, m, W, c, show(S), cj))
                if len(S) <= 4:
                    print('SHORT %s m=%d W=%s c=%s S=%s' % (sec, m, W, c, show(S)))
        for k in sorted(stats, key=str):
            print('#', k, stats[k])
        return
    if mode == 'census':
        name, R, L, ms = sys.argv[2], sys.argv[3], int(sys.argv[4]), [int(v) for v in sys.argv[5].split(',')]
        cs = primitive_words(L)
        stats = collections.Counter()
        keys = set()
        for eps, base in ((1, R), (-1, inv(R))):
            for k in range(len(base)):
                W = base[k:] + base[:k]
                P = base[:k]
                for c in cs:
                    key = (eps, red(P + c + inv(P)))
                    if key in keys:
                        continue
                    keys.add(key)
                    try:
                        l, t, syl, W2, out = scan_case(W, c, ms)
                    except ValueError:
                        continue
                    for m, S, cl, d, cj in out:
                        stats[(m, 'len%d' % min(len(S), 13))] += 1
                        if d:
                            stats[(m, 'D8k')] += 1
                            print('D8K %s m=%d W=%s c=%s S=%s shape=%s' % (name, m, W, c, show(S), d), flush=True)
                        elif cj:
                            stats[(m, 'conjlaw')] += 1
                            print('CONJ %s m=%d W=%s c=%s S=%s law=%s' % (name, m, W, c, show(S), cj))
                        if len(S) <= 4:
                            print('SHORT %s m=%d W=%s c=%s S=%s' % (name, m, W, c, show(S)))
        print('# %s cokernel keys %d (|c| <= %d, %d primitive words)' % (name, len(keys), L, len(cs)))
        for k in sorted(stats, key=str):
            print('#', name, k, stats[k])
        return


if __name__ == '__main__':
    main()
