#!/usr/bin/env python3
"""Round 24, quotients track: independent verifier for 'round24-quotient-ac-v1' certificates.

Written separately from the builder: words are tuples of nonzero integers
(x=1, y=2, negatives are inverses); the word problem check for QSUB steps uses a
generic Dehn algorithm built from the symmetrized closure of the listed relators
(no use of the periodic structure of [x,y]^n).  Soundness of a QSUB check does not
depend on small cancellation: each Dehn replacement multiplies by a conjugate of a
relator, so reaching the empty word proves membership in the normal closure.
In addition each QSUB is classified: 'single' if u_old^{-1} u_new is a conjugate
of a relator or its inverse.

Usage: python3 round24_quotients_verify.py cert.json [cert2.json ...]
Exit code 0 iff every certificate replays from its start pair exactly to (x, y).
"""
import json
import sys

LET = {'x': 1, 'X': -1, 'y': 2, 'Y': -2}


def parse(s):
    return tuple(LET[c] for c in s)


def show(w):
    r = {1: 'x', -1: 'X', 2: 'y', -2: 'Y'}
    return ''.join(r[a] for a in w)


def reduce_word(w):
    st = []
    for a in w:
        if st and st[-1] == -a:
            st.pop()
        else:
            st.append(a)
    return tuple(st)


def inverse(w):
    return tuple(-a for a in reversed(w))


def mult(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return reduce_word(out)


def symmetrize(relators):
    S = set()
    for r in relators:
        r = reduce_word(r)
        # cyclically reduce
        while len(r) >= 2 and r[0] == -r[-1]:
            r = r[1:-1]
        for v in (r, inverse(r)):
            for i in range(len(v)):
                S.add(v[i:] + v[:i])
    return sorted(S)


def dehn_trivial(w, sym):
    """Return True if Dehn's algorithm reduces w to the empty word (proof of triviality)."""
    w = list(reduce_word(w))
    progress = True
    while w and progress:
        progress = False
        n = len(w)
        for i in range(n):
            for rho in sym:
                L = len(rho)
                k = 0
                while k < L and i + k < n and w[i + k] == rho[k]:
                    k += 1
                if 2 * k > L:
                    # w[i:i+k] = rho[:k] = (rho[k:])^{-1} in Q
                    w = list(reduce_word(w[:i] + list(inverse(rho[k:])) + w[i + k:]))
                    progress = True
                    break
            if progress:
                break
    return len(w) == 0


def is_conj_of_relator(w, sym):
    w = reduce_word(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w in set(sym)


def verify(path):
    cert = json.load(open(path))
    assert cert['format'] == 'round24-quotient-ac-v1', cert['format']
    rels = [parse(r) for r in cert['relators']]
    sym = symmetrize(rels)
    u = [reduce_word(parse(cert['start'][0])), reduce_word(parse(cert['start'][1]))]
    counts = {'INV': 0, 'RMUL': 0, 'CONJ': 0, 'QSUB': 0}
    single = 0
    peak = 0
    for k, m in enumerate(cert['moves']):
        op = m[0]
        i = m[1]
        assert i in (0, 1)
        if op == 'INV':
            u[i] = inverse(u[i])
        elif op == 'RMUL':
            e = m[2]
            assert e in (1, -1)
            o = u[1 - i] if e == 1 else inverse(u[1 - i])
            u[i] = mult(u[i], o)
        elif op == 'CONJ':
            g = parse(m[2])
            u[i] = mult(inverse(g), u[i], g)
        elif op == 'QSUB':
            new = reduce_word(parse(m[2]))
            diff = mult(inverse(u[i]), new)
            if not dehn_trivial(diff, sym):
                return False, 'QSUB at move %d not verified' % k, counts
            if is_conj_of_relator(diff, sym) or len(diff) == 0:
                single += 1
            u[i] = new
        else:
            return False, 'unknown op %s' % op, counts
        counts[op] += 1
        peak = max(peak, len(u[0]) + len(u[1]))
    ok = (u[0] == parse(cert['target'][0]) and u[1] == parse(cert['target'][1]))
    info = dict(counts)
    info['qsub_single_relator'] = single
    info['raw_peak_total_length'] = peak
    info['final'] = [show(u[0]), show(u[1])]
    return ok, ('replay reaches target' if ok else 'final pair %s %s' % (show(u[0]), show(u[1]))), info


def main():
    allok = True
    for p in sys.argv[1:]:
        ok, msg, info = verify(p)
        print(p, 'OK' if ok else 'FAIL', msg, info)
        allok &= ok
    sys.exit(0 if allok else 1)


if __name__ == '__main__':
    main()
