#!/usr/bin/env python3
"""Round 50 en §2 (experiments/round50_en_torusfam.py): exact torus end-state families of a closure signature (C lines: class word + D-coset; E lines: end state
W|t with t a torus word).  Each end state is brought by a signed letter permutation p to t ~ W_E (T(2,5)-type) or
t ~ R_n (T(2,2n-1)-type) and the partner class of p(W) in G_{p(t)} is identified EXACTLY by the central-extension invariant:
  T(2,5):     G_{W_E} / Z = Z/5 * Z/2 via phi (x -> a^3 b a^2 b a^3 b, y -> b a^2), G^ab = Z via p - q;
  T(2,2n-1):  nu = (x -> x, y -> x^(n-1) y) maps R_n to x^P y^2 (P = 2n-1), G/Z = Z/P * Z/2 via x -> a, y -> b, G^ab via 2p - q.
Two partners are conjugate (up to inversion) iff their invariants agree (cyclic normal form up to rotation and the abelian
coordinate, jointly up to inversion).  Families are compared with f1 = class of R_n in G_{W_E} and f0 = class of W_E in G_{R_n};
within each exact family the D-cosets of all end states are compared (a difference would be an element of S^ outside D).
usage: round50_en_torusfam.py SIGFILE n   (SIGFILE = sig_en{n}_und.txt of a closure run)"""
import sys
from collections import defaultdict, Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def canon(w):
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best: best = r
    return best
PERMS = ['xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx']
def mu(p):
    ab = {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}
    cx, cy = ab[p[0]], ab[p[2]]
    return ((cx[0], cy[0]), (cx[1], cy[1]))
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def minv(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return ((A[1][1] * d, -A[0][1] * d), (-A[1][0] * d, A[0][0] * d))
REFC = "-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
D = [tuple(int(v) for v in s.split(',')) for s in REFC.split(';')]
D = [((a, b), (c, d)) for a, b, c, d in D]
def dcos(F): return min(mm(d, F) for d in D)
# ---- free product Z/m * Z/2: syllables ('a', k) or ('b', 1)
def fp_reduce(syls, m):
    st = []
    for s in syls:
        if st and st[-1][0] == s[0]:
            if s[0] == 'b': st.pop()
            else:
                e = (st[-1][1] + s[1]) % m; st.pop()
                if e: st.append(('a', e))
        else: st.append(s)
    # cyclic reduction
    while len(st) >= 2 and st[0][0] == st[-1][0]:
        if st[0][0] == 'b': st = st[1:-1]
        else:
            e = (st[0][1] + st[-1][1]) % m; st = st[1:-1]
            if e: st = [('a', e)] + st
    return tuple(st)
def rotcanon(t):
    if not t: return t
    return min(t[i:] + t[:i] for i in range(len(t)))
def inv_syl(t, m): return tuple(('b', 1) if s[0] == 'b' else ('a', (m - s[1]) % m) for s in reversed(t))
PHI = {'x': [('a', 3), ('b', 1), ('a', 2), ('b', 1), ('a', 3), ('b', 1)], 'y': [('b', 1), ('a', 2)]}
PHI['X'] = [('b', 1), ('a', 2), ('b', 1), ('a', 3), ('b', 1), ('a', 2)]; PHI['Y'] = [('a', 3), ('b', 1)]
def inv25(w):
    N = fp_reduce([s for c in w for s in PHI[c]], 5)
    pq = sum({'x': 1, 'X': -1, 'y': -1, 'Y': 1}[c] for c in w)
    A = (rotcanon(N), pq); B = (rotcanon(inv_syl(N, 5)), -pq)
    return min(A, B)
def invP(w, n):
    P = 2 * n - 1; syl = []
    for c in w:
        if c == 'x': syl.append(('a', 1))
        elif c == 'X': syl.append(('a', P - 1))
        elif c == 'y': syl += [('a', (n - 1) % P), ('b', 1)]
        else: syl += [('b', 1), ('a', (P - (n - 1)) % P)]
    N = fp_reduce(syl, P)
    ab = sum({'x': 2, 'X': -2, 'y': -1, 'Y': 1}[c] for c in w)
    A = (rotcanon(N), ab); B = (rotcanon(inv_syl(N, P)), -ab)
    return min(A, B)
def main():
    sig, n = sys.argv[1], int(sys.argv[2])
    WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
    cWE, cRn = canon(WE), canon(Rn)
    f1 = inv25(Rn); f0 = invP(WE, n)
    coset = {}
    for l in open(sig):
        if l.startswith('C '):
            f = l.split(); c = f[f.index('coset') + 1].split(',')
            coset.setdefault(f[2], set()).add(((int(c[0]), int(c[1])), (int(c[2]), int(c[3]))))
    ends = [l.split()[1] for l in open(sig) if l.startswith('E ')]
    fam = defaultdict(list); types = Counter(); nperm = Counter(); unknown = 0
    for e in ends:
        W, t = e.split('|')
        found = False
        for p in PERMS:
            tt = canon(t.translate(str.maketrans('xXyY', p)))
            if tt == cWE: typ = 'T25'
            elif tt == cRn: typ = 'T2P'
            else: continue
            found = True
            Wp = W.translate(str.maketrans('xXyY', p))
            key = inv25(Wp) if typ == 'T25' else invP(Wp, n)
            for F in coset[W]:
                fam[(typ, key)].append((dcos(mm(F, minv(mu(p)))), W, t, p))
            nperm[typ] += 1
        if not found: unknown += 1
        else: types[typ] += 1
    print(f'n={n}: end states {len(ends)}: T(2,5)-type {types["T25"]}, T(2,{2*n-1})-type {types["T2P"]}, other torus words {unknown}; '
          f'(end state, valid permutation) pairs {dict(nperm)}')
    for (typ, key), lst in sorted(fam.items(), key=lambda kv: -len(kv[1])):
        name = 'f1 = [R_n] in G_{W_E}' if (typ == 'T25' and key == f1) else ('f0 = [W_E] in G_{R_n}' if (typ == 'T2P' and key == f0) else 'OTHER')
        cos = Counter(c for c, _, _, _ in lst)
        K = sum((1 if s[0] == 'b' else min(s[1], (5 if typ == 'T25' else 2 * n - 1) - s[1])) for s in key[0])
        print(f'  family {typ} {name}: (end state, permutation, frame) entries {len(lst)}, distinct D-cosets {len(cos)}; key syllables {len(key[0])}, '
              f'abelian coordinate {key[1]}, key weight {K}')
        if len(cos) > 1:
            print('    D-COSET MISMATCH (element of S^ outside D?)', dict(cos))
main()
