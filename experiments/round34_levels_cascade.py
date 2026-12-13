#!/usr/bin/env python3
"""Round 34 (levels): divisibility cascade of Felsch cyclicity tests for flip cokernels M_m(W, c).

M_d is a quotient of M_m for d | m, so M_m can only be cyclic if every M_d (d | m, d > 1) is.  For each pair
(W, c) the levels in MLIST are tested in increasing order; a level is run only if every proper divisor d > 1 of it
that lies in MLIST came out CYCLIC.  Cap per level: CAPS (same length as MLIST).  Felsch enumerator:
experiments/round33_levels_felsch.cpp (index of <d>, d a complement of c; index 1 <=> M_m cyclic).
Usage: python3 -B round34_levels_cascade.py FELSCH PAIRFILE M1,M2,... CAP1,CAP2,... OUTFILE
PAIRFILE lines "W c" ('##' section lines are kept).
"""
import sys, subprocess, gzip

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def red(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return ''.join(out)


def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def pick_d(c):
    a, b = ev(c)
    for d in ('x', 'y', 'xy', 'xY', 'xxy', 'xyy'):
        e = ev(d)
        if abs(a * e[1] - b * e[0]) == 1:
            return d
    raise ValueError(c)


def run(felsch, W, c, m, cap):
    d = pick_d(c)
    p = subprocess.run([felsch, str(cap), red(W + c) + ',' + c * m, d], capture_output=True, text=True)
    out = p.stdout.strip().splitlines()
    last = out[-1] if out else 'ERROR'
    if last.startswith('INDEX'):
        k = int(last.split()[1])
        tag = 'CYCLIC' if k == 1 else 'NONCYCLIC'
        if 'table check OK' not in last:
            tag = 'ERROR'
    elif last.startswith('OVERFLOW'):
        tag = 'UNDECIDED'
    else:
        tag = 'ERROR'
    return tag, d, last


def main():
    felsch, pf = sys.argv[1], sys.argv[2]
    ms = [int(v) for v in sys.argv[3].split(',')]
    caps = [int(v) for v in sys.argv[4].split(',')]
    outf = sys.argv[5]
    op = gzip.open if pf.endswith('.gz') else open
    sec = ''
    seen = set()
    counts = {}
    with op(pf, 'rt') as f, open(outf, 'w') as out:
        out.write('# cascade: pairs %s, m %s, caps %s\n' % (pf, ms, caps))
        for line in f:
            if line.startswith('##'):
                sec = line[2:].strip().split()[0]
                out.write(line)
                continue
            if line.startswith('#') or not line.strip():
                continue
            W, c = line.split()[:2]
            if (sec, W, c) in seen:
                continue
            seen.add((sec, W, c))
            res = {}
            for m, cap in zip(ms, caps):
                if any(m % d == 0 and res.get(d) != 'CYCLIC' for d in ms if 1 < d < m):
                    continue
                tag, d, last = run(felsch, W, c, m, cap)
                res[m] = tag
                counts[(sec, m, tag)] = counts.get((sec, m, tag), 0) + 1
                out.write('%s %s %s m=%d d=%s %s | %s\n' % (sec, W, c, m, d, tag, last))
                out.flush()
        out.write('# SUMMARY\n')
        for k in sorted(counts):
            out.write('# %s m=%d %s: %d\n' % (k[0], k[1], k[2], counts[k]))


if __name__ == '__main__':
    main()
