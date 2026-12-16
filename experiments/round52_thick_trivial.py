#!/usr/bin/env python3
"""round52_thick_trivial.py -- Round 52, track thick.  Written for this round.

Certify that the group of a balanced presentation <x, y, z | r1, r2, r3> is trivial by Tietze eliminations:
while some generator g occurs exactly once in some relator r (as g or G), rotate r to g^e w (w free of g), replace
g by w^(-e) in every other relator and delete g and r.  Each step keeps the group (Tietze), so reaching zero
generators, or one generator whose relators have exponent sums with gcd 1, proves the group trivial.  When no
generator occurs exactly once, one Nielsen transvection g -> g h^k or g -> h^k g (|k| <= KMAX, an automorphism of
the free group, so the group is unchanged) is tried first, and the search recurses (depth <= DEPTH).

Input: lines "r1,r2,r3[<TAB>...]" (letters xXyYzZ, capital = inverse).  Output: one line per input,
  key<TAB>TRIVIAL<TAB>step;step;...      (each step "g=w" or "subst g->w"; the word w is in the current generators)
  key<TAB>STUCK<TAB>residual presentation (generators:relators)
Usage: python3 -I -B round52_thick_trivial.py [--kmax K] [--depth D] < IN > OUT
"""
import sys
from math import gcd

def inv(w):
    return w[::-1].swapcase()

def red(w):
    st = []
    for c in w:
        if st and st[-1] == c.swapcase():
            st.pop()
        else:
            st.append(c)
    return ''.join(st)

def cyc(w):
    w = red(w)
    i, j = 0, len(w)
    while j - i >= 2 and w[i] == w[j - 1].swapcase():
        i += 1
        j -= 1
    return w[i:j]

def occ(w, g):
    return w.count(g) + w.count(g.upper())

def subst(w, g, s):
    """replace g by s and G by s^-1 in w"""
    si = inv(s)
    out = []
    for c in w:
        if c == g:
            out.append(s)
        elif c == g.upper():
            out.append(si)
        else:
            out.append(c)
    return red(''.join(out))

def eliminate(gens, rels, steps):
    """Tietze-eliminate while possible; returns (gens, rels) at the end."""
    while True:
        rels = [cyc(r) for r in rels]
        rels = [r for r in rels if r]
        if not gens:
            return gens, rels
        best = None
        for ri, r in enumerate(rels):
            for g in gens:
                if occ(r, g) == 1:
                    p = r.find(g) if g in r else r.find(g.upper())
                    rot = r[p:] + r[:p]           # rot = g^e w
                    e = 1 if rot[0] == g else -1
                    w = rot[1:]
                    s = inv(w) if e == 1 else w   # g = s
                    newrels = [cyc(subst(q, g, s)) for qi, q in enumerate(rels) if qi != ri]
                    cost = sum(len(q) for q in newrels)
                    if best is None or cost < best[0]:
                        best = (cost, g, s, newrels)
        if best is None:
            return gens, rels
        _, g, s, rels = best
        gens = [h for h in gens if h != g]
        steps.append('%s=%s' % (g, s if s else '1'))

def trivial_end(gens, rels):
    if not gens:
        return True
    if len(gens) == 1:
        g = gens[0]
        d = 0
        for r in rels:
            d = gcd(d, abs(r.count(g) - r.count(g.upper())))
        return d == 1
    return False

def search(gens, rels, steps, depth, kmax):
    gens, rels = eliminate(gens, rels, steps)
    if trivial_end(gens, rels):
        return True, gens, rels, steps
    if depth == 0 or len(gens) < 2:
        return False, gens, rels, steps
    cands = []
    for g in gens:
        for h in gens:
            if h == g:
                continue
            for k in range(-kmax, kmax + 1):
                if k == 0:
                    continue
                hk = h * k if k > 0 else h.upper() * (-k)
                for s in (g + hk, hk + g):
                    nr = [cyc(subst(r, g, s)) for r in rels]
                    if any(occ(r, gg) == 1 for r in nr for gg in gens):
                        cands.append((sum(len(r) for r in nr), g, s, nr))
    cands.sort()
    for _, g, s, nr in cands[:40]:
        ok, g2, r2, st2 = search(list(gens), nr, steps + ['subst %s->%s' % (g, s)], depth - 1, kmax)
        if ok:
            return ok, g2, r2, st2
    return False, gens, rels, steps

def main():
    kmax, depth = 5, 2
    a = sys.argv[1:]
    for i in range(len(a)):
        if a[i] == '--kmax':
            kmax = int(a[i + 1])
        if a[i] == '--depth':
            depth = int(a[i + 1])
    for line in sys.stdin:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        key = next(f for f in line.split('\t') if ',' in f)
        rels = key.split(',')
        ok, gens, res, steps = search(['x', 'y', 'z'], rels, [], depth, kmax)
        if ok:
            print('%s\tTRIVIAL\t%s' % (key, ';'.join(steps)))
        else:
            print('%s\tSTUCK\t%s:%s' % (key, ''.join(gens), ','.join(res)))
        sys.stdout.flush()

if __name__ == '__main__':
    main()
