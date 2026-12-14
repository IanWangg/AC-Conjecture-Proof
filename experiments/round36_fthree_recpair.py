#!/usr/bin/env python3
"""Round 36, track fthree: the recurring pair (torus partner vs hub partner of one W) for every k in explicit residue classes.

W_k = x^{k+1} y x y x^{-k-1} y x^{-1} y^{-2},  a_k = x^{k+1} y x^{-k} y  (T(2,2k+1)),  b_k = x^{k+1} y x^{-k} y^{-4}  (hub H_k).
(F3: k = 3, V20b: k = 5, V22: k = 6.)  Periodicity lemma (proved): if rho: F(x,y) -> S_n has rho(x)^d = 1, then rho(W_k),
rho(a_k), rho(b_k) depend only on k mod d.  So one permutation representation of G_{W_k0} with rho(x)^d = 1 in which
a_k0 and b_k0 have different cycle types separates a_k from b_k^{+-1} in G_{W_k} for EVERY k = k0 (mod d).

  find LISFILE KMAX : search the representations of LISFILE (round33_bridge4_lowindex.cpp output for the words W_k)
                      and print one certificate "REC d r k0 n X Y" per new residue class (d, r = k0 mod d)
  check CERTFILE KMAX: for every certificate check rho(x)^d = 1 and, for every k = r (mod d), 0 <= k <= KMAX,
                      W_k(X,Y) = 1 and cycle types of a_k, b_k differ; then report the union of the classes.
  lemmaR KMAX       : numeric check of Lemma R (Lean recpair_sep_all) for 1 <= k <= KMAX: on the 2k+3 points
                      0..2k+1 (= ZMod(2k+2)) and N = 2k+2 (= none), x -> shift by 1 fixing N, y -> 3-cycle N -> 0 -> k+1 -> N,
                      composed as functions (rho(uv) = rho(u) o rho(v), as Equiv.Perm in Lean): rho(W_k) = 1,
                      rho(a_k) has order 2k+2, rho(b_k)^(2k+2) != 1 (so the cycle types differ).
  uniform FILE...   : list the cases (CASE lines of famsep certificate files) closed by the uniform Lean lemmas:
                      'exact' = literally one of (W_k; a_k or c_k | b_k), (W'_k; a_k or d_k | b_k) up to cyclic
                      permutation and inversion (recpair_sep_all, recpair_sep_ck, recpair_sep_all2, recpair_sep_dk);
                      'kernel' = v ~ b_k^{+-1} with rho_k(W) = 1 and rho_k(u)^(2k+2) = 1 checked here (hubpartner_sep).
"""
import sys
from math import gcd

LET = {'x': (0, 1), 'X': (0, -1), 'y': (1, 1), 'Y': (1, -1)}
def W(k): return 'x' * (k + 1) + 'yxy' + 'X' * (k + 1) + 'yXYY'
def A(k): return 'x' * (k + 1) + 'y' + 'X' * k + 'y'
def B(k): return 'x' * (k + 1) + 'y' + 'X' * k + 'YYYY'

def perm(word, P, n):
    Pi = [[0] * n for _ in range(2)]
    for g in range(2):
        for i in range(n): Pi[g][P[g][i]] = i
    r = list(range(n))
    for c in word:
        g, e = LET[c]; q = P[g] if e == 1 else Pi[g]
        r = [q[r[i]] for i in range(n)]
    return r

def ct(p):
    n = len(p); seen = [0] * n; out = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = 1; j = p[j]; l += 1
            out.append(l)
    return sorted(out)

def order(p):
    o = 1
    for l in ct(p): o = o * l // gcd(o, l)
    return o

if sys.argv[1] == 'find':
    K = int(sys.argv[3]); byW = {}
    for line in open(sys.argv[2]):
        p = line.split(); n = int(p[1])
        byW.setdefault(p[0], []).append((n, [int(t) for t in p[2:2 + n]], [int(t) for t in p[2 + n:2 + 2 * n]]))
    have = set()
    for k in range(0, K + 1):
        for n, X, Y in byW.get(W(k), []):
            assert perm(W(k), [X, Y], n) == list(range(n))
            if ct(perm(A(k), [X, Y], n)) != ct(perm(B(k), [X, Y], n)):
                d = order(X); key = (d, k % d)
                if key not in have:
                    have.add(key); print('REC', d, k % d, k, n, ' '.join(map(str, X)), ' '.join(map(str, Y)))
