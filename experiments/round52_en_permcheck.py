#!/usr/bin/env python3
"""Round 52 en §2.3: independent line checker for the separation certificates of round52_en_permsep.cpp.
A block 'W s homs ...' followed by lines '  t sep K a b' (a, b images of 0..K-1, comma separated) certifies that
x -> a, y -> b defines a homomorphism G_W -> S_K (W(a, b) = id) and that t(a, b) and s(a, b) have different cycle types,
hence t is conjugate to neither s nor s^{-1} in G_W: (W, t) is not in Fam(W, [s]).  Permutations act on the right
(x y means: first x, then y), as in the C++ program; the check does not depend on this convention for W(a, b) = id
(a relator and its reversal are both trivial or both not), and cycle types are conjugation-invariant either way.
usage: round52_en_permcheck.py CERTFILE [CERTFILE ...]    (exit 1 on any failure)"""
import sys, gzip
def compose(p, q): return tuple(q[i] for i in p)          # p then q
def inverse(p):
    r = [0] * len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def ev(w, a, b):
    K = len(a); A, B = inverse(a), inverse(b); r = tuple(range(K))
    for c in w: r = compose(r, {'x': a, 'X': A, 'y': b, 'Y': B}[c])
    return r
def ctype(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen: continue
        l, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; l += 1
        out.append(l)
    return tuple(sorted(out))
ok = bad = opn = 0
for fn in sys.argv[1:]:
    W = s = None
    for line in (gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)):
        f = line.split()
        if not f or line.startswith('#'): continue
        if not line.startswith(' '):
            W, s = f[0], f[1]; continue
        if f[1] == 'OPEN': opn += 1; continue
        t, K = f[0], int(f[2])
        a = tuple(int(v) for v in f[3].split(',')); b = tuple(int(v) for v in f[4].split(','))
        good = (len(a) == K == len(b) and sorted(a) == list(range(K)) and sorted(b) == list(range(K))
                and ev(W, a, b) == tuple(range(K)) and ctype(ev(t, a, b)) != ctype(ev(s, a, b)))
        if good: ok += 1
        else:
            bad += 1; print('FAILED:', W, s, line.strip())
print(f'certificates verified {ok}, failed {bad}, open lines {opn}')
sys.exit(1 if bad else 0)
