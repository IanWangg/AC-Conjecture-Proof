#!/usr/bin/env python3
"""Round 25 kingtv: print the markdown table of |F| = 3 CRT-component runs (output of
round25_kingtv_batch.py, one or more JSON files).

  python3 round25_kingtv_mktable.py results/round25_kingtv_F3_components.json
  python3 round25_kingtv_mktable.py --reduced results/round25_kingtv_F3_reduced.json

Columns: GB size of the component ideal (all weight and twist variables substituted unless the
weight entry is 'none'/'x'); dim_W = Krull dimension in the 6j variables W only (the Singular ring
also carries the substituted w, t variables, which are free, so dim_W = dim - #free variables);
#classes = number of distinct normal forms among the 41 test polyhedra; the partition is described
by the torsion H_1 of the non-acyclic controls in each class ('[acyclic]' marks the class that
contains the 23 acyclic polyhedra, among them Y3, Y5, Y7, Y9 and the B^3 spines); controls with the
same H_1 but different numbers of twisted 2-cells are checked to lie in one class, otherwise the row
is flagged TWIST-SENSITIVE.
"""
import json
import os
import sys

NORBS = {"triv3": 3, "inv3": 2, "triv2": 2, "inv2": 1, "triv1": 1}


def detect(groups):
    """Describe a partition of the 41 test polyhedra by the H_1 of the controls in each class.
    Returns (description, twist_blind) where twist_blind says that controls with equal H_1 and
    different numbers of twisted 2-cells always share a class."""
    names = [sorted(g) for g in groups]
    where = {}
    for i, g in enumerate(names):
        for x in g:
            if '_H1_' in x:
                where.setdefault(x.split('_H1_')[1].split('_')[0], set()).add(i)
    twist_blind = all(len(v) == 1 for v in where.values())
    if len(names) == 1:
        return "constant", twist_blind
    out = []
    for g in names:
        tors = sorted({x.split('_H1_')[1].split('_')[0] if '_H1_' in x else x.replace('_King', '')
                       for x in g if x.startswith(('C', 'L'))},
                      key=lambda t: (t.startswith('L'), len(t), t))
        has_acyc = any(x.startswith(('Y', 'V1_', 'V2_')) for x in g)
        out.append(("[acyclic] " if has_acyc else "") + ",".join(tors))
    return " / ".join(out), twist_blind


def reduced_table(files):
    """Table of round25_kingtv_reduced.py records (last record per component wins)."""
    recs = {}
    for f in files:
        for r in json.load(open(f)):
            recs[(r['colourset'], r['signs'], r['weights'], r['char'])] = r
    print("| colour set | t-signs | weights | char | dim_W | vdim A | #points (vdim A_red) | reduced | TV(B³) = 0 in A | tests with TV ≠ TV(B³) in A | of these, nilpotent differences |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    order = {'triv3': 0, 'inv3': 1}
    for (cs, sg, w, ch), r in sorted(recs.items(), key=lambda kv: (order.get(kv[0][0], 9), kv[0][1], kv[0][2], kv[0][3])):
        diff = [k for k, v in r['tests'].items() if not v['equal_B3']]
        nil = [k for k, v in r['tests'].items() if (not v['equal_B3']) and v['equal_B3_mod_nilradical']]
        red = r.get('reduced')
        print("| %s | %s | %s | %d | %s | %s | %s | %s | %s | %d of %d | %s |" % (
            cs, sg, w, ch, r.get('dim_W', '?'), r.get('vdim', '—'), r.get('vdim_reduced', '—'),
            {True: 'yes', False: 'NO', None: 'not tested'}[red], 'yes' if r['TV_B3_is_zero'] else 'no',
            len(diff), len(r['tests']), (str(len(nil)) if red is not None else '—')))


def main():
    if sys.argv[1] == '--reduced':
        reduced_table(sys.argv[2:])
        return
    rows = []
    for f in sys.argv[1:]:
        if os.path.exists(f):
            rows += json.load(open(f))
    print("| colour set | t-signs | weights | char | GB size | dim_W | #classes | Y7 = B³ | Y5 = B³ | all acyclic equal | classes (H₁ of the controls in each class) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        parts = (r.get('gb') or '').split()
        size = parts[1] if len(parts) > 1 else '?'
        dimw = '?'
        if len(parts) > 3:
            w = r['wvals']
            nfree_w = NORBS[r['colourset']] if w in ('none', None) else w.split(',').count('x')
            nfixed = 2 * NORBS[r['colourset']] - nfree_w
            dimw = str(int(parts[3]) - nfixed)
        print("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            r['colourset'], r['signs'], r['wvals'], r['char'], size, dimw,
            r.get('n_classes', r.get('status', '?')), r.get('Y7_equals_B3'), r.get('Y5_equals_B3'),
            r.get('all_acyclic_equal'), (detect(r['groups'])[0] + ("" if detect(r['groups'])[1] else " (TWIST-SENSITIVE)"))
            if 'groups' in r else (r.get('status') or '')[:60]))


if __name__ == '__main__':
    main()
