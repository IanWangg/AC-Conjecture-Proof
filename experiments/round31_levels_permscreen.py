#!/usr/bin/env python3
"""Round 31 (levels): exhaustive permutation screen of flip cokernels M_m(W,c) = <x,y | W c, c^m>.

For every pair (a, b) of permutations of degree n (a over conjugacy-class representatives of S_n,
b over all of S_n; this meets every homomorphism F2 -> S_n up to conjugation) we evaluate c(a,b)
and W(a,b) c(a,b).  A pair with W c = 1, ord c(a,b) | m and c(a,b) != 1 is a homomorphism
M_m -> S_n with c not killed: M_m is NOT cyclic (Round 29 Lemma D1), so the witness (W, c)
cannot close level m (nor any multiple of m).
Exhaustive for degree n: "no such pair" means no quotient of M_m acting on <= n points with c != 1
(every transitive or intransitive action of degree <= n is a degree-n action).
Usage: python3 -B round31_levels_permscreen.py WCFILE NMAX MLIST [OUT]
  WCFILE: lines "W c" ; MLIST e.g. 4,5,7
Output per (W,c): for each m the least degree n <= NMAX with a pair killing Wc and not c (or '-').
"""
import sys, itertools
import numpy as np

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield []
        return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def perm_of_cycle_type(n, ct):
    p = list(range(n))
    i = 0
    for k in ct:
        cyc = list(range(i, i + k))
        for j in range(k):
            p[cyc[j]] = cyc[(j + 1) % k]
        i += k
    return p


def pairs(n):
    reps = [perm_of_cycle_type(n, ct) for ct in partitions(n)]
    allp = np.array(list(itertools.permutations(range(n))), dtype=np.int8)
    A = np.repeat(np.array(reps, dtype=np.int8), len(allp), axis=0)
    B = np.tile(allp, (len(reps), 1))
    return A, B


def compose(P, Q):
    """(P then Q): i -> Q[P[i]]"""
    return np.take_along_axis(Q, P.astype(np.intp), axis=1)


def inverse(P):
    N, n = P.shape
    out = np.empty_like(P)
    rows = np.arange(N)[:, None]
    out[rows, P.astype(np.intp)] = np.arange(n, dtype=P.dtype)[None, :]
    return out


def evaluate(word, gens, ident):
    P = ident.copy()
    for ch in word:
        P = compose(P, gens[ch])
    return P


def orders(P):
    """order of each permutation (row)"""
    N, n = P.shape
    o = np.ones(N, dtype=np.int64)
    Q = P.copy()
    ident = np.arange(n, dtype=P.dtype)[None, :]
    done = np.all(Q == ident, axis=1)
    k = 1
    res = np.where(done, 1, 0).astype(np.int64)
    while not np.all(done):
        Q = compose(Q, P)
        k += 1
        hit = (~done) & np.all(Q == ident, axis=1)
        res[hit] = k
        done |= hit
    return res


def main():
    wcfile, nmax, mlist = sys.argv[1], int(sys.argv[2]), [int(t) for t in sys.argv[3].split(',')]
    out = open(sys.argv[4], 'w') if len(sys.argv) > 4 else sys.stdout
    cases = [tuple(l.split()[:2]) for l in open(wcfile) if l.strip() and not l.startswith('#')]
    Ws = sorted({w for w, c in cases})
    cs = sorted({c for w, c in cases})
    result = {(w, c): {m: '-' for m in mlist} for w, c in cases}
    info = {(w, c): {} for w, c in cases}
    for n in range(2, nmax + 1):
        A, B = pairs(n)
        N = len(A)
        ident = np.tile(np.arange(n, dtype=np.int8), (N, 1))
        gens = {'x': A, 'X': inverse(A), 'y': B, 'Y': inverse(B)}
        Wv = {w: evaluate(w, gens, ident) for w in Ws}
        cv = {c: evaluate(c, gens, ident) for c in cs}
        co = {c: orders(cv[c]) for c in cs}
        todo = 0
        for (w, c) in cases:
            if all(result[(w, c)][m] != '-' for m in mlist):
                continue
            todo += 1
            P = compose(Wv[w], cv[c])
            killed = np.all(P == ident, axis=1) & (co[c] > 1)
            if not killed.any():
                continue
            ords = co[c][killed]
            for m in mlist:
                if result[(w, c)][m] == '-':
                    sel = (m % ords == 0)
                    if sel.any():
                        result[(w, c)][m] = n
                        i = np.nonzero(killed)[0][np.nonzero(sel)[0][0]]
                        info[(w, c)][m] = (A[i].tolist(), B[i].tolist())
        print('degree', n, 'pairs', N, 'open cases', todo, file=sys.stderr, flush=True)
    for (w, c) in cases:
        r = result[(w, c)]
        line = '%s %s ' % (w, c) + ' '.join('m%d:%s' % (m, r[m]) for m in mlist)
        for m in mlist:
            if m in info[(w, c)]:
                a, b = info[(w, c)][m]
                line += ' | m%d a=%s b=%s' % (m, ''.join(str(t) for t in a), ''.join(str(t) for t in b))
        print(line, file=out)


if __name__ == '__main__':
    main()
