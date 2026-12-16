#!/usr/bin/env python3
"""Round 49, track thick: Alexander polynomials of the three knots of every classified genus-3 S^3 orbit.

For an S^3 reading (r1, r2, r3), M_k = H_alpha + 2-handles along beta_i, beta_j is a knot exterior with
pi_1 = <x,y,z | r_i, r_j> and meridian r_k (research/round-49-thick.md section 4.2).  This script computes, for each
of the three pairs, the Alexander polynomial by Fox calculus in pure integer arithmetic (Laurent polynomials as
dicts): abelianisation phi = primitive integer kernel vector of the 2x3 exponent matrix, the 2x2 minor with the
column of a generator c (phi(c) != 0, smallest |phi(c)|) deleted, divided exactly by (t^|phi(c)| - 1)/(t - 1),
normalised (lowest exponent 0, positive leading coefficient, then the smaller of p(t), t^deg p(1/t) as a tuple).
Output: per S3 orbit "key m wavefree_only D1 D2 D3" and a summary (how often each polynomial occurs, degrees,
where Lehmer's L(-t) occurs).
Usage: python3 -I -B round49_thick_knotscan.py CLASSIFY.txt[.gz] ORBITS.tsv[.gz] > OUT.txt
  (ORBITS.tsv = g3w --enum orbit table: column 10 = wave-free embeddings, column 9 = embeddings; an S3 orbit is
   wave-free-only when they are equal.)
"""
import gzip
import sys
from math import gcd

GEN = {'x': 0, 'y': 1, 'z': 2, 'X': 0, 'Y': 1, 'Z': 2}


def opener(fn):
    return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def exps(w):
    e = [0, 0, 0]
    for c in w:
        e[GEN[c]] += 1 if c.islower() else -1
    return e


def kernel(a, b):
    """primitive integer vector v with a.v = b.v = 0 (cross product), or None if rank < 2."""
    v = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    g = 0
    for c in v:
        g = gcd(g, abs(c))
    if g == 0:
        return None
    return [c // g for c in v]


def fox(w, g, phi):
    res = {}
    pref = 0
    for c in w:
        if GEN[c] == g:
            if c.islower():
                res[pref] = res.get(pref, 0) + 1
            else:
                e = pref - phi[g]
                res[e] = res.get(e, 0) - 1
        pref += phi[GEN[c]] * (1 if c.islower() else -1)
    return {k: v for k, v in res.items() if v}


def pmul(p, q):
    r = {}
    for a, x in p.items():
        for b, y in q.items():
            r[a + b] = r.get(a + b, 0) + x * y
    return {k: v for k, v in r.items() if v}


def psub(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) - v
    return {k: v for k, v in r.items() if v}


def to_list(p):
    lo = min(p)
    hi = max(p)
    return [p.get(lo + i, 0) for i in range(hi - lo + 1)]


def divide(num, n):
    """exact division of the coefficient list num (low degree first) by 1 + t + ... + t^(n-1)."""
    num = list(num)
    if n == 1:
        return num
    dl = len(num) - (n - 1)
    if dl <= 0:
        return None
    q = [0] * dl
    for i in range(dl - 1, -1, -1):          # from the top degree down
        c = num[i + n - 1]
        q[i] = c
        for j in range(n):
            num[i + j] -= c
    if any(num):
        return None
    return q


def normalise(c):
    while c and c[0] == 0:
        c = c[1:]
    while c and c[-1] == 0:
        c = c[:-1]
    if not c:
        return ()
    if c[-1] < 0:
        c = [-v for v in c]
    r = c[::-1]
    if r[-1] < 0:
        r = [-v for v in r]
    return min(tuple(c), tuple(r))


def alexander(r1, r2):
    phi = kernel(exps(r1), exps(r2))
    if phi is None:
        return None
    cols = sorted([g for g in range(3) if phi[g] != 0], key=lambda g: abs(phi[g]))
    J = [[fox(r, g, phi) for g in range(3)] for r in (r1, r2)]
    c = cols[0]
    a, b = [g for g in range(3) if g != c]
    minor = psub(pmul(J[0][a], J[1][b]), pmul(J[0][b], J[1][a]))
    if not minor:
        return ()
    q = divide(to_list(minor), abs(phi[c]))
    if q is None:
        return ('nodiv',)
    return normalise(q)


def fmt(p):
    return ','.join(map(str, p))


def main():
    cls = {}
    for line in opener(sys.argv[1]):
        f = line.rstrip('\n').split('\t')
        if len(f) >= 3 and not line.startswith('#'):
            cls[f[0]] = (int(f[1]), f[2])
    wfo = {}
    for line in opener(sys.argv[2]):
        if line.startswith('#'):
            continue
        f = line.rstrip('\n').split('\t')
        if len(f) > 9:
            wfo[f[0]] = (f[8] == f[9] and f[9] != '0')
    lehmer_m = normalise([1, -1, 0, 1, -1, 1, -1, 1, 0, -1, 1])   # L(-t) coefficients, low degree first
    count = {}
    lehmer_hits = []
    maxdeg = {}
    nodiv = 0
    n = 0
    for key, (m, c) in sorted(cls.items(), key=lambda kv: (kv[1][0], kv[0])):
        if c != 'S3':
            continue
        R = key.split(',')
        D = []
        for k in range(3):
            i, j = [t for t in range(3) if t != k]
            D.append(alexander(R[i], R[j]))
        n += 1
        wf = wfo.get(key, False)
        print(key, m, 'WAVEFREE_ONLY' if wf else '-', *[fmt(d) if d is not None else 'NA' for d in D], sep='\t')
        for d in D:
            if d is None:
                continue
            if d and d[0] == 'nodiv':
                nodiv += 1
                continue
            count[d] = count.get(d, 0) + 1
            deg = len(d) - 1
            if deg > maxdeg.get(m, (-1, ''))[0]:
                maxdeg[m] = (deg, key)
            if d == lehmer_m:
                lehmer_hits.append((key, m, wf))
    print('# S3 orbits scanned', n, '; knots (3 per orbit) by Alexander polynomial: distinct', len(count), '; not divisible', nodiv)
    for d, v in sorted(count.items(), key=lambda kv: -kv[1])[:25]:
        print('#  ', v, fmt(d))
    print('# largest degree per m:', ' '.join('%d:%d' % (m, maxdeg[m][0]) for m in sorted(maxdeg)))
    for m in sorted(maxdeg):
        print('#   m', m, 'degree', maxdeg[m][0], maxdeg[m][1])
    print('# orbits with a knot of Alexander polynomial L(-t):', len(lehmer_hits))
    for k, m, wf in lehmer_hits:
        print('#   ', k, m, 'WAVEFREE_ONLY' if wf else '')


if __name__ == '__main__':
    main()
