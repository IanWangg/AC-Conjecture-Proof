#!/usr/bin/env python3
"""Round 42, track exact: two-region ladders with balanced columns (|a_i| = |c_i|), the configuration in which the peeling bound of
Theorem 3 gives excess |f_0| + |f_1| (up to 2m).  Search: random P3 words W (not proper powers); for every element r1 of R and every
split r1 = a1 f1 c1^-1 f0^-1 with f0, f1 nonempty pieces and |a1| = |c1|, every element r2 = a2 f0 c2^-1 f1^-1 of R with |a2| = |c2|;
u = a1 a2, v = c1 c2 (then u = f0 (c1 c2) f0^-1 in G_W).  Kept if u, v are cyclically reduced, Dehn-reduced, distinct cyclic words up to
inversion.  Output lines "W u v CMAX" for `open42 --mincap` (least cap joining u and v) and a side file with the ladder data.
usage: ladder2.py SEED NWORDS NMIN NMAX OUT.in OUT.data"""
import sys, random
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def winv(w): return ''.join(INV[c] for c in reversed(w))
def fred(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    return ''.join(st)
def cred(w):
    w = fred(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def canon(w):
    iv = winv(w); return min(min(w[i:] + w[:i] for i in range(len(w))), min(iv[i:] + iv[:i] for i in range(len(iv))))
def ppow(w): n = len(w); return any(n % d == 0 and w == w[d:] + w[:d] for d in range(1, n))
def lcp(a, b):
    k = 0
    while k < len(a) and k < len(b) and a[k] == b[k]: k += 1
    return k
def rels(W):
    n = len(W); return sorted(set([W[i:] + W[:i] for i in range(n)] + [winv(W)[i:] + winv(W)[:i] for i in range(n)]))
def pieceinfo(W):
    R = rels(W); n = len(W)
    # longest piece starting at each position of each element: max lcp with any other element
    e = {}
    for r in R:
        e[r] = [max(lcp(r[i:] + r[:i], s) if (r[i:] + r[:i]) != s else 0 for s in R) for i in range(n)]
    def Pk(k):
        best = 0
        for r in R:
            for i in range(n):
                p, tot = i, 0
                for _ in range(k):
                    l = e[r][p % n]
                    if l == 0: break
                    tot += l; p += l
                best = max(best, min(tot, n))
        return best
    m = max(max(v) for v in e.values()); return R, m, Pk(2), Pk(3), Pk(4)
def is_piece(f, R):
    return sum(1 for r in R if r.startswith(f)) >= 2
def dehn_reduced(u, R, n):
    L = len(u); uu = u * 3
    subs = set()
    for r in R:
        for i in range(n):
            for l in range(n // 2 + 1, n + 1): subs.add(r[i:i + l] if i + l <= n else None)
    subs.discard(None)
    allsub = set()
    for r in R:
        rr = r + r
        for i in range(n):
            for l in range(n // 2 + 1, n + 1): allsub.add(rr[i:i + l])
    for i in range(L):
        for l in range(n // 2 + 1, min(L, n) + 1):
            if uu[i:i + l] in allsub: return False
    return True
def cyclic_reduced(w): return len(w) > 0 and fred(w) == w and w[0] != INV[w[-1]]
def main():
    seed, NW, NMIN, NMAX, fin, fdat = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
    rng = random.Random(seed); out = []; seen = set(); ntried = 0; np3 = 0
    with open(fin, 'w') as fo, open(fdat, 'w') as fd:
        while ntried < NW:
            n = rng.randint(NMIN, NMAX)
            W = ''.join(rng.choice('xXyY') for _ in range(n)); W = cred(W)
            if len(W) < NMIN or ppow(W) or set(W) <= set('xX') or set(W) <= set('yY'): continue
            ntried += 1; n = len(W)
            R, m, P2, P3, P4 = pieceinfo(W)
            if not 2 * P3 < n: continue
            np3 += 1
            for r1 in R:
                for p in range(1, m + 1):
                    for q in range(1, m + 1):
                        if (n - p - q) % 2 or n - p - q < 2: continue
                        k = (n - p - q) // 2
                        a1, f1, c1p, f0p = r1[:k], r1[k:k + p], r1[k + p:2 * k + p], r1[2 * k + p:]
                        f0, c1 = winv(f0p), winv(c1p)
                        if not (is_piece(f1, R) and is_piece(f0, R)): continue
                        for r2 in R:
                            if r2[k:k + q] != f0 or r2[2 * k + q:] != winv(f1): continue
                            a2, c2 = r2[:k], winv(r2[k + q:2 * k + q])
                            u, v = a1 + a2, c1 + c2
                            if not (cyclic_reduced(u) and cyclic_reduced(v)): continue
                            if canon(u) == canon(v): continue
                            if not (dehn_reduced(u, R, n) and dehn_reduced(v, R, n)): continue
                            key = (canon(W), canon(u), canon(v))
                            if key in seen: continue
                            seen.add(key)
                            cmax = min(60, len(u) + 2 * m + 2)
                            fo.write(f"{W} {u} {v} {cmax} 3000000\n")
                            fd.write(f"{W} {u} {v} n {n} m {m} P2 {P2} P3 {P3} P4 {P4} f0 {f0} f1 {f1} a1 {a1} c1 {c1} a2 {a2} c2 {c2} sides {p + q}\n")
    print(f"# ladder2: words tried {ntried}, P3 {np3}, configurations {len(seen)}")
main()
