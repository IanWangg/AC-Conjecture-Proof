#!/usr/bin/env python3
"""Round 37, track exact: structural census of the frozen classes of a closure (decisive question 2 of research/round-37-exact.md).

For every class word W (Whitehead-minimal cyclic word; one per line, first field, or the C lines of a signature file) it records:
  * torus: W ~ x^P y^Q (Lemma E applies; exact since Round 36);
  * C'(1/6), C'(1/4), C'(1/3): the longest piece of the symmetrised closure of W (common prefix of two distinct cyclic permutations
    of W^{+-1}) is < |W|/6, < |W|/4, < |W|/3;
  * T(4): no three elements r1, r2, r3 of the symmetrised closure, r_{i+1} != r_i^-1, with cancellation in r1 r2, r2 r3 and r3 r1;
  * Brown: G_W^ab = Z (ab(W) primitive), psi = the epimorphism with psi(W) = 0; the psi-height along the cyclic word W attains its
    maximum and its minimum exactly once each.  Then (Brown 1987, external) ker(psi) is finitely generated, hence free, and G_W is
    free-by-cyclic (word and conjugacy problem solvable; explicit model as in round37_exact_infstab.py).  Only this boolean is used:
    the rank of the free fibre is NOT max - min in general (example: x^5 y^2), and no rank is computed here;
  * infstab: ab(W) normalised to (1, 0) and W conjugate into <x, y x y^-1> (Stab(W) infinite: the classes of round37_exact_infstab.py).
Usage: python3 round37_exact_census.py FILE [FILE ...]   (FILE: --dumpclasses output or --sig file)
"""
import sys, math
from collections import Counter
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    o = []
    for ch in w:
        if o and o[-1] == INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def inv(w): return ''.join(INV[c] for c in reversed(w))
GEN = [{'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'}, {'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'},
       {'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'}, {'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'}, {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}]
def app(g, w): return red(''.join(GEN[g][c] for c in w))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def is_torus(w):
    n = len(w); syl = sum(1 for i in range(n) if (w[i] in 'xX') != (w[i - 1] in 'xX'))
    ex, ey = ab(w)
    return syl == 2 and abs(ex) >= 2 and abs(ey) >= 2 and abs(ex) + abs(ey) == n
def sym(w):
    R = set()
    for v in (w, inv(w)):
        for i in range(len(v)): R.add(v[i:] + v[:i])
    return sorted(R)
def max_piece(w):
    R = sym(w); n = len(w); best = 0
    for a, b in zip(R, R[1:]):
        k = 0
        while k < n and a[k] == b[k]: k += 1
        best = max(best, k)
    return best
def t4(w):
    R = sym(w); fl = Counter((r[0], r[-1]) for r in R)
    keys = list(fl)
    # r1 r2 has cancellation iff last(r1) = first(r2)^-1.  r2 = r1^-1 is excluded; r1^-1 has first letter last(r1)^-1 and last letter first(r1)^-1.
    for (f1, l1) in keys:
        for (f2, l2) in keys:
            if f2 != INV[l1]: continue
            for (f3, l3) in keys:
                if f3 != INV[l2] or f1 != INV[l3]: continue
                # need representatives with r2 != r1^-1, r3 != r2^-1, r1 != r3^-1; check on actual words
                for r1 in R:
                    if (r1[0], r1[-1]) != (f1, l1): continue
                    for r2 in R:
                        if (r2[0], r2[-1]) != (f2, l2) or r2 == inv(r1): continue
                        for r3 in R:
                            if (r3[0], r3[-1]) != (f3, l3) or r3 == inv(r2) or r1 == inv(r3): continue
                            return False
    return True
def brown(w):
    ex, ey = ab(w)
    if math.gcd(ex, ey) != 1: return None
    a, b = ey, -ex          # psi(x) = a, psi(y) = b, psi(W) = 0
    h = 0; hs = []
    for ch in w:
        hs.append(h); h += {'x': a, 'X': -a, 'y': b, 'Y': -b}[ch]
    assert h == 0
    mx, mn = max(hs), min(hs)
    return (hs.count(mx) == 1 and hs.count(mn) == 1, mx - mn)
def euclid_seq(v):
    a, b = v; seq = []
    while not (b == 0 and abs(a) == 1):
        if a == 0: seq.append(4); a, b = b, a; continue
        if b == 0: return None
        if abs(a) <= abs(b):
            if (a > 0) == (b > 0): seq.append(1); b -= a
            else: seq.append(0); b += a
        else:
            if (a > 0) == (b > 0): seq.append(3); a -= b
            else: seq.append(2); a += b
    return seq
def infstab(w):
    sq = euclid_seq(ab(w))
    if sq is None: return False
    for g in sq: w = app(g, w)
    w = cred(w); h = 0; hs = []
    for ch in w:
        if ch in 'xX': hs.append(h)
        elif ch == 'y': h += 1
        else: h -= 1
    return max(hs) - min(hs) <= 1
def words(fn):
    out = []
    for line in open(fn):
        f = line.split()
        if not f or f[0].startswith('#'): continue
        if f[0] == 'C' and len(f) > 2: out.append(f[2])
        elif f[0] in 'NE' and len(f) > 2 and f[0] != 'C': continue
        elif all(ch in 'xXyY' for ch in f[0]): out.append(f[0])
    return out
def main():
    for fn in sys.argv[1:]:
        ws = sorted(set(cred(w) for w in words(fn)))
        cnt = Counter(); bywl = {}
        for w in ws:
            n = len(w); mp = max_piece(w); tor = is_torus(w); br = brown(w)
            tags = {'torus': tor, "C'(1/6)": 6 * mp < n, "C'(1/4)": 4 * mp < n, "C'(1/3)": 3 * mp < n,
                    'Brown (free-by-cyclic)': bool(br and br[0]), 'infstab': infstab(w)}
            tags["C'(1/4)-T(4)"] = tags["C'(1/4)"] and t4(w)
            tags['any explicit (torus, C\'(1/6), C\'(1/4)-T(4), Brown, infstab)'] = tor or tags["C'(1/6)"] or tags["C'(1/4)-T(4)"] or tags['Brown (free-by-cyclic)'] or tags['infstab']
            for k, v in tags.items():
                if v: cnt[k] += 1
            cnt['all'] += 1
            bywl.setdefault(n, Counter()); bywl[n]['all'] += 1
            for k in ('Brown (free-by-cyclic)', "C'(1/6)", "C'(1/4)-T(4)", 'infstab'):
                if tags[k]: bywl[n][k] += 1
        print(f'== {fn}: {len(ws)} distinct classes')
        for k in ['all', 'torus', "C'(1/6)", "C'(1/4)", "C'(1/4)-T(4)", "C'(1/3)", 'Brown (free-by-cyclic)', 'infstab',
                  'any explicit (torus, C\'(1/6), C\'(1/4)-T(4), Brown, infstab)']:
            print(f'  {k:62s} {cnt[k]:7d}  ({100.0 * cnt[k] / max(1, cnt["all"]):.1f} %)')
        print('  by WL: WL all Brown C\'(1/6) C\'(1/4)-T(4) infstab')
        for n in sorted(bywl):
            c = bywl[n]; print(f'    {n:3d} {c["all"]:7d} {c["Brown (free-by-cyclic)"]:7d} {c["C\'(1/6)"]:5d} {c["C\'(1/4)-T(4)"]:5d} {c["infstab"]:5d}')
if __name__ == '__main__':
    main()
