#!/usr/bin/env python3
"""Round 33 e977: independent check of the GAP quotient separations (experiments/round33_e977_quotsep.g).
For each case: permutations a, b (GAP cycle notation, GAP convention i^(p*q) = (i^p)^q), check H(a,b) = 1,
then compute the conjugacy class of u(a,b) inside <a,b> by closure and test whether v(a,b) or v(a,b)^-1 lies in it.
Usage: python3 experiments/round33_e977_permcheck.py [GAP_OUTPUT CASEFILE]
With two arguments: parse every "SEPARATED" block of a quotsep.g output together with the CASES file used.
"""
import sys
import re

def parse(s, n):
    p = list(range(n + 1))
    for cyc in re.findall(r'\(([^)]*)\)', s):
        pts = [int(t) for t in cyc.split(',')]
        for i, q in enumerate(pts):
            p[q] = pts[(i + 1) % len(pts)]
    return tuple(p)

def mul(p, q):  # first p then q
    return tuple(q[p[i]] for i in range(len(p)))

def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)

def ev(w, a, b):
    d = {'x': a, 'X': inv(a), 'y': b, 'Y': inv(b)}
    r = tuple(range(len(a)))
    for c in w:
        r = mul(r, d[c])
    return r

def order(p):
    e = tuple(range(len(p))); k = 1; q = p
    while q != e:
        q = mul(q, p); k += 1
    return k

def group_size(gens):
    e = tuple(range(len(gens[0]))); seen = {e}; fr = [e]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                k = mul(g, h)
                if k not in seen:
                    seen.add(k); nf.append(k)
        fr = nf
    return len(seen)

def conj_class(u, gens):
    seen = {u}; fr = [u]
    while fr:
        nf = []
        for g in fr:
            for h in gens:
                k = mul(mul(inv(h), g), h)
                if k not in seen:
                    seen.add(k); nf.append(k)
        fr = nf
    return seen

CASES = [
    ("V20b-hub", "xxxxyyyyyyXYYYYY", "xxxxxxyxy", "yyxxxxx", 12,
     "( 2, 8, 3, 6, 7)( 4,12, 9,11, 5)", "( 1, 9, 5,12,10, 3, 6, 4,11, 7, 2)"),
    ("F3-hub", "xxxxyyyyXYYY", "xxxxxxyxy", "yyxxxxx", 7, "(3,7,4,5,6)", "(1,2,3,4,5,6,7)"),
    ("V22-hub", "xxxxyyyyyyyXYYYYYY", "xxxxxxyxy", "yyxxxxx", 26,
     "( 2,18,23,13, 8)( 3, 9,22,10,21)( 4,15,14,26, 7)( 5,11,20,12,19)( 6,17,16,24,25)",
     "( 1,17, 8,23,26,22, 5,11, 7,10,25,16, 2)( 3,15, 6, 9,13,19,21,12,14,20,24, 4,18)"),
]
if len(sys.argv) == 3:
    out = open(sys.argv[1]).read()
    cases = re.findall(r'\["([^"]+)", "(\w+)", "(\w+)", "(\w+)"\]', open(sys.argv[2]).read())
    blocks = re.findall(r'(\S+): SEPARATED by \S+ \(\d+ epis\); orders u,v: \d+ \d+\s+images of a,b:\s*\[(.*?)\]', out, re.S)
    assert len(blocks) == len(cases), (len(blocks), len(cases))
    CASES = []
    for (nm, H, u, v), (nm2, perms) in zip(cases, blocks):
        assert nm == nm2
        perms = perms.replace('\n', ' ')
        pa, pb = re.match(r'\s*((?:\([^)]*\)\s*)+),\s*((?:\([^)]*\)\s*)+)', perms).groups()
        n = max(int(t) for t in re.findall(r'\d+', perms))
        CASES.append((nm, H, u, v, n, pa, pb))
for name, H, u, v, n, sa, sb in CASES:
    a, b = parse(sa, n), parse(sb, n)
    e = tuple(range(n + 1))
    rel = ev(H, a, b) == e
    U, V = ev(u, a, b), ev(v, a, b)
    cl = conj_class(U, [a, b])
    sep = (V not in cl) and (inv(V) not in cl)
    print(f"{name}: |<a,b>| = {group_size([a, b])}, H(a,b) = 1: {rel}, ord u = {order(U)}, ord v = {order(V)}, "
          f"|class(u)| = {len(cl)}, v or v^-1 conjugate to u: {not sep}  => separated: {rel and sep}")
