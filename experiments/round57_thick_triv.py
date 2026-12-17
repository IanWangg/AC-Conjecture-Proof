#!/usr/bin/env python3
"""Round 57 thick: trivial groups by Tietze substitution (research/round-57-thick.md sections 1.3 and 3).

A relator in which a generator g occurs exactly once is solved for g, the relator is deleted and g is substituted
away (free and cyclic reduction after each step); recursively, depth <= 4, every relator and every such generator is
tried.  The presentation stays balanced (one generator and one relator removed per step).  The group is proved
trivial when no generator is left, or one generator g is left whose relator has exponent sum +-1.  A branch in which
a relator becomes trivial is abandoned (the group of that branch has b_1 > 0).  Sound for "trivial"; "not trivial"
is NOT claimed by this script.

usage:
  round57_thick_triv.py --dm FILE.dm.tsv[.gz] OUT.list   every DM reading (column 3, witness column 4) with trivial
                                                         group, written as a --dtest --list line (verdict DUALMIN)
  round57_thick_triv.py --keys < KEYS > OUT              "S3<TAB>key" for every orbit key with trivial group
"""
import sys, gzip


def red(w):
    s = []
    for c in w:
        if s and s[-1] == c.swapcase():
            s.pop()
        else:
            s.append(c)
    i, j = 0, len(s) - 1
    while i < j and s[i] == s[j].swapcase():
        i += 1
        j -= 1
    return ''.join(s[i:j + 1])


def one_gen_trivial(rels, g):
    # <g | rels> is cyclic of order gcd of the exponent sums; trivial iff that gcd is 1
    from math import gcd
    d = 0
    for r in rels:
        d = gcd(d, abs(sum(1 if c == g else -1 for c in r)))
    return d == 1


def triv(rels, gens, depth=0):
    """True only if <gens | rels> is proved trivial (sound; False means 'not proved')."""
    rels = [red(r) for r in rels]
    if any(not r for r in rels) and gens:
        return False         # a relator became trivial: fewer non-trivial relators than generators, b_1 > 0
    if not gens:
        return True
    if len(gens) == 1:
        return one_gen_trivial(rels, gens[0])
    if depth > 4:
        return False
    for idx, r in enumerate(rels):
        for g in gens:
            pos = [k for k, c in enumerate(r) if c.lower() == g]
            if len(pos) != 1:
                continue
            k = pos[0]
            w = r[k + 1:] + r[:k]
            winv = w.swapcase()[::-1]
            img = winv if r[k] == g else w          # r = g w (up to rotation) gives g = w^-1; r = g^-1 w gives g = w
            imgi = img.swapcase()[::-1]
            new = [''.join(img if c == g else (imgi if c == g.upper() else c) for c in rr) for t, rr in enumerate(rels) if t != idx]
            if max((len(x) for x in new), default=0) > 3000:
                continue
            if triv(new, [h for h in gens if h != g], depth + 1):
                return True
    return False


def trivial_group(rels):
    # balanced presentation on the generators x, y, z (all three must be present as generators even if unused)
    return triv(list(rels), ['x', 'y', 'z'])


if __name__ == '__main__':
    if sys.argv[1] == '--dm':
        fn = sys.argv[2]
        fh = gzip.open(fn, 'rt') if fn.endswith('.gz') else open(fn)
        out = open(sys.argv[3], 'w')
        n = t = 0
        for line in fh:
            if line.startswith('#') or not line.strip():
                continue
            f = line.rstrip('\n').split('\t')
            if len(f) < 4:
                continue
            n += 1
            if trivial_group(f[2].split(',')):
                out.write('-\t%s\t%s\tDUALMIN\n' % (f[2], f[3]))
                t += 1
        print('DM readings %d, trivial group %d' % (n, t))
    elif sys.argv[1] == '--keys':
        n = t = 0
        for line in sys.stdin:
            k = line.split('\t')[0].strip()
            if not k or k.startswith('#'):
                continue
            n += 1
            if trivial_group(k.split(',')):
                print('S3\t%s' % k)
                t += 1
        print('# keys %d, trivial group %d' % (n, t), file=sys.stderr)
