#!/usr/bin/env python3
"""Round 50 en §2.2 (experiments/round50_en_whred.py): greedy length reduction of torus words by elementary Nielsen
transformations (x -> x y^{+-1}, x -> y^{+-1} x, y -> y x^{+-1}, y -> x^{+-1} y and conjugations), then a canonical form up to
rotation, inversion and signed letter permutation.  usage: round50_en_whred.py WORD...  (the extra torus words of the
cap-raised closures reduce to the same 7-letter word as W_E)."""
import sys
INV = {'x':'X','X':'x','y':'Y','Y':'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def fred(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    s = ''.join(st)
    while len(s) >= 2 and s[0] == INV[s[-1]]: s = s[1:-1]
    return s
def apply(w, m):  # m: dict letter -> image for x, y
    full = {'x': m['x'], 'y': m['y'], 'X': inv(m['x']), 'Y': inv(m['y'])}
    return fred(''.join(full[c] for c in w))
AUTS = []
for a, b in (('x', 'y'), ('y', 'x')):
    for e in (b, INV[b]):
        AUTS.append(({a: a + e, b: b}, f'{a}->{a}{e}'))
        AUTS.append(({a: e + a, b: b}, f'{a}->{e}{a}'))
# also Whitehead-type conjugation x -> e^-1 x e
for e in 'xXyY':
    other = 'y' if e.lower() == 'x' else 'x'
    AUTS.append(({other: inv(e) + other + e, e.lower(): e.lower()}, f'{other}->{inv(e)}{other}{e}'))
def reduce(t, track=False):
    w = fred(t); steps = []
    while True:
        best = None
        for m, name in AUTS:
            v = apply(w, m)
            if len(v) < len(w) and (best is None or len(v) < len(best[0])): best = (v, name)
        if best is None: return w, steps
        w = best[0]; steps.append(best[1])
PERMS = ['xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx']
def key(w): return min(v[i:] + v[:i] for v in (w, inv(w)) for i in range(len(v)))
def pkey(w): return min(key(w.translate(str.maketrans('xXyY', p))) for p in PERMS)
for t in sys.argv[1:]:
    w, steps = reduce(t)
    print(f'{t} -> {w} by {steps}; canonical form up to rotation, inversion and signed letter permutation: {pkey(w)}')
