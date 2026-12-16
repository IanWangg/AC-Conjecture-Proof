#!/usr/bin/env python3
# Round 53 en §3: final tally of a family-test extension (stage files TAG.cand.psl, TAG.open.perm, TAG.open2.psl in ./fam, candrefl output).
# usage: python3 round53_en_tally.py TAG REFLOUT
# final tally of a family-test extension: TAG with stage files fam/TAG.cand.psl, fam/TAG.open.perm, fam/TAG.open2.psl, refl out
import sys
from collections import Counter
T, reflout = sys.argv[1], sys.argv[2]
refl = {}
for l in open(reflout):
    r = l.split()
    if r[2] == 'NOT-T(2,P)': refl[(r[0], r[1])] = ('notT2P', '?'); continue
    refl[(r[0], r[1])] = ('dec' if r[7] != '0' and r[5] == '0' else ('inD' if r[7] == '0' else 'mixed'), r[3])
def parse(fn):
    out = {}; W = None
    for l in open(fn):
        f = l.split()
        if not f or l.startswith('#'): continue
        if not l.startswith(' '): W = f[0]; continue
        out[(W, f[0])] = f[1]
    return out
a = parse(f'fam/{T}.cand.psl'); b = parse(f'fam/{T}.open.perm'); c = parse(f'fam/{T}.open2.psl')
ncand = len(a)
s1 = sum(1 for v in a.values() if v == 'psl'); o1 = [k for k, v in a.items() if v == 'OPEN']
s2 = sum(1 for k in o1 if b.get(k) == 'sep'); o2 = [k for k in o1 if b.get(k) == 'OPEN']
s3 = sum(1 for k in o2 if c.get(k) == 'psl'); o3 = [k for k in o2 if c.get(k) == 'OPEN']
print(f'{T}: candidates {ncand}; PSL(2,p) p<=73 separated {s1}, open {len(o1)} ' +
      f'(decisive {sum(1 for k in o1 if refl[k][0]=="dec")}); S5-S8 separated {s2}, open {len(o2)} ' +
      f'(decisive {sum(1 for k in o2 if refl[k][0]=="dec")}); PSL(2,p) 79<=p<=139 separated {s3}; FINAL OPEN {len(o3)} ' +
      f'(decisive {sum(1 for k in o3 if refl[k][0]=="dec")}, R in D {sum(1 for k in o3 if refl[k][0]=="inD")}, other {sum(1 for k in o3 if refl[k][0] not in ("dec","inD"))})')
print('  open-after-PSL73 by (status, P):', sorted(Counter(refl[k] for k in o1).items()))
for k in o3: print('  FINAL OPEN', k[0], k[1], refl[k])
