#!/usr/bin/env python3
"""Round 24 (literature track): computational check of the misprint in
Myasnikov-Myasnikov-Shpilrain, "On the Andrews-Curtis equivalence"
(Contemp. Math. 296 (2002); arXiv math/0302080), proof of Theorem 1.4, p. 10,
as reported in Shehper et al., arXiv:2408.15332v2, Remark 14 and Appendix F.

Data (typed from the PDFs; see research/round-24-literature.md):
  W  = corrected Wirtinger presentation (Shehper v2, p. 44), relator 13: x13 = x4 x12 x4^-1
  W' = as printed in MMS02 p. 10,                            relator 13: x13 = x5 x12 x5^-1
Relator i has the form x_i = x_j^e x_k x_j^-e, encoded as (i, j, e, k).

Checks (all exact, finite computations):
  1. For W and W' and every i, homomorphisms of W \\ r_i and W' \\ r_i into S3.
     A presentation of Z in which all generators are conjugate admits only
     homomorphisms sending all generators to one element; a homomorphism with
     non-constant image therefore proves that the group is not Z.
  2. The 3-generator 2-relator group G of MMS02 Theorem 1.4,
       x = z [[y^-1, x^-1], z],   y = x [[y^-1, x^-1], z^-1] [z^-1, x]   ([a,b] = a b a^-1 b^-1),
     is tested for homomorphisms onto A5 (perfect).  From such a homomorphism an explicit
     word w of exponent sum +1 is constructed for which <x,y,z | r1, r2, w> maps onto A5, so
     the statement of Theorem 1.4 ("any presentation of this form determines the trivial group")
     is false as printed.
  3. The member w = x^-1 y z: substituting z = y^-1 x into r1, r2 and reducing gives, up to
     cyclic permutation and inversion, the length-25 presentation P of Shehper et al.

Usage: python3 round24_literature_mms_check.py [--json OUT]
"""
import itertools
import json
import sys

import numpy as np

W = [(1, 10, 1, 14), (2, 10, -1, 1), (3, 1, -1, 2), (4, 6, -1, 3), (5, 12, 1, 4), (6, 7, -1, 5),
     (7, 4, -1, 6), (8, 1, 1, 7), (9, 11, -1, 8), (10, 14, 1, 9), (11, 2, -1, 10), (12, 1, -1, 11),
     (13, 4, 1, 12), (14, 1, 1, 13)]
W_PRINTED = list(W)
W_PRINTED[12] = (13, 5, 1, 12)


# ---------------------------------------------------------------- permutation groups
def pmul(p, q):          # (p*q)(i) = p(q(i)): apply q first
    return tuple(p[i] for i in q)


def pinv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def sign(p):
    s, seen = 1, set()
    for i in range(len(p)):
        if i in seen:
            continue
        j, L = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            L += 1
        if L % 2 == 0:
            s = -s
    return s


def sym(n):
    return [tuple(p) for p in itertools.permutations(range(n))]


def alt(n):
    return [p for p in sym(n) if sign(p) == 1]


def generated(gens, n):
    e = tuple(range(n))
    seen = {e}
    frontier = [e]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = pmul(g, s)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return seen


# ---------------------------------------------------------------- check 1
def wirtinger_homs(rels, group, n_gens=14):
    """Enumerate all homomorphisms {x_1..x_n} -> group satisfying the relators
    x_i = x_j^e x_k x_j^-e (propagation + branching). Returns (total, nonconstant)."""
    inv = {g: pinv(g) for g in group}
    total = nonconst = 0

    def val(a, i, j, e, k):
        xj = a[j] if e == 1 else inv[a[j]]
        return pmul(pmul(xj, a[k]), inv[xj])

    def propagate(a):
        changed = True
        while changed:
            changed = False
            for (i, j, e, k) in rels:
                if j in a and k in a:
                    v = val(a, i, j, e, k)
                    if i in a:
                        if a[i] != v:
                            return False
                    else:
                        a[i] = v
                        changed = True
                elif j in a and i in a and k not in a:
                    xj = a[j] if e == 1 else inv[a[j]]
                    a[k] = pmul(pmul(inv[xj], a[i]), xj)
                    changed = True
        return True

    def rec(a):
        nonlocal total, nonconst
        if not propagate(a):
            return
        free = [g for g in range(1, n_gens + 1) if g not in a]
        if not free:
            total += 1
            if len(set(a.values())) > 1:
                nonconst += 1
            return
        g = free[0]
        for h in group:
            b = dict(a)
            b[g] = h
            rec(b)

    rec({})
    return total, nonconst


