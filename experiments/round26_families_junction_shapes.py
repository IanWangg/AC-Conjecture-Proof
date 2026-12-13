#!/usr/bin/env python3
"""Classify the junction edges of round26_families_skeleton outputs by partner shape.
The EDGE partner word is written in the parent family's standard coordinates (parent relator x^P y^Q, P > Q).
For a child of type T(2,m): x-progression iff (cyclically, up to inversion and iota) the word has exactly two
y-letters of the same sign and otherwise only x-letters (Prop. 6.4); y-progression iff exactly two x-letters
of the same sign.  Otherwise twisted.  For a child of type T(p,q), p<q, p>=3: 'prog' iff one generator occurs
exactly p or q times, all with the same sign, and the cyclic gaps (exponent sums of the other generator between
consecutive occurrences) take at most two values with one of them occurring at most once.
Also checks the chi-parity statement of Lemma 6.6 on every x-progression T(2,m) partner: Q must be odd."""
import re, sys
from collections import Counter

def cyc_reduce(w):
    s = []
    inv = {'x':'X','X':'x','y':'Y','Y':'y'}
    for c in w:
        if s and s[-1] == inv[c]: s.pop()
        else: s.append(c)
    while len(s) >= 2 and s[0] == inv[s[-1]]:
        s = s[1:-1]
    return ''.join(s)

def gaps(w, g):
    """g in 'x','y': return (count, signs, cyclic gaps) of letter g (either case) in cyclic word w."""
    G = (g, g.upper())
    pos = [i for i,c in enumerate(w) if c in G]
    signs = set(w[i] for i in pos)
    other = 'y' if g == 'x' else 'x'
    if not pos: return 0, signs, []
    n = len(w); gl = []
    for k in range(len(pos)):
        a = pos[k]; b = pos[(k+1) % len(pos)]
        seg = w[a+1:b] if b > a else w[a+1:] + w[:b]
        e = sum(1 if c == other else -1 for c in seg)
        if any(c in G for c in seg): raise ValueError
        gl.append(e)
    return len(pos), signs, gl

def classify(word, p, q):
    w = cyc_reduce(word)
    if p == 2:
        for g, name in (('y','x-prog'), ('x','y-prog')):
            cnt, signs, gl = gaps(w, g)
            if cnt == 2 and len(signs) == 1:
                return name, w
        return 'twisted', w
    for g in ('y','x'):
        cnt, signs, gl = gaps(w, g)
        if cnt in (p, q) and len(signs) == 1:
            c = Counter(gl)
            if len(c) == 1 or (len(c) == 2 and min(c.values()) == 1):
                return 'prog(' + ('x' if g == 'y' else 'y') + ')', w
    return 'other', w

def main(path):
    fam = {}
    edges = []
    for line in open(path):
        m = re.match(r'FAM (\d+) T\((\d+),(\d+)\) .* parent (-?\d+) via (\S+)', line)
        if m:
            fam[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
            continue
        m = re.match(r'EDGE fam (\d+) T\((\d+),(\d+)\) partner (\S+) T\((\d+),(\d+)\) -> fam (\d+) (NEW|old)', line)
        if m:
            edges.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4), int(m.group(5)), int(m.group(6)), int(m.group(7)), m.group(8)))
    tally = Counter(); parity_bad = 0; lines = []
    for (pf, P2, Q2, word, p, q, cf, st) in edges:
        # parent type printed as T(a,b) with a<b; standard relator x^b y^a (larger exponent on x)
        Pbig, Qsmall = max(P2, Q2), min(P2, Q2)
        cls, w = classify(word, p, q)
        tally[(f'parent T({P2},{Q2})' if Qsmall == 2 else 'parent T(m>=3,.)', f'child T({p},.)' if p == 2 else 'child T(>=3,.)', cls, st)] += 1
        if p == 2 and cls == 'x-prog':
            ex = w.count('x') - w.count('X'); ey = w.count('y') - w.count('Y')
            chi = Qsmall * ex - Pbig * ey
            if Qsmall % 2 == 0 or abs(chi) != 1: parity_bad += 1
        if (p == 2 and cls == 'twisted') or (p > 2 and cls == 'other') or (p == 2 and cls == 'y-prog'):
            lines.append(f'  fam {pf} T({P2},{Q2}) -> fam {cf} T({p},{q}) {st} {cls} partner_len {len(w)}')
    print(f'# {path}: {len(fam)} families, {len(edges)} edges')
    for k in sorted(tally): print('  ', ' | '.join(k), tally[k])
    print(f'  x-progression T(2,.) partners violating Lemma 6.6 (Q odd, chi=+-1): {parity_bad}')
    print('  non-progression edges:')
    for l in lines: print(l)

for p in sys.argv[1:]: main(p)
