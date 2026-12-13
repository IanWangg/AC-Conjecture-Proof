#!/usr/bin/env python3
"""Round 32, track mech2: which torus-like partners are genuine fake-torus relators?

Input: lines "label torus_type word p q canonical_length" (from round32_mech2_fakeadj.py --all).  For each word w
GAP compares the list of (index, abelian invariants) over all subgroups of index <= N of <x,y | w> with the same
list for the torus knot group <a,b | a^p b^-q> (an isomorphism invariant; "true" means the profiles agree, which
is necessary for G_w being the T(p,q) group; "false" proves G_w is not that group).
Usage: python3 round32_mech2_fakecheck.py FILE [N] [gap]
"""
import sys, subprocess
fn = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 5
gap = sys.argv[3] if len(sys.argv) > 3 else 'gap'
rows = [l.split() for l in open(fn) if l.strip()]
def gw(w): return '*'.join({'x': 'a', 'X': 'a^-1', 'y': 'b', 'Y': 'b^-1'}[c] for c in w)
lines = ['F := FreeGroup("a","b");; a := F.1;; b := F.2;;',
         'prof := function(rel) local G; G := F/[rel];; return SortedList(List(LowIndexSubgroupsFpGroup(G, %d), H -> [Index(G, H), AbelianInvariants(H)])); end;;' % N,
         'cache := rec();;']
for r in rows:
    lab, T, w, p, q, L = r
    key = 't%s_%s' % (p, q)
    lines.append('if not IsBound(cache.%s) then cache.%s := prof(a^%s*b^-%s); fi;' % (key, key, p, q))
    lines.append('Print("FAKE %s %s %s T(%s,%s) %s ", prof(%s) = cache.%s, "\\n");' % (lab, T, w, p, q, L, gw(w), key))
lines.append('QUIT;')
out = subprocess.run([gap, '-q', '-b', '-o', '2g'], input='\n'.join(lines) + '\n', capture_output=True, text=True).stdout
res = [l for l in out.splitlines() if l.startswith('FAKE ')]
assert len(res) == len(rows), out[-1000:]
from collections import Counter
cnt = Counter()
for l in res:
    t = l.split()
    cnt[(t[1], t[2], t[-1])] += 1
print('subgroup profile up to index %d compared with the torus knot group of the same Alexander polynomial' % N)
for k in sorted(cnt): print('  %-5s family %-7s profile matches: %-5s %d' % (k[0], k[1], k[2], cnt[k]))
print()
for l in res:
    if l.endswith('true'): print(l)
