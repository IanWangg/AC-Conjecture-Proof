#!/usr/bin/env python3
# Round 57 en (research/round-57-en.md §3): copy of the scratch script py/gapaff.py used for results/round57_en_summary.txt §C.
# write the affine permutation action (afflean conventions) of the given modules as GAP permutations (1-based) and
# a GAP script: Q = <x, y>, t, s; IsConjugate(Q, t, s^e) for e = 1, -1; the k with t ~ s^k; |Q|
import sys, itertools, numpy as np
out = sys.argv[1]; specs = sys.argv[2:]   # groups of 8 args: l d X Y beta W s t
blocks = []
for i in range(0, len(specs), 8):
    l, d, X, Y, be, W, s, t = specs[i:i+8]; l, d = int(l), int(d)
    X = np.array([int(v) for v in X.split()], dtype=np.int64).reshape(d, d) % l
    Y = np.array([int(v) for v in Y.split()], dtype=np.int64).reshape(d, d) % l
    be = np.array([int(v) for v in be.split()], dtype=np.int64) % l
    N = l ** d
    P = np.array(list(itertools.product(range(l), repeat=d)), dtype=np.int64).T
    wts = np.array([l ** (d - 1 - j) for j in range(d)], dtype=np.int64)
    ax = ((X @ P + be[:d][:, None]) % l).T @ wts; ay = ((Y @ P + be[d:][:, None]) % l).T @ wts
    blocks.append((N, ax, ay))
# disjoint union of the actions
off = 0; gx = []; gy = []
for N, ax, ay in blocks:
    gx += [int(v) + off for v in ax]; gy += [int(v) + off for v in ay]; off += N
W, s, t = specs[5], specs[6], specs[7]
def gw(w):
    # left action w(v) = c1(c2(...cn(v))); GAP acts on the right, so the GAP element is cn * ... * c1
    return '*'.join({'x': 'x', 'y': 'y', 'X': 'x^-1', 'Y': 'y^-1'}[c] for c in reversed(w))
with open(out, 'w') as f:
    f.write('x := PermList([' + ','.join(str(v + 1) for v in gx) + ']);;\n')
    f.write('y := PermList([' + ','.join(str(v + 1) for v in gy) + ']);;\n')
    f.write(f'Q := Group(x, y);; W := {gw(W)};; s := {gw(s)};; t := {gw(t)};;\n')
    f.write('Print("relator trivial: ", IsOne(W), "  |Q| = ", Size(Q), "  ord t = ", Order(t), "  ord s = ", Order(s), "\\n");\n')
    f.write('Print("t ~ s: ", IsConjugate(Q, t, s), "   t ~ s^-1: ", IsConjugate(Q, t, s^-1), "\\n");\n')
    f.write('Print("k with t ~ s^k (k coprime to ord s): ", Filtered([1..Order(s)], k -> Gcd(k, Order(s)) = 1 and IsConjugate(Q, t, s^k)), "\\n");\n')
    f.write('Print("<t> ~ <s>: ", IsConjugate(Q, Subgroup(Q, [t]), Subgroup(Q, [s])), "\\n");\nQUIT;\n')