# ---------------------------------------------------------------- words over x, y, z (1, 2, 3)
def red(w):
    out = []
    for c in w:
        if out and out[-1] == -c:
            out.pop()
        else:
            out.append(c)
    return out


def winv(w):
    return [-c for c in reversed(w)]


def comm(a, b):
    return red(a + b + winv(a) + winv(b))


X, Y, Z = [1], [2], [3]
Xi, Yi, Zi = [-1], [-2], [-3]
C = comm(Yi, Xi)                                         # [y^-1, x^-1]
R1 = red(Xi + Z + comm(C, Z))                            # x^-1 z [[y^-1,x^-1],z]
R2 = red(Yi + X + comm(C, Zi) + comm(Zi, X))             # y^-1 x [[y^-1,x^-1],z^-1][z^-1,x]
# relators of the 3-generator presentation printed in MMS02 p. 10 (x = x5, y = x7, z = x12)
R1_P10 = red(Xi + [3, -2, -1, 2, 1, 3, -1, -2, 1, 2, -3])
R2_P10 = red(Yi + [-1, 2, 1, -3, -1, -2, 1, 2, 1, 3, -1, -2, 1])


def evalw(w, imgs, inv):
    r = None
    for c in w:
        g = imgs[abs(c) - 1] if c > 0 else inv[imgs[abs(c) - 1]]
        r = g if r is None else pmul(r, g)
    return r


def table(elems):
    idx = {g: n for n, g in enumerate(elems)}
    M = np.array([[idx[pmul(g, h)] for h in elems] for g in elems], dtype=np.int32)
    I = np.array([idx[pinv(g)] for g in elems], dtype=np.int32)
    return idx, M, I


def psl27():
    """PSL(2,7) as permutations of the 8 points of P^1(F_7) (0..6 and infinity = 7)."""
    def mob(a, b, c, d):
        img = []
        for t in range(8):
            if t == 7:
                img.append(7 if c == 0 else (a * pow(c, 5, 7)) % 7)
            else:
                num, den = (a * t + b) % 7, (c * t + d) % 7
                img.append(7 if den == 0 else (num * pow(den, 5, 7)) % 7)
        return tuple(img)
    gens = [mob(1, 1, 0, 1), mob(0, 6, 1, 0)]
    return sorted(generated(gens, 8))


def quotient_search(rels, elems):
    """All (X,Y,Z) in elems^3 satisfying the relators (vectorised)."""
    idx, M, I = table(elems)
    n = len(elems)
    g = np.indices((n, n, n), dtype=np.int32).reshape(3, -1)
    e = idx[tuple(range(len(elems[0])))]
    ok = np.ones(g.shape[1], dtype=bool)
    for r in rels:
        acc = np.full(g.shape[1], e, dtype=np.int32)
        for c in r:
            v = g[abs(c) - 1] if c > 0 else I[g[abs(c) - 1]]
            acc = M[acc, v]
        ok &= acc == e
    sols = g[:, ok].T
    return [tuple(elems[k] for k in row) for row in sols]


def normal_closure(gens, elems_set, deg):
    conj_gens = set()
    for g in gens:
        for h in elems_set:
            conj_gens.add(pmul(pmul(h, g), pinv(h)))
    return generated(list(conj_gens), deg)


def nontrivial_quotients(rels):
    """For several finite groups H: count homomorphisms G -> H and those that are onto H and
    satisfy H = normal closure of {X^-1 Y, X^-1 Z} (the condition for some exponent-sum-1 word
    w to map to 1)."""
    groups = [('S4', sym(4)), ('A5', alt(5)), ('S5', sym(5)), ('PSL(2,7)', psl27())]
    res = {}
    examples = {}
    for name, elems in groups:
        sols = quotient_search(rels, elems)
        deg = len(elems[0])
        full = set(elems)
        onto = [s for s in sols if len(generated(list(s), deg)) == len(full)]
        good = []
        for s in onto:
            a, b, c = s
            if len(normal_closure([pmul(pinv(a), b), pmul(pinv(a), c)], full, deg)) == len(full):
                good.append(s)
        res[name] = {'homs': len(sols), 'onto': len(onto), 'onto_and_killable': len(good)}
        if good:
            examples[name] = good[0]
    return res, examples


