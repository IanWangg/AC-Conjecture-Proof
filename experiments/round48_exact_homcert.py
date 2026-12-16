#!/usr/bin/env python3
"""Round 48 exact: compact separation certificates for certify3 pairs with many NEW3 candidates.

  make  CERT3FILE SEPFILE...  > HOMCERT   for every CAND3 pair (W, u) all of whose NEW3 words have a SEP line, print the distinct
                                          homomorphisms used: "HOM W u k X Y" (X, Y comma-separated 0-based images of x, y; words act
                                          on the right, letter by letter, as in round48_exact_permsep / round36_coord_sepcheck)
  left  SEPFILE > CERT3LEFT              CERT3-format lines with only the UNSEP words of each pair (fewest first), input of a
                                          further permsep run with a larger KMAX
  check CERT3FILE HOMCERT                 for every pair with HOM lines: every listed (X, Y) is a pair of permutations with W -> 1, and
                                          every NEW3 word v of the pair's CERT3 line has a listed hom with cycle type of u != cycle
                                          type of v (so u is conjugate neither to v nor to v^-1 in G_W).  Self-contained.
CERT3FILE may be gzipped.
"""
import sys, gzip


def opn(fn):
    return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def pev(w, X, Y):
    n = len(X)
    Xi, Yi = [0] * n, [0] * n
    for i in range(n):
        Xi[X[i]] = i
        Yi[Y[i]] = i
    d = {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}
    r = list(range(n))
    for c in w:
        g = d[c]
        r = [g[r[i]] for i in range(n)]
    return r


def ctype(q):
    n, seen, c = len(q), set(), []
    for i in range(n):
        if i in seen:
            continue
        j, k = i, 0
        while j not in seen:
            seen.add(j)
            j = q[j]
            k += 1
        c.append(k)
    return tuple(sorted(c))


def cand_rows(fn):
    for ln in opn(fn):
        if ln.startswith('CERT3') and ' CAND3' in ln:
            f = ln.split()
            yield f[2], f[f.index('u') + 1], [t[5:] for t in f if t.startswith('NEW3:')]


def make(cert, seps):
    sep = {}
    for fn in seps:
        for ln in opn(fn):
            f = ln.split()
            if f and f[0] == 'SEP':
                k = int(f[8]); ix, iy = f.index('X'), f.index('Y')
                sep[(f[2], f[4], f[6])] = (k, ','.join(f[ix + 1:ix + 1 + k]), ','.join(f[iy + 1:iy + 1 + k]))
    npairs = nhom = 0
    for W, u, new in cand_rows(cert):
        if all((W, u, v) in sep for v in new):
            hs = sorted({sep[(W, u, v)] for v in new})
            for k, X, Y in hs:
                print('HOM', W, u, k, X, Y)
            npairs += 1; nhom += len(hs)
    print('# homcert: %d pairs, %d homomorphisms' % (npairs, nhom))


def check(cert, hc):
    homs = {}
    for ln in opn(hc):
        f = ln.split()
        if f and f[0] == 'HOM':
            homs.setdefault((f[1], f[2]), []).append(([int(z) for z in f[4].split(',')], [int(z) for z in f[5].split(',')]))
    ok = bad = nw = 0
    for W, u, new in cand_rows(cert):
        if (W, u) not in homs:
            continue
        H = []
        for X, Y in homs[(W, u)]:
            n = len(X)
            if sorted(X) != list(range(n)) or sorted(Y) != list(range(n)) or pev(W, X, Y) != list(range(n)):
                H = None
                break
            H.append((X, Y, ctype(pev(u, X, Y))))
        good = H is not None and all(any(ctype(pev(v, X, Y)) != cu for X, Y, cu in H) for v in new)
        nw += len(new)
        if good:
            ok += 1
        else:
            bad += 1
            print('BAD', W, u)
    print('# homcert check: %d pairs OK (%d NEW3 words), %d BAD, %d pairs in the certificate%s' % (ok, nw, bad, len(homs), ' ALL OK' if bad == 0 and ok == len(homs) else ''))


def left(sepfile):
    d = {}
    for l in opn(sepfile):
        f = l.split()
        if f and f[0] == 'UNSEP':
            d.setdefault((f[2], f[4]), []).append(f[6])
    for (W, u), vs in sorted(d.items(), key=lambda kv: len(kv[1])):
        print('CERT3 W', W, 's', u, 'L 27 u', u, 'CAND3', ' '.join('NEW3:' + v for v in vs))


if __name__ == '__main__':
    if sys.argv[1] == 'make':
        make(sys.argv[2], sys.argv[3:])
    elif sys.argv[1] == 'left':
        left(sys.argv[2])
    else:
        check(sys.argv[2], sys.argv[3])
