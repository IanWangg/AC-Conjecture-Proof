#!/usr/bin/env python3
"""Round 57, track exact: Lean permutation certificates for SEP lines (round56_exact_lowidx.g / round48_exact_permsep format:
'SEP W .. u .. v .. k K X x_0 .. x_{K-1} Y y_0 .. y_{K-1}', point i goes to x_i under X).
For each line: checks in Python that W acts trivially (right action, letter by letter) and finds the least power e <= 12 for which
the numbers of fixed points of u^e and v^e differ (then v is conjugate to neither u nor u^-1: conjugate permutations, and a
permutation and its inverse, have equal numbers of fixed points); prints a Lean block (namespace given) proving
  inv: the inverse tables are inverse;  relW: W acts trivially;  fix: the two fixed-point counts (by decide).
usage: round57_exact_leanperm.py SEPFILE NAMESPACE > block.lean"""
import sys

def word(w): return [{'x': 0, 'X': 1, 'y': 2, 'Y': 3}[c] for c in w]

def act(w, X, Xi, Y, Yi, i):
    for c in w: i = (X, Xi, Y, Yi)[c][i]
    return i

out = []; ns = sys.argv[2]; tags = 'abcdefghijklmnop'
out.append('namespace %s\n' % ns)
names = []
for t, ln in zip(tags, [l for l in open(sys.argv[1]) if l.startswith('SEP ')]):
    f = ln.split(); W, u, v, K = f[2], f[4], f[6], int(f[8])
    ix, iy = f.index('X'), f.index('Y')
    X = [int(a) for a in f[ix + 1:ix + 1 + K]]; Y = [int(a) for a in f[iy + 1:iy + 1 + K]]
    Xi = [0] * K; Yi = [0] * K
    for i in range(K): Xi[X[i]] = i; Yi[Y[i]] = i
    assert all(act(word(W), X, Xi, Y, Yi, i) == i for i in range(K)), 'W not trivial'
    e = next(e for e in range(1, 13) if sum(act(word(u) * e, X, Xi, Y, Yi, i) == i for i in range(K)) !=
             sum(act(word(v) * e, X, Xi, Y, Yi, i) == i for i in range(K)))
    fu = sum(act(word(u) * e, X, Xi, Y, Yi, i) == i for i in range(K)); fv = sum(act(word(v) * e, X, Xi, Y, Yi, i) == i for i in range(K))
    L = lambda a: '![' + ', '.join(map(str, a)) + ']'
    Lw = lambda w: '[' + ', '.join(map(str, word(w))) + ']'
    pw = lambda s: ' ++ '.join([s] * e) if e > 1 else s
    out.append('/-! Certificate %s: `W = %s`, `u = %s`, `v = %s`, `k = %d`, power %d -/' % (t, W, u, v, K, e))
    out.append('def X_%s : Fin %d → Fin %d := %s' % (t, K, K, L(X)))
    out.append('def Xi_%s : Fin %d → Fin %d := %s' % (t, K, K, L(Xi)))
    out.append('def Y_%s : Fin %d → Fin %d := %s' % (t, K, K, L(Y)))
    out.append('def Yi_%s : Fin %d → Fin %d := %s' % (t, K, K, L(Yi)))
    out.append('def step_%s (j : Fin %d) (c : Fin 4) : Fin %d := if c = 0 then X_%s j else if c = 1 then Xi_%s j else if c = 2 then Y_%s j else Yi_%s j'
               % (t, K, K, t, t, t, t))
    out.append('def act_%s (w : List (Fin 4)) (i : Fin %d) : Fin %d := w.foldl step_%s i' % (t, K, K, t))
    out.append('def W_%s : List (Fin 4) := %s' % (t, Lw(W)))
    out.append('def u_%s : List (Fin 4) := %s' % (t, Lw(u)))
    out.append('def v_%s : List (Fin 4) := %s' % (t, Lw(v)))
    out.append('theorem inv_%s : (∀ i, Xi_%s (X_%s i) = i) ∧ (∀ i, Yi_%s (Y_%s i) = i) := by decide' % (t, t, t, t, t))
    out.append('theorem relW_%s : ∀ i, act_%s W_%s i = i := by decide' % (t, t, t))
    if e > 1: out.append('set_option maxRecDepth 20000 in')
    out.append('theorem fix_%s : (Finset.univ.filter (fun i => act_%s (%s) i = i)).card = %d ∧\n    (Finset.univ.filter (fun i => act_%s (%s) i = i)).card = %d := by decide'
               % (t, t, pw('u_' + t), fu, t, pw('v_' + t), fv))
    out.append('')
    names += ['inv_' + t, 'relW_' + t, 'fix_' + t]
out.append('end %s\n' % ns)
out += ['#print axioms %s.%s' % (ns, x) for x in names]
print('\n'.join(out))
