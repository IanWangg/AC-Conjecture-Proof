#!/usr/bin/env python3
"""Round 25 (towers track): length-matched AC-trivial control presentations.

Generates pairs of cyclically reduced words of total length 13 or 14, both coordinates
non-primitive, by a seeded random walk of AC moves starting at (x, y).  Each control comes with
its walk, written as a certificate in the repository's quotient format (round24-quotient-ac-v1,
with an empty relator list, i.e. moves in the free group F itself):  the certificate replays the
REVERSED walk from the control to (x, y) using INV / RMUL / CONJ moves only, so it is an ordinary
AC trivialization in F.  The certificates are replayed here with an independent free reduction.

Usage: python3 round25_towers_controls.py --seed 25 --count 6 --out results/round25_towers_controls.json
       python3 round25_towers_controls.py --seed 2513 --count 100 --exact 13 --prefix T13_ \
           --out results/round25_towers_controls13.json --elementary-out results/round25_towers_controls13_elementary.json
"""
import argparse, json, random

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def fr(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_split(w):
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == INV[w[j - 1]]:
        i += 1
        j -= 1
    return w[:i], w[i:j]


def is_primitive(w):
    """Whitehead greedy test for cyclic words in F(x,y) (exact for rank 2: a cyclically reduced
    primitive word of length > 1 can be shortened by one of x->xy^{+-1}, y->yx^{+-1})."""
    _, w = cyc_split(fr(w))
    if not w:
        return False
    autos = [('x', 'xy'), ('x', 'xY'), ('y', 'yx'), ('y', 'yX')]
    while len(w) > 1:
        best = None
        for a, img in autos:
            m = {a: img, INV[a]: inv(img)}
            v = ''.join(m.get(c, c) for c in w)
            _, v = cyc_split(fr(v))
            if len(v) < len(w):
                best = v
                break
        if best is None:
            return False
        w = best
    return True


def apply(u, m):
    u = list(u)
    op, i = m[0], m[1]
    if op == 'INV':
        u[i] = fr(inv(u[i]))
    elif op == 'RMUL':
        o = u[1 - i] if m[2] == 1 else inv(u[1 - i])
        u[i] = fr(u[i] + o)
    elif op == 'CONJ':
        u[i] = fr(inv(m[2]) + u[i] + m[2])
    return tuple(u)


def inverse_move(m, before):
    op, i = m[0], m[1]
    if op == 'INV':
        return ['INV', i]
    if op == 'RMUL':
        return ['RMUL', i, -m[2]]
    if op == 'CONJ':
        return ['CONJ', i, inv(m[2])]


def walk(rng, maxlen=14, steps=400, exact=0):
    u = ('x', 'y')
    moves = []
    for _ in range(steps):
        i = rng.randrange(2)
        r = rng.random()
        if r < 0.45:
            m = ['RMUL', i, rng.choice([1, -1])]
        elif r < 0.9:
            m = ['CONJ', i, rng.choice('xXyY')]
        else:
            m = ['INV', i]
        v = apply(u, m)
        # keep coordinates cyclically reduced by an explicit conjugation
        extra = []
        c, core = cyc_split(v[i])
        if c:
            extra = [['CONJ', i, c]]
            v = apply(v, extra[0])
        if len(v[0]) + len(v[1]) > maxlen:
            continue
        moves.append(m)
        moves.extend(extra)
        u = v
        L = len(u[0]) + len(u[1])
        if (L == exact if exact else L >= 13) and not is_primitive(u[0]) and not is_primitive(u[1]) \
                and len(u[0]) >= 4 and len(u[1]) >= 4:
            return u, moves
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, default=25)
    ap.add_argument('--count', type=int, default=6)
    ap.add_argument('--out', default=None)
    ap.add_argument('--exact', type=int, default=0,
                    help='require total length exactly this value (default: first pair of length >= 13)')
    ap.add_argument('--maxlen', type=int, default=14)
    ap.add_argument('--prefix', default='CTRL')
    ap.add_argument('--elementary-out', default=None,
                    help='also write each trivialization in ordinary-ac-elementary-v1 form (single-letter '
                         'conjugators, right multiplication only) for experiments/elementary_verify.py')
    a = ap.parse_args()
    rng = random.Random(a.seed)
    found = []
    seen = set()
    while len(found) < a.count:
        u, moves = walk(rng, maxlen=a.maxlen, exact=a.exact)
        if u is None or u in seen:
            continue
        seen.add(u)
        # certificate: reversed walk from u to (x,y)
        states = [('x', 'y')]
        for m in moves:
            states.append(apply(states[-1], m))
        assert states[-1] == u
        rev = []
        for k in range(len(moves) - 1, -1, -1):
            rev.append(inverse_move(moves[k], states[k]))
        # independent replay
        v = u
        for m in rev:
            v = apply(v, m)
        assert v == ('x', 'y'), v
        found.append({'start': list(u), 'length': len(u[0]) + len(u[1]), 'moves': rev})
    for k, f in enumerate(found):
        print('%s%d' % (a.prefix, k), f['start'][0], f['start'][1], 'len', f['length'], 'moves', len(f['moves']))
    if a.elementary_out:
        certs = []
        for k, f in enumerate(found):
            el = []
            for m in f['moves']:
                op, i = m[0], m[1]
                if op == 'INV':
                    el.append({'op': 'invert', 'i': i})
                elif op == 'RMUL' and m[2] == 1:
                    el.append({'op': 'multiply', 'i': i, 'j': 1 - i})
                elif op == 'RMUL':
                    el += [{'op': 'invert', 'i': 1 - i}, {'op': 'multiply', 'i': i, 'j': 1 - i},
                           {'op': 'invert', 'i': 1 - i}]
                else:  # CONJ i g : u_i <- g^-1 u_i g, as single-letter steps h u h^-1 with h = g_t^-1
                    for ch in m[2]:
                        el.append({'op': 'conjugate', 'i': i, 'g': INV[ch]})
            certs.append({'name': '%s%d' % (a.prefix, k), 'format': 'ordinary-ac-elementary-v1',
                          'start': list(f['start']), 'target': ['x', 'y'], 'moves': el})
        json.dump({'format': 'round25-towers-elementary-bundle-v1',
                   'note': 'list of ordinary-ac-elementary-v1 certificates; replay each with '
                           'experiments/elementary_verify.py (replay function)', 'certificates': certs},
                  open(a.elementary_out, 'w'), indent=0)
    if a.out:
        json.dump({'format': 'round25-towers-controls-v1',
                   'note': 'each entry: start pair and an ordinary AC trivialization in F (moves INV/RMUL/CONJ, '
                           'conventions of round24-quotient-ac-v1); replayed by this script',
                   'controls': found}, open(a.out, 'w'), indent=0)


if __name__ == '__main__':
    main()
