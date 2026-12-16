#!/usr/bin/env python3
"""Round 49 (track thick): look up every state of a stabilised walk in the classified genus-3 S^3 table.

A walk of `round48_thick_g3w --walk ... --ckpt FILE` stores every discovered state as a line
  orbit_key<TAB>parent_index<TAB>how
(first line: the queue head).  An orbit key is the Aut(F_3)-canonical key of a Whitehead-minimal triple.  The S^3
table is the set of keys classified S3 by `g3w --classify` (Round 48: results/round48_thick_classify_L22.txt.gz,
m <= 22; Round 49: m <= 24).  A walk state whose key is in the table is the reading of a genus-3 Heegaard diagram of
S^3 (up to Aut(F_3)), hence AC-trivial (Lackenby's Theorem 1.3; with M3 computed for every table orbit, by
<= 2-conjugate steps); the walk start (r1, r2, z) would then be AC-trivial up to Aut(F_3), i.e. the candidate
(r1, r2) would be STABLY AC-trivial (not an ordinary-AC statement).  Hits are printed with their parent chain.
Also: the number of states, of states by key length, of states that contain a one-letter relator (stabilised
genus-2 states, outside the table by construction), and of states whose key is any table orbit (S3 or not).
Usage: python3 -I -B round49_thick_walkhits.py WALK.ckpt CLASSIFY1[.gz] [CLASSIFY2 ...]
"""
import gzip
import sys


def opener(fn):
    return gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)


def main():
    ck = sys.argv[1]
    cls = {}
    for fn in sys.argv[2:]:
        for line in opener(fn):
            f = line.rstrip('\n').split('\t')
            if len(f) >= 3 and not line.startswith('#'):
                cls[f[0]] = (int(f[1]), f[2])
    keys, parent, how = [], [], []
    with open(ck) as fh:
        head = int(fh.readline())
        for line in fh:
            f = line.rstrip('\n').split('\t')
            keys.append(f[0])
            parent.append(int(f[1]))
            how.append(f[2] if len(f) > 2 else '')
    bylen = {}
    oneletter = 0
    intable = {}
    hits = []
    for i, k in enumerate(keys):
        L = sum(len(w) for w in k.split(','))
        bylen[L] = bylen.get(L, 0) + 1
        if min(len(w) for w in k.split(',')) == 1:
            oneletter += 1
        if k in cls:
            c = cls[k][1]
            intable[c] = intable.get(c, 0) + 1
            if c == 'S3':
                hits.append(i)
    print('walk', ck, 'states', len(keys), 'expanded (queue head)', head)
    print('table rows', len(cls), 'states in table by class', intable, 'S3 hits', len(hits))
    print('states with a one-letter relator', oneletter)
    print('states by total length', dict(sorted(bylen.items())))
    for i in hits[:20]:
        chain = []
        j = i
        while j >= 0:
            chain.append((j, keys[j], how[j]))
            j = parent[j]
        print('HIT', keys[i], 'chain:')
        for j, k, h in reversed(chain):
            print('   ', j, k, h)


if __name__ == '__main__':
    main()
