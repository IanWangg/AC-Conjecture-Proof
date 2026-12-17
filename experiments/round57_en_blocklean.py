#!/usr/bin/env python3
"""Round 57 en (research/round-57-en.md §3.3): Lean data for block-translation separations.
Spec file lines: NAME SIGN W s t l k p0block a_list b_list beta  (a_list, b_list: GAP right-action lists of a degree-n
image, comma-separated; beta: a cocycle of the permutation module F_l^n, 2n entries, found by round57_en_blocksearch.py).
Builds the action of G_W on Fin (n l) (point l*i + z; g.(i, z) = (pi(g) i, z + f(g)(pi(g) i)), pi = left action), checks
with Lean conventions that W acts trivially, that the generators and inverses are block translations, and the separation
hypotheses of not_conj_of_blockTr (ACResearch.Round57.EnBlockTr), and writes the Lean definitions a_NAME, b_NAME.
usage: round57_en_blocklean.py SPECFILE OUT"""
#   pi(g) the LEFT action (inverse of the right-action list), checks everything with Lean's conventions and prints Lean.
import sys
def inv(p): r = [0]*len(p); [r.__setitem__(v, i) for i, v in enumerate(p)]; return r
def comp(p, q): return [p[q[i]] for i in range(len(p))]
out = []
for ln in open(sys.argv[1]):
    if not ln.strip() or ln.startswith('#'): continue
    name, sign, W, s, t, l, k, p0b, al, bl, be = ln.split()
    sign, l, k, p0b = int(sign), int(l), int(k), int(p0b)
    a = [int(v) for v in al.split(',')]; b = [int(v) for v in bl.split(',')]; be = [int(v) for v in be.split(',')]
    n = len(a); N = n * l; gx, gy = inv(a), inv(b); b1, b2 = be[:n], be[n:]
    X = [l * gx[p // l] + (p % l + b1[gx[p // l]]) % l for p in range(N)]
    Y = [l * gy[p // l] + (p % l + b2[gy[p // l]]) % l for p in range(N)]
    G = {'x': X, 'y': Y, 'X': inv(X), 'Y': inv(Y)}
    def ev(w):
        p = list(range(N))
        for c in w: p = comp(p, G[c])
        return p
    def pw(p, e):
        r = list(range(N))
        for _ in range(e): r = comp(r, p)
        return r
    fib = lambda p: p // l; dif = lambda p, q: (p % l + l - q % l) % l
    assert ev(W) == list(range(N)), 'relator'
    def bt(g): return all(fib(g[p]) == fib(g[q]) and dif(g[p], g[q]) == dif(p, q) for p in range(N) for q in range(N) if fib(p) == fib(q))
    assert all(bt(G[c]) for c in 'xyXY'), 'block translation'
    Sp = ev(s) if sign == 1 else inv(ev(s)); Sk = pw(Sp, k); Tk = pw(ev(t), k)
    p0 = l * p0b
    assert fib(Sk[p0]) == fib(p0), 'p0 block not fixed'
    d = dif(Sk[p0], p0)
    bad = [q for q in range(N) if fib(Tk[q]) == fib(q) and dif(Tk[q], q) == d]
    assert not bad, ('not separated', bad)
    L = lambda p: '![' + ', '.join(map(str, p)) + ']'
    print(f'# {name} sign {sign:+d}: {N} points (degree {n} x F_{l}), k = {k}, p0 = {p0}, translation of s^e on its block {d}', file=sys.stderr)
    out.append(f'''/-- `{name}`, sign `{sign:+d}`: block translations of `Fin {n} × ZMod {l}` ({N} points) from a cocycle of the
permutation module `F_{l}^{n}` of a degree-{n} image (generators: right-action lists `x = {a}`, `y = {b}`;
`β = {be}`) -/
def a_{name} : Equiv.Perm (Fin {N}) := ⟨{L(X)}, {L(inv(X))}, by decide, by decide⟩
def b_{name} : Equiv.Perm (Fin {N}) := ⟨{L(Y)}, {L(inv(Y))}, by decide, by decide⟩
''')
    print(f'{name} {N} {l} {k} {p0}')
open(sys.argv[2], 'w').write('\n'.join(out))
