#!/usr/bin/env python3
"""Round 52 en §2.1 (research/round-52-en.md): the frozen words of the closures, corrected.
In a signature line 'C id W s size ...' the third field W is the class word (the frozen relator of the node, CL[cls].w in
experiments/round40_en_open.cpp) and the fourth field s is the least partner word of the component (Comp.minw).
Round 51's round51_en_frozen.py read the fourth field; this script reads the third (the frozen words) and, for comparison,
the fourth.  For every distinct word (up to rotation, inversion, signed letter permutation) it computes
  exponent sums, phi = (e_y, -e_x), the phi-path of the cyclic word and Brown's criterion on both sides:
    type F  : max and min of the path each attained once  (ker phi free of finite rank r = w + 1 - |phi(x)| - |phi(y)|:
              G = F_r x| Z, Round 47 Lemma F),
    type A+ / A- : only the min / only the max attained once (ascending HNN extension of a f.g. free group, Brown),
    type N  : neither (ker phi not finitely generated on either side);
  the Alexander polynomial (round51_en_frozen.alexander, optional with --delta) and whether all its factors are cyclotomic.
usage: round52_en_frozen2.py [--delta] [--field 2|3] SIGFILE ..."""
import sys, os
from math import gcd
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import round51_en_whitehead as WH
args = sys.argv[1:]
delta = '--delta' in args
field = 2
if '--field' in args: field = int(args[args.index('--field') + 1])
sigs = [a for a in args if a.endswith('.txt')]
if delta:
    import round51_en_frozen as FR

def pkey(w): return min(WH.canon(w.translate(str.maketrans('xXyY', p))) for p in WH.PERMS)
def expsums(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def brown(w):
    ex, ey = expsums(w)
    if gcd(ex, ey) != 1: return ('gcd', None, None)
    a, b = ey, -ex
    st = {'x': a, 'X': -a, 'y': b, 'Y': -b}
    h = [0]
    for c in w[:-1]: h.append(h[-1] + st[c])
    M, m = max(h), min(h)
    um, uM = h.count(m) == 1, h.count(M) == 1
    typ = 'F' if (um and uM) else ('A+' if um else ('A-' if uM else 'N'))
    return (typ, (M - m) + 1 - abs(a) - abs(b), (a, b))

words = defaultdict(set)
for sig in sigs:
    for l in open(sig):
        if l.startswith('C '):
            f = l.split(); words[pkey(f[field])].add(os.path.basename(sig))
tally = Counter(); bylen = defaultdict(Counter)
torus = 0
TK = set()
for p in range(2, 70):
    for q in range(2, 70):
        if p + q <= 72: TK.add(WH.orbit_key('x' * p + 'y' * q)[0])
out = []
for k in sorted(words, key=lambda w: (len(w), w)):
    if len(k) <= 72 and WH.orbit_key(k)[0] in TK: tally['torus'] += 1; continue
    typ, r, ph = brown(k)
    tally[typ] += 1; bylen[typ][len(k)] += 1
    extra = ''
    if delta and typ != 'gcd':
        P, cyc = FR.alexander(k)
        tally[f'{typ}, Delta cyclotomic' if cyc else f'{typ}, Delta not cyclotomic'] += 1
        if typ == 'F' and P.degree() != r: tally['F with rank != deg Delta (check!)'] += 1
        extra = f' deg Delta {P.degree()} cyclotomic {cyc}'
    out.append(f'{k} len {len(k)} type {typ} rank {r} phi {ph}{extra}')
print(f'# round52_en_frozen2.py field {field} ({"class words = frozen relators" if field == 2 else "least partners of components"}); signatures {len(sigs)}; distinct words {len(words)}')
print('# tally:', dict(tally))
for t in bylen: print(f'# type {t} by length:', dict(sorted(bylen[t].items())))
for o in out: print(o)
