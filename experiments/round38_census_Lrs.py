#!/usr/bin/env python3
"""Round 38, track census, Theorem E: independent check (pure Python, exact rational arithmetic) that
L = <a,b | a^2, u^5, v^2>, u = b^-1 a b a b a, v = aBaBabaBaBabaB, is infinite and not virtually cyclic.

Input: a file with two lines, the images of 1..N under a and b (a transitive permutation representation of L,
e.g. the action on the 132 cosets of the preimage of a subgroup C5 of PSL(2,11), written by
experiments/round38_census_Linf.g).  The script checks that the permutations satisfy the relators (so they
define a homomorphism L -> Sym(N)) and are transitive, builds a Schreier transversal for the stabiliser U of
point 1 (index N), rewrites every relator at every coset (Reidemeister-Schreier), and computes the rank r of
the abelianised relation matrix over Q.  U^ab has torsion-free rank (#Schreier generators) - r.  A finitely
generated virtually cyclic group has every finite-index subgroup with abelianisation of torsion-free rank <= 1,
so rank >= 2 shows that L is infinite and not virtually cyclic.

Usage: python3 -B round38_census_Lrs.py PERMFILE
"""
import sys
from fractions import Fraction


def main():
    rows = [list(map(int, ln.split())) for ln in open(sys.argv[1]) if ln.strip()]
    N = len(rows[0])
    A = [x - 1 for x in rows[0]]
    B = [x - 1 for x in rows[1]]
    Ai = [0] * N
    Bi = [0] * N
    for i in range(N):
        Ai[A[i]] = i
        Bi[B[i]] = i
    perm = {'a': A, 'A': Ai, 'b': B, 'B': Bi}
    u = 'Bababa'
    v = 'aBaBabaBaBabaB'
    rels = ['aa', u * 5, v * 2]
    for r in rels:      # right action: point i goes to perm[c][i] letter by letter
        for i in range(N):
            j = i
            for c in r:
                j = perm[c][j]
            assert j == i, 'relator %s fails at %d' % (r, i)
    # Schreier transversal by BFS; tree edges (coset, letter) get value 0
    rep = {0: ''}
    order = [0]
    tree = set()
    for i in order:
        for c in 'abAB':
            j = perm[c][i]
            if j not in rep:
                rep[j] = rep[i] + c
                order.append(j)
                tree.add((i, c))
                tree.add((j, c.swapcase()))
    assert len(rep) == N, 'not transitive'
    # Schreier generators: edges (i, c) for c in 'ab' not in the tree
    gen = {}
    for i in range(N):
        for c in 'ab':
            if (i, c) not in tree:
                gen[(i, c)] = len(gen)
    ng = len(gen)

    def rewrite(i, w):
        vec = [0] * ng
        for c in w:
            if c in 'ab':
                if (i, c) in gen:
                    vec[gen[(i, c)]] += 1
                i = perm[c][i]
            else:
                j = perm[c][i]            # edge j --(c lower)--> i traversed backwards
                if (j, c.lower()) in gen:
                    vec[gen[(j, c.lower())]] -= 1
                i = j
        assert i is not None
        return vec

    M = []
    for r in rels:
        for i in range(N):
            M.append(rewrite(i, r))
    # rank over Q by fraction-free Gaussian elimination (exact)
    M = [[Fraction(x) for x in row] for row in M if any(row)]
    rank, col = 0, 0
    rowsM = M
    for col in range(ng):
        piv = None
        for k in range(rank, len(rowsM)):
            if rowsM[k][col] != 0:
                piv = k
                break
        if piv is None:
            continue
        rowsM[rank], rowsM[piv] = rowsM[piv], rowsM[rank]
        p = rowsM[rank][col]
        for k in range(len(rowsM)):
            if k != rank and rowsM[k][col] != 0:
                f = rowsM[k][col] / p
                rowsM[k] = [x - f * y for x, y in zip(rowsM[k], rowsM[rank])]
        rank += 1
    print('degree %d: relators hold, transitive; Schreier generators %d, relation rows %d, rank over Q %d, '
          'torsion-free rank of U^ab = %d' % (N, ng, len(rels) * N, rank, ng - rank))
    print('L is infinite and not virtually cyclic' if ng - rank >= 2 else 'inconclusive')


if __name__ == '__main__':
    main()