def word_str(w):
    return ''.join({1: 'x', -1: 'X', 2: 'y', -2: 'Y', 3: 'z', -3: 'Z'}[c] for c in w)


def find_killing_word(imgs, maxlen=11):
    """Shortest word w (exponent sum +1) with image 1 under x,y,z -> imgs."""
    e = tuple(range(len(imgs[0])))
    inv = {g: pinv(g) for g in imgs}
    letters = [1, -1, 2, -2, 3, -3]
    # BFS over reduced words, tracking (image, exponent sum)
    frontier = [([], e, 0)]
    seen = {(e, 0)}
    for L in range(1, maxlen + 1):
        nxt = []
        for w, g, s in frontier:
            for c in letters:
                if w and w[-1] == -c:
                    continue
                h = pmul(g, imgs[abs(c) - 1] if c > 0 else inv[imgs[abs(c) - 1]])
                t = s + (1 if c > 0 else -1)
                if h == e and t == 1:
                    return w + [c]
                if (h, t) not in seen and abs(t) <= maxlen:
                    seen.add((h, t))
                    nxt.append((w + [c], h, t))
        frontier = nxt
    return None


def cyclic_forms(w):
    w = red(w)
    while len(w) > 1 and w[0] == -w[-1]:
        w = w[1:-1]
    forms = set()
    for u in (w, winv(w)):
        for k in range(len(u)):
            forms.add(tuple(u[k:] + u[:k]))
    return forms


def substitute(w, gen, image):
    out = []
    for c in w:
        if abs(c) == gen:
            out += image if c > 0 else winv(image)
        else:
            out.append(c)
    return red(out)


def ab_to_int(s):
    return [{'a': 1, 'A': -1, 'b': 2, 'B': -2}[c] for c in s]


def main():
    out = {}
    # check 1
    res = {}
    for name, rels in (('W_corrected', W), ('W_printed_MMS02', W_PRINTED)):
        for gname, grp in (('S3', sym(3)),):
            row = []
            for i in range(14):
                tot, nc = wirtinger_homs([r for k, r in enumerate(rels) if k != i], grp)
                row.append({'deleted_relator': i + 1, 'homs': tot, 'nonconstant_homs': nc})
            res['%s/%s' % (name, gname)] = row
    out['check1_wirtinger_deletions'] = res
    # check 2
    out['check2'] = {}
    for label, rels in (('theorem_1.4_form', [R1, R2]), ('page10_eliminated_form', [R1_P10, R2_P10])):
        res, examples = nontrivial_quotients(rels)
        entry = {'relators': [word_str(r) for r in rels], 'quotients': res}
        for gname, imgs in examples.items():
            w = find_killing_word(imgs)
            inv = {g: pinv(g) for g in imgs}
            entry['example_' + gname] = {
                'images_x_y_z': [list(p) for p in imgs],
                'killing_word_w': word_str(w) if w else None,
                'w_exponent_sum': sum(1 if c > 0 else -1 for c in w) if w else None,
                'verified_r1_r2_w_map_to_1': bool(w) and all(
                    evalw(r, imgs, inv) == tuple(range(len(imgs[0]))) for r in rels + [w]),
                'image_is_whole_group': True}
        out['check2'][label] = entry
    # check 3
    P = [ab_to_int('ABaBAbaBBabAb'), ab_to_int('BAbbABabaBBa')]
    zsub = [-2, 1]                    # z = y^-1 x  (from w = x^-1 y z)
    res3 = {}
    for label, rels in (('theorem_1.4_form', [R1, R2]), ('page10_eliminated_form', [R1_P10, R2_P10])):
        s = [substitute(r, 3, zsub) for r in rels]
        s_ab = [[{1: 1, -1: -1, 2: 2, -2: -2}[c] for c in r] for r in s]
        match = [any(cyclic_forms(r) & cyclic_forms(p) for p in P) for r in s_ab]
        res3[label] = {'after_substitution': [word_str(r) for r in s],
                       'lengths': [len(r) for r in s],
                       'each_relator_matches_a_relator_of_P_up_to_cyclic_perm_and_inversion': match}
    out['check3_w_eq_x^-1yz'] = res3
    print(json.dumps(out, indent=1))
    if '--json' in sys.argv:
        with open(sys.argv[sys.argv.index('--json') + 1], 'w') as f:
            json.dump(out, f, indent=1)


if __name__ == '__main__':
    main()
