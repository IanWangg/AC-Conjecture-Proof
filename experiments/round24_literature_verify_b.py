#!/usr/bin/env python3
"""Round 24 (literature track): second, independent replay of the published
P -> AK(3) sequences (implementation B).

Independent of round24_literature_verify.py: words are Python strings over
a, b, A, B (capital = inverse); free reduction repeatedly deletes adjacent
inverse pairs by scanning (no stack); files are parsed with a different method
(regular expressions); the h-moves are re-encoded from the definitions printed in
arXiv:2408.15332v2, Appendix B / Section 3.5.  The only shared data are the
input files and the printed h-sequence, re-typed here from the paper.

Usage: python3 round24_literature_verify_b.py ZENODO_DIR
"""
import json
import re
import sys

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}


def red(w):
    changed = True
    while changed:
        changed = False
        for k in range(len(w) - 1):
            if INV[w[k]] == w[k + 1]:
                w = w[:k] + w[k + 2:]
                changed = True
                break
    return w


def inv(w):
    return ''.join(INV[c] for c in w[::-1])


def conj(g, w):
    return red(g + w + inv(g))


# h-moves of Shehper et al. (a = x, b = y); state is the pair [r1, r2]
H = {
    1: lambda r: [r[0], red(r[1] + r[0])],
    2: lambda r: [red(r[0] + inv(r[1])), r[1]],
    3: lambda r: [r[0], red(r[1] + inv(r[0]))],
    4: lambda r: [red(r[0] + r[1]), r[1]],
    5: lambda r: [r[0], conj('A', r[1])],
    6: lambda r: [conj('B', r[0]), r[1]],
    7: lambda r: [r[0], conj('B', r[1])],
    8: lambda r: [conj('a', r[0]), r[1]],
    9: lambda r: [r[0], conj('a', r[1])],
    10: lambda r: [conj('b', r[0]), r[1]],
    11: lambda r: [r[0], conj('b', r[1])],
    12: lambda r: [conj('A', r[0]), r[1]],
}

PAPER_SEQUENCE = ('h9 h7 h4 h8 h11 h5 h11 h9 h3 h10 h12 h7 h7 h9 h11 h5 h3 h5 '
                  'h4 h3 h12 h5 h7 h7 h1 h9 h11 h8 h3 h5 h10 h2 h6 h12 h9 h7 '
                  'h5 h11 h10 h3 h8 h11 h9 h2 h10 h12 h5 h7 h9 h11 h1 h9 h8')
# x^-1 y^-1 x y^-1 x^-1 y x y^-2 x y x^-1 y  and  y^-1 x^-1 y^2 x^-1 y^-1 x y x y^-2 x
P = ['ABaBAbaBBabAb', 'BAbbABabaBBa']
AK3 = ['aaaBBBB', 'abaBAB']


TYPOS = []


def lisitsa_step(r, mv, nxt):
    mv = mv.strip()
    m = re.fullmatch(r'h(\d+)', mv)
    if m:
        return H[int(m.group(1))](r)
    if mv == 'INV':
        return [inv(r[0]), r[1]]
    if mv == 'INV-R':
        return [r[0], inv(r[1])]
    if mv == 'MULT-L':
        return [red(r[0] + r[1]), r[1]]
    if mv == 'MULT-R':
        return [r[0], red(r[1] + r[0])]
    m = re.fullmatch(r'CONJ(-R)? ([aAbB]*)[Xx]([aAbB]*)', mv)
    if m:
        slot = 1 if m.group(1) else 0
        cands = {m.group(2), inv(m.group(3))}
        outs = []
        for w in cands:
            s = list(r)
            s[slot] = red(w + s[slot] + inv(w))
            outs.append(s)
        good = [s for s in outs if s == nxt]
        if len(cands) > 1:
            TYPOS.append(mv)
        if len(cands) == 1 or good:
            return good[0] if good else outs[0]
        return outs[0]
    raise ValueError('unsupported move ' + mv)


def replay_file(path):
    rows = []
    del TYPOS[:]
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'^\s*(?:\d+\s*\.\s*)?([aAbB]+),([aAbB]+)\b[^-]*(?:->\s*(.*\S))?\s*$', line)
        if m:
            rows.append(([m.group(1), m.group(2)], m.group(3)))
    r = rows[0][0]
    for k in range(len(rows) - 1):
        r = lisitsa_step(r, rows[k][1], rows[k + 1][0])
        if r != rows[k + 1][0]:
            raise SystemExit('B: mismatch in %s at move %d: %s vs %s' % (path, k + 1, r, rows[k + 1][0]))
    return {'file': path.split('/')[-1], 'moves': len(rows) - 1, 'end': ','.join(r), 'end_is_AK3': r == AK3,
            'inconsistent_conjugation_patterns_resolved_by_recorded_state': list(TYPOS)}


def main():
    zdir = sys.argv[1] if len(sys.argv) > 1 else '.'
    out = {'implementation': 'B (string words, scanning reduction, regex parsing)'}
    r = list(P)
    peak = len(r[0]) + len(r[1])
    seq = PAPER_SEQUENCE.split()
    for h in seq:
        r = H[int(h[1:])](r)
        peak = max(peak, len(r[0]) + len(r[1]))
    out['shehper'] = {'moves': len(seq), 'end': ','.join(r), 'end_is_AK3': r == AK3, 'peak_total_length': peak}
    out['lisitsa'] = [replay_file(zdir + '/' + f) for f in
                      ('AK3-stable.proof-1-S1.txt', 'AK3-stable.proof-1-S2.txt', 'AK3-stable.proof-2-S5.txt')]
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
