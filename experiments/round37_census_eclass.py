#!/usr/bin/env python3
"""Round 37, track census: classify the low-excess states of the E(n) closures (uniformity in n).

Input: seed files written by experiments/round34_e562_ckptseeds.py from an r25orb checkpoint of E(n)
(experiments/round25_c4_orbit.cpp; vertices = Aut(F2)-orbits of states, canonical Whitehead-minimal pairs).
For every stored orbit (pair a, b; only the first of the two orientation lines is used) of canonical length
<= base + EMAX the script prints the excess e = |a| + |b| - base and a classification of each relator:
  T(2,P)  -- the relator is Aut(F2)-equivalent to x^P y^2 (torus relator; P from the minimal length P + 2)
  N(wl)   -- not torus; wl = its Whitehead-minimal length
Torus test: greedy Whitehead reduction to minimal cyclic length (Whitehead's theorem: a non-minimal cyclic word
is shortened by some Whitehead automorphism; in rank 2 the type-II ones are x -> xy^e, y^e x, y^-e x y^e and the
same with x, y exchanged), then a breadth-first search of the whole minimal level set under these automorphisms
and the signed letter permutations; the word is torus iff the level set contains a cyclic word a^P b^2 with
a, b letters of different generators.  A state is a bridge state iff neither relator is torus.
A "shape" is printed in which every maximal run whose length depends on n is shown symbolically: runs of length
>= RUNMIN are written as letter^(n+k) with k = length - n, so states of different n can be matched.

Fast path (--fast): a relator that is literally (up to rotation and inversion) one of the two base torus relators
of the canonical frame, W' = xxxyxxxyXYXXXYXy (type T(2,5), family f1) or x^n y X^(n-1) y (type T(2,2n-1), family
f0), or an image of one of them under a signed letter permutation, is labelled T(2,5)* resp. T(2,2n-1)* without the Whitehead search; all other relators get the full test.
Only bridge states and states with a torus relator of a type other than T(2,5), T(2,2n-1) are then listed.

usage: python3 -B experiments/round37_census_eclass.py N SEEDFILE EMAX [RUNMIN] [--fast]
"""
import sys
from collections import deque

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def freered(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cyccanon(w):
    """canonical representative of the cyclic word up to rotation and inversion"""
    if not w:
        return w
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best:
                best = r
    return best


def apply(w, img):
    return cycred(''.join(img[c] for c in w))


def mkimg(xi, yi):
    return {'x': xi, 'X': inv(xi), 'y': yi, 'Y': inv(yi)}


WH = []
for a, b in (('x', 'y'), ('y', 'x')):
    A, B = a.upper(), b.upper()
    for xi in (a + b, a + B, b + a, B + a, B + a + b, b + a + B):
        d = {a: xi, b: b}
        WH.append(mkimg(d['x'], d['y']))
PERMS = []
for xi in ('x', 'X', 'y', 'Y'):
    for yi in ('x', 'X', 'y', 'Y'):
        if xi.lower() != yi.lower():
            PERMS.append(mkimg(xi, yi))


def minimise(w):
    w = cycred(w)
    improved = True
    while improved:
        improved = False
        for img in WH:
            v = apply(w, img)
            if len(v) < len(w):
                w = v
                improved = True
                break
    return w


def is_torus_shape(w):
    # cyclic word = a^P b^2 (two maximal runs, letters of different generators, one of length 2)
    if len(w) < 3:
        return None
    # rotate so that w[0] != w[-1]
    for i in range(len(w)):
        u = w[i:] + w[:i]
        if u[0] != u[-1]:
            break
    else:
        return None
    runs = []
    for c in u:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    if len(runs) != 2:
        return None
    (c1, l1), (c2, l2) = runs
    if c1.lower() == c2.lower():
        return None
    if l2 == 2 and l1 % 2 == 1:
        return l1
    if l1 == 2 and l2 % 2 == 1:
        return l2
    return None


_cache = {}


def classify(w):
    key = cyccanon(cycred(w))
    if key in _cache:
        return _cache[key]
    m = minimise(key)
    P = is_torus_shape(m)
    if P is None:
        seen = {cyccanon(m)}
        dq = deque([m])
        while dq and P is None and len(seen) < 20000:
            u = dq.popleft()
            for img in WH + PERMS:
                v = apply(u, img)
                if len(v) != len(m):
                    continue
                c = cyccanon(v)
                if c in seen:
                    continue
                seen.add(c)
                P = is_torus_shape(v)
                if P is not None:
                    break
                dq.append(v)
    res = ('T(2,%d)' % P) if P is not None else ('N(%d)' % len(m))
    _cache[key] = res
    return res


def shape(w, n, runmin):
    out = []
    i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        L = j - i
        if L >= runmin:
            k = L - n
            out.append('%s^(n%+d)' % (w[i], k) if k else '%s^n' % w[i])
        else:
            out.append(w[i] * L)
        i = j
    return ''.join(out)


def main():
    fast = '--fast' in sys.argv
    args = [a for a in sys.argv[1:] if a != '--fast']
    n = int(args[0])
    fn = args[1]
    emax = int(args[2])
    runmin = int(args[3]) if len(args) > 3 else 5
    base = 2 * n + 17
    lit = {}
    for w0, lab in (('xxxyxxxyXYXXXYXy', 'T(2,5)*'), ('x' * n + 'y' + 'X' * (n - 1) + 'y', 'T(2,%d)*' % (2 * n - 1))):
        for img in PERMS:   # all 8 signed letter permutations (the canonical pair key may use any of them)
            lit[cyccanon(apply(w0, img))] = lab
    lines = [ln.split() for ln in open(fn) if ln.strip()]
    rows = []
    for k in range(0, len(lines), 2):
        a, b = lines[k][0].split(',')
        e = len(a) + len(b) - base
        if e > emax:
            continue
        if fast and (cyccanon(a) in lit or cyccanon(b) in lit):
            ca = lit.get(cyccanon(a), 'lit-partner')
            cb = lit.get(cyccanon(b), 'lit-partner')
        else:
            ca, cb = classify(a), classify(b)
        kind = 'bridge' if (ca[0] == 'N' and cb[0] == 'N') else 'torus'
        rows.append((e, kind, ca, cb, a, b))
    rows.sort()
    from collections import Counter
    cnt = Counter((e, kind) for e, kind, *_ in rows)
    print('# E(%d): base %d, orbits with excess <= %d: %d' % (n, base, emax, len(rows)))
    for e in sorted(set(r[0] for r in rows)):
        types = Counter(tuple(sorted((r[2], r[3]))) for r in rows if r[0] == e)
        print('# excess %d: torus-family states %d, bridge states %d; relator types %s'
              % (e, cnt[(e, 'torus')], cnt[(e, 'bridge')], dict(types)))
    for e, kind, ca, cb, a, b in rows:
        if fast and kind == 'torus' and all(c in ('T(2,5)*', 'T(2,%d)*' % (2 * n - 1), 'lit-partner', 'T(2,5)', 'T(2,%d)' % (2 * n - 1)) or c[0] == 'N' for c in (ca, cb)):
            continue
        print('%d %s %s %s %s,%s  shape %s , %s' % (e, kind, ca, cb, a, b, shape(a, n, runmin), shape(b, n, runmin)))


if __name__ == '__main__':
    main()
