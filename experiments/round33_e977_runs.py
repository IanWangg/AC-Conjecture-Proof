#!/usr/bin/env python3
"""Round 33, track e977: run table of an escape certificate with exact frozen relators, Whitehead class
representatives (least canonical word of the minimal level), Sym groups and Alexander polynomials.
Usage: python3 round33_e977_runs.py CERT.json [first_state last_state]
"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round33_e977_lib import *
from round32_mech2_anatomy import alexander, TOR

def wclass(w):
    L, S, ov = minimal_set(w)
    return L, min(S), len(S)

def main():
    fn = sys.argv[1]
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    c, st = load_states(fn)
    print('certificate', fn, 'moves', len(st) - 1, 'h =', c['automorphism']['matrix'])
    cls = {}
    for (j, a, b) in runs_of(st):
        if b < lo or a > hi:
            continue
        w = cycred(st[a][j]); p0 = cycred(st[a][1 - j]); p1 = cycred(st[b][1 - j])
        L, rep, ns = wclass(w)
        cl = classify(w)
        if rep not in cls:
            cls[rep] = 'C%d' % len(cls)
        al = alexander(w) if not cl.startswith('T(') else None
        tor = TOR.get(al)
        pcl0 = classify(p0); pcl1 = classify(p1)
        print('run states %3d-%3d frozen[%d] %-8s %-4s rep %-20s |w|=%3d  partner %s(%d) -> %s(%d)  Alex %s%s'
              % (a, b, j, cl, cls[rep], rep, len(w), pcl0, len(p0), pcl1, len(p1), al,
                 ('  =T%s' % (tor,)) if tor else ''))
    print('classes:', cls)

if __name__ == '__main__':
    main()
