#!/usr/bin/env python3
"""Round 38, track uniform, question 3: is P(m, eps) ~ P(m + 30, eps)^{+-1} in G_k = <x, y | W2_k>?  SL(2, p) test.

W2_k = x^k y x^-1 y^-3 x y x^-k y^2,  P(m, eps) = x^k y^eps x^-1 y^m x^-k y^eps.  Since P(m, -) ~ P(m - 3, +) in G_k
(Lean ACResearch.Round38.UniformW2Conj.P_conj), it suffices to treat eps = +.

For a prime p, every pair (A, B) in SL(2, p) with B in a fixed set of conjugacy-class representatives and A arbitrary
is tested.  Let N = ord(A), n = ord(B).  W2_k(A, B) and P(m, +)(A, B) depend only on (k mod N, m mod n).  For each
k0 in Z/N with W2_k0(A, B) = I and n not dividing 30, the rep separates P(m, +) from P(m + 30, +)^{+-1} for ALL m in Z
(for every k = k0 mod N) iff tr P(m, +) != tr P(m + 30, +) for every residue m mod n (traces are class invariants of
SL(2, p) and tr U^-1 = tr U).  The script reports, per p, the residues k0 mod N covered, and whether the union of the
covered progressions contains every k >= 1 (tested on k = 1 .. KTEST).
Usage: python3 experiments/round38_uniform_sl2m.py P1,P2,... [KTEST] [--cert FILE]     (all k at once, per residue k0 mod ord A)
       python3 experiments/round38_uniform_sl2m.py fixed K1,K2,.. P1,P2,.. [--cert FILE]   (fixed k; residues m covered jointly)
  --cert FILE  write MAT lines (round36_coord_sepcheck.py format) for W2_k, u = P(m,+), v = P(m+30,+), k in {3,5,6},
               every residue m mod n of the separating rep (the checker re-verifies each line from scratch)
"""
import sys
from math import gcd


def ops(p):
    def mul(x, y):
        return ((x[0] * y[0] + x[1] * y[2]) % p, (x[0] * y[1] + x[1] * y[3]) % p,
                (x[2] * y[0] + x[3] * y[2]) % p, (x[2] * y[1] + x[3] * y[3]) % p)

    def inv(x):
        return (x[3], (-x[1]) % p, (-x[2]) % p, x[0])
    return mul, inv


def sl2(p):
    out = []
    for a in range(p):
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    if (a * d - b * c) % p == 1:
                        out.append((a, b, c, d))
    return out


def order(x, mul):
    I = (1, 0, 0, 1)
    y, n = x, 1
    while y != I:
        y = mul(y, x)
        n += 1
    return n


def class_reps(G, mul, inv):
    seen = set()
    reps = []
    for g in G:
        if g in seen:
            continue
        reps.append(g)
        for h in G:
            seen.add(mul(mul(h, g), inv(h)))
    return reps


def run(p, KTEST, cert):
    mul, inv = ops(p)
    I = (1, 0, 0, 1)
    G = sl2(p)
    reps = class_reps(G, mul, inv)
    covered = {}          # N -> set of k0 covered
    found = []
    for B in reps:
        n = order(B, mul)
        if 30 % n == 0:
            continue
        Bp = [I]
        for _ in range(n - 1):
            Bp.append(mul(Bp[-1], B))
        Bi = inv(B)
        B3i = Bp[(-3) % n]
        B2 = Bp[2 % n]
        for A in G:
            N = order(A, mul)
            Ai = inv(A)
            Ap = [I]
            for _ in range(N - 1):
                Ap.append(mul(Ap[-1], A))
            for k0 in range(N):
                Ak, Aki = Ap[k0], Ap[(-k0) % N]
                # W2 = A^k B A^-1 B^-3 A B A^-k B^2
                w = mul(mul(mul(mul(mul(mul(mul(Ak, B), Ai), B3i), A), B), Aki), B2)
                if w != I:
                    continue
                pre = mul(mul(Ak, B), Ai)          # A^k B A^-1
                post = mul(Aki, B)                 # A^-k B
                tr = []
                for m in range(n):
                    U = mul(mul(pre, Bp[m]), post)
                    tr.append((U[0] + U[3]) % p)
                ok = all(tr[m] != tr[(m + 30) % n] for m in range(n))
                if ok:
                    covered.setdefault(N, set()).add(k0)
                    found.append((N, k0, n, A, B))
    # coverage of k = 1 .. KTEST
    cov = [k for k in range(1, KTEST + 1) if any(k % N in s for N, s in covered.items())]
    miss = [k for k in range(1, KTEST + 1) if k not in set(cov)]
    print('p=%d: |SL(2,p)|=%d, %d class reps; separating (A, B) found for (N = ord A: residues k0 mod N) %s' %
          (p, len(G), len(reps), {N: sorted(s) for N, s in sorted(covered.items())}))
    print('p=%d: k in [1, %d] covered: %d; not covered: %s' % (p, KTEST, len(cov), miss[:40]))
    return covered, found


def word_P(k, m):
    return 'x' * k + 'y' + 'X' + ('y' * m if m >= 0 else 'Y' * (-m)) + 'X' * k + 'y'


