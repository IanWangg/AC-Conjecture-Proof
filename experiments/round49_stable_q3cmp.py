#!/usr/bin/env python3
"""Round 49, stable track, section 4: compare the verdicts of the C++ cascade (round49_stable_walk.cpp, mode dtest:
one line "tw V D3 D5 D7 thmC verdict" per input row) with the reference freeness decisions of Rounds 47-49.

usage: round49_stable_q3cmp.py DTFILE REF
  REF = ver:FILE[,FILE...]     Round 48/49 GAP verdict files ("i k= V= ... VERDICT", FREE_THM_D = free), concatenated
        meta:FILE:N            Round 48 v5ns.meta ("row code ... VERDICT", FREE_* = free; rows not listed are
                               structured, i.e. non-free by Corollary A'), N = number of rows of the layer
        allfree | allnonfree   every row free / non-free (residual-0 sample / pi-angle-structured sample)
Prints the confusion table (cascade verdict x reference) and "SURV == FREE: yes/no".
"""
import sys
from collections import Counter


def ref_list(spec, n):
    if spec == 'allfree':
        return ['free'] * n
    if spec == 'allnonfree':
        return ['nonfree'] * n
    kind, rest = spec.split(':', 1)
    if kind == 'ver':
        out = []
        for fn in rest.split(','):
            for line in open(fn):
                p = line.split()
                if p:
                    out.append('free' if p[-1] == 'FREE_THM_D' else 'nonfree' if p[-1].startswith('NONFREE') else 'open')
        return out
    if kind == 'meta':
        fn, N = rest.rsplit(':', 1)
        out = ['nonfree'] * int(N)
        for line in open(fn):
            p = line.split()
            if p:
                out[int(p[0]) - 1] = 'free' if p[-1].startswith('FREE') else 'nonfree'
        return out
    raise SystemExit('bad REF ' + spec)


def main():
    dt = [l.split() for l in open(sys.argv[1]) if l.strip()]
    ref = ref_list(sys.argv[2], len(dt))
    if len(ref) != len(dt):
        raise SystemExit('length mismatch: %d cascade lines, %d reference rows' % (len(dt), len(ref)))
    tab = Counter((d[-1], r) for d, r in zip(dt, ref))
    verdicts = sorted({d[-1] for d in dt})
    print('%s: %d rows' % (sys.argv[1], len(dt)))
    for v in verdicts:
        print('  %-11s free %6d  non-free %6d  open %d' % (v, tab[(v, 'free')], tab[(v, 'nonfree')], tab[(v, 'open')]))
    surv_ok = all((d[-1] == 'SURV') == (r == 'free') for d, r in zip(dt, ref))
    print('  SURV == FREE: %s' % ('yes' if surv_ok else 'no'))


if __name__ == '__main__':
    main()
