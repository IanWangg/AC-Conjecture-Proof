#!/usr/bin/env python3
"""Round 43 twfam (research/round-43-twfam.md, Section 1): mu(Sigma) = Gamma for P = 5, 7 (any odd P >= 3).

Checks every finite ingredient of the proof of Theorem 1 (mu(Sigma) = <T_P, L_2, R_P>) and of Corollary 2
(the Nielsen class of (x, y) in G_P = <x, y | x^P = y^-2> contains (x^A, y^B) iff (A, B) lies in Gamma.(1, 1)):

 (C1) Christoffel construction: for every coprime (m, n) with 0 <= m, n <= N the recursively built word W(m, n)
      (x -> x, y -> x^k y and the swap x <-> y, Section 1.2 of the report) is a positive word with abelianization
      (m, n); it is primitive (independent check: greedy Whitehead reduction to length 1); for m >= n >= 1 all y's
      are isolated and all x-runs lie in {floor(m/n), ceil(m/n)}.
 (C2) Gamma-reduction of primitive vectors (column action T(m,n) = (m+Pn, n), L(m,n) = (m, n+2m), S(m,n) = (m,-n)):
      every primitive (m, n), |m|, |n| <= N, reduces to +-e1, +-e2 or a point of
      F = {n != 0, |n| <= |m|, 2|m| <= P|n|};  the image rho0(W) in Z/P * Z/2 has cyclic syllable length 0 exactly when
      the representative is +-e1 or +-e2 (type a^{+-1} resp. b), and 2|n0| when it is (m0, n0) in F.
 (C3) Independent matrix check: for every M in GL2(Z) with entries bounded by B, lift M to an automorphism psi
      (Round 40's lift, re-implemented) and test EXACT membership in Sigma (rho0 psi (x) ~ a and rho0 psi (y) ~ b,
      hence simultaneously conjugate to (a, b)); compare with membership in Gamma decided (i) by the reduction of
      Theorem 1 and (ii) by a breadth-first enumeration of Gamma (reduced words) restricted to the box.
 (C4) The (A, B) table: for A = 1 mod P, B odd, gcd(A, B) = 1, |A|, |B| <= NA: membership of (A, B) in Gamma.(1,1)
      by inverse ping-pong on slopes z = -PB/(2A), cross-checked by a BFS of the orbit; the four candidates
      (6,5), (6,7), (-4,-3), (-4,-5) of Round 42 (P = 5) are reported.
usage: python3 experiments/round43_twfam_sigma.py [N] [B] [NA]
"""
import sys
from fractions import Fraction as Fr
from math import gcd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
BOX = int(sys.argv[2]) if len(sys.argv) > 2 else 20
NA = int(sys.argv[3]) if len(sys.argv) > 3 else 60

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}

def red(w):
    s = []
    for c in w:
        if s and s[-1] == INV[c]:
            s.pop()
        else:
            s.append(c)
    return ''.join(s)

def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w

def winv(w):
    return ''.join(INV[c] for c in reversed(w))

def sub(aut, w):
    d = {'x': aut[0], 'X': winv(aut[0]), 'y': aut[1], 'Y': winv(aut[1])}
    return red(''.join(d[c] for c in w))

