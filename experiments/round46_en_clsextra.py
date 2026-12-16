#!/usr/bin/env python3
"""Round 46, track en (research/round-46-en.md, section 4.3): classify extra f0 slice words (partners of frozen R_n, not in the cap-L ball) by the independent canonicaliser of
round44_en_spawnconc (reduce_pair, level); compare with closure class dumps. usage: n WORDS DUMP1 [DUMP2 ...]"""
import sys
from collections import Counter
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_spawnconc as S
n = int(sys.argv[1]); words = open(sys.argv[2]).read().split()
dumps = [set(l.split()[0] for l in open(d)) for d in sys.argv[3:]]
BWL = 2 * n + 20
Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
key = lambda z: z.translate(S.CODE)
res = Counter(); newcls = {}
for w in words:
    wr, Fr = S.reduce_pair(w, Rn)
    st, t = S.level(wr, Fr)
    if t: res['torus'] += 1; continue
    if len(wr) > BWL: res['WL>bwl'] += 1; continue
    K = min((u for u, _ in st), key=key)
    tag = ''.join(str(i) if K in D else '-' for i, D in enumerate(dumps))
    res[(len(K) - 2 * n, tag)] += 1
    if all(K not in D for D in dumps): newcls.setdefault(K, w)
print('n=%d: %d extra slice words; classification (WL-2n, membership in dumps) ->' % (n, len(words)))
for k in sorted(res, key=str): print('  ', k, res[k])
print('classes in none of the dumps: %d' % len(newcls))
for K, w in sorted(newcls.items())[:10]: print('   ', K, len(K), 'from', w)
open('newcls_n%d.txt' % n, 'w').write(''.join('%s %s\n' % (K, w) for K, w in sorted(newcls.items())))
