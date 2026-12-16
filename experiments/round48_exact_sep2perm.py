#!/usr/bin/env python3
"""Round 48 exact: turn SEP lines of round48_exact_permsep (0-based permutations of 0..k-1, possibly intransitive)
into transitive PERM lines in the format of experiments/round36_coord_sepcheck.py:

  PERM cls W u v n ximg yimg

For each SEP line we restrict the action to an orbit O of <X, Y> on which u and v have different cycle types (such an
orbit exists whenever the cycle types differ on the whole set, since cycle types are additive over orbits), relabel O
as 0..|O|-1 and print the line.  W acts trivially on O because it acts trivially on the whole set.
Usage: python3 experiments/round48_exact_sep2perm.py CLS SEPFILE [SEPFILE ...] > PERMFILE
"""
import sys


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


def ctype_on(q, O):
    seen, c = set(), []
    for i in O:
        if i in seen:
            continue
        j, k = i, 0
        while j not in seen:
            seen.add(j)
            j = q[j]
            k += 1
        c.append(k)
    return sorted(c)


def orbits(X, Y):
    n, seen, res = len(X), set(), []
    for s in range(n):
        if s in seen:
            continue
        O, fr = [s], [s]
        seen.add(s)
        while fr:
            i = fr.pop()
            for g in (X, Y):
                for j in (g[i], g.index(i)):
                    if j not in seen:
                        seen.add(j)
                        O.append(j)
                        fr.append(j)
        res.append(sorted(O))
    return res


def main():
    cls = sys.argv[1]
    nout = nbad = 0
    for path in sys.argv[2:]:
        for l in open(path):
            t = l.split()
            if not t or t[0] != 'SEP':
                continue
            d = dict()
            W, u, v = t[2], t[4], t[6]
            k = int(t[8])
            ix, iy = t.index('X'), t.index('Y')
            X = [int(z) for z in t[ix + 1:ix + 1 + k]]
            Y = [int(z) for z in t[iy + 1:iy + 1 + k]]
            U, V = pev(u, X, Y), pev(v, X, Y)
            done = False
            for O in orbits(X, Y):
                if ctype_on(U, O) != ctype_on(V, O):
                    lab = {p: i for i, p in enumerate(O)}
                    Xo = [lab[X[p]] for p in O]
                    Yo = [lab[Y[p]] for p in O]
                    print('PERM', cls, W, u, v, len(O), ','.join(map(str, Xo)), ','.join(map(str, Yo)))
                    nout += 1
                    done = True
                    break
            if not done:
                nbad += 1
                print('# no separating orbit for', W, u, v)
    print('# sep2perm: %d PERM lines, %d without separating orbit' % (nout, nbad))


if __name__ == '__main__':
    main()
