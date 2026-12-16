#!/usr/bin/env python3
"""Round 52 en §3 (research/round-52-en.md): list the torus words t of a closure signature's end states that are not a
signed-letter-permutation image of W_E or R_n (rotation and inversion allowed), with their lengths, multiplicities,
Whitehead orbit keys (round51_en_whitehead.orbit_key) and the minimal length of their Aut-orbit.
usage: round52_en_othertorus.py n SIG"""
import sys, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round51_en_whitehead.py')).read().split("if __name__ == '__main__':")[0]
exec(src)
n = int(sys.argv[1]); sig = sys.argv[2]
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
cE, cR = canon(WE), canon(Rn)
cnt = Counter(); typ = {}
for l in open(sig):
    if not l.startswith('E '): continue
    W, t = l.split()[1].split('|')
    if t not in typ:
        typ[t] = any(canon(t.translate(str.maketrans('xXyY', p))) in (cE, cR) for p in PERMS)
    if not typ[t]: cnt[canon(t)] += 1
kE = orbit_key(WE)[0]; kR = orbit_key(Rn)[0]
print(f'# {sig}: {sum(cnt.values())} end states with a torus word that is not a signed-permutation image of W_E or R_{n}; {len(cnt)} distinct words (up to rotation, inversion)')
bylen = Counter(len(t) for t in cnt)
print('# by length:', dict(sorted(bylen.items())))
for t, c in sorted(cnt.items(), key=lambda a: (len(a[0]), a[0])):
    k, L, sz = orbit_key(t)
    print(f'{t} len {len(t)} x{c} orbit-min-length {L} key {k} {"= key(W_E)" if k == kE else ("= key(R_n)" if k == kR else "OTHER")}')
