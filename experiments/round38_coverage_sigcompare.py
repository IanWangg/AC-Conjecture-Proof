#!/usr/bin/env python3
"""Round 38, track coverage: compare two closure signature files (research/round-38-coverage.md section 2).
OLD = a Round 37 closure (directed frozen BFS), NEW = the same closure with the undirected BFS (--symbfs) and/or --bfscap.
Reports: components, classes, states (class, double coset D F Stab(W)), T(2,.) end states (class|word -> type, reflection R);
the states and end states of NEW missing from OLD and vice versa; and an independent check that every reflection R of every
E line of NEW lies in D (D = closure of the --ref generators under multiplication, |D| = 12 expected).
Usage: python3 round38_coverage_sigcompare.py REF OLD.sig NEW.sig [--list K]"""
import sys
from collections import Counter

def mul(A, B):
    return (A[0]*B[0] + A[1]*B[2], A[0]*B[1] + A[1]*B[3], A[2]*B[0] + A[3]*B[2], A[2]*B[1] + A[3]*B[3])

def group(ref):
    gens = [tuple(int(t) for t in g.split(',')) for g in ref.split(';')]
    D = {(1, 0, 0, 1)}; fr = list(D)
    while fr:
        nw = []
        for A in fr:
            for g in gens:
                C = mul(A, g)
                if C not in D: D.add(C); nw.append(C)
        fr = nw
    return D

def load(fn):
    states, comps, classes, ends = set(), 0, set(), {}
    for ln in open(fn):
        if ln.startswith('C '):
            f = ln.split(); comps += 1; classes.add(f[2]); states.add((f[2], f[f.index('dcoset2') + 1]))
        elif ln.startswith('E '):
            f = ln.split(); ends[f[1]] = (f[2], f[3])
    return comps, classes, states, ends

ref, fo, fn = sys.argv[1:4]
K = int(sys.argv[sys.argv.index('--list') + 1]) if '--list' in sys.argv else 10
D = group(ref)
print(f'|D| = {len(D)}')
co, clo, so, eo = load(fo); cn, cln, sn, en = load(fn)
print(f'OLD {fo}: components {co}, classes {len(clo)}, states {len(so)}, T(2,.) end states {len(eo)}')
print(f'NEW {fn}: components {cn}, classes {len(cln)}, states {len(sn)}, T(2,.) end states {len(en)}')
print(f'classes: new not old {len(cln - clo)}, old not new {len(clo - cln)}')
print(f'states: new not old {len(sn - so)}, old not new {len(so - sn)}')
newe = {k: v for k, v in en.items() if k not in eo}
print(f'end states: new not old {len(newe)}, old not new {len([k for k in eo if k not in en])}')
bad = [(k, v) for k, v in en.items() if tuple(int(t) for t in v[1].split(',')) not in D]
c = Counter(v for v in newe.values())
print(f'NEW end states with reflection outside D: {len(bad)}')
print('new end states by (type, R): ' + ', '.join(f'{t} {r} x{n}' for (t, r), n in c.most_common()))
for k, v in bad[:K]: print('OUTSIDE D:', k, v)
for x in sorted(sn - so)[:K]: print('NEW STATE', x[0], x[1])
for x in sorted(so - sn)[:K]: print('OLD-ONLY STATE', x[0], x[1])
