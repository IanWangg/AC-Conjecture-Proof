#!/usr/bin/env python3
"""Round 50 en §1.5, check (c) (experiments/round50_en_segcheck.py): every factor R of the M+ / M- pieces of tau = N(V') (V' a clean rotation of a slice word) whose
segment Sigma_R has no good literal stretch letter strictly inside must have cost(Sigma_R) >= c(|R|) from the local-search table.
Also reports the largest such |R| met and the smallest slack cost - c(|R|).
usage: round50_en_segcheck.py n SLICE_FILE results/round50_en_xfree.txt"""
import sys
IMG = {'x': [3,5,2,5,3,5], 'X': [5,2,5,3,5,2], 'y': [5,2], 'Y': [3,5]}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def w(s): return 1 if s == 5 else min(s, 5 - s)
def table(f, header):
    lines = open(f).read().split('\n'); i = lines.index(header)
    for line in lines[i + 1:]:
        if line.startswith('min cost by length:'):
            return {int(a): int(b) for a, b in (t.split(':') for t in line.split(':', 1)[1].split())}
def reduce_groups(word):
    """stack entries: [value, creator_pos, last_member_pos, letter, sylidx, merged]; sigma list of (syl, letter idx)"""
    sig = []; st = []
    for i, c in enumerate(word):
        for k, s in enumerate(IMG[c]):
            pos = len(sig); sig.append((s, i))
            if st and ((st[-1][0] == 5) == (s == 5)):
                if s == 5: st.pop()
                else:
                    e = (st[-1][0] + s) % 5
                    if e == 0: st.pop()
                    else: st[-1][0] = e; st[-1][2] = pos; st[-1][5] = True
            else: st.append([s, pos, pos, i, k, False])
    return sig, st
def main():
    n = int(sys.argv[1]); words = [l.split()[0] for l in open(sys.argv[2]) if l.strip()]
    cx, cX = table(sys.argv[3], '## round50_en_xfree x 221 90 10 1'), table(sys.argv[3], '## round50_en_xfree X 221 90 10 1')
    Pp, Pm, J1, J2 = IMG['x'], IMG['X'], [3,5,4,5,3,5,2], [5,2,5,3,5,4,5,3,5]
    T = Pp * (n - 2) + J1 + Pm * (n - 3) + J2; LT = len(T)
    # cyclic position sets of M+ and M-
    Mp = set((LT - 3 + i) % LT for i in range(6 * (n - 2) + 5))
    Mm = set((6 * (n - 2) + 3 + i) % LT for i in range(6 * (n - 3) + 9))
    assert len(Mp & Mm) == 0
    rot = {}
    for p in range(LT): rot.setdefault(tuple(T[p:] + T[:p]), []).append(p)
    mid = {}
    for p in range(LT):
        R = T[p:] + T[:p]
        if R[0] != 5: mid.setdefault(tuple(R[1:]), []).append(p)
    viol = 0; checked = 0; maxlen = {0: 0, 1: 0}; minslack = {0: 10 ** 9, 1: 10 ** 9}; rots = 0
    for V in words:
        m = len(V)
        for r in range(m):
            W = V[r:] + V[:r]
            sig, st = reduce_groups(W); syl = tuple(e[0] for e in st)
            if syl in rot: cands = [(p, 0) for p in rot[syl]]; off = 0
            elif len(syl) == LT + 1 and syl[0] != 5 and syl[-1] != 5 and syl[1:-1] in mid:
                cands = [(p, 1) for p in mid[syl[1:-1]] if (syl[0] + syl[-1]) % 5 == T[p]]
            else: continue
            rots += 1
            # prefix sums
            sw = [0]
            for s, _ in sig: sw.append(sw[-1] + w(s))
            tw = [0]
            for e in st: tw.append(tw[-1] + w(e[0]))
            ycnt = [0]
            for c in W: ycnt.append(ycnt[-1] + (c in 'yY'))
            for SLi, SL in ((0, 'x'), (1, 'X')):
                good = [0] * m
                lit = set()
                for k in range(len(st) - 5):
                    e = st[k]
                    if not e[5] and e[4] == 0 and W[e[3]] == SL and all(st[k + t][3] == e[3] and st[k + t][4] == t and not st[k + t][5] for t in range(6)):
                        lit.add(e[3])
                for i in lit:
                    if 0 < i < m - 1 and not (W[i - 1] in 'yY' and W[i + 1] == INV[W[i - 1]]): good[i] = 1
                gp = [0]
                for g in good: gp.append(gp[-1] + g)
                cost_t = cx if SLi == 0 else cX
                for (p, split) in cands:
                    # positions of tau entries k (k = 0..len(st)-1) in cyclic T: split form shifts by one, ends are partial
                    def tpos(k): return (p + k - split) % LT
                    inM = [(not split or 0 < k < len(st) - 1) and (tpos(k) in (Mp if SLi == 0 else Mm)) for k in range(len(st))]
                    k = 0
                    while k < len(st):
                        if not inM[k]: k += 1; continue
                        a = k
                        while k < len(st) and inM[k]: k += 1
                        b = k   # piece [a, b)
                        for s0 in range(a, b):
                            for e0 in range(s0 + 1, b + 1):
                                S = st[s0][1]; E = st[e0 - 1][2]
                                li, lj = sig[S][1], sig[E][1]
                                hasgood = gp[lj] - gp[li + 1] > 0 if lj > li + 1 else False
                                if hasgood: continue
                                L = e0 - s0
                                cost = (sw[E + 1] - sw[S]) - (tw[e0] - tw[s0]) + 6 * (ycnt[lj + 1] - ycnt[li])
                                checked += 1
                                need = cost_t.get(L)
                                if need is None or cost < need:
                                    viol += 1
                                    if viol <= 5: print('VIOLATION', V, r, SL, L, cost, need)
                                else:
                                    maxlen[SLi] = max(maxlen[SLi], L); minslack[SLi] = min(minslack[SLi], cost - need)
    print(f'n={n}: words {len(words)}, clean rotations {rots}, good-literal-free factors checked {checked}, violations {viol}; '
          f'longest such factor x-side {maxlen[0]}, X-side {maxlen[1]}; min slack {minslack}')
main()
