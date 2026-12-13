#!/usr/bin/env python3
"""Round 32 (levels): distinct side-B witness pairs (W, c) from gflip B-ONLY output, minus an old list.

Each B-ONLY line "B-ONLY W=.. k=.. c=.. v=.. b=.. a=.." of experiments/round29_levels_gflip.cpp (k = |R|)
means AK(3) ~AC (W c, v) in F2 (side B).  W is a rotation of R^{+-1}: W = P^-1 R^e P with |P| = r, so
M_m(W, c) = <x,y | W c, c^m> is literally <x,y | R^e c', c'^m> with c' = red(P c P^-1) (conjugate the first
relator by P).  The key (e, c') identifies the cokernel; pairs with equal keys have equal cokernels.
Usage: python3 -B round32_levels_newpairs.py R OLDPAIRS OUT_PAIRS GFLIP_OUT [GFLIP_OUT ...]
  OLDPAIRS: lines "W c" (e.g. Round 31's list); OUT_PAIRS: lines "W c v e c'" for new distinct keys.
"""
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[ch] for ch in reversed(w))


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def key(R, W, c):
    n = len(R)
    for e, RR in ((1, R), (-1, inv(R))):
        for r in range(n):
            if RR[r:] + RR[:r] == W:
                P = RR[:r]
                return e, red(P + c + inv(P))
    raise ValueError('W is not a rotation of R^{+-1}: ' + W)


def main():
    R, oldf, outf = sys.argv[1], sys.argv[2], sys.argv[3]
    old = set()
    for l in open(oldf):
        t = l.split()
        if len(t) >= 2 and not l.startswith('#'):
            old.add(key(R, t[0], t[1]))
    seen = {}
    nlines = 0
    for f in sys.argv[4:]:
        for l in open(f):
            if not l.startswith('B-ONLY'):
                continue
            nlines += 1
            d = dict(tok.split('=', 1) for tok in l.split()[1:] if '=' in tok)
            W, c, v = d['W'], d['c'], d['v']
            k = key(R, W, c)
            if k in old or k in seen:
                continue
            seen[k] = (W, c, v)
    with open(outf, 'w') as out:
        for (e, cp), (W, c, v) in sorted(seen.items(), key=lambda t: (len(t[0][1]), t[0])):
            out.write('%s %s %s %d %s\n' % (W, c, v, e, cp))
    print('B-ONLY lines', nlines, 'old keys', len(old), 'new distinct keys', len(seen), file=sys.stderr)


if __name__ == '__main__':
    main()
