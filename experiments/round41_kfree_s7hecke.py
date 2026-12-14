#!/usr/bin/env python3
"""Round 41, track kfree: independent check of experiments/round41_kfree_s7bs.py at fixed K (shape 7).

Independent code path: the cyclic word is expanded into letters at the given K, rotated by hand, the prefix is turned
into an element of H = <c, b> by its own pinch routine, and equality in H is tested in the faithful image
H -> PSL(2, R) x Z: s -> S = (0 -1; 1 0), c -> U = (0 -1; 1 lam), lam = 2 cos(pi/(2K-1)) (Hecke group, a faithful copy
of Z/2 * Z/(2K-1)), together with the abelianisation (c -> 2, b -> 1).  b = s c^(1-K).
Decision (Collins + Britton): g1 y^e ~ h1 y^e  iff  h1 = g1, or g1 = b^j & h1 = c^j, or g1 = c^j & h1 = b^j.
Also runs self-tests on pairs that are conjugate by construction.
Usage: python3 experiments/round41_kfree_s7hecke.py QUESTIONS.json [--kmax 30]
"""
import sys, json, math
import numpy as np


def letters(tok, K):
    m = {'x': 'x', 'X': 'X', 'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y'}
    return ''.join(m[c] for c in tok)


def runs(w):
    """cyclic runs [(letter_type, exponent)] of a cyclically reduced letter word"""
    out = []
    for ch in w:
        typ, e = ('x', 1) if ch == 'x' else ('x', -1) if ch == 'X' else ('y', 1) if ch == 'y' else ('y', -1)
        if out and out[-1][0] == typ:
            out[-1] = (typ, out[-1][1] + e)
            if out[-1][1] == 0:
                out.pop()
        else:
            out.append((typ, e))
    while len(out) > 1 and out[0][0] == out[-1][0]:
        out[0] = (out[0][0], out[0][1] + out[-1][1]); out.pop()
    return out


def to_H(tok, K):
    r = runs(letters(tok, K))
    odd = [i for i, (t, e) in enumerate(r) if t == 'y' and e % 2]
    assert len(odd) == 1
    i = odd[0]
    r = r[i + 1:] + r[:i + 1]
    o = r[-1][1]
    eps = 1 if o > 0 else -1
    toks = []                       # stack of ('c', n) / ('b', n) / ('w', +-1)
    seq = [('c', e) if t == 'x' else ('w', e // 2) for t, e in r[:-1]] + [('w', (o - eps) // 2)]
    for t, n in seq:
        if t == 'w':
            for _ in range(abs(n)):
                toks.append(('w', 1 if n > 0 else -1))
                # pinch w^-1 c^j w
                if len(toks) >= 3 and toks[-1] == ('w', 1) and toks[-3] == ('w', -1) and toks[-2][0] == 'c':
                    j = toks[-2][1]; del toks[-3:]; toks.append(('b', j))
                elif len(toks) >= 2 and toks[-1] == ('w', 1) and toks[-2] == ('w', -1):
                    del toks[-2:]
                elif len(toks) >= 2 and toks[-1] == ('w', -1) and toks[-2] == ('w', 1):
                    del toks[-2:]
        else:
            toks.append((t, n))
    assert all(t != 'w' for t, _ in toks), toks
    return toks, eps


class Heck:
    def __init__(self, K):
        self.K = K
        lam = 2 * math.cos(math.pi / (2 * K - 1))
        self.S = np.array([[0., -1.], [1., 0.]])
        self.U = np.array([[0., -1.], [1., lam]])
        self.Ui = np.linalg.inv(self.U)

    def cpow(self, n):
        n %= (2 * self.K - 1)
        return np.linalg.matrix_power(self.U, n)

    def mat(self, toks):
        M = np.eye(2)
        for t, n in toks:
            if t == 'c':
                M = M @ self.cpow(n)
            else:
                B = self.S @ self.cpow(1 - self.K)          # b = s c^(1-K)
                P = np.linalg.matrix_power(B if n > 0 else np.linalg.inv(B), abs(n))
                M = M @ P
        return M

    def eq(self, A, B):
        return min(np.abs(A - B).max(), np.abs(A + B).max()) < 1e-7


def ab(toks):
    return sum(2 * n if t == 'c' else n for t, n in toks)


def inv(toks):
    return [(t, -n) for t, n in reversed(toks)]


def decide(g1, h1, K):
    Hk = Heck(K)
    M1, M2 = Hk.mat(g1), Hk.mat(h1)
    a1, a2 = ab(g1), ab(h1)
    I = np.eye(2)
    if (Hk.eq(M1, I) and a1 == 0) or (Hk.eq(M2, I) and a2 == 0):
        return 'TRIVIAL'
    if Hk.eq(M1, M2) and a1 == a2:
        return 'CONJ'
    for (p, q, pa, qa) in ((M1, M2, a1, a2), (M2, M1, a2, a1)):
        j = pa
        if j != 0 and qa == 2 * j:
            if Hk.eq(p, Hk.mat([('b', j)])) and Hk.eq(q, Hk.mat([('c', j)])):
                return 'CONJ'
    return 'SEP'


def pair(u, v, K):
    gu, eu = to_H(u, K)
    gv, ev = to_H(v, K)
    h1 = gv if eu == ev else inv(gv)
    return decide(gu, h1, K)


def main():
    qs = json.load(open(sys.argv[1]))
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 30
    res = {}
    for i, q in enumerate(qs):
        if q['shape'] != 7:
            continue
        res[i] = [K for K in range(2, kmax + 1) if pair(q['u'], q['v'], K) != 'SEP']
    for i in sorted(res):
        print('Q%d non-separated K in [2,%d]: %s' % (i, kmax, res[i]))
    # self-tests: pairs conjugate by construction
    tests = [('TTxttt', 'xt', 'conj by y^2: b y -> c y'),
             ('xTTxttzzXt', 'xzzXTTxttt', 'c b z0 y vs c z0 b y: z0 = c^(2K-1) central in H (uses W)'),
             ('TTxxttt', 'xxt', 'b^2 y vs c^2 y (pinch, k = 1)'),
             ('xTTxttzzXt', 'xzzXTTxxttt', 'control: different abelianisation, must be SEP'),
             ('TTxtttX', 'XTTxttt', 'rotation'),
             ('TTXttXXXTz', 'TTXtttzzXX', 'Q76 (conjugate only at K=2, as v^-1)'),
             ('TTxtttx', 'TTxtttxx', 'different abelianisation (control, must be SEP)')]
    for u, v, what in tests:
        print('selftest', u, v, what, [pair(u, v, K) for K in range(2, 8)])


if __name__ == '__main__':
    main()
