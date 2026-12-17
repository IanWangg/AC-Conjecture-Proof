#!/usr/bin/env python3
"""Round 57, track exact (research/round-57-exact.md section 1.5): independent re-check, from the definitions (no code shared
with the C++ engines or with round54_exact_tau.py), of the small-cancellation facts the swap certification uses:

  for each pair (W, u) at cap L:  C(7) (P6 < n), 2 P2 < n, u cyclically and Dehn-reduced and not a proper power,
  sigma_max = floor(L / (n - P3)) (each v-shell has a run >= n - P3 on v, runs are disjoint), and
  tau_max <= 1: no two letter-disjoint 3-site occurrences in u (an occurrence is a cyclic subword a of u with a b = r a cyclic
  conjugate of W or W^-1, |a| < n, b a product of <= 3 pieces; a u-shell's run on u is such an occurrence, runs of distinct
  shells are disjoint); and no occurrence is all of u (the swapped test's whole-word case, research/round-57-exact.md 1.3).

usage: round57_exact_check.py FILE     FILE lines: 'CERT3 tag W s u u u lines k ...' (swap input) or 'tag W u k'
L is 27 for tag b27 and 26 for tags b25lam5 / b26lam5 (or given as a 5th field 'L=..').  Prints one line per pair, then a tally;
pairs with any other tag (e.g. 'p140', 'f3') get 'PIECES' lines: their piece data only, the U3SITE criteria are not applied."""
import sys

def inv(w): return w[::-1].swapcase()

def rels(W):
    return sorted({c[i:] + c[:i] for c in (W, inv(W)) for i in range(len(W))})

def pieces(R):
    P = set()
    for a in R:
        for b in R:
            if a != b:
                k = 0
                while k < len(a) and a[k] == b[k]: k += 1
                P.update(a[:l] for l in range(1, k + 1))
    return P

def npieces(b, P):  # least number of pieces with product b (0 for the empty word), by dynamic programming
    INF = 10 ** 6; best = [0] + [INF] * len(b)
    for j in range(1, len(b) + 1):
        for i in range(j):
            if best[i] + 1 < best[j] and b[i:j] in P: best[j] = best[i] + 1
    return best[len(b)]

def Pk(R, P, k):  # longest prefix of a relator that is a product of <= k pieces (every subword is a prefix of a cyclic conjugate)
    return max(l for r in R for l in range(0, len(r) + 1) if npieces(r[:l], P) <= k)

def cycred(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase(): out.pop()
        else: out.append(c)
    w = ''.join(out)
    while len(w) > 1 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w

def dehn_reduced(z, R, n):  # no cyclic subword of z of length > n/2 is a subword of a relator
    N = len(z); zz = z * (2 + n // max(N, 1))
    subs = {r[:l] for r in R for l in range(1, n + 1)}
    return not any(zz[p:p + l] in subs for p in range(N) for l in range(n // 2 + 1, n + 1))

def occurrences(u, R, P):  # 3-site occurrences in cyclic u: (start, length)
    N = len(u); uu = u * 3; occ = []
    for p in range(N):
        for l in range(1, min(N, len(R[0]) - 1) + 1):
            a = uu[p:p + l]
            if any(r.startswith(a) and npieces(r[l:], P) <= 3 for r in R): occ.append((p, l))
    return occ

def disjoint(o1, o2, N):
    s1 = {(o1[0] + t) % N for t in range(o1[1])}; s2 = {(o2[0] + t) % N for t in range(o2[1])}
    return not (s1 & s2)

def proper_power(w):
    n = len(w); return any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))

LDEF = {'b27': 27, 'b25lam5': 26, 'b26lam5': 26}
cnt = {}; bad = 0
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0].startswith('#'): continue
    if f[0] == 'CERT3': tag, W, u, k = f[1], f[2], f[f.index('u') + 1], f[f.index('lines') + 1]
    else: tag, W, u, k = f[0], f[1], f[2], f[3]
    L = LDEF.get(tag)
    for x in f:
        if x.startswith('L='): L = int(x[2:])
    R = rels(W); n = len(W); P = pieces(R)
    P2, P3, P6 = Pk(R, P, 2), Pk(R, P, 3), Pk(R, P, 6)
    m = max(len(p) for p in P)
    occ = occurrences(u, R, P); N = len(u)
    tau2 = any(disjoint(a, b, N) for i, a in enumerate(occ) for b in occ[i + 1:])
    smax = L // (n - P3)
    ok = {'C7': P6 < n, '2P2<n': 2 * P2 < n, 'u_cycred': cycred(u) == u, 'u_dehn': dehn_reduced(u, R, n),
          'u_notpower': not proper_power(u), 'sigma_max<=3': smax <= 3, 'u3site': len(occ) > 0, 'tau<=1': not tau2,
          'u_not_whole_3site': not any(l == N for p, l in occ)}   # Round 49's engine skips a tile covering the whole word
    good = all(ok.values()); cnt[tag] = cnt.get(tag, 0) + 1
    verdict = ('OK' if good else 'FAIL') if tag in LDEF else 'PIECES'   # other tags: piece data only (no U3SITE criteria)
    bad += verdict == 'FAIL'
    print('%s %s W %s u %s lines %s n %d m %d P2 %d P3 %d P6 %d L %d sigma_max %d occ3 %d tau_max %s %s' % (
        verdict, tag, W, u, k, n, m, P2, P3, P6, L, smax, len(occ), '>=2' if tau2 else '1',
        ' '.join(x for x, v in ok.items() if not v)))
print('# pairs %s failures %d' % (cnt, bad))
