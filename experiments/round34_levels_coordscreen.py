#!/usr/bin/env python3
"""Round 34 (levels): Felsch screen of COORDINATE cokernels <x,y | u, R^m> (Round 32 section 4 route).

For a pair (u, v) with AK(3) ~AC (u, v) in F2, a cyclic cokernel <x,y | u, R^m> closes level m of the tower
<x,y | R^m> (TH05 Theorem 1+, Lean pair_metabelian_cokernel; for flips u = W c this is Corollary D2).  Input: the
Alexander-filtered coordinate list of experiments/round32_levels_alexfilter.py (lines "u v", one per cyclic class,
all 8 signed letter images of AK(3)'s exhausted cap-24 component).  Cyclic iff [G : <d>] = 1 (d a complement of
u); Felsch enumerator experiments/round33_levels_felsch.cpp.  With a list of levels, a level is tested only if
every smaller level in the list dividing it came out CYCLIC (divisibility cascade).
Usage: python3 -B round34_levels_coordscreen.py FELSCH COORDFILE R M1,M2,.. CAP1,CAP2,.. OUT [MAXLEN]
"""
import sys, subprocess

def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

def pick_d(u):
    a, b = ev(u)
    for d in ('x', 'y', 'xy', 'xY', 'xxy', 'xyy', 'xxY', 'xYY', 'xxxy', 'xyyy'):
        e = ev(d)
        if abs(a * e[1] - b * e[0]) == 1:
            return d
    # general case: Bezout, d = x^e0 y^e1 with a*e1 - b*e0 = +-1 (exists since ev(u) is primitive)
    for s in range(1, 60):
        for e0 in range(-s, s + 1):
            for e1 in (s - abs(e0), abs(e0) - s):
                if abs(a * e1 - b * e0) == 1:
                    return ('x' if e0 > 0 else 'X') * abs(e0) + ('y' if e1 > 0 else 'Y') * abs(e1)
    raise ValueError(u)

def main():
    felsch, cf, R = sys.argv[1], sys.argv[2], sys.argv[3]
    ms = [int(v) for v in sys.argv[4].split(',')]
    caps = [int(v) for v in sys.argv[5].split(',')]
    outf = sys.argv[6]
    maxlen = int(sys.argv[7]) if len(sys.argv) > 7 else 999
    counts = {}
    with open(outf, 'w') as out:
        out.write('# coordinate cokernels <x,y | u, R^m>, R = %s, m %s, caps %s, |u| <= %d\n' % (R, ms, caps, maxlen))
        for line in open(cf):
            u, v = line.split()[:2]
            if len(u) > maxlen:
                continue
            d = pick_d(u)
            res = {}
            for m, cap in zip(ms, caps):
                if any(m % k == 0 and res.get(k) != 'CYCLIC' for k in ms if 1 < k < m):
                    continue
                p = subprocess.run([felsch, str(cap), u + ',' + R * m, d], capture_output=True, text=True)
                o = p.stdout.strip().splitlines()
                last = o[-1] if o else 'ERROR'
                if last.startswith('INDEX'):
                    tag = 'CYCLIC' if last.split()[1] == '1' else 'NONCYCLIC'
                    if 'table check OK' not in last:
                        tag = 'ERROR'
                elif last.startswith('OVERFLOW'):
                    tag = 'UNDECIDED'
                else:
                    tag = 'ERROR'
                res[m] = tag
                counts[(m, tag)] = counts.get((m, tag), 0) + 1
                if tag != 'UNDECIDED':
                    out.write('%s %s m=%d d=%s %s | %s\n' % (u, v, m, d, tag, last))
                    out.flush()
        out.write('# SUMMARY ' + ' '.join('m=%d:%s=%d' % (k[0], k[1], c) for k, c in sorted(counts.items())) + '\n')

if __name__ == '__main__':
    main()
