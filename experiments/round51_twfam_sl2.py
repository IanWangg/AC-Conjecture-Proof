#!/usr/bin/env python3
"""Round 51 twfam: search for SL(2,p)-representations of G_w = <x, y | w> separating t = XYYYXyy from T^{+-1}, T = xxxxxyy.

For each prime p and each trace triple (tr A, tr B, tr AB) in F_p^3 one pair (A, B) in SL(2,p) with these traces is
built (A = [[0,-1],[1,s]] and B solved from the traces; triples without a solution are skipped).  If w(A, B) = I
(kind S) or w(A, B) = -I (kind P, a PSL(2,p)-representation) and tr t(A,B) differs from tr T(A,B) (kind S) resp. from
+-tr T(A,B) (kind P), then t is conjugate to neither T nor T^-1 in G_w (conjugate elements of SL(2,p) have equal
traces, and T^-1 has the trace of T).  Each hit is printed in the experiments/round36_coord_sepcheck.py MAT format:
  MAT CLS W XYYYXyy xxxxxyy K p a11,a12,a21,a22 b11,b12,b21,b22
usage: python3 round51_twfam_sl2.py WORDFILE CLS PMAX [MAXHITS]   (WORDFILE: last token of the first non-comment line)
       python3 round51_twfam_sl2.py common PMAX   (PSL(2,p)-representations of the common quotient <x, y | T, c5>)
       python3 round51_twfam_sl2.py killcheck CERT INSFILE   (do the MAT quotients of CERT kill the insertables?)"""
import sys


def primes(n):
    return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def main():
    path, cls, pmax = sys.argv[1], sys.argv[2], int(sys.argv[3])
    maxhits = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    W = None
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'):
            W = ln.split()[-1]
            break
    t, T = 'XYYYXyy', 'xxxxxyy'
    hits = 0
    for p in primes(pmax):
        def mul(x, y):
            return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                    (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

        def inv(x):                     # det 1
            return (x[3], (-x[1]) % p, (-x[2]) % p, x[0])

        def ev(w, A, B):
            d = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
            r = (1, 0, 0, 1)
            for c in w:
                r = mul(r, d[c])
            return r
        sq = {}
        for z in range(p):
            sq.setdefault(z * z % p, z)
        I, mI = (1, 0, 0, 1), (p - 1, 0, 0, p - 1)
        found_p = 0
        for s in range(p):
            A = (0, p - 1, 1, s)
            for tb in range(p):
                for z in range(p):
                    B = None
                    for u in range(p):           # B = [[tb - u, q], [r, u]], q = r + z - s u, det 1
                        c1 = (z - s * u) % p
                        c0 = (1 - (tb - u) * u) % p
                        disc = (c1 * c1 - 4 * c0) % p
                        if disc in sq:
                            r = ((-c1 + sq[disc]) * pow(2, p - 2, p)) % p
                            q = (r + c1) % p
                            B = ((tb - u) % p, q, r, u)
                            break
                    if B is None:
                        continue
                    Wm = ev(W, A, B)
                    if Wm != I and Wm != mI:
                        continue
                    tt = sum(ev(t, A, B)[0::3]) % p
                    tT = sum(ev(T, A, B)[0::3]) % p
                    if Wm == I and tt != tT:
                        kind = 'S'
                    elif tt != tT and tt != (-tT) % p:
                        kind = 'P'
                    else:
                        continue
                    print(f'MAT {cls} {W} {t} {T} {kind} {p} {",".join(map(str, A))} {",".join(map(str, B))}'
                          f'  # tr t = {tt}, tr T = {tT}', flush=True)
                    hits += 1
                    found_p += 1
                    if hits >= maxhits:
                        return
        print(f'# p = {p}: {found_p} separating pairs', flush=True)


def common(pmax):
    """the common quotient Q1 = <x, y | T, c5> of every G_w (w in W_t): pairs (A, B) in SL(2,p) (one per trace triple)
    with T(A,B) = +-I and c5(A,B) = +-I, i.e. PSL(2,p)-representations of Q1, and whether t(A,B) != +-I there"""
    c5 = 'YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx'
    t, T = 'XYYYXyy', 'xxxxxyy'
    for p in primes(pmax):
        def mul(x, y):
            return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                    (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

        def inv(x):
            return (x[3], (-x[1]) % p, (-x[2]) % p, x[0])

        def ev(w, A, B):
            d = {'x': A, 'X': inv(A), 'y': B, 'Y': inv(B)}
            r = (1, 0, 0, 1)
            for c in w:
                r = mul(r, d[c])
            return r
        sq = {}
        for z in range(p):
            sq.setdefault(z * z % p, z)
        pm = ((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
        reps = sep = 0
        for s_ in range(p):
            A = (0, p - 1, 1, s_)
            for tb in range(p):
                for z in range(p):
                    B = None
                    for u in range(p):
                        c1 = (z - s_ * u) % p
                        c0 = (1 - (tb - u) * u) % p
                        disc = (c1 * c1 - 4 * c0) % p
                        if disc in sq:
                            r = ((-c1 + sq[disc]) * pow(2, p - 2, p)) % p
                            B = ((tb - u) % p, (r + c1) % p, r, u)
                            break
                    if B is None or ev(T, A, B) not in pm or ev(c5, A, B) not in pm:
                        continue
                    reps += 1
                    if ev(t, A, B) not in pm:
                        sep += 1
                        print(f'# Q1 SEPARATES: p = {p}, A = {A}, B = {B}', flush=True)
        print(f'# Q1 = <x, y | T, c5>, p = {p}: {reps} trace triples with T, c5 -> +-I; with t != +-I: {sep}', flush=True)


def killcheck(cert, insf):
    """for every MAT line of a certificate: how many of the insertable commutators (round41_twfam_mkins.py output) map
    to +-I; a quotient killing all of them (and one member) kills every member reachable by insertion walks"""
    ins = [l.strip() for l in open(insf) if l.strip()]
    tot = allk = mx = 0
    for l in open(cert):
        if not l.startswith('MAT'):
            continue
        t = l.split('#')[0].split()
        p = int(t[6])
        a, b = tuple(int(z) for z in t[7].split(',')), tuple(int(z) for z in t[8].split(','))

        def mm(x, y):
            return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                    (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

        def iv(x):
            return (x[3], (-x[1]) % p, (-x[2]) % p, x[0])
        D = {'x': a, 'X': iv(a), 'y': b, 'Y': iv(b)}

        def ev(w):
            r = (1, 0, 0, 1)
            for c in w:
                r = mm(r, D[c])
            return r
        pm = ((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
        nk = sum(1 for c in ins if ev(c) in pm)
        tot += 1
        mx = max(mx, nk)
        allk += nk == len(ins)
        print(f'{t[1]} p = {p}: kills {nk} of {len(ins)} insertable commutators')
    print(f'# {tot} MAT quotients; killing all insertables: {allk}; largest number killed: {mx}')


if __name__ == '__main__':
    if sys.argv[1] == 'common':
        common(int(sys.argv[2]))
    elif sys.argv[1] == 'killcheck':
        killcheck(sys.argv[2], sys.argv[3])
    else:
        main()
