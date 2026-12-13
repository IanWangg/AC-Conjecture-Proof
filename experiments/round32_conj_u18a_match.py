#!/usr/bin/env python3
"""Round 32, track conj: which of the 1412 U18a family-length-2 candidates of Round 31 (Run D of
results/round31_bridge2_u18a.txt) have a first half (W_d, u, t1) refuted by a certificate file of SEP lines
(round32_conj_sl2sep format).  Prints the count and the h-distribution of the refuted candidates.
Usage: round32_conj_u18a_match.py results/round31_bridge2_u18a.txt certificates/round32_conj_sep_u18a.txt
"""
import collections
import sys

cand_file, sep_file = sys.argv[1], sys.argv[2]
sep = set()
for line in open(sep_file):
    if line.startswith('SEP '):
        t = line.split()
        sep.add((t[1], t[2], t[3]))
lines = open(cand_file).read().split('\n')
start = [i for i, l in enumerate(lines) if l.startswith('## All 1412 candidates')][0]
cands = [l for l in lines[start:] if l.startswith('CAND')]
hit = collections.Counter()
n = 0
for l in cands:
    t = l.split()
    d = {k: t[t.index(k) + 1] for k in ('Wd', 'u', 't1', 'h')}
    if (d['Wd'], d['u'], d['t1']) in sep:
        n += 1
        hit[d['h']] += 1
print('candidates in Run D: %d; first half refuted by %s: %d' % (len(cands), sep_file, n))
print('h distribution of the refuted candidates:', dict(hit))
