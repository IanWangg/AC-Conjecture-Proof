#!/usr/bin/env python3
"""Assemble certificates/round38_twinf_kadj_sep.txt from kadjsep_*.out (MAT lines) and kadj_perm.txt (GAP PERM records)."""
import re, sys, os
words = open(sys.argv[4] if len(sys.argv) > 4 else 'both13.txt').read().split()
L = ['# Round 38, track twinf: (K_adj) separations for the 13 cross-type classes (one word W per class: the canonical',
     '# Whitehead-minimal word).  For each W: base partners t (Theorem T base key; T(2,7) and T(2,5)) and every T(2,5)/T(2,7)',
     '# word u with |u| <= 18, |det(ab u, ab W)| = 1 and a NON-base key.  Each line shows that u is conjugate neither to t nor to',
     '# t^-1 in G_W = <x,y | W>, so (u, W) is not in the W-frozen family of (t, W): (K_adj) holds for these candidates.',
     '# Format of experiments/round36_coord_sepcheck.py (MAT ... S p a b: SL(2,p); PERM ... n ximg yimg: coset action of G_W).',
     '# Produced by experiments/round38_twinf_kadjsep.py (SL(2,p), p <= 13) and round38_twinf_kadj_gap.g (index <= 12).']
for w in words:
    for l in open(os.path.join(sys.argv[3] if len(sys.argv) > 3 else '.', 'kadjsep_%s.out' % w)):
        if l.startswith('MAT '): L.append(l.strip())
txt = open(sys.argv[2] if len(sys.argv) > 2 else 'round38_twinf_kadj_perm.txt').read()
recs = re.findall(r'\[\s*"(\w+)",\s*"(\w+)",\s*"(\w+)",\s*(\d+),\s*\[([\d,\s]*)\],\s*\[([\d,\s]*)\]\s*\]', txt)
for W, u, t, n, a, b in recs:
    n = int(n)
    a = [int(z) for z in a.replace(' ', '').replace('\n', '').split(',') if z != '']
    b = [int(z) for z in b.replace(' ', '').replace('\n', '').split(',') if z != '']
    L.append('PERM kadj %s %s %s %d %s %s' % (W, u, t, n, ','.join(map(str, a)), ','.join(map(str, b))))
open(sys.argv[1], 'w').write('\n'.join(L) + '\n')
print('MAT lines', sum(1 for l in L if l.startswith('MAT')), 'PERM lines', sum(1 for l in L if l.startswith('PERM')))