def ab(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

# ---------------- (C1) Christoffel words by the recursion of the report ----------------
def sigma_k(w, k):          # x -> x, y -> x^k y  (positive words stay positive)
    return ''.join(('x' * k + 'y') if c == 'y' else c for c in w)

def swap(w):
    return w.translate(str.maketrans('xy', 'yx'))

def W(m, n):
    assert m >= 0 and n >= 0 and gcd(m, n) == 1
    if (m, n) == (1, 0):
        return 'x'
    if (m, n) == (0, 1):
        return 'y'
    if m >= n:
        k, r = divmod(m, n)
        if r == 0:
            assert n == 1
            return 'x' * k + 'y'
        u = swap(W(n, r))          # ab (r, n), isolated x's
        return sigma_k(u, k)
    return swap(W(n, m))

def whitehead_primitive(w):
    """greedy Whitehead reduction of the cyclic word; primitive iff it reaches length 1."""
    w = cred(w)
    auts = [('xy', 'y'), ('xY', 'y'), ('yx', 'y'), ('Yx', 'y'), ('x', 'yx'), ('x', 'yX'), ('x', 'xy'), ('x', 'Xy')]
    while len(w) > 1:
        best = None
        for a in auts:
            v = cred(sub(a, w))
            if len(v) < len(w) and (best is None or len(v) < len(best)):
                best = v
        if best is None:
            return False
        w = best
    return len(w) == 1

def runs_ok(w, m, n):
    """cyclic word with isolated y's and x-runs in {floor(m/n), ceil(m/n)} (m >= n >= 1)."""
    if 'yy' in w + w[:1] or w.count('y') != n:
        return False
    i = w.index('y')
    ww = w[i + 1:] + w[:i + 1]          # rotate so that the word ends with y
    runs = [len(r) for r in ww.split('y')[:-1]]
    lo, hi = m // n, -(-m // n)
    return len(runs) == n and all(lo <= r <= hi for r in runs) and sum(runs) == m

# ---------------- Z/P * Z/2 normal forms ----------------
def gbar(w, P):
    syl = []
    for c in w:
        t = 'x' if c in 'xX' else 'y'
        e = 1 if c in 'xy' else -1
        mod = P if t == 'x' else 2
        if syl and syl[-1][0] == t:
            e2 = (syl[-1][1] + e) % mod
            syl.pop()
            if e2:
                syl.append((t, e2))
        else:
            e2 = e % mod
            if e2:
                syl.append((t, e2))
        while len(syl) >= 2 and syl[-1][0] == syl[-2][0]:
            t2, e1 = syl.pop()
            t3, e0 = syl.pop()
            e2 = (e0 + e1) % (P if t2 == 'x' else 2)
            if e2:
                syl.append((t2, e2))
    return syl

def cyc(syl, P):
    s = list(syl)
    while len(s) >= 2 and s[0][0] == s[-1][0]:
        t, e = s[0]
        mod = P if t == 'x' else 2
        e2 = (e + s[-1][1]) % mod
        s = s[1:-1]
        if e2:
            s = [(t, e2)] + s
            while len(s) >= 2 and s[0][0] == s[1][0]:
                t0, f0 = s[0]; t1, f1 = s[1]
                f = (f0 + f1) % (P if t0 == 'x' else 2)
                s = ([(t0, f)] if f else []) + s[2:]
    return s

def cyclen(w, P):
    return len(cyc(gbar(w, P), P))

def ell_type(w, P):
    """'a^e' / 'b' if rho0(w) is conjugate into a factor (non-trivially), 'hyp' otherwise, '1' if trivial."""
    s = cyc(gbar(w, P), P)
    if len(s) == 0:
        return '1'
    if len(s) == 1:
        return ('a^%d' % s[0][1]) if s[0][0] == 'x' else 'b'
    return 'hyp'

def prim_word(m, n):
    """a primitive element with abelianization exactly (m, n) (gcd 1)."""
    w = W(abs(m), abs(n))
    if m < 0:
        w = w.replace('x', 'X')
    if n < 0:
        w = w.replace('y', 'Y')
    return w

# ---------------- (C2) Gamma reduction of vectors ----------------
def gamma_reduce(m, n, P):
    """returns (m0, n0) in {+-e1, +-e2} or in F, reached from (m, n) by T^k, L^k, S."""
    while True:
        if m == 0 or n == 0:
            return (m, n)
        if 2 * abs(m) > P * abs(n):
            q = P * n
            r = m % abs(q)
            if 2 * r > abs(q):
                r -= abs(q)
            m = r
            continue
        if abs(n) > abs(m):
            q = 2 * m
            r = n % abs(q)
            if 2 * r > abs(q):
                r -= abs(q)
            n = r
            continue
        return (m, n)

def inF(v, P):
    m, n = v
    return n != 0 and abs(n) <= abs(m) and 2 * abs(m) <= P * abs(n)

# ---------------- (C3) matrices ----------------
def mmul(A, B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])

def minv(A):
    d = A[0]*A[3]-A[1]*A[2]
    return (A[3]*d, -A[1]*d, -A[2]*d, A[0]*d)

def mat(aut):
    a = ab(aut[0]); b = ab(aut[1])
    return (a[0], b[0], a[1], b[1])

def comp(s, t):
    return (sub(s, t[0]), sub(s, t[1]))

ID = ('x', 'y')

def lift(M):
    """an automorphism psi with mu(psi) = M (columns ab psi(x), ab psi(y)); Euclid on the first column."""
    A = M; post = ID
    if A[0]*A[3]-A[1]*A[2] == -1:
        A = mmul(A, (1, 0, 0, -1)); post = ('x', 'Y')
    seq = []
    while A[2] != 0:
        k = A[0] // A[2]
        A = mmul((1, -k, 0, 1), A); seq.append(('T', k))
        A = mmul((0, 1, -1, 0), A); seq.append(('S',))
    if A[0] == -1:
        A = mmul((-1, 0, 0, -1), A); seq.append(('N',))
    b = A[1]
    aut = ID
    for op in seq:
        if op[0] == 'T':
            g = ('x', 'y' + ('x' * op[1] if op[1] >= 0 else 'X' * (-op[1])))
        elif op[0] == 'S':
            g = ('y', 'X')
        else:
            g = ('X', 'Y')
        aut = comp(aut, g)
    aut = comp(aut, ('x', 'y' + ('x' * b if b >= 0 else 'X' * (-b))))
    aut = comp(aut, post)
    assert mat(aut) == M, (M, mat(aut))
    return aut

