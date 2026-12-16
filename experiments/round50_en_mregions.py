#!/usr/bin/env python3
"""Round 50 en §1.1 (experiments/round50_en_mregions.py): T(n) = P+^(n-2) J1 P-^(n-3) J2 by direct reduction of phi(R_n), the maximal
cyclic factors M+ (of P+^inf, length 6(n-2)+5) and M- (of P-^inf, length 6(n-3)+9), and the occurrences of the full images
phi(x), phi(X) in the cyclic key (only the stretch periods), for n = 9..40.  usage: round50_en_mregions.py"""
IMG = {'x': [3,5,2,5,3,5], 'X': [5,2,5,3,5,2], 'y': [5,2], 'Y': [3,5]}
def push(st, s):
    if st and ((st[-1] == 5) == (s == 5)):
        if s == 5: st.pop()
        else:
            e = (st[-1] + s) % 5; st.pop()
            if e: st.append(e)
    else: st.append(s)
def T_of(n):
    st = []
    for c in 'x' * n + 'y' + 'X' * (n - 1) + 'y':
        for s in IMG[c]: push(st, s)
    while len(st) >= 2 and ((st[0] == 5) == (st[-1] == 5)):
        if st[0] == 5: st = st[1:-1]
        else:
            e = (st[0] + st[-1]) % 5; st = st[1:-1]
            if e: st = [e] + st
    return st
def is_factor(seg, P):
    return any(all(seg[i] == P[(ph + i) % 6] for i in range(len(seg))) for ph in range(6))
for n in range(9, 41):
    T = T_of(n); LT = len(T)
    Pp, Pm, J1, J2 = IMG['x'], IMG['X'], [3,5,4,5,3,5,2], [5,2,5,3,5,4,5,3,5]
    assert any(T[r:] + T[:r] == Pp * (n - 2) + J1 + Pm * (n - 3) + J2 for r in range(LT))
    T = Pp * (n - 2) + J1 + Pm * (n - 3) + J2
    res = []
    for P in (Pp, Pm):
        best = (0, 0)
        for st in range(LT):
            L = 0
            while L < LT and is_factor([T[(st + i) % LT] for i in range(L + 1)], P): L += 1
            if L > best[0]: best = (L, st)
        res.append(best)
    # occurrences of the full images
    occx = [p for p in range(LT) if all(T[(p + i) % LT] == Pp[i] for i in range(6))]
    occX = [p for p in range(LT) if all(T[(p + i) % LT] == Pm[i] for i in range(6))]
    ok = occx == [6 * k for k in range(n - 2)] and occX == [6 * (n - 2) + 7 + 6 * k for k in range(n - 3)]
    if n <= 12 or n % 10 == 0: print(n, 'M+ (len,start)', res[0], '6(n-2)+5 =', 6 * (n - 2) + 5, '| M- ', res[1], '6(n-3)+9 =', 6 * (n - 3) + 9, '| image occurrences only in stretches:', ok)
    assert res[0][0] == 6 * (n - 2) + 5 and res[1][0] == 6 * (n - 3) + 9 and ok
print('checked n = 9..40')
