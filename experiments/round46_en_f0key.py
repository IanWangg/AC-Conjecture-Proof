#!/usr/bin/env python3
"""Round 46, track en: the Lemma K key of the base family f0 = Fam(R_n, [W_E]) (section 1.2): cyclic normal form of nu(W_E) in
Z/(2n-1) * Z/2, nu = (y -> x^(n-1) y), its chi and Lemma E weight; checks the closed form 9n + 4 (22 syllables, chi = -1) for
n = 5..80.  usage: python3 -B round46_en_f0key.py"""
WE = 'xyXYYYXYYYXyxyyy'
def key(n):
    P = 2 * n - 1
    img = {'x': [('a', 1)], 'X': [('a', -1)], 'y': [('a', n - 1), ('b', 1)], 'Y': [('b', 1), ('a', 1 - n)]}
    st = []
    def push(s):
        g, e = s
        if st and st[-1][0] == g:
            e2 = (st[-1][1] + e) % (P if g == 'a' else 2)
            st.pop()
            if e2: st.append((g, e2))
        else:
            e %= (P if g == 'a' else 2)
            if e: st.append((g, e))
    for c in WE:
        for s in img[c]: push(s)
    # cyclic reduction
    while len(st) > 1 and st[0][0] == st[-1][0]:
        g = st[0][0]; e = (st[0][1] + st[-1][1]) % (P if g == 'a' else 2)
        st.pop(); st.pop(0)
        if e: st.insert(0, (g, e))
    w = sum(min(e, P - e) for g, e in st if g == 'a') + sum(1 for g, e in st if g == 'b')
    ex = [e for g, e in st if g == 'a']
    exs = sorted(set(e if e <= P // 2 else e - P for e in ex))
    exn = Counter(e if e <= P // 2 else e - P for e in ex)
    ex_x = sum(1 if c == 'x' else -1 if c == 'X' else 0 for c in WE); ex_y = sum(1 if c == 'y' else -1 if c == 'Y' else 0 for c in WE)
    chi = 2 * (ex_x + (n - 1) * ex_y) - P * ex_y
    return len(st), w, dict(exn), chi
from collections import Counter
bad = 0
for n in range(5, 81):
    L, w, exn, chi = key(n)
    if w != 9 * n + 4 or L != 22 or chi != -1: bad += 1; print('MISMATCH', n, L, w, exn, chi)
    if n in (9, 12, 20): print(n, 'syllables', L, 'weight', w, '= 9n+4:', w == 9 * n + 4, 'exponents (symmetric reps)', exn, 'chi', chi)
print('n = 5..80: mismatches', bad)
