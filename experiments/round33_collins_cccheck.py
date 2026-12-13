#!/usr/bin/env python3
"""Round 33, track collins: independent checker for compact cyclic-cover separation certificates.

Line format (one per question):
  CCCERT W u t Sx=<word in x,y> Sy=<word in x,y> m=<int> top=<i:e,i:e,...> Q=<n> init=<perm>;<perm>;... p=<int>
The checker builds, from the data alone, permutations X', Y' of {0..p*n-1} (points (j,w) -> j*n+w):
  X'(j,w) = (j+1 mod p, w),   Y'(j,w) = (j, s[(-j-m) mod p](w)),
where s_0..s_{r-1} = init and s_{k+r} = prod over top of s_{k+i}^e (permutations composed as maps, left factor last
applied ... i.e. (ab)(w) = a(b(w))).  Then X = Sx(X',Y'), Y = Sy(X',Y') (words evaluated as composed maps, so that
x -> X, y -> Y is a homomorphism to Sym), and it verifies
  (1) W(X,Y) = identity          -> x -> X, y -> Y is a homomorphism G_W -> S_{pn};
  (2) cycle type of u(X,Y) != cycle type of t(X,Y)  -> u is conjugate to neither t nor t^-1 in G_W.
Nothing else is trusted: (1) and (2) are the whole proof.  Exit code 0 iff every line is valid.
Large degrees: permutations of {0..pn-1} are numpy index arrays (composition = fancy indexing), cycle types by
pointer jumping; the small permutations s_k are interned.  The list-based helpers comp/pinv/ev/ctype are kept for
small explicit checks (round33_collins_status.py uses pinv and ctype).
"""
import sys
import numpy as np


def comp(a, b):          # (a o b)(w) = a(b(w))
    return [a[i] for i in b]


def pinv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return r


def ev(word, P):         # word c1...cL -> P[c1] o ... o P[cL]
    n = len(P['x'])
    res = list(range(n))
    for c in reversed(word):
        pc = P[c]
        res = [pc[i] for i in res]
    return res


def ctype(a):
    n = len(a)
    seen = bytearray(n)
    out = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = 1
                j = a[j]
                l += 1
            out.append(l)
    return tuple(sorted(out))


def _np_inv(a):
    r = np.empty_like(a)
    r[a] = np.arange(len(a), dtype=a.dtype)
    return r


def _np_ev(word, P, N, dt):    # word c1...cL -> P[c1] o ... o P[cL]  (same convention as ev)
    res = np.arange(N, dtype=dt)
    for c in reversed(word):
        res = P[c][res]
    return res


def _np_ctype(a):
    """Cycle type by pointer jumping: after k rounds lab[i] = min{a^j(i) : 0 <= j < 2^k}, jump = a^(2^k)."""
    N = len(a)
    lab = np.arange(N, dtype=a.dtype)
    jump = a.copy()
    span = 1
    while span < N:
        lab = np.minimum(lab, lab[jump])
        jump = jump[jump]
        span *= 2
    cnt = np.bincount(lab, minlength=N)
    return tuple(sorted(cnt[cnt > 0].tolist()))


def check(line):
    f = line.split()
    W, u, t = f[1], f[2], f[3]
    kv = dict(x.split('=', 1) for x in f[4:])
    Sx, Sy, m, p, n = kv['Sx'], kv['Sy'], int(kv['m']), int(kv['p']), int(kv['Q'])
    top = [tuple(map(int, z.split(':'))) for z in kv['top'].split(',')]
    init = [list(map(int, z.split(','))) for z in kv['init'].split(';')]
    r = len(init)
    for a in init:
        assert sorted(a) == list(range(n))
    # the recurrence s_{k+r} = prod_{(i,e) in top} s_{k+i}^e on {0..n-1}; small permutations are interned
    table, index, cache = [], {}, {}

    def iid(tp):
        if tp not in index:
            index[tp] = len(table)
            table.append(tp)
        return index[tp]

    def cmp(i, j):              # table[i] o table[j]
        k = (i, j)
        if k not in cache:
            a, b = table[i], table[j]
            cache[k] = iid(tuple(a[x] for x in b))
        return cache[k]

    def inv_id(i):
        k = ('inv', i)
        if k not in cache:
            cache[k] = iid(tuple(pinv(list(table[i]))))
        return cache[k]

    s = [iid(tuple(a)) for a in init]
    ident = iid(tuple(range(n)))
    for k in range(p):
        v = ident
        for (i, e) in top:
            g = s[k + i] if e > 0 else inv_id(s[k + i])
            for _ in range(abs(e)):
                v = cmp(v, g)
        s.append(v)
    periodic = all(s[p + i] == s[i] for i in range(r))
    N = p * n
    dt = np.int32 if N < 2 ** 31 - 1 else np.int64
    T = np.array(table, dtype=dt)
    J = np.arange(p, dtype=dt)
    Xp = (((J + 1) % p)[:, None] * n + np.arange(n, dtype=dt)[None, :]).ravel()
    sid = np.array(s[:p], dtype=np.int64)
    Yp = (J[:, None] * n + T[sid[(-J.astype(np.int64) - m) % p]]).ravel().astype(dt)
    P = {'x': Xp, 'X': _np_inv(Xp), 'y': Yp, 'Y': _np_inv(Yp)}
    X = _np_ev(Sx, P, N, dt)
    Y = _np_ev(Sy, P, N, dt)
    del P, Xp, Yp
    Q = {'x': X, 'X': _np_inv(X), 'y': Y, 'Y': _np_inv(Y)}
    hom = bool(np.array_equal(_np_ev(W, Q, N, dt), np.arange(N, dtype=dt)))
    cu = _np_ctype(_np_ev(u, Q, N, dt))
    ct = _np_ctype(_np_ev(t, Q, N, dt))
    return periodic and hom and cu != ct, (periodic, hom, N, cu[:6], ct[:6])


if __name__ == '__main__':
    ok = bad = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            if not line.startswith('CCCERT'):
                continue
            good, info = check(line)
            ok += good
            bad += not good
            print('VALID' if good else 'INVALID', line.split()[1], line.split()[2], line.split()[3], 'degree', info[2],
                  'periodic', info[0], 'hom', info[1], flush=True)
    print('cyclic-cover certificates: %d valid, %d invalid' % (ok, bad))
    sys.exit(0 if bad == 0 else 1)
