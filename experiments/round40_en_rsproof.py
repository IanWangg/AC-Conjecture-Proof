#!/usr/bin/env python3
"""Round 40, track en: experiments/round39_census_rsproof.py generalised to any 2-generator presentation
(research/round-40-en.md, section 4).  The Round 39 program has the relators of L = <a, b | a^2, u^5, v^2> hard-coded
(RELS, 'range(3)', and a BFS transversal that uses only a, b, b^-1, which assumes a = a^-1).  This wrapper loads the
Round 39 source unchanged on disk and makes five textual substitutions before executing it:
  RELS := the relators given with --rels (comma separated words; letters a/b, p/q or x/y, capitals = inverses),
  the BFS transversal uses a, a^-1, b, b^-1, every relator is rewritten (range(len(RELS))),
  the certificate header lists the relators as 'REL r word' lines (checked by experiments/round40_en_bcheck.py) and drops the
  pointer to the Round 39 checker.
usage: python3 -B experiments/round40_en_rsproof.py --rels R0,R1,... [--use CERT] ACTION_FILE TARGET_WORD OUT_CERT
ACTION_FILE: lines 'N n', 'PA perm of a (1-based images)', 'PB perm of b' (point 1 = the subgroup), as in Round 39.
"""
import os
import sys

TR = str.maketrans('pPqQxXyY', 'aAbBaAbB')
i = sys.argv.index('--rels')
RELS40 = [w.translate(TR) for w in sys.argv[i + 1].split(',')]
del sys.argv[i:i + 2]
if len(sys.argv) > 2:
    sys.argv[2] = sys.argv[2].translate(TR)
src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'round39_census_rsproof.py')
src = open(src_path).read()
subs = [
    ("RELS = [parse('aa'), U * 5, V * 2]", "RELS = [parse(r) for r in RELS40]"),
    ("    for x in (1, 2, -2):", "    for x in (1, -1, 2, -2):"),
    ("        for r in range(3):", "        for r in range(len(RELS)):"),
    ('        f.write("# L = <a,b | R0, R1, R2>, R0 = aa, R1 = (Bababa)^5, R2 = (aBaBabaBaBabaB)^2  (A = a^-1, B = b^-1)\\n")',
     '        f.write("# G = <a,b | R0, R1, ...> (A = a^-1, B = b^-1); generalised by experiments/round40_en_rsproof.py\\n")\n'
     '        f.write("# checker: python3 -B experiments/round40_en_bcheck.py THIS_FILE\\n")\n'
     '        for k, r in enumerate(RELS):\n'
     '            f.write(f"REL {k} {show(r)}\\n")'),
    ('        f.write("# checker: python3 -B experiments/round39_census_bcheck.py THIS_FILE\\n")\n', ''),
]
for a, b in subs:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
g = {'__name__': '__main__', '__file__': src_path, 'RELS40': RELS40}
exec(compile(src, src_path + ' (round40 generalised)', 'exec'), g)
