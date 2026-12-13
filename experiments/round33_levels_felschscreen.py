#!/usr/bin/env python3
"""Round 33 (levels): Felsch coset-enumeration screen for cyclicity of flip cokernels M_m(W,c) = <x,y | W c, c^m>.

M_m is cyclic iff [M_m : <d>] = 1 for d with det[ev c; ev d] = +-1 (Round 31 tcscreen convention).  Uses the
from-scratch Felsch enumerator experiments/round33_levels_felsch.cpp (binary given as FELSCH).  Prints one line per
case: CYCLIC (index 1) / NONCYCLIC index k / UNDECIDED (overflow at MAXCOSETS), with definitions and coincidences.
Input lines: "W c" (side-B pair lists of round31_levels_sideB_pairs.txt.gz) or "W c m"; '#' lines are copied.
Usage: python3 -B round33_levels_felschscreen.py FELSCH PAIRFILE M[,M2,...] MAXCOSETS OUTFILE [SECTIONFILTER]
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


def run_case(felsch, W, c, m, maxc):
    rel1 = red(W + c)
    rel2 = c * m
    d = pick_d(c)
    p = subprocess.run([felsch, str(maxc), rel1 + ',' + rel2, d], capture_output=True, text=True)
    out = p.stdout.strip().splitlines()
    last = out[-1] if out else 'ERROR'
    if last.startswith('INDEX'):
        k = int(last.split()[1])
        tag = 'CYCLIC' if k == 1 else 'NONCYCLIC index %d' % k
        if 'table check OK' not in last:
            tag = 'ERROR(check) ' + tag
    elif last.startswith('OVERFLOW'):
        tag = 'UNDECIDED'
    else:
        tag = 'ERROR'
    return tag, d, last


def main():
    felsch, pf, ms, maxc, outf = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
    filt = sys.argv[6] if len(sys.argv) > 6 else None
    mlist = [int(x) for x in ms.split(',')]
    op = gzip.open if pf.endswith('.gz') else open
    section = ''
    counts = {}
    with op(pf, 'rt') as f, open(outf, 'w') as out:
        out.write('# felsch screen: pairs %s, m in %s, max cosets %d, section filter %s\n' % (pf, mlist, maxc, filt))
        for line in f:
            if line.startswith('##'):
                section = line[2:].strip()
                if filt is None or filt in section:
                    out.write(line)
                continue
            if line.startswith('#') or not line.strip():
                continue
            if filt is not None and filt not in section:
                continue
            parts = line.split()
            W, c = parts[0], parts[1]
            ml = [int(parts[2])] if len(parts) > 2 else mlist
            for m in ml:
                tag, d, last = run_case(felsch, W, c, m, maxc)
                key = (section, m, tag.split()[0])
                counts[key] = counts.get(key, 0) + 1
                out.write('%s %s m=%d d=%s %s | %s\n' % (W, c, m, d, tag, last))
                out.flush()
        out.write('# SUMMARY\n')
        for k in sorted(counts):
            out.write('# %s m=%d %s: %d\n' % (k[0], k[1], k[2], counts[k]))


if __name__ == '__main__':
    main()
