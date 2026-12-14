#!/usr/bin/env python3
"""Round 42 twfam (research/round-42-twfam.md §3.2): is (x^A, y^B) Nielsen-equivalent to (x, y) in G5 = <x,y | x^5 y^2>?
Two necessary-condition tests (a separation in either proves NON-equivalence; agreement proves nothing):
 (1) finite permutation quotients (file from round42_twfam_nielsen_acts.g): BFS of the Nielsen orbit of (x, y) on pairs;
 (2) SL(2,p) characters: x -> order 10 (tr a, a^2 - a - 1 = 0, x^5 = -I), y -> trace 0 (y^2 = -I), tr xy = c arbitrary;
     the Aut(F2)-orbit of (tr u, tr v, tr uv) is a Nielsen invariant.  For (A, B) = (6, 5): (x^6, y^5) = (-x, y).
Controls: (2, 1) is NOT equivalent (Zieschang); (11, 1) and (1, 3) lie in the Gamma-orbit of (1, 1).
usage: python3 round42_twfam_nielsen.py [../results/round42_twfam_nielsen_acts.txt]
"""
import sys, ast

def comp(a, b):
    return tuple(b[a[i]] for i in range(len(a)))

def inv(a):
    r = [0] * len(a)
    for i, j in enumerate(a):
        r[j] = i
    return tuple(r)

def pw(a, k):
    r = tuple(range(len(a)))
    if k < 0:
        a, k = inv(a), -k
    for _ in range(k):
        r = comp(r, a)
    return r

def porbit(u, v):
    seen = {(u, v)}; fr = [(u, v)]
    while fr:
        nf = []
        for (a, b) in fr:
            for nx in ((b, a), (inv(a), b), (comp(a, b), b)):
                if nx not in seen:
                    seen.add(nx); nf.append(nx)
        fr = nf
    return seen

def torbit(t, p):
    seen = {t}; fr = [t]
    while fr:
        nf = []
        for (a, b, c) in fr:
            for nx in ((b, a, c), (a, b, (a * b - c) % p), (c, b, (b * c - a) % p)):
                if nx not in seen:
                    seen.add(nx); nf.append(nx)
        fr = nf
    return seen

PAIRS = [(6, 5), (-4, -3), (-4, -5), (6, 7), (2, 1), (11, 1), (1, 3)]
if len(sys.argv) > 1:
    acts = []
    for line in open(sys.argv[1]):
        n, q, rest = line.split(' ', 2)
        i = rest.index(']') + 1
        X = tuple(k - 1 for k in ast.literal_eval(rest[:i])); Y = tuple(k - 1 for k in ast.literal_eval(rest[i:].strip()))
        acts.append((int(n), int(q), X, Y))
    for (A, B) in PAIRS:
        sep = []
        for (n, q, X, Y) in acts:
            if (pw(X, A), pw(Y, B)) not in porbit(X, Y):
                sep.append((n, q))
        print("perm test (A,B) = (%d,%d): %d actions, separating: %s" % (A, B, len(acts), sep))
# trace test: x^5 = -I (order 10), y^2 = -I (order 4); exponents are reduced mod 10 and mod 4 (B odd, so B = 1 or 3)
def tr_pow(a, k, p):  # trace of x^k from tr x = a (Chebyshev), x in SL2
    t0, t1 = 2 % p, a % p
    if k == 0: return t0
    for _ in range(k - 1):
        t0, t1 = t1, (a * t1 - t0) % p
    return t1
for (A0, B0) in PAIRS:
    A, B = A0 % 10, B0 % 4  # x has order 10 and y order 4 in these representations
    out = []
    for p in [11, 19, 29, 31, 41, 59, 61, 71]:
        cnt = 0; tot = 0
        for a in [a for a in range(p) if (a * a - a - 1) % p == 0]:
            for c in range(p):
                # tr(x^A y^B): y^B = (-1)^((B-1)//2) y for odd B; x^A y = tr(x^A) * ... use tr(x^A y) = U_{A-1}(a) tr(xy) - U_{A-2}(a) tr(y)
                # with tr y = 0: tr(x^A y) = U_{A-1}(a) * c, where U_k(a) = tr-recursion with U_0 = 1, U_1 = a
                U0, U1 = 1, a % p
                for _ in range(A - 1):
                    U0, U1 = U1, (a * U1 - U0) % p
                UA1 = U0 if A >= 1 else 0  # U_{A-1}
                sgn = -1 if ((B - 1) // 2) % 2 else 1
                tgt = (tr_pow(a, A, p), 0, (sgn * UA1 * c) % p)
                tot += 1
                if tgt not in torbit((a, 0, c), p):
                    cnt += 1
        out.append("p%d:%d/%d" % (p, cnt, tot))
    print("trace test (A,B) = (%d,%d): separating (p: count/total) " % (A0, B0) + " ".join(out))
