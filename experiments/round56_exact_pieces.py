#!/usr/bin/env python3
"""Round 56, track exact (research/round-56-exact.md section 4): piece data of relators, as in R49's engine (Rl): m = P_1 (longest
piece), P_k (greedy longest product of k pieces), n - P_3, and for a length bound L and sigma the quantities g_max = L - sigma (n - P_3),
n - 2m, n - P_2, n - m, used by the applicability conditions of Theorems G, G=, G^O and Lemma NP.
usage: round56_exact_pieces.py FILE L SIGMA   (FILE lines "W ..." ; W the first token)"""
import sys
def cinv(c): return {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}[c]
def winv(w): return ''.join(cinv(c) for c in reversed(w))
def data(W):
    n = len(W); R = set()
    for i in range(n):
        R.add(W[i:] + W[:i]); v = winv(W); R.add(v[i:] + v[:i])
    rot = sorted(R); cnt = {}
    for r in rot:
        for l in range(1, n + 1): cnt[r[:l]] = cnt.get(r[:l], 0) + 1
    mp = []
    for r in rot:
        row = []
        for p in range(n):
            q = r[p:] + r[:p]; l = 0
            while l < n and cnt.get(q[:l + 1], 0) >= 2: l += 1
            row.append(l)
        mp.append(row)
    P = [0] * 9
    for i in range(len(rot)):
        pos = 0
        for k in range(1, 9):
            if pos < n: pos = min(n, pos + mp[i][pos % n])
            P[k] = max(P[k], pos)
    return n, P
if __name__ == '__main__':
    fn, L, sig = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for l in open(fn):
        t = l.split()
        if not t or t[0].startswith('#'): continue
        W = t[0]; n, P = data(W); m = P[1]; g = L - sig * (n - P[3])
        print('W %s n %d m %d P2 %d P3 %d gmax %d  n-2m %d n-P2 %d n-m %d  2gmax<n %s  gmax<n-P2 %s  gmax<n-m %s  n-2m>gmax %s' % (
            W, n, m, P[2], P[3], g, n - 2 * m, n - P[2], n - m, 2 * g < n, g < n - P[2], g < n - m, n - 2 * m > g))
