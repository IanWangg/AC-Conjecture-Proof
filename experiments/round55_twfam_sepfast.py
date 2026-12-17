#!/usr/bin/env python3
"""Round 55 twfam: the SL(2,p)/PSL(2,p) separation search of round52_twfam_sep_np.py (same pairs, one (A, B) per trace triple,
A = [[0,-1],[1,s]]; same MAT output, checked by experiments/round36_coord_sepcheck.py), with a faster evaluation of very long
relators W: the word is cut into chunks and each chunk's product is computed by a balanced tree of vectorised 2x2 products
(over all pairs and all positions at once), so a 882,376-letter member costs a few hundred numpy calls per chunk instead of
16 numpy calls per letter.  Kind S: W(A,B) = I and tr u != tr v; kind P: W(A,B) = -I or I and tr u != +-tr v.
usage: python3 experiments/round55_twfam_sepfast.py WORDFILE CLS PMIN PMAX MAXHITS u1:v1 [u2:v2 ...]
       python3 experiments/round55_twfam_sepfast.py --selftest"""
import sys, time
import numpy as np


def primes(a, b):
    return [p for p in range(max(a, 3), b + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def pairs(p):
    """identical to round52_twfam_sep_np.pairs"""
    sq = {}
    for z in range(p):
        sq.setdefault(z * z % p, z)
    inv2 = pow(2, p - 2, p)
    As, Bs = [], []
    for s in range(p):
        A = (0, p - 1, 1, s)
        for tb in range(p):
            for z in range(p):
                for u in range(p):
                    c1 = (z - s * u) % p
                    c0 = (1 - (tb - u) * u) % p
                    disc = (c1 * c1 - 4 * c0) % p
                    if disc in sq:
                        r = ((-c1 + sq[disc]) * inv2) % p
                        q = (r + c1) % p
                        As.append(A); Bs.append(((tb - u) % p, q, r, u))
                        break
    return np.array(As, dtype=np.int64), np.array(Bs, dtype=np.int64)


def mulv(P, Q, p):
    R = np.empty(np.broadcast_shapes(P.shape, Q.shape), dtype=P.dtype)
    R[..., 0] = (P[..., 0] * Q[..., 0] + P[..., 1] * Q[..., 2]) % p
    R[..., 1] = (P[..., 0] * Q[..., 1] + P[..., 1] * Q[..., 3]) % p
    R[..., 2] = (P[..., 2] * Q[..., 0] + P[..., 3] * Q[..., 2]) % p
    R[..., 3] = (P[..., 2] * Q[..., 1] + P[..., 3] * Q[..., 3]) % p
    return R


def adj(M, p):   # inverse of a determinant-1 matrix
    return np.stack([M[:, 3], (-M[:, 1]) % p, (-M[:, 2]) % p, M[:, 0]], axis=1)


LUT = np.zeros(256, dtype=np.int64)
for _i, _c in enumerate('xXyY'):
    LUT[ord(_c)] = _i


def evalw_fast(word, A, B, p, budget=1 << 22):
    dt = np.int32 if p < 32768 else np.int64
    N = A.shape[0]
    G = np.stack([A, adj(A, p), B, adj(B, p)]).astype(dt)          # (4, N, 4)
    codes = LUT[np.frombuffer(word.encode(), dtype=np.uint8)]
    I = np.zeros((1, N, 4), dtype=dt); I[..., 0] = 1; I[..., 3] = 1
    R = I[0].copy()
    L = int(max(16, min(8192, budget // max(N, 1))))
    for i in range(0, len(codes), L):
        M = G[codes[i:i + L]]
        while M.shape[0] > 1:
            if M.shape[0] % 2:
                M = np.concatenate([M, I], axis=0)
            M = mulv(M[0::2], M[1::2], p)
        R = mulv(R, M[0], p)
    return R.astype(np.int64)


def block_table(A, B, p, k):
    """matrices of all freely reduced words of length k in x, X, y, Y (letters coded 0..3), for every pair at once"""
    dt = np.int32 if p < 32768 else np.int64
    gens = [M.astype(dt) for M in (A, adj(A, p), B, adj(B, p))]
    INVL = (1, 0, 3, 2)
    words, mats = [(c,) for c in range(4)], list(gens)
    for _ in range(k - 1):
        nw, nm = [], []
        for w, M in zip(words, mats):
            for c in range(4):
                if c != INVL[w[-1]]:
                    nw.append(w + (c,)); nm.append(mulv(M, gens[c], p))
        words, mats = nw, nm
    index = np.full(4 ** k, -1, dtype=np.int64)
    for i, w in enumerate(words):
        index[sum(c * 4 ** j for j, c in enumerate(w))] = i
    return index, np.stack(mats)


def evalw_blocks(word, A, B, p, k=6, budget=1 << 22):
    """same value as evalw_fast for a freely reduced word: the word is read in blocks of k letters (table lookup), then the
    chunked tree product runs over blocks (about k times fewer products)"""
    dt = np.int32 if p < 32768 else np.int64
    N = A.shape[0]
    codes = LUT[np.frombuffer(word.encode(), dtype=np.uint8)]
    nfull = len(codes) // k
    index, T = block_table(A, B, p, k)
    sym = index[(codes[:nfull * k].reshape(nfull, k) * (4 ** np.arange(k))).sum(axis=1)]
    assert (sym >= 0).all(), 'word not freely reduced'
    I = np.zeros((1, N, 4), dtype=dt); I[..., 0] = 1; I[..., 3] = 1
    R = I[0].copy()
    L = int(max(16, min(8192, budget // max(N, 1))))
    for i in range(0, nfull, L):
        M = T[sym[i:i + L]]
        while M.shape[0] > 1:
            if M.shape[0] % 2:
                M = np.concatenate([M, I], axis=0)
            M = mulv(M[0::2], M[1::2], p)
        R = mulv(R, M[0], p)
    rest = word[nfull * k:]
    if rest:
        R = mulv(R, evalw_fast(rest, A, B, p).astype(dt), p)
    return R.astype(np.int64)


def evalw_slow(word, A, B, p):   # round52_twfam_sep_np.evalw, letter by letter
    Ai, Bi = adj(A, p), adj(B, p)
    d = {'x': A, 'X': Ai, 'y': B, 'Y': Bi}
    n = A.shape[0]
    r = np.zeros((n, 4), np.int64); r[:, 0] = 1; r[:, 3] = 1
    for c in word:
        r = mulv(r, d[c], p)
    return r


def selftest():
    rng = np.random.default_rng(1)
    for p in (5, 7, 13):
        A, B = pairs(p)
        for n in (1, 2, 3, 17, 1000, 4097):
            w = ''.join(rng.choice(list('xXyY'), n))
            assert np.array_equal(evalw_fast(w, A, B, p, budget=1 << 12), evalw_slow(w, A, B, p)), (p, n)
            wr = []
            for c in w:   # freely reduced version for the block evaluator
                if wr and wr[-1] == {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c]: wr.pop()
                else: wr.append(c)
            wr = ''.join(wr)
            assert np.array_equal(evalw_blocks(wr, A, B, p, k=4, budget=1 << 12), evalw_slow(wr, A, B, p)), (p, n, 'blocks')
    print('selftest OK (tree and block evaluations == letter-by-letter evaluation, p = 5, 7, 13)')


def main():
    if sys.argv[1] == '--selftest':
        selftest(); return
    path, cls, pmin, pmax, maxh = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    prs = [tuple(a.split(':')) for a in sys.argv[6:]]
    W = None
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'):
            W = ln.split()[-1]
            break
    hits = {pr: 0 for pr in prs}
    for p in primes(pmin, pmax):
        t0 = time.time()
        A, B = pairs(p)
        r = evalw_blocks(W, A, B, p, k=6 if len(A) < 20000 else 5).T
        isI = (r[0] == 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == 1)
        ismI = (r[0] == p - 1) & (r[1] == 0) & (r[2] == 0) & (r[3] == p - 1)
        idx = np.nonzero(isI | ismI)[0]
        if len(idx) == 0:
            print(f'# p = {p}: {len(A)} pairs, 0 representations ({time.time() - t0:.0f}s)', flush=True)
            continue
        Ar, Br = A[idx], B[idx]
        trs = {}
        for wd in set(x for pr in prs for x in pr):
            q = evalw_slow(wd, Ar, Br, p).T
            trs[wd] = (q[0] + q[3]) % p
        nsep = {pr: 0 for pr in prs}
        for k, i in enumerate(idx):
            kindS = bool(isI[i])
            for (u, v) in prs:
                tu, tv = int(trs[u][k]), int(trs[v][k])
                if kindS and tu != tv:
                    kind = 'S'
                elif tu != tv and tu != (-tv) % p:
                    kind = 'P'
                else:
                    continue
                nsep[(u, v)] += 1
                if hits[(u, v)] < maxh:
                    hits[(u, v)] += 1
                    print(f'MAT {cls} {W} {u} {v} {kind} {p} {",".join(map(str, A[i]))} {",".join(map(str, B[i]))}'
                          f'  # tr u = {tu}, tr v = {tv}', flush=True)
        print(f'# p = {p}: {len(A)} pairs, {len(idx)} representations (W = +-I); separating: ' +
              ', '.join(f'{u}/{v} {nsep[(u, v)]}' for (u, v) in prs) + f' ({time.time() - t0:.0f}s)', flush=True)
        if all(hits[pr] >= maxh for pr in prs):
            break


if __name__ == '__main__':
    main()
