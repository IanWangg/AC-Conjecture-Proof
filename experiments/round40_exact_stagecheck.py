#!/usr/bin/env python3
"""Round 40, track exact: numerical sanity check of the brick-wall stage algebra in the proof of Theorem 3 (research/round-40-exact.md §1.2).
Not a proof: random brick walls (n = 3..9), stage lengths S1, S2, S3_j, S4_j, S5, S6 computed from the boundary words of the proof after
the weighted-cycle-lemma relabelling, compared with max(|u|, |v|) + E*.  Usage: python3 round40_exact_stagecheck.py"""
import random
random.seed(1)
def stages(n, a, c, s, t, g, h, Wl):
    L = []
    u = sum(a); v = sum(c)
    idx = lambda k: k % n
    # S1
    L.append(u - a[0] + s[idx(-1)] + h[idx(-1)] + g[0] + s[0])
    # S2
    L.append(u - a[0] - a[1] + s[idx(-1)] + h[idx(-1)] + g[0] + h[0] + g[1] + s[1])
    for j in range(1, n - 1):        # S3_j: [s_n h_n t_n] c_1..c_j [t_j g_{j+1} s_{j+1}] a_{j+2}..a_n  (0-based: c[0..j-1], a[j+1..n-1])
        L.append(s[n-1] + h[n-1] + t[n-1] + sum(c[:j]) + t[j-1] + g[j] + s[j] + sum(a[j+1:]))
        if j <= n - 3:               # S4_j
            L.append(s[n-1] + h[n-1] + t[n-1] + sum(c[:j]) + t[j-1] + g[j] + h[j] + g[j+1] + s[j+1] + sum(a[j+2:]))
    # S5: c_1..c_{n-2} t_{n-2} g_{n-1} h_{n-1} g_n h_n t_n
    L.append(sum(c[:n-2]) + t[n-3] + g[n-2] + h[n-2] + g[n-1] + h[n-1] + t[n-1])
    # S6: c_1..c_{n-1} t_{n-1} g_n h_n t_n
    L.append(sum(c[:n-1]) + t[n-2] + g[n-1] + h[n-1] + t[n-1])
    return L
bad = 0; tests = 0
for it in range(20000):
    n = random.randint(3, 9); m = random.randint(1, 6); Wl = random.randint(4 * m + 1, 12 * m)
    s = [random.randint(1, m) for _ in range(n)]; t = [random.randint(1, m) for _ in range(n)]
    g = [random.randint(1, m) for _ in range(n)]; h = [random.randint(1, m) for _ in range(n)]
    # O_k = a_k s_k g_k h_{k-1} s_{k-1}; I_k = c_k t_k h_k g_k t_{k-1}   (0-based k)
    Oe = [[s[k], g[k], h[k-1], s[k-1]] for k in range(n)]; Ie = [[t[k], h[k], g[k], t[k-1]] for k in range(n)]
    a = [Wl - sum(e) for e in Oe]; c = [Wl - sum(e) for e in Ie]
    if min(a + c) < 1: continue
    P = [0] * 5
    for e in Oe + Ie:
        for j in range(1, 5):
            for st in range(0, 5 - j): P[j] = max(P[j], sum(e[st:st + j]))
    mm = P[1]
    Es = max(2 * mm, P[2], 2 * P[4] - Wl, 2 * P[4] + 2 * P[3] - 2 * Wl, 2 * P[4] + 2 * mm - Wl, 2 * P[4] + 2 * P[3] + 2 * mm - 2 * Wl, 2 * P[4] + 2 * P[2] + 2 * mm - 2 * Wl)
    # weighted cycle lemma: x_i = c_i - a_{i+1} + phi(i+1) - phi(i), phi(k) = t_{k-1} + g_k + s_k; choose start after the max prefix sum
    phi = [t[k-1] + g[k] + s[k] for k in range(n)]
    x = [c[i] - a[(i+1) % n] + phi[(i+1) % n] - phi[i] for i in range(n)]
    pre = [0]
    for i in range(n): pre.append(pre[-1] + x[i])
    k = max(range(n), key=lambda q: pre[q])
    r = lambda arr: arr[k:] + arr[:k]
    a2, c2, s2, t2, g2, h2 = r(a), r(c), r(s), r(t), r(g), r(h)
    u, v = sum(a), sum(c)
    for Lst in stages(n, a2, c2, s2, t2, g2, h2, Wl):
        tests += 1
        if Lst > max(u, v) + Es: bad += 1
print('stage checks', tests, 'violations', bad)
