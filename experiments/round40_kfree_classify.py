#!/usr/bin/env python3
"""Round 40, track kfree: classify the cross-family (FAMOPEN) cases of new closures into the 247 collapse components
of Round 39 (research/round-39-collapse.md §2; templates and components in results/round39_collapse_ids.json).

For each certificate line (MAT/PERM/FTHREE id W u v ...): Round 38's pair_template gives the relator shape, K and the
canonical frame; if the shape is one of the 93 multi-K shapes, both partners are tokenised at K (Round 39 convention,
z-sum forced) and looked up among the shape's templates.  Outcomes:
  QUESTION  both templates known, different components (an existing question; already separated or open);
  SAME      both templates in ONE component (with a Lean conjugacy QC W u v from CollapseIds): an elimination
            candidate if the frames differ outside D -> must become a full certificate;
  NEWTEMP   a partner template not in the table (needs its own identity search);
  NOSHAPE   relator shape not among the 93 multi-K shapes.
Usage: python3 experiments/round40_kfree_classify.py CERTFILE [CERTFILE ...]
"""
import sys, json
from collections import Counter, defaultdict
sys.path.insert(0, 'experiments')
from round39_collapse_lib import (load_classification, cred, ckey, tokenize_cyc, partner_zsum, hkey, hparse, shape_H,
                                  check_shape_word, hinst)

IDS = 'results/round39_collapse_ids.json'


def main():
    g, rows = load_classification()
    ids = json.load(open(IDS))
    shapes = {s['sh']: s for s in ids['shapes']}
    tkey = {}
    for s in ids['shapes']:
        tkey[s['sh']] = {hkey(hparse(t['h'])): (name, t['comp']) for name, t in s['templates'].items()}
    open_q = set()
    for l in open('results/round39_collapse_models.txt'):
        pass
    tot = Counter()
    per_shape = defaultdict(Counter)
    same = []
    newt = []
    for fn in sys.argv[1:]:
        for l in open(fn):
            if l.startswith('#') or not l.strip():
                continue
            f = l.split()
            typ, cid, W, u, v = f[0], f[1], f[2], f[3], f[4]
            if typ not in ('MAT', 'PERM', 'FTHREE'):
                continue
            d = {'W': W, 'u': u, 'v': v}
            try:
                sh, K, pr, fi = g['pair_template'](d)
            except Exception as e:
                tot[(fn, 'ERROR')] += 1
                continue
            if sh not in shapes:
                tot[(fn, 'NOSHAPE')] += 1
                continue
            S = shapes[sh]
            fr = g['SIGNED'][fi]
            Wc, uc, vc = cred(fr(W)), cred(fr(u)), cred(fr(v))
            if not check_shape_word(sh, K, Wc):
                tot[(fn, 'BADFRAME')] += 1
                continue
            W_h = shape_H(sh)
            res = []
            for p in (uc, vc):
                th = tokenize_cyc(p, K, partner_zsum(W_h, p, K))
                assert ckey(hinst(th, K)) == ckey(p)
                res.append(tkey[sh].get(hkey(th)))
            if None in res:
                tot[(fn, 'NEWTEMP')] += 1
                per_shape[S['shape']]['NEWTEMP'] += 1
                newt.append((fn, cid, S['shape'], K))
                continue
            (ta, ca), (tb, cb) = res
            if ca == cb:
                tot[(fn, 'SAME')] += 1
                same.append((fn, cid, S['shape'], K, ta, tb, ca))
            else:
                tot[(fn, 'QUESTION')] += 1
                per_shape[S['shape']][tuple(sorted((ca, cb)))] += 1
    print('# Round 40 kfree: python3 experiments/round40_kfree_classify.py', ' '.join(sys.argv[1:]))
    for k in sorted(tot):
        print('TOTAL', k[0], k[1], tot[k])
    for s in sorted(per_shape):
        print('SHAPE', s, dict(per_shape[s]))
    for x in same:
        print('SAME', *x)
    for x in newt[:50]:
        print('NEWTEMP', *x)


if __name__ == '__main__':
    main()
