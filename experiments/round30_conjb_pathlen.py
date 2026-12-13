#!/usr/bin/env python3
"""Round 30, track conjb: canonical lengths along the engine paths of an --explain output of
experiments/round25_c4_orbit.cpp (before certificate encoding).

For every CHAINHIT block: the canonical length (|Ka|+|Kb| of the 'key' fields) of every orbit on PATH1 and
PATH2 (the two paths whose frames are compared), their maximum, and the source canonical length.  The certificate
produced by round25_c4_chain2cert.py realises some engine edges with extra multiplications (role changes of the two
relators), whose intermediate states can be longer; the maximum printed here is the canonical length the bridge
actually needs in the orbit graph.

Usage: python3 round30_conjb_pathlen.py EXPLAIN.txt
"""
import re
import sys

for fn in sys.argv[1:]:
    blk = None
    out = []
    for line in open(fn):
        if line.startswith('CHAINHIT'):
            blk = {'hit': line.split(' kind')[0][9:].strip(), 'p1': [], 'p2': [], 'cur': None}
        elif blk is not None and line.startswith('PATH1'):
            blk['cur'] = 'p1'
        elif blk is not None and line.startswith('PATH2'):
            blk['cur'] = 'p2'
        elif blk is not None and line.startswith('PROD') and blk['cur']:
            m = re.search(r'\| key (\S+) (\S+) \|', line)
            if m:
                blk[blk['cur']].append(len(m.group(1)) + len(m.group(2)))
        elif blk is not None and line.startswith('ENDCHAIN'):
            out.append(blk)
            blk = None
        elif line.startswith('SRCCANON'):
            m = re.search(r'key (\S+) (\S+)', line)
            src = len(m.group(1)) + len(m.group(2)) if m else None
    for b in out:
        allv = b['p1'] + b['p2']
        print('%s chain %s: source %s, path1 %s, path2 %s, max canonical length on the engine paths %s' % (
            fn.split('/')[-1], b['hit'], src, b['p1'], b['p2'], max(allv) if allv else src))
