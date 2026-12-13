"""Round 27 / cokernel: census coordinates of "Baumslag type" L^C = L^2 with C a power of a conjugate of L.

Generalized Lemma B (proved in research/round-27-cokernel.md, Section 5): if c^-1 a c = a^2 and
c = g a^j g^-1 (j in Z) in some group, and a has finite order, then a = 1.  So a coordinate
s ~ (g L^j g^-1)^-1 L (g L^j g^-1) L^-2 of AK(3) (L a letter) gives a Theorem-BG-type statement:
if the image of L has finite order in Q/<<phi(s)>>, then phi does not obstruct AK(3) (TH05, since
the cokernel is then cyclic).

This script enumerates all words (g L^j g^-1)^-1 L (g L^j g^-1) L^-2 with |g| <= G, 1 <= |j| <= J,
cyclically reduces and canonicalizes them (rotation, inversion, signed letter permutations), and
intersects with the relators of AK(3)'s census component.

Usage: python3 -B experiments/round27_cokernel_bglike.py QUEUE.bin CAP [G J]
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, canon, alexander, ev  # noqa: E402
from round27_cokernel_whitehead import inv, freered, cycred  # noqa: E402
from round27_cokernel_sigma import sides  # noqa: E402

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def words_upto(n):
    out = ['']
    frontier = ['']
    for _ in range(n):
        nf = []
        for w in frontier:
            for c in 'xXyY':
                if w and w[-1] == INV[c]:
                    continue
                nf.append(w + c)
        out += nf
        frontier = nf
    return out


def main():
    path, cap = sys.argv[1], int(sys.argv[2])
    G = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    J = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rel = set()
    for A, B in read_queue(path, cap):
        rel.add(canon(A))
        rel.add(canon(B))
    found = {}
    L = 'x'   # by the signed-permutation symmetry of canon, L = x suffices
    for g in words_upto(G):
        for j in list(range(1, J + 1)) + list(range(-J, 0)):
            c = freered(g + (L * j if j > 0 else INV[L] * (-j)) + inv(g))
            if not c:
                continue
            w = cycred(inv(c) + L + c + INV[L] * 2)
            if len(w) > cap:
                continue
            k = canon(w)
            if k in rel and k not in found:
                found[k] = (g, j)
    print('census relators of the form (g x^j g^-1)^-1 x (g x^j g^-1) x^-2, |g| <= %d, |j| <= %d: %d'
          % (G, J, len(found)))
    for k, (g, j) in sorted(found.items(), key=lambda kv: (len(kv[0]), kv[0])):
        a, b = sides(k)
        print('   %-24s len %2d  g=%-8s j=%+d  Delta=%s  ascending=%s' % (k, len(k), g or '1', j,
              ' '.join('%+d' % t for t in alexander(k)), a or b))


if __name__ == '__main__':
    main()
