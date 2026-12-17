#!/usr/bin/env python3
"""round55_thick_levelset.py -- Round 55, track thick.  Written for this round.

Independent (pure Python) computation of the Whitehead level set of a tuple of cyclic words in F_3 = <x, y, z>
(letters xXyYzZ, capitals = inverses): all tuples of minimal total length in the Aut(F_3)-orbit, up to renaming and
inverting generators, cyclic permutation and inversion of each relator and permutation of the relators.  By
Whitehead's peak reduction (Higgins-Lyndon), the set of minimal representatives is connected under the level
Whitehead automorphisms (A, a) together with signed permutations, so a breadth-first search from one minimal
representative finds all of them.  The input must be Whitehead-minimal (checked: no Whitehead automorphism shortens it).

Used in research/round-55-thick.md section 2.4 as a second check (independent of dm52's level_set) that two S^3
orbits of m = 33 with DM diagrams have no minimal representative with a relator of length <= 2.
Usage: python3 -I -B round55_thick_levelset.py KEY [KEY ...]
Prints per key: minimality, level-set size, the minimum and the multiset of shortest-relator lengths over the set.
"""
import sys
from itertools import permutations, product
from collections import Counter

LET = 'xXyYzZ'


def inv(w):
    return w[::-1].swapcase()


def cyc(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    i, j = 0, len(st) - 1
    while i < j and st[i] == st[j].swapcase():
        i += 1
        j -= 1
    return ''.join(st[i:j + 1])


def canon_cyc(w):
    if not w:
        return w
    cands = []
    for v in (w, inv(w)):
        for k in range(len(v)):
            cands.append(v[k:] + v[:k])
    return min(cands)


SIGNED = []
for perm in permutations('xyz'):
    for signs in product([0, 1], repeat=3):
        m = {}
        for g, h, s in zip('xyz', perm, signs):
            m[g] = h.upper() if s else h
            m[g.upper()] = h if s else h.upper()
        SIGNED.append(m)


def normal(R):
    best = None
    for m in SIGNED:
        t = tuple(sorted((canon_cyc(''.join(m[c] for c in r)) for r in R), key=lambda w: (len(w), w)))
        if best is None or t < best:
            best = t
    return best


def whitehead_autos():
    out = []
    for a in LET:
        others = [c for c in LET if c.lower() != a.lower()]
        for bits in product([0, 1], repeat=4):
            A = {a} | {c for c, b in zip(others, bits) if b}
            img = {}
            for g in 'xyz':
                if g == a.lower():
                    img[g] = g
                    continue
                pre = inv(a) if g.upper() in A else ''
                post = a if g in A else ''
                img[g] = pre + g + post
            out.append(img)
    return out


AUTOS = whitehead_autos()


def apply(img, w):
    return cyc(''.join(img[c] if c.islower() else inv(img[c.lower()]) for c in w))


def level_set(R0):
    m0 = sum(len(r) for r in R0)
    start = normal([cyc(r) for r in R0])
    seen = {start}
    todo = [start]
    shorter = False
    while todo:
        R = todo.pop()
        for img in AUTOS:
            S = [apply(img, r) for r in R]
            L = sum(len(s) for s in S)
            if L < m0:
                shorter = True
            if L == m0:
                n = normal(S)
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
    return seen, shorter


def main():
    for key in sys.argv[1:]:
        R = key.split(',')
        ls, shorter = level_set(R)
        mins = Counter(min(len(r) for r in T) for T in ls)
        print('%s\tminimal %s\tlevel set %d\tmin relator length %d\tshortest-relator lengths %s' % (
            key, not shorter, len(ls), min(mins), dict(sorted(mins.items()))))


if __name__ == '__main__':
    main()
