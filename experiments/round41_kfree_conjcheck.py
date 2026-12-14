#!/usr/bin/env python3
"""Round 41, track kfree: check CONJ lines (explicit conjugacies modulo a relator) by free reduction.

A line  CONJ id K W u v g h e  asserts  g u g^-1 v^e = h W h^-1  in F(x, y)  (so u ~ v^{-e} modulo W).
With a questions file (experiments/round40_kfree_questions.py --json Q.json) and id of the form Q<n>_K<k>, the
words W, u, v are also checked to be the K-expansions (z = x^K, t = y) of question n's token words.
Usage: python3 experiments/round41_kfree_conjcheck.py CERT [QUESTIONS.json]
"""
import sys, json

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def expand(tok, K):
    m = {'x': 'x', 'X': 'X', 'z': 'x' * K, 'Z': 'X' * K, 't': 'y', 'T': 'Y'}
    return ''.join(m[c] for c in tok)


def main():
    qs = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    ok = bad = 0
    for line in open(sys.argv[1]):
        if not line.startswith('CONJ'):
            continue
        _, cid, K, W, u, v, g, h, e = line.split()
        K, e = int(K), int(e)
        ve = v if e > 0 else inv(v)
        lhs = red(g + u + inv(g) + ve)
        rhs = red(h + W + inv(h))
        good = lhs == rhs and red(W) == W and len(W) > 0
        if qs is not None and cid.startswith('Q'):
            n = int(cid[1:].split('_')[0])
            q = qs[n]
            good = good and (red(expand(q['W'], K)), red(expand(q['u'], K)), red(expand(q['v'], K))) == (W, u, v)
        print(('OK  ' if good else 'BAD ') + cid, 'lhs =', lhs, '| rhs =', rhs)
        ok += good; bad += (not good)
    print('%d OK, %d BAD' % (ok, bad), 'ALL OK' if bad == 0 and ok > 0 else '')


if __name__ == '__main__':
    main()
