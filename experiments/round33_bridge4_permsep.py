#!/usr/bin/env python3
"""Round 33, track bridge4: separate halves "is u conjugate to t^{+-1} in G_W?" by transitive permutation
representations of G_W (lists from experiments/round33_bridge4_lowindex.cpp or experiments/round31_bridge2_lis.g).

Input: LIS files (lines "W n X_0..X_{n-1} Y_0..Y_{n-1}") and a halves file whose lines contain at least three tokens
made of the letters xXyY; the first three such tokens are W u t (so OPEN1 lines of round33_bridge4_fl2 --open,
"W u t" lines and NOSEP lines are all accepted).  For every half the representations of W are tried in order of
degree; the first one under which u and t have different cycle types gives a certificate line
    SEP W u t n X_0..X_{n-1} Y_0..Y_{n-1}
in the format checked by experiments/round31_bridge2_check.py sep (independent checker); otherwise
    NOSEP W u t maxdeg=<largest degree available for W> reps=<number of representations of W>
Usage: python3 round33_bridge4_permsep.py HALVES LIS [LIS ...]
"""
import sys

def perm_eval(w, X, Y, Xi, Yi):
    P = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    n = len(X); out = [0] * n
    for i in range(n):
        p = i
        for c in w:
            p = P[c][p]
        out[i] = p
    return out

def cycle_type(p):
    n = len(p); seen = [False] * n; t = []
    for i in range(n):
        if not seen[i]:
            c, j = 0, i
            while not seen[j]:
                seen[j] = True; j = p[j]; c += 1
            t.append(c)
    return tuple(sorted(t))

def isword(s):
    return len(s) > 0 and all(c in 'xXyY' for c in s)

def main():
    halves, lisfiles = sys.argv[1], sys.argv[2:]
    want = []
    for line in open(halves):
        if line.startswith('#'):
            continue
        toks = [s for s in line.split() if isword(s)]
        if len(toks) >= 3:
            want.append(tuple(toks[:3]))
    need = set(w for w, _, _ in want)
    reps = {}
    for fn in lisfiles:
        for line in open(fn):
            f = line.split()
            if len(f) < 2 or f[0] not in need:
                continue
            n = int(f[1]); X = [int(v) for v in f[2:2 + n]]; Y = [int(v) for v in f[2 + n:2 + 2 * n]]
            Xi = [0] * n; Yi = [0] * n
            for i in range(n):
                Xi[X[i]] = i; Yi[Y[i]] = i
            if perm_eval(f[0], X, Y, Xi, Yi) != list(range(n)):
                print('BADREP', line.strip()[:100]); continue
            reps.setdefault(f[0], []).append((n, X, Y, Xi, Yi))
    for w in reps:
        reps[w].sort(key=lambda r: r[0])
    nsep = nno = 0
    for (W, u, t) in want:
        found = None
        for (n, X, Y, Xi, Yi) in reps.get(W, []):
            if cycle_type(perm_eval(u, X, Y, Xi, Yi)) != cycle_type(perm_eval(t, X, Y, Xi, Yi)):
                found = (n, X, Y); break
        if found:
            n, X, Y = found; nsep += 1
            print('SEP', W, u, t, n, ' '.join(map(str, X)), ' '.join(map(str, Y)))
        else:
            nno += 1; R = reps.get(W, [])
            print('NOSEP', W, u, t, f'maxdeg={max((r[0] for r in R), default=0)}', f'reps={len(R)}')
    print(f'# halves {len(want)}: separated {nsep}, not separated {nno}')

if __name__ == '__main__':
    main()
