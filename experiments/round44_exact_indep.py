#!/usr/bin/env python3
# Round 44, track exact: independent re-check of the CAPCLOSED lines of round44_exact_shell.py capvertex (research/round-44-exact.md §1.5).
# usage: python3 round44_exact_indep.py CAPVERTEX_OUTPUT
# independent re-check (written from the definitions, no shared code) of the CAPCLOSED pairs: u strongly reduced (Dehn-reduced, no 3-site),
# v Dehn-reduced, u not a proper power, the class C(7) \ P3 with 2P2 < n
import sys
def inv(w): return w[::-1].swapcase()
def cycred(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase(): out.pop()
        else: out.append(c)
    w = ''.join(out)
    while len(w) > 1 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w
def rels(W):
    n = len(W); return sorted({v[i:] + v[:i] for v in (W, inv(W)) for i in range(n)})
def subwords(R):
    return {r[i:j] for r in R for i in range(len(r)) for j in range(i + 1, len(r) + 1)} | {(r + r)[i:i + l] for r in R for i in range(len(r)) for l in range(1, len(r) + 1)}
def piece_set(R):
    P = set()
    for a in R:
        for b in R:
            if a == b: continue
            k = 0
            while k < len(a) and a[k] == b[k]: k += 1
            for l in range(1, k + 1): P.add(a[:l])
    return P
def min_pieces(b, P):  # least number of pieces whose product is b (DP, no greedy assumption)
    INF = 99; best = [0] + [INF] * len(b)
    for j in range(1, len(b) + 1):
        for i in range(j):
            if best[i] + 1 < best[j] and b[i:j] in P: best[j] = best[i] + 1
    return best[len(b)]
def Pk(R, P, k):
    return max(max((l for l in range(1, len(r) + 1) if min_pieces(r[:l], P) <= k), default=0) for r in R)
def dehn_reduced(z, SW, n):
    N = len(z); zz = z + z
    return not any(zz[p:p + l] in SW for p in range(N) for l in range(n // 2 + 1, min(N, n) + 1))
def three_site(z, R, P):
    N = len(z); zz = z + z
    for p in range(N):
        for l in range(1, min(N, len(R[0])) + 1):
            a = zz[p:p + l]
            for r in R:
                if r.startswith(a) and len(a) < len(r) and min_pieces(r[len(a):], P) <= 3: return True
    return False
def proper_power(w):
    n = len(w); return any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))
ok = bad = 0
for ln in open(sys.argv[1]):
    f = ln.split()
    if not f or f[0] != 'CAPCLOSED': continue
    W, u, v = f[2], f[13], f[15]
    R = rels(W); n = len(W); P = piece_set(R); SW = subwords(R)
    P2, P3, P6 = Pk(R, P, 2), Pk(R, P, 3), Pk(R, P, 6)
    checks = {'C(7)': P6 < n, 'not P3': 2 * P3 >= n, '2P2<n': 2 * P2 < n, 'u cyc. reduced': cycred(u) == u, 'v cyc. reduced': cycred(v) == v,
              'u Dehn-reduced': dehn_reduced(u, SW, n), 'u no 3-site': not three_site(u, R, P), 'v Dehn-reduced': dehn_reduced(v, SW, n),
              'u not a proper power': not proper_power(u)}
    good = all(checks.values()); ok += good; bad += not good
    print('INDEP W %s u %s v %s: n %d P2 %d P3 %d P6 %d %s' % (W, u, v, n, P2, P3, P6, 'all checks pass' if good else [k for k, x in checks.items() if not x]))
print('# independent check: %d pass, %d fail' % (ok, bad))
