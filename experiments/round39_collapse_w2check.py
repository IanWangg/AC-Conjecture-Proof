#!/usr/bin/env python3
"""Round 39, track collapse: independent re-check of every REP line of round39_collapse_w2sl2.c (pure Python, from
scratch): det A = det B = 1, ord A = N, ord B = n, W2_k0(A, B) = I evaluated letter by letter at k = k0 and
k = k0 + N, tr[A,B] != 2, the unsplit set U (traces of P(m,+) = x^k y x^-1 y^m x^-k y evaluated letter by letter for
m = r and m = r + 30, r < n), the symmetry flag, and tr(AB) = (s, t, u) as printed.
Usage: python3 experiments/round39_collapse_w2check.py REPFILE
"""
import sys


def mul(x, y, p):
    return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
            (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)


def pw(x, e, p):
    r = (1, 0, 0, 1)
    for _ in range(e):
        r = mul(r, x, p)
    return r


def order(x, p):
    y, n = x, 1
    while y != (1, 0, 0, 1):
        y = mul(y, x, p)
        n += 1
    return n


def main():
    ok = bad = 0
    stats = {'sym': 0, '2u=st': 0, 'odd_center_only': 0, 'odd_empty': 0, 'even_empty': 0, 'even_nonempty': 0,
             'degenerate': 0}
    for line in open(sys.argv[1]):
        if not line.startswith('REP'):
            continue
        f = line.split()
        p, k0, N, n, s, t, u, sym, nU = map(int, f[1:10])
        U = sorted(int(z) for z in f[10:] if not z.startswith(('A=', 'B=')))
        A = tuple(int(z) for z in [z for z in f if z.startswith('A=')][0][2:].split(','))
        B = tuple(int(z) for z in [z for z in f if z.startswith('B=')][0][2:].split(','))
        Ai = (A[3], -A[1] % p, -A[2] % p, A[0])
        Bi = (B[3], -B[1] % p, -B[2] % p, B[0])
        L = {'x': A, 'X': Ai, 'y': B, 'Y': Bi}

        def ev(w):
            M = (1, 0, 0, 1)
            for c in w:
                M = mul(M, L[c], p)
            return M

        def tr(M):
            return (M[0] + M[3]) % p
        errs = []
        if (A[0] * A[3] - A[1] * A[2]) % p != 1 or (B[0] * B[3] - B[1] * B[2]) % p != 1:
            errs.append('det')
        if order(A, p) != N or order(B, p) != n:
            errs.append('order')
        for k in (k0, k0 + N):
            if ev('x' * k + 'yX' + 'YYY' + 'xy' + 'X' * k + 'yy') != (1, 0, 0, 1):
                errs.append('W2')
        if tr(ev('xyXY')) == 2:
            errs.append('reducible')
        if (tr(A), tr(B), tr(mul(A, B, p))) != (s % p, t % p, u % p):
            errs.append('traces')
        k = k0 if k0 > 0 else N
        # traces of P(r,+) for r in [0, n + 33): letter by letter via the prefix x^k y x^-1 and suffix x^-k y
        pre = ev('x' * k + 'yX')
        suf = ev('X' * k + 'y')
        trs = []
        Bp = (1, 0, 0, 1)
        for r in range(n + 34):
            trs.append(tr(mul(mul(pre, Bp, p), suf, p)))
            Bp = mul(Bp, B, p)
        Uc = [r for r in range(n) if trs[r] == trs[r + 30]]
        symc = int(all(trs[r] == trs[(-3 - r) % n] for r in range(n)))
        if nU <= 8 and Uc != U:
            errs.append('U')
        if len(Uc) != nU:
            errs.append('nU')
        if symc != sym:
            errs.append('sym')
        if errs:
            bad += 1
            print('BAD', line.strip()[:80], errs)
            continue
        ok += 1
        stats['sym'] += symc
        stats['2u=st'] += (2 * u - s * t) % p == 0
        if len(Uc) == n:
            stats['degenerate'] += 1
        elif n % 2:
            ctr = (-33 * pow(2, -1, n)) % n
            if Uc == [ctr]:
                stats['odd_center_only'] += 1
            elif not Uc:
                stats['odd_empty'] += 1
        else:
            stats['even_empty' if not Uc else 'even_nonempty'] += 1
    print(f'REP lines OK {ok} BAD {bad}')
    print('  ' + ', '.join(f'{a}: {b}' for a, b in stats.items()))


if __name__ == '__main__':
    main()
