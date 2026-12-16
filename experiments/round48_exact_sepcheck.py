# Round 48, track exact: independent checker of the SEP certificates of round48_exact_permsep.cpp (research/round-48-exact.md 1.5).
# A line "SEP W u v k X x_0 .. x_{k-1} Y y_0 .. y_{k-1}" is accepted iff X, Y are permutations of {0..k-1}, the relator W evaluates
# to the identity (so x -> X, y -> Y defines an action of G_W = <x, y | W> on k points), and the cycle types of the images of u and
# v differ (then v is conjugate neither to u nor to u^-1 in G_W; cycle types are invariant under conjugation and inversion).
# Usage: python3 round48_exact_sepcheck.py FILE [FILE ...]
import sys
def perm_of(word, X, Y):
    k = len(X); Xi = [0] * k; Yi = [0] * k
    for i in range(k): Xi[X[i]] = i; Yi[Y[i]] = i
    g = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    p = list(range(k))
    for c in word:
        q = g[c]; p = [q[p[i]] for i in range(k)]
    return p
def cycle_type(p):
    seen = [False] * len(p); t = []
    for i in range(len(p)):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return sorted(t)
ok = bad = 0
for fn in sys.argv[1:]:
    for ln in open(fn):
        f = ln.split()
        if not f or f[0] != 'SEP': continue
        W, u, v, k = f[2], f[4], f[6], int(f[8])
        ix = f.index('X'); iy = f.index('Y')
        X = [int(a) for a in f[ix + 1:iy]]; Y = [int(a) for a in f[iy + 1:]]
        good = (len(X) == k and len(Y) == k and sorted(X) == list(range(k)) and sorted(Y) == list(range(k))
                and all(c in 'xXyY' for c in W + u + v)
                and perm_of(W, X, Y) == list(range(k))
                and cycle_type(perm_of(u, X, Y)) != cycle_type(perm_of(v, X, Y)))
        if good: ok += 1
        else: bad += 1; print('BAD', ln.strip())
print(f'# sepcheck: {ok} OK, {bad} BAD' + (' ALL OK' if bad == 0 else ''))