def main():
    ps = [int(a) for a in sys.argv[1].split(',')]
    KTEST = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 120
    cert = sys.argv[sys.argv.index('--cert') + 1] if '--cert' in sys.argv else None
    print('# Round 38, track uniform: python3 experiments/round38_uniform_sl2m.py %s' % ' '.join(sys.argv[1:]))
    allcov = {}
    lines = []
    for p in ps:
        covered, found = run(p, KTEST, cert)
        for N, s in covered.items():
            allcov.setdefault(N, set()).update(s)
        if cert:
            for k in (3, 5, 6):
                for (N, k0, n, A, B) in found:
                    if k % N == k0:
                        W = 'x' * k + 'yXYYYxyX' + 'X' * (k - 1) + 'yy'
                        for m in range(n):
                            lines.append('MAT w2m_k%d_m%d_p%d %s %s %s S %d %s %s' % (
                                k, m, p, W, word_P(k, m), word_P(k, m + 30), p,
                                ','.join(map(str, A)), ','.join(map(str, B))))
                        break
    miss = [k for k in range(1, KTEST + 1) if not any(k % N in s for N, s in allcov.items())]
    print('# all primes together: k in [1, %d] not covered: %s' % (KTEST, miss[:60]))
    if cert:
        with open(cert, 'w') as f:
            f.write('# Round 38, track uniform: P(m,+) is conjugate neither to P(m+30,+) nor to its inverse in G_k = <x,y | W2_k>,\n')
            f.write('# k in {3, 5, 6}, by an SL(2,p) quotient in which y has order n not dividing 30; one line per residue m mod n,\n')
            f.write('# which covers every m in Z since y^n = 1 in the quotient. Format of experiments/round36_coord_sepcheck.py.\n')
            f.write('# Generated by: python3 experiments/round38_uniform_sl2m.py %s\n' % ' '.join(sys.argv[1:]))
            for l in lines:
                f.write(l + '\n')
        print('# wrote %d MAT lines to %s' % (len(lines), cert))


def fixed_k(ks, ps, cert):
    """for each fixed k: all irreducible SL(2,p) reps with ord(y) not dividing 30; residues m covered"""
    from math import lcm
    print('# Round 38, track uniform: python3 experiments/round38_uniform_sl2m.py fixed %s %s' %
          (','.join(map(str, ks)), ','.join(map(str, ps))))
    lines = []
    for k in ks:
        reps_found = []
        for p in ps:
            mul, inv = ops(p)
            I = (1, 0, 0, 1)
            G = sl2(p)
            for B in class_reps(G, mul, inv):
                n = order(B, mul)
                if 30 % n == 0:
                    continue
                Bp = [I]
                for _ in range(n - 1):
                    Bp.append(mul(Bp[-1], B))
                B3i, B2 = Bp[(-3) % n], Bp[2 % n]
                for A in G:
                    Ak = I
                    for _ in range(k):
                        Ak = mul(Ak, A)
                    Ai, Aki = inv(A), inv(Ak)
                    if mul(mul(mul(mul(mul(mul(mul(Ak, B), Ai), B3i), A), B), Aki), B2) != I:
                        continue
                    c = mul(mul(mul(A, B), Ai), inv(B))
                    if (c[0] + c[3]) % p == 2:
                        continue                      # reducible
                    pre, post = mul(mul(Ak, B), Ai), mul(Aki, B)
                    tr = [(lambda U: (U[0] + U[3]) % p)(mul(mul(pre, Bp[m]), post)) for m in range(n)]
                    S = frozenset(m for m in range(n) if tr[m] != tr[(m + 30) % n])
                    if S and all(not (r[1] == n and r[2] >= S) for r in reps_found if r[0] == p):
                        reps_found.append((p, n, S, A, B))
        L = 1
        for r in reps_found:
            L = lcm(L, r[1])
        cover = {}
        for m in range(L):
            for (p, n, S, A, B) in reps_found:
                if m % n in S:
                    cover[m] = (p, n, A, B)
                    break
        miss = [m for m in range(L) if m not in cover]
        print('k=%d: %d irreducible reps with ord(y) not dividing 30 that split some residue (orders %s, primes %s); '
              'L = lcm = %d; residues m mod L with P(m,+) split from P(m+30,+)^{+-1}: %d of %d; unsplit residues: %s' %
              (k, len(reps_found), sorted(set(r[1] for r in reps_found)), sorted(set(r[0] for r in reps_found)),
               L, len(cover), L, miss[:30]))
        if cert and not miss:
            W = 'x' * k + 'yXYYYxyX' + 'X' * (k - 1) + 'yy'
            for m in range(L):
                p, n, A, B = cover[m]
                lines.append('MAT w2m_k%d_m%d %s %s %s S %d %s %s' % (k, m, W, word_P(k, m), word_P(k, m + 30), p,
                                                                     ','.join(map(str, A)), ','.join(map(str, B))))
    if cert:
        with open(cert, 'w') as f:
            f.write('# Round 38, track uniform: in G_k = <x, y | W2_k>, P(m,+) = x^k y x^-1 y^m x^-k y is conjugate neither to P(m+30,+)\n')
            f.write('# nor to its inverse, for every m in Z: one MAT line per residue m mod L (L = lcm of the orders of y in the\n')
            f.write('# SL(2,p) quotients used; y^n = 1 there, so the line for m covers every m\' = m mod L). Since P(m,-) ~ P(m-3,+)\n')
            f.write('# (Lean ACResearch.Round38.UniformW2Conj.P_conj), this also covers P(m,-) / P(m+30,-).\n')
            f.write('# Format of experiments/round36_coord_sepcheck.py. Generated by: python3 experiments/round38_uniform_sl2m.py %s\n'
                    % ' '.join(sys.argv[1:]))
            for l in lines:
                f.write(l + '\n')
        print('# wrote %d MAT lines to %s' % (len(lines), cert))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'fixed':
        fixed_k([int(a) for a in sys.argv[2].split(',')], [int(a) for a in sys.argv[3].split(',')],
                sys.argv[sys.argv.index('--cert') + 1] if '--cert' in sys.argv else None)
    else:
        main()
