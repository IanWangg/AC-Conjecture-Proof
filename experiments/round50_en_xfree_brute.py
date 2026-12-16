#!/usr/bin/env python3
"""Round 50 en (experiments/round50_en_xfree_brute.py). Independent brute force for the x-free (X-free) factor bound (round-50-en §1.2), small budgets only.
Enumerates segments Sigma_R = (suffix of a letter image)(full images)(prefix of an image), consecutive letters not inverse,
reduces each prefix from scratch (no incremental stack, no memo, no return cost), and keeps a branch while
cost + 2*w(junk) <= B and every literal stretch letter can still be reached (2*(w(above)+1)).  Reports the maximal |R| of a
P^inf-factor reduction without a literal stretch letter (MODE 0) and the minimal cost per length."""
import sys
IMG = {0: [3,5,2,5,3,5], 1: [5,2,5,3,5,2], 2: [5,2], 3: [3,5]}
def w(s): return 1 if s == 5 else min(s, 5 - s)
def isA(s): return s != 5
def reduce(syls):
    st = []   # entries (value, origin) origin = (letter idx, syl idx) or None if merged
    for (s, o) in syls:
        if st and isA(st[-1][0]) == isA(s):
            if not isA(s): st.pop()
            else:
                e = (st[-1][0] + s) % 5; st.pop()
                if e: st.append((e, None))
        else: st.append((s, o))
    return st
def main():
    SL = 0 if sys.argv[1] == 'x' else 1; B = int(sys.argv[2]); P = IMG[SL]
    best = {}; maxlen = [-1]
    def evaluate(letters, first_s, cut):
        # syllable list of the segment; cut = number of syllables of the last letter included
        syls = []
        for i, l in enumerate(letters):
            img = IMG[l]
            lo = first_s if i == 0 else 0
            hi = cut if i == len(letters) - 1 else len(img)
            for j in range(lo, hi): syls.append((img[j], (i, j)))
        tot = sum(w(s) for s, _ in syls); st = reduce(syls)
        loss = tot - sum(w(s) for s, _ in st); cost = loss + 6 * sum(1 for l in letters if l >= 2)
        return st, cost
    def match(st, phi0):
        k = 0
        while k < len(st) and st[k][0] == P[(phi0 + k) % 6]: k += 1
        return k
    def intact_positions(st, letters):
        out = []
        for p in range(len(st) - 5):
            o = st[p][1]
            if o is None or o[1] != 0 or letters[o[0]] != SL: continue
            if all(st[p + t][1] == (o[0], t) for t in range(6)): out.append(p)
        return out
    sys.setrecursionlimit(10000)
    def rec(letters, first_s, phi0):
        last = letters[-1]; img = IMG[last]
        lo = first_s if len(letters) == 1 else 0
        alive = True
        for cut in range(lo + 1, len(img) + 1):
            st, cost = evaluate(letters, first_s, cut)
            k = match(st, phi0)
            kk = k + 1 if (k < len(st) and isA(st[k][0])) else k
            wz = sum(w(s) for s, _ in st[kk:])
            if cost + 2 * wz > B: alive = False; break
            ip = intact_positions(st, letters)
            if ip:
                p = ip[0]; above = sum(w(s) for s, _ in st[p + 6:])
                if cost + 2 * (above + 1) > B: alive = False; break
            if k == len(st) and not ip:
                L = len(st)
                if L not in best or cost < best[L]: best[L] = cost
                maxlen[0] = max(maxlen[0], L)
        if not alive: return
        for l in range(4):
            if (last ^ 1) == l: continue
            if cost_lb(letters + [l], first_s) > B: continue
            rec(letters + [l], first_s, phi0)
    def cost_lb(letters, first_s):
        return 6 * sum(1 for l in letters if l >= 2)
    for phi0 in range(6):
        for l in range(4):
            for s in range(len(IMG[l])):
                if not (IMG[l][s] == P[phi0] or (isA(IMG[l][s]) and isA(P[phi0]))): continue
                rec([l], s, phi0)
    print(f"brute stretch {'xX'[SL]} B={B} maxlen={maxlen[0]}")
    print('min cost by length:', ' '.join(f'{L}:{best[L]}' for L in sorted(best)))
main()
