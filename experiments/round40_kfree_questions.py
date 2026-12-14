#!/usr/bin/env python3
"""Round 40, track kfree: list the 120 collapse questions without a uniform separation
(research/round-39-collapse.md §5): the 63 framed questions left open by the Round 39 models (shapes 1 and 2 are
closed by Theorems S1, S2 and excluded) and the 57 questions of the 13 unframed shapes.

For each question: shape, relator W (canonical frame, tokens z = x^K, Z = x^-K, t = y, T = y^-1), the component
roots u, v (root = template of smallest index, as in Lean `CollapseIds`), the number of cases and the K values.
Usage: python3 experiments/round40_kfree_questions.py [--json OUT]
"""
import json, re, sys

IDS = 'results/round39_collapse_ids.json'
MODELS = 'results/round39_collapse_models.txt'
NOFRAME = [7, 63, 66, 138, 162, 166, 170, 188, 241, 259, 265, 269, 279]


def load():
    d = json.load(open(IDS))
    shapes = {s['shape']: s for s in d['shapes']}
    opens = []
    for l in open(MODELS):
        m = re.match(r'SHAPE (\d+) ', l)
        if m:
            cur = int(m.group(1))
        m = re.search(r'OPEN (C\d+) vs (C\d+)\s+\((\d+) cases\)', l)
        if m:
            opens.append((cur, m.group(1), m.group(2), int(m.group(3))))
    qs = []
    for (s, a, b, n) in opens:
        if s in (1, 2):
            continue
        qs.append((s, a, b, n, 'framed'))
    for s in NOFRAME:
        for (a, b, n) in shapes[s]['questions']:
            qs.append((s, a, b, n, 'unframed'))
    out = []
    for (s, a, b, n, kind) in qs:
        S = shapes[s]
        def root(c):
            mem = [t for t, v in S['templates'].items() if v['comp'] == c]
            r = min(mem, key=lambda t: int(t[1:]))
            return r, S['templates'][r]['h']
        ra, ua = root(a)
        rb, ub = root(b)
        # K values of the cases of this question
        Ks = sorted({K for p in S['pairs'] for K in p[3]
                     if {S['templates'][p[0]]['comp'], S['templates'][p[1]]['comp']} == {a, b}})
        out.append(dict(shape=s, kind=kind, a=a, b=b, ra=ra, rb=rb, u=ua, v=ub, W=S['W'], sh=S['sh'],
                        cases=n, Ks=Ks, shapeKs=S['Ks']))
    return out


if __name__ == '__main__':
    qs = load()
    print(len(qs), 'questions;', sum(q['kind'] == 'framed' for q in qs), 'framed,',
          sum(q['kind'] == 'unframed' for q in qs), 'unframed;', sum(q['cases'] for q in qs), 'cases')
    for i, q in enumerate(qs):
        print(i, q['shape'], q['kind'], q['a'], q['b'], q['ra'], q['rb'], q['cases'], q['Ks'], q['W'], q['u'], q['v'])
    if '--json' in sys.argv:
        json.dump(qs, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=0)
