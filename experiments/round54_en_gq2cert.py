#!/usr/bin/env python3
"""Round 54 en (research/round-54-en.md §3): convert the SEP records of round54_en_gq.g (GAP GQuotients onto finite simple
groups) into certificate lines for round52_en_permcheck.py ('W s homs GAP-GQuotients-H' / '  t sep K a b', 0-based images),
when the cycle types of t and s differ in the given action; records with equal cycle types (non-conjugate in H, same cycle
type) are written to a second file 'W s t H K a b' for the conjugacy-class checker round54_en_orbcheck.py (orbital counts of powers).
usage: round54_en_gq2cert.py GAPOUT CERT CONJ"""
import sys, re
txt = open(sys.argv[1]).read().replace('\\\n', '')   # GAP wraps long lines with a backslash
# join wrapped lines: records start with SEP, #, OPEN
recs = re.split(r'\n(?=SEP |# |OPEN )', txt)
cert, conj = [], []
for r in recs:
    r = ' '.join(r.split())
    if not r.startswith('SEP '): continue
    m = re.match(r'SEP (\S+) (\S+) (\S+) (\S+) (\d+) \[ ([\d, ]+) \] \[ ([\d, ]+) \] ctype_t (.*) ctype_s (.*)$', r)
    W, s, t, H, K = m.group(1), m.group(2), m.group(3), m.group(4), int(m.group(5))
    a = [int(v) - 1 for v in m.group(6).split(',')]; b = [int(v) - 1 for v in m.group(7).split(',')]
    assert len(a) == K == len(b)
    ct, cs = m.group(8).replace(' ', ''), m.group(9).replace(' ', '')
    line = (W, s, t, H, K, ','.join(map(str, a)), ','.join(map(str, b)))
    (cert if ct != cs else conj).append(line)
with open(sys.argv[2], 'w') as fo:
    fo.write('# Round 54 en §3: epimorphisms G_W -> H (GAP GQuotients) with different cycle types of t and s; check: python3 experiments/round52_en_permcheck.py FILE\n')
    for W, s, t, H, K, a, b in cert:
        fo.write(f'{W} {s} homs GAP-GQuotients-{H}\n  {t} sep {K} {a} {b}\n')
with open(sys.argv[3], 'w') as fo:
    for rec in conj: fo.write(' '.join(map(str, rec)) + '\n')
print('cycle-type certificates', len(cert), 'equal cycle type (conjugacy check needed)', len(conj))
