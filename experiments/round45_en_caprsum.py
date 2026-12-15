#!/usr/bin/env python3
"""Round 45, track en: one-line summaries of E(n) closure runs Cl(n, c) (research/round-45-en.md, sections 1.4-1.5).

Reads the run logs run_en{n}_und{TAG}.txt written by experiments/round40_en_run.sh (TAG = '' for c = 0, 'd2', 'd4', ...) and
prints, per run: nodes, classes, T(2,.) end states (in D / outside D, by type from the sig file), family-test triples (g outside
D, FAMESC, FAMOPEN), exact torus families enumerated, hub tests (HUBESC / HUBOPEN), torus re-entry nodes, time, exit code.
usage: python3 -B experiments/round45_en_caprsum.py RUNDIR 'n1,n2,...' 'TAG1,TAG2,...'
"""
import os
import re
import sys
from collections import Counter


def grab(pat, txt, default='-'):
    m = re.search(pat, txt)
    return m.group(1) if m else default


def main():
    d = sys.argv[1]
    ns = [int(v) for v in sys.argv[2].split(',')]
    tags = sys.argv[3].split(',')
    print('# c  n   exit  nodes  classes  endstates(inD/outD)  T(2,2n-1)/T(2,5)  triples(gOutD,FAMESC,FAMOPEN)  torusfam  '
          'hub(tests,HUBESC,HUBOPEN)  reentry  time')
    for tag in tags:
        c = 0 if tag in ('', '0') else int(tag[1:])
        t = '' if tag in ('', '0') else tag
        for n in ns:
            f = '%s/run_en%d_und%s.txt' % (d, n, t)
            if not os.path.exists(f):
                continue
            txt = open(f).read()
            ex = grab(r'\nEXIT (\d+)', txt, '?')
            nodes = grab(r'# nodes (\d+)', txt)
            cls = grab(r'\), classes (\d+), frozen', txt)
            ind = grab(r'reflection in D (\d+), OUTSIDE D', txt)
            outd = grab(r'reflection in D \d+, OUTSIDE D (\d+)', txt)
            trip = grab(r'\(component pair, tau\) triples (\d+)', txt)
            gout = grab(r'with g outside D (\d+)', txt)
            fesc = grab(r'connected \(FAMESC\) (\d+)', txt)
            fopen = grab(r'not connected \(FAMOPEN\) (\d+)', txt)
            tf = grab(r'exact torus families \(Round 36\): enumerated (\d+)', txt)
            ht = grab(r'partner tests (\d+):', txt)
            hesc = grab(r'member \(HUBESC\) (\d+)', txt)
            hopen = grab(r'undecided \(HUBOPEN\) (\d+)', txt)
            ren = grab(r'torus re-entry nodes created (\d+)', txt)
            tm = grab(r'; time ([0-9.]+)s\n', txt)
            typ = Counter()
            sg = '%s/sig_en%d_und%s.txt' % (d, n, t)
            if os.path.exists(sg) and ex == '0':
                for ln in open(sg):
                    if ln.startswith('E '):
                        typ[ln.split()[2]] += 1
            big = typ.get('T(2,%d)' % (2 * n - 1), 0)
            five = typ.get('T(2,5)', 0)
            print('%3d %3d %5s %7s %8s %9s/%-3s %9d/%-5d %7s(%s,%s,%s) %4s %10s(%s,%s,%s) %4s %7s'
                  % (c, n, ex, nodes, cls, ind, outd, big, five, trip, gout, fesc, fopen, tf, '', ht, hesc, hopen, ren, tm))


if __name__ == '__main__':
    main()
