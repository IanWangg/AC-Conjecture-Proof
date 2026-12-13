#!/usr/bin/env python3
"""Round 25 (towers track): independent replay of instruction paths in G = <x, y | x^m, y^k>.

Reads the output of `PATHS=1 round25_towers_freeprod m k cap < pres` (FREEPROD / PATH blocks) and a
presentation file (lines: name w0 w1).  For every PATH block it checks:
  * the first state is the normal form of phi(U) for the named pair U,
  * the last state is (x, y),
  * each state is obtained from the previous one by one of research-e's 15 instructions
    (invert u0 or u1; swap; u0 <- u0 u1^{+-1}; u1 <- u1 u0^{+-1}; u_i <- g^-1 u_i g, g in {x,X,y,Y}),
  * the number of steps equals the distance reported on the FREEPROD line.
Normal forms are computed here by a syllable fixpoint (merge adjacent syllables of the same generator,
reduce exponents into (-n/2, n/2], drop empty syllables, repeat), an algorithm independent of the
letter stack used in round25_towers_freeprod.cpp.  A path of length d is an explicit AC trivialization
in G, hence d_Q(U) <= d for every marked quotient Q of G.
Usage: python3 round25_towers_fpverify.py m k paths.txt pres.txt
"""
import sys


def make_nf(m, k):
    order = {'x': m, 'y': k}

    def nf(word):
        syl = []
        for c in word:
            if c == '-':
                continue
            syl.append([c.lower(), 1 if c.islower() else -1])
        changed = True
        while changed:
            changed = False
            out = []
            for g, e in syl:
                if out and out[-1][0] == g:
                    out[-1][1] += e
                    changed = True
                else:
                    out.append([g, e])
            res = []
            for g, e in out:
                n = order[g]
                if n:
                    r = e % n
                    if 2 * r > n:
                        r -= n
                    if r != e:
                        changed = True
                    e = r
                if e != 0:
                    res.append([g, e])
                else:
                    changed = True
            syl = res
        return ''.join((g if e > 0 else g.upper()) * abs(e) for g, e in syl)
    return nf


def main():
    m, k = int(sys.argv[1]), int(sys.argv[2])
    nf = make_nf(m, k)
    inv = lambda w: nf(''.join(c.swapcase() for c in reversed(w)))
    pres = {}
    for line in open(sys.argv[4]):
        p = line.split()
        if len(p) >= 3:
            pres[p[0]] = (p[1], p[2])
    lines = [l.split() for l in open(sys.argv[3]) if l.strip()]
    dist, i, nok, nbad = {}, 0, 0, 0
    while i < len(lines):
        p = lines[i]
        if p[0] == 'FREEPROD':
            dist[p[1]] = p[3]
            i += 1
            continue
        if p[0] != 'PATH':
            i += 1
            continue
        name, L = p[1], int(p[2])
        states = [tuple('' if w == '-' else w for w in lines[i + 1 + j]) for j in range(L + 1)]
        i += L + 2
        ok = True
        w0, w1 = pres[name]
        if states[0] != (nf(w0), nf(w1)):
            ok = False
        if states[-1] != (nf('x'), nf('y')):
            ok = False
        if dist.get(name) != str(L):
            ok = False
        for (u, v), nxt in zip(states, states[1:]):
            iu, iv = inv(u), inv(v)
            nb = {(iu, v), (u, iv), (v, u), (nf(u + v), v), (nf(u + iv), v), (u, nf(v + u)), (u, nf(v + iu))}
            for g in 'xXyY':
                gi = g.swapcase()
                nb.add((nf(gi + u + g), v))
                nb.add((u, nf(gi + v + g)))
            if nxt not in nb:
                ok = False
                break
        print('%s %s: path of %d instructions in <x,y | x^%d, y^%d> %s' % (
            'OK ' if ok else 'BAD', name, L, m, k, 'replays from phi(U) to (x, y)' if ok else 'FAILS'))
        nok += ok
        nbad += not ok
    print('paths OK: %d, failed: %d' % (nok, nbad))
    sys.exit(1 if nbad else 0)


if __name__ == '__main__':
    main()