elif sys.argv[1] == 'uniform':
    def inv(w): return w[::-1].swapcase()
    def canon(w):
        c = []
        for v in (w, inv(w)): c += [v[i:] + v[:i] for i in range(len(v))]
        return min(c)
    def lrho_k(k, word):
        m = 2 * k + 2; n = m + 1; N = m
        X = [(i + 1) % m for i in range(m)] + [N]; Y = list(range(n)); Y[N] = 0; Y[0] = k + 1; Y[k + 1] = N
        Xi = [0] * n; Yi = [0] * n
        for i in range(n): Xi[X[i]] = i; Yi[Y[i]] = i
        P = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}; r = list(range(n))
        for c in reversed(word):
            q = P[c]; r = [q[r[i]] for i in range(n)]
        return r
    def pw(p, e):
        r = list(range(len(p)))
        for _ in range(e): r = [p[r[i]] for i in range(len(p))]
        return r
    W2 = lambda k: 'x' * (k + 1) + 'yy' + 'X' * k + 'YYYX' + 'yy'
    C = lambda k: 'x' * (k + 1) + 'y' + 'X' * (k + 1) + 'yX' + 'YYY'
    D = lambda k: 'x' * k + 'y' + 'X' * k + 'YYYX' + 'y'
    tot = nex = nker = 0
    for fn in sys.argv[2:]:
        for line in open(fn):
            if not line.startswith('CASE '): continue
            _, name, Wd, u, v = line.split(); tot += 1
            cW, cu, cv = canon(Wd), canon(u), canon(v); hit = None
            for k in range(1, 40):
                cb = canon(B(k))
                for (x, y, xw) in ((cu, cv, u), (cv, cu, v)):
                    if y != cb: continue
                    if (cW == canon(W(k)) and x in (canon(A(k)), canon(C(k)))) or (cW == canon(W2(k)) and x in (canon(A(k)), canon(D(k)))):
                        hit = ('exact', k)
                    elif hit is None:
                        n = 2 * k + 3
                        if lrho_k(k, Wd) == list(range(n)) and pw(lrho_k(k, xw), 2 * k + 2) == list(range(n)):
                            hit = ('kernel', k)
            if hit:
                nex += hit[0] == 'exact'; nker += hit[0] == 'kernel'
                print(hit[0], 'k=%d' % hit[1], name, Wd, u, v)
    print('cases %d: closed by the uniform lemmas %d (exact shapes %d, kernel form %d)' % (tot, nex + nker, nex, nker))
elif sys.argv[1] == 'lemmaR':
    K = int(sys.argv[2]); allok = True
    for k in range(1, K + 1):
        m = 2 * k + 2; n = m + 1; N = m
        X = [(i + 1) % m for i in range(m)] + [N]
        Y = list(range(n)); Y[N] = 0; Y[0] = k + 1; Y[k + 1] = N
        def lrho(word):                      # left composition: rho(l1 l2 .. ln) = q1 o q2 o .. o qn
            r = list(range(n))
            for c in reversed(word):
                g, e = LET[c]; q = X if g == 0 else Y
                if e == -1:
                    qi = [0] * n
                    for i in range(n): qi[q[i]] = i
                    q = qi
                r = [q[r[i]] for i in range(n)]
            return r
        a, b = lrho(A(k)), lrho(B(k))
        def pw(p, e):
            r = list(range(n))
            for _ in range(e): r = [p[r[i]] for i in range(n)]
            return r
        ok = lrho(W(k)) == list(range(n)) and order(a) == m and pw(b, m) != list(range(n)) and ct(a) != ct(b)
        allok = allok and ok
        if not ok: print('k', k, 'FAILED')
    print('Lemma R numeric check, k = 1..%d: %s' % (K, 'all valid' if allok else 'FAILURES'))
else:
    K = int(sys.argv[3]); classes = []; ok = True
    for line in open(sys.argv[2]):
        p = line.split()
        if not p or p[0] != 'REC': continue
        d, r, k0, n = map(int, p[1:5]); X = [int(t) for t in p[5:5 + n]]; Y = [int(t) for t in p[5 + n:5 + 2 * n]]
        assert sorted(X) == list(range(n)) and sorted(Y) == list(range(n))
        good = k0 % d == r and perm('x' * d, [X, Y], n) == list(range(n))
        for k in range(r, K + 1, d):
            good = good and perm(W(k), [X, Y], n) == list(range(n)) and ct(perm(A(k), [X, Y], n)) != ct(perm(B(k), [X, Y], n))
        print('REC d=%d r=%d k0=%d degree %d: %s' % (d, r, k0, n, 'valid' if good else 'INVALID'))
        ok = ok and good
        if good: classes.append((d, r))
    L = 1
    for d, r in classes: L = L * d // gcd(L, d)
    unc = [k for k in range(L) if not any(k % d == r for d, r in classes)]
    print('all valid:', ok, '| lcm of moduli', L, '| uncovered residues mod', L, ':', len(unc), '(density %.4f)' % (len(unc) / L),
          '| smallest uncovered k:', unc[:6])
