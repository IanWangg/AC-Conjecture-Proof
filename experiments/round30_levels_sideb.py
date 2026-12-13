#!/usr/bin/env python3
"""Round 30 (levels): side-B-only flip search for trivially cyclic cokernels (Corollary D2).

If R lies in <<c^m>> (c primitive; see round30_levels_autpow.py), then M_m(W, c) = <x,y | W c, c^m>
is cyclic for every rotation W of R^{+-1}.  By Round 29 Corollary D2 (TH05 Theorem 1+), AK(3) is then
AC-trivial in Q_m = <x,y | R^m> as soon as AK(3) ~AC (W c, v) in F2 for some v with
det[ev(c); ev(v)] = +-1.  (No side-A condition is needed.)
For each rotation W of R^{+-1}, each c in CLIST and each v in VLIST (with the det condition), shorten
W c by Lemma F1 moves with v fixed (Round 28 reduce_fixed_v) and look (b, v) up in AK(3)'s exhausted
cap-CAP cyclic-AC component (8 signed letter images tried).
Usage: python3 -B experiments/round30_levels_sideb.py QUEUE CAP R CLIST VLIST [EXPANSIONS]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue
import importlib.util
spec = importlib.util.spec_from_file_location('fs', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round28_towers_flipsearch.py'))
src = open(spec.origin).read().replace('\nmain()\n', '\n')
fs = {'__file__': spec.origin, '__name__': 'fs'}
exec(compile(src, spec.origin, 'exec'), fs)
canon, inv, apply_map, SIGNED, expo, reduce_fixed_v = fs['canon'], fs['inv'], fs['apply_map'], fs['SIGNED'], fs['expo'], fs['reduce_fixed_v']

def main():
    qf, cap, R, cl, vf = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4].split(','), sys.argv[5]
    expansions = int(sys.argv[6]) if len(sys.argv) > 6 else 12
    comp = set()
    for A, B in read_queue(qf, cap):
        comp.add(tuple(sorted((canon(A), canon(B)))))
    vs = set()
    for line in open(vf):
        v0 = line.split()[0]
        for m in SIGNED:
            vs.add(canon(apply_map(m, v0)))
    vs = sorted(vs)
    Ws = sorted({w[j:] + w[:j] for w in (R, inv(R)) for j in range(len(R))})
    print('AK(3) component states', len(comp), 'R', R, '|W|', len(Ws), '|v|', len(vs), 'c', cl, flush=True)
    ntr = 0; hits = []
    for v in vs:
        ev = expo(v)
        for c in cl:
            ec = expo(c)
            if abs(ec[0] * ev[1] - ec[1] * ev[0]) != 1:
                continue
            for W in Ws:
                ntr += 1
                b = reduce_fixed_v(W + c, v, expansions)
                for m in SIGNED:
                    if tuple(sorted((canon(apply_map(m, b)), canon(apply_map(m, v))))) in comp:
                        hits.append((W, c, v, b))
                        print('HIT W=%s c=%s v=%s  (W c, v) -> (%s, v) in AK(3) component' % (W, c, v, b), flush=True)
                        break
    print('triples', ntr, 'side-B hits', len(hits))

main()