def in_sigma_exact(M, P):
    psi = lift(M)
    return ell_type(psi[0], P) == 'a^1' and ell_type(psi[1], P) == 'b'

def in_gamma_reduce(M, P):
    """Gamma membership through Theorem 1's reduction (column 1 to e1, then upper triangular test)."""
    G = M
    for _ in range(10000):
        m, n = G[0], G[2]
        if n == 0:
            break
        if m == 0:
            return False
        if 2 * abs(m) > P * abs(n):
            q = P * n; r = m % abs(q)
            if 2 * r > abs(q):
                r -= abs(q)
            k = (m - r) // (P * n)                  # T^-k on the left
            G = mmul((1, -k * P, 0, 1), G); continue
        if abs(n) > abs(m):
            q = 2 * m; r = n % abs(q)
            if 2 * r > abs(q):
                r -= abs(q)
            k = (n - r) // (2 * m)                  # L^-k on the left
            G = mmul((1, 0, -2 * k, 1), G); continue
        return False                                # column 1 is in F: hyperbolic
    # G = [[a, b], [0, d]]
    if G[0] != 1:
        return False
    return G[1] % P == 0 and G[3] in (1, -1)

def gamma_box(P, B, maxlen=60):
    gens = [(1, P, 0, 1), (1, -P, 0, 1), (1, 0, 2, 1), (1, 0, -2, 1), (1, -P, 0, -1)]
    seen = {(1, 0, 0, 1)}
    fr = [(1, 0, 0, 1)]
    for _ in range(maxlen):
        nf = []
        for M in fr:
            for g in gens:
                N2 = mmul(M, g)
                if max(abs(e) for e in N2) > 4 * B * P:   # entries only grow along reduced words (ping-pong);
                    continue                               # generous slack
                if N2 not in seen:
                    seen.add(N2); nf.append(N2)
        fr = nf
        if not fr:
            break
    return {M for M in seen if max(abs(e) for e in M) <= B}

# ---------------- (C4) (A, B) orbit ----------------
def in_orbit_AB(A, B, P):
    """(A, B) in Gamma.(1,1) (affine action T: (A, B-2A), L: (A-PB, B), R: (A, 2A-B)), by inverse ping-pong."""
    if A % P != 1 % P or B % 2 == 0:
        return False
    z0 = Fr(-P, 2); delta = Fr(P, 2 * (P - 1))
    z = Fr(-P * B, 2 * A)
    for _ in range(10000):
        if (z - z0) / P == int((z - z0) / P):       # z = z0 + kP: a pure T-word (k = 0: z = z0)
            return True
        if abs(z) >= P - delta:
            k = round(z / P)
            z = z - k * P
            if not (abs(z) <= delta or z == z0):
                return False
            continue
        if abs(z) <= delta and z != 0:
            iz = 1 / z
            j = round(iz / 2)
            iz2 = iz - 2 * j
            if iz2 == 0:
                return False
            z2 = 1 / iz2
            if not abs(z2) >= Fr(P, 2):
                return False
            z = z2
            continue
        return False
    raise RuntimeError('no termination')

def orbit_AB_bfs(P, NA):
    """BFS of the orbit of (1, 1) under T^{+-1}, L^{+-1} (R fixes (1, 1) and normalises H = <T, L>, so
    Gamma.(1,1) = H.(1,1)) inside the box max(|A|, |B|) <= NA.  Complete: along a reduced word in T, L the size
    max(|A|, |B|) never decreases (ping-pong), so every prefix of a word reaching a point of the box lies in the box."""
    seen = {(1, 1)}; fr = [(1, 1)]
    while fr:
        nf = []
        for (A, B) in fr:
            for v in ((A, B - 2 * A), (A, B + 2 * A), (A - P * B, B), (A + P * B, B)):
                if max(abs(v[0]), abs(v[1])) <= NA and v not in seen:
                    seen.add(v); nf.append(v)
        fr = nf
    return seen

