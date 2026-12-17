#!/usr/bin/env python3
# Round 57 en (research/round-57-en.md §3): copy of the scratch script py/c11wr.py used for results/round57_en_summary.txt §C.
# c11: the 24-point imprimitive (wreath) action of G_W on Fin 8 x F_3 from the permutation-module cocycle, and the
# 3-point translation action (y-exponent mod 3); verify everything with Lean's conventions (left actions, words
# composed left to right as functions: w = c1...cn acts as c1 o ... o cn), print Lean lists.
W = 'xxxxxxxxyXXXXXXXXyyxYYXYYYXYxYXXyxyyyxyyXYY'; s = 'xyXYYYXYYYXyxyyy'; t = 'XYXYYXYXYxyyxyxyyxY'
Lx = [2,4,1,7,5,0,3,6]; Ly = [1,2,3,4,0,6,5,7]          # BASEPERM of epi1_S8 (GAP right action)
beta = [2,2,1,0,0,1,0,0, 2,0,0,0,0,0,0,1]
def inv(p): r = [0]*len(p); [r.__setitem__(v, i) for i, v in enumerate(p)]; return r
gx, gy = inv(Lx), inv(Ly)                                # left-action base permutations
b1, b2 = beta[:8], beta[8:]
X24 = [3*gx[p//3] + (p % 3 + b1[gx[p//3]]) % 3 for p in range(24)]
Y24 = [3*gy[p//3] + (p % 3 + b2[gy[p//3]]) % 3 for p in range(24)]
X3 = [0, 1, 2]; Y3 = [1, 2, 0]
def comp(p, q): return [p[q[i]] for i in range(len(p))]
def ev(w, a, b):
    G = {'x': a, 'y': b, 'X': inv(a), 'Y': inv(b)}; p = list(range(len(a)))
    for c in w: p = comp(p, G[c])
    return p
fib = lambda p: p // 3; dif = lambda p, q: (p % 3 + 3 - q % 3) % 3
for nm, a, b in (('24', X24, Y24), ('3', X3, Y3)):
    K = len(a); f = fib if K == 24 else (lambda p: 0)
    assert ev(W, a, b) == list(range(K)), nm
    def wr(g): return all((f(g[p]) == f(g[q]) and dif(g[p], g[q]) == dif(p, q)) for p in range(K) for q in range(K) if f(p) == f(q))
    print(nm, 'W trivial; Wr a, b, a^-1, b^-1:', wr(a), wr(b), wr(inv(a)), wr(inv(b)))
    At = ev(t, a, b); As = ev(s, a, b); Asi = inv(As)
    sp = As if K == 24 else Asi
    p0 = 6 if K == 24 else 0; p1 = sp[p0]
    print(nm, 'p0', p0, 'p1', p1, 'fib equal', f(p1) == f(p0), 'dif', dif(p1, p0))
    bad = [q for q in range(K) if f(At[q]) == f(q) and dif(At[q], q) == dif(p1, p0)]
    print(nm, 'points q with fib(At q) = fib q and dif(At q, q) = dif(p1, p0):', bad)
print('X24', X24, inv(X24)); print('Y24', Y24, inv(Y24))
