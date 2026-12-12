#!/usr/bin/env python3
"""Round 24 (quotients track): minimal third replay of single-relator quotient certificates.

Independent of round24_quotients_verify.py: it uses no Dehn reduction at all. It replays
INV / RMUL / CONJ by plain free reduction and accepts a QSUB step u_i <- w only if u_i^-1 w
cyclically reduces to a cyclic rotation of R or R^-1, where R is the certificate's single relator
(so u_i^-1 w is conjugate in F to R^{+-1} and hence trivial in F/<<R>>).
Exit status 0 iff every certificate given replays to its target with every QSUB accepted.

Usage: python3 experiments/round24_quotients_replay3.py certificates/round24_quotients_*.json
"""
import json
import sys

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def cyc(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def is_rot(a, b):
    return len(a) == len(b) and a in b + b


def replay(path):
    d = json.load(open(path))
    if len(d['relators']) != 1:
        return False, 'not a single-relator certificate'
    R = red(d['relators'][0])
    u = [red(w) for w in d['start']]
    nq = 0
    for k, m in enumerate(d['moves']):
        if m[0] == 'INV':
            u[m[1]] = inv(u[m[1]])
        elif m[0] == 'RMUL':
            i, e = m[1], m[2]
            o = u[1 - i]
            u[i] = red(u[i] + (o if e == 1 else inv(o)))
        elif m[0] == 'CONJ':
            i, g = m[1], m[2]
            u[i] = red(inv(g) + u[i] + g)
        elif m[0] == 'QSUB':
            i, w = m[1], red(m[2])
            r = cyc(inv(u[i]) + w)
            if not (is_rot(r, R) or is_rot(r, inv(R))):
                return False, 'QSUB at move %d rejected' % k
            u[i] = w
            nq += 1
        else:
            return False, 'unknown move %r' % (m[0],)
    if u != [red(w) for w in d['target']]:
        return False, 'final pair %r is not the target' % (u,)
    return True, '%d moves, %d QSUB accepted' % (len(d['moves']), nq)


def main():
    bad = 0
    for path in sys.argv[1:]:
        ok, msg = replay(path)
        print(path, 'OK' if ok else 'FAIL', msg)
        bad += not ok
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
