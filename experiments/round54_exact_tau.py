#!/usr/bin/env python3
"""Round 54, track exact: independent check of the u-shell bound tau (research/round-54-exact.md section 4).

A u-shell is a region with one run s on u and i = 3 interior edges; its relator is s c with c the three interior edges (pieces), so s
is a 3-site occurrence of the cyclic word u (or of u^-1, depending on the reading direction): a cyclic subword s of u^{+-1} that is a
prefix r[0, l) of a rotation r of W^{+-1} whose complement r[l, n) is a product of <= 3 pieces.  Distinct u-shells have disjoint
u-runs, so tau <= the largest number of pairwise disjoint 3-site occurrences (letters of the cyclic word u).  This program lists
ALL occurrences (every length, not only maximal ones; both orientations, mapped to positions of u) and computes that maximum by
brute force.  Pieces: common prefixes of two distinct rotations of W^{+-1}; the least number of pieces covering a word is found
greedily (subwords of pieces are pieces).
usage: round54_exact_tau.py FILE      (CERT3 lines: W = 3rd field, u = field after 'u')
"""
import sys, itertools

def inv(w): return w[::-1].swapcase()

def rels(W):
    n = len(W); R = set()
    for v in (W, inv(W)):
        for i in range(n): R.add(v[i:] + v[:i])
    return sorted(R)

def piece_len_table(R):
    # longest piece starting at each position of each r: longest common prefix of r[p:]+... with another rotation
    n = len(R[0]); pref = {}
    for r in R:
        for l in range(1, n + 1): pref.setdefault(r[:l], set()).add(r)
    def lp(word):
        # longest prefix of word that is a prefix of two distinct relators
        k = 0
        while k < len(word) and len(pref.get(word[:k + 1], ())) >= 2: k += 1
        return k
    return lp

def pieces_needed(word, lp):
    k = 0; pos = 0
    while pos < len(word):
        a = lp(word[pos:])
        if a == 0: return 99
        pos += a; k += 1
    return k

def occurrences(W, u):
    R = rels(W); n = len(W); lp = piece_len_table(R); N = len(u)
    occ = set()
    for orient, w in ((1, u), (-1, inv(u))):
        ww = w + w
        for p in range(N):
            for l in range(1, min(N, n) + 1):
                s = ww[p:p + l]
                for r in R:
                    if r.startswith(s) and pieces_needed(r[l:], lp) <= 3:
                        # letters of u covered: positions p..p+l-1 of w; map to u's positions
                        cov = frozenset(((p + t) % N) if orient == 1 else ((N - 1 - (p + t)) % N) for t in range(l))
                        occ.add(cov); break
    return occ

def max_disjoint(occ):
    occ = sorted(occ, key=len)
    best = 0
    def rec(i, used, cnt):
        nonlocal best
        best = max(best, cnt)
        for j in range(i, len(occ)):
            if not (occ[j] & used): rec(j + 1, used | occ[j], cnt + 1)
    rec(0, frozenset(), 0)
    return best

def main():
    tot = {}
    for ln in open(sys.argv[1]):
        f = ln.split()
        if not f or f[0] != 'CERT3': continue
        W = f[2]; u = f[f.index('u') + 1]
        occ = occurrences(W, u)
        # keep only minimal occurrences for the disjointness count (supersets cannot help)
        mins = [o for o in occ if not any(o2 < o for o2 in occ)]
        t = max_disjoint(mins)
        tot[t] = tot.get(t, 0) + 1
        print('TAU W %s u %s occurrences %d minimal %d tau_max %d' % (W, u, len(occ), len(mins), t), flush=True)
    print('# tau_max counts', tot)

if __name__ == '__main__':
    main()