def main():
    print('# Round 43 twfam: python3 experiments/round43_twfam_sigma.py %d %d %d' % (N, BOX, NA))
    # (C1)
    cnt = 0
    for m in range(0, N + 1):
        for n in range(0, N + 1):
            if gcd(m, n) != 1:
                continue
            w = W(m, n)
            assert set(w) <= set('xy') and ab(w) == (m, n)
            assert whitehead_primitive(w), (m, n, w)
            if m >= n >= 1:
                assert runs_ok(w, m, n), (m, n, w)
            elif n > m >= 1:
                assert runs_ok(swap(w), n, m), (m, n, w)
            cnt += 1
    print('C1 Christoffel words: %d coprime (m, n) with 0 <= m, n <= %d: positive, ab = (m, n), primitive '
          '(Whitehead), isolated minority letter, runs in {floor, ceil}: OK' % (cnt, N))
    for P in (5, 7):
        # (C2)
        stats = {'e': 0, 'F': 0}; maxF = 0
        for m in range(-N, N + 1):
            for n in range(-N, N + 1):
                if gcd(m, n) != 1:
                    continue
                v0 = gamma_reduce(m, n, P)
                w = prim_word(m, n)
                t = ell_type(w, P)
                if v0 in ((1, 0), (-1, 0)):
                    assert t == ('a^1' if v0 == (1, 0) else 'a^%d' % (P - 1)), (P, m, n, v0, t)
                    stats['e'] += 1
                elif v0 in ((0, 1), (0, -1)):
                    assert t == 'b', (P, m, n, v0, t)
                    stats['e'] += 1
                else:
                    assert inF(v0, P), (P, m, n, v0)
                    assert t == 'hyp' and cyclen(w, P) == 2 * abs(v0[1]), (P, m, n, v0, t)
                    stats['F'] += 1
                    maxF = max(maxF, abs(v0[1]))
                # the fundamental region itself: words W(m0, n0) are hyperbolic of length 2|n0|
        for m0 in range(-N, N + 1):
            for n0 in range(1, N + 1):
                if gcd(m0, n0) == 1 and inF((m0, n0), P):
                    w = prim_word(m0, n0)
                    assert ell_type(w, P) == 'hyp' and cyclen(w, P) == 2 * n0
        print('C2 P=%d: primitive (m, n), |m|, |n| <= %d: %d reduce to +-e1/+-e2 (elliptic, type a^(+-1) resp. b), '
              '%d reduce into F (hyperbolic, cyclic syllable length 2|n0|): OK' % (P, N, stats['e'], stats['F']))
        # (C3)
        insig = set(); ingam = set(); tot = 0
        for a in range(-BOX, BOX + 1):
            for b in range(-BOX, BOX + 1):
                for c in range(-BOX, BOX + 1):
                    for d in range(-BOX, BOX + 1):
                        if a * d - b * c not in (1, -1):
                            continue
                        M = (a, b, c, d); tot += 1
                        s = in_sigma_exact(M, P)
                        g = in_gamma_reduce(M, P)
                        assert s == g, (P, M, s, g)
                        if s:
                            insig.add(M)
        gb = gamma_box(P, BOX)
        assert gb == insig, (P, len(gb), len(insig), sorted(gb ^ insig)[:5])
        print('C3 P=%d: %d matrices in GL2(Z) with entries <= %d; exact Sigma-membership (lift + Z/P*Z/2 test) = '
              'Gamma-membership by Theorem 1 reduction = BFS of Gamma: %d matrices, 0 differences' % (P, tot, BOX, len(insig)))
        # (C4)
        orb = orbit_AB_bfs(P, NA)
        cand = []; ninorb = 0; nall = 0
        for A in range(-NA, NA + 1):
            for B in range(-NA, NA + 1):
                if A % P != 1 or B % 2 == 0 or gcd(A, B) != 1:
                    continue
                nall += 1
                r = in_orbit_AB(A, B, P)
                assert r == ((A, B) in orb), (P, A, B)
                ninorb += r
                if not r and abs(A - B) == 1:
                    cand.append((abs(A) + abs(B), A, B))
        cand.sort()
        print('C4 P=%d: (A, B) with A = 1 mod P, B odd, gcd = 1, |A|, |B| <= %d: %d pairs, %d in Gamma.(1,1) '
              '(ping-pong = BFS); first |A-B| = 1 pairs NOT Nielsen equivalent to (x, y): %s'
              % (P, NA, nall, ninorb, [(A, B) for _, A, B in cand[:6]]))
        if P == 5:
            for (A, B) in ((6, 5), (6, 7), (-4, -3), (-4, -5)):
                print('   (x^%d, y^%d) Nielsen-equivalent to (x, y) in G_5: %s' % (A, B, in_orbit_AB(A, B, P)))
    print('ALL CHECKS PASSED')

if __name__ == '__main__':
    main()
