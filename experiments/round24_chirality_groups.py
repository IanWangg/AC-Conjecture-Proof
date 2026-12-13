#!/usr/bin/env python3
"""Round 24 (chirality track): exact tests on finitely generated subgroups of GL2(Z).

Given generators (matrices [[a,b],[c,d]], columns = images of x and y), decide
  * finiteness (a subgroup of GL2(Z) is finite iff its closure has <= 12 elements);
  * membership of target matrices by a bounded breadth-first search over products of the
    generators and their inverses with all entries bounded by --bound (a FOUND word is an
    exact certificate: the product is recomputed; NOT found proves nothing);
  * surjectivity onto GL2(Z/N) for small N (non-surjectivity PROVES H != GL2(Z)).

Usage:
  python3 round24_chirality_groups.py --self-test
  python3 round24_chirality_groups.py FILE_WITH_MAT_LINES [--with-d6] [--bound B] [--max N]
     (reads lines 'MAT [[a,b],[c,d]]' as printed by round24_chirality_orbitgraph.cpp)
"""
import sys
import re
import itertools

I2 = ((1, 0), (0, 1))
D6_GENS = [((-1, 0), (0, -1)), ((-1, 0), (-1, 1)), ((-1, 3), (0, 1))]
TARGETS = {
    'E1 = [[-1,2],[0,1]] (decides C4: <D6,E1> = GL2(Z))': ((-1, 2), (0, 1)),
    'T_y = [[1,1],[0,1]] (y->yx)': ((1, 1), (0, 1)),
    'T_x = [[1,0],[1,1]] (x->xy)': ((1, 0), (1, 1)),
    'swap': ((0, 1), (1, 0)),
    'eps_x = diag(-1,1)': ((-1, 0), (0, 1)),
}


def mul(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def inv(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    assert d in (1, -1)
    return ((d * A[1][1], -d * A[0][1]), (-d * A[1][0], d * A[0][0]))


def closure(gens, limit=100):
    el = [I2]
    seen = {I2}
    i = 0
    while i < len(el):
        for g in gens:
            p = mul(el[i], g)
            if p not in seen:
                seen.add(p)
                el.append(p)
                if len(el) > limit:
                    return el
        i += 1
    return el


def bounded_search(gens, targets, bound=60, maxn=2000000):
    """BFS over products g1 g2 ... gk (gi in gens or inverses) keeping entries <= bound.
    Returns dict target-name -> word (list of generator indices, negative = inverse)."""
    alph = []
    for k, g in enumerate(gens):
        alph.append((k + 1, g))
        gi = inv(g)
        if gi != g:
            alph.append((-(k + 1), gi))
    parent = {I2: None}
    queue = [I2]
    found = {}
    want = dict(targets)
    qi = 0
    while qi < len(queue) and len(parent) < maxn and want:
        A = queue[qi]
        qi += 1
        for lab, g in alph:
            B = mul(A, g)
            if B in parent or max(abs(B[0][0]), abs(B[0][1]), abs(B[1][0]), abs(B[1][1])) > bound:
                continue
            parent[B] = (A, lab)
            queue.append(B)
            for name, T in list(want.items()):
                if B == T:
                    w = []
                    C = B
                    while parent[C] is not None:
                        C, l = parent[C][0], parent[C][1]
                        w.append(l)
                    found[name] = list(reversed(w))
                    del want[name]
    return found, len(parent)


def word_value(gens, word):
    A = I2
    for l in word:
        g = gens[abs(l) - 1]
        A = mul(A, g if l > 0 else inv(g))
    return A


def image_mod(gens, N):
    """size of the image of <gens> in GL2(Z/N) and the size of the image of GL2(Z)"""
    def red(A):
        return tuple(tuple(x % N for x in row) for row in A)
    G = [red(g) for g in gens]
    el = {red(I2)}
    stack = [red(I2)]
    while stack:
        A = stack.pop()
        for g in G:
            B = red(mul(A, g))
            if B not in el:
                el.add(B)
                stack.append(B)
    # the image of GL2(Z) in GL2(Z/N) is {A : det A = +-1 mod N} (SL2(Z) -> SL2(Z/N) is onto)
    full = sum(1 for a, b, c, d in itertools.product(range(N), repeat=4)
               if (a * d - b * c) % N in (1 % N, (-1) % N))
    return len(el), full


def analyse(gens, bound=60, maxn=2000000, moduli=(2, 3, 4, 5, 7, 8, 9)):
    out = {}
    cl = closure(gens, 24)
    out['finite'] = len(cl) <= 12
    out['closure_size_capped'] = len(cl)
    found, n = bounded_search(gens, TARGETS, bound, maxn)
    out['bfs_elements'] = n
    out['found_targets'] = {k: v for k, v in found.items()}
    for k, w in found.items():
        assert word_value(gens, w) == TARGETS[k]
    mods = {}
    for N in moduli:
        a, b = image_mod(gens, N)
        mods[N] = (a, b)
    out['image_mod_N'] = mods
    out['proved_proper_by_congruence'] = any(a < b for a, b in mods.values())
    return out


def parse_mats(path):
    mats = []
    for line in open(path):
        if line.startswith('MAT '):
            a, b, c, d = map(int, re.findall(r'-?\d+', line[4:]))
            mats.append(((a, b), (c, d)))
    return mats


def self_test():
    assert len(closure(D6_GENS)) == 12
    # <D6, E1> = GL2(Z): all targets reachable
    r = analyse(D6_GENS + [TARGETS['E1 = [[-1,2],[0,1]] (decides C4: <D6,E1> = GL2(Z))']], bound=10, maxn=200000)
    assert len(r['found_targets']) == len(TARGETS), r
    assert not r['proved_proper_by_congruence']
    # Gamma^0(3)^+- = <D6, eps_x> is proper: detected mod 3
    r = analyse(D6_GENS + [((-1, 0), (0, 1))], bound=10, maxn=100000)
    assert r['proved_proper_by_congruence'] and 'T_y = [[1,1],[0,1]] (y->yx)' not in r['found_targets']
    print('round24_chirality_groups self-test OK')


def main(argv):
    if not argv or argv[0] == '--self-test':
        self_test()
        return 0
    mats = parse_mats(argv[0])
    bound, maxn = 60, 2000000
    if '--bound' in argv:
        bound = int(argv[argv.index('--bound') + 1])
    if '--max' in argv:
        maxn = int(argv[argv.index('--max') + 1])
    gens = list(mats)
    if '--with-d6' in argv:
        gens = D6_GENS + gens
    r = analyse(gens, bound, maxn)
    print('generators:', len(gens))
    for k, v in r.items():
        print(k, ':', v)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
