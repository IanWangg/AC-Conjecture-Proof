"""Round 27 / cokernel: extract and independently verify a path in AK(3)'s cyclic-AC component
from the Round 26 engine's queue (see experiments/round27_cokernel_coord_census.py, Step 1).

Given queue.bin of a free run (dummy relator (xyXY)^12, --symm D8, cap N), find the first visited
orbit containing a target relator (up to rotation, inversion and signed letter permutations),
follow the parent pointers back to AK(3), and re-verify every step in pure Python: consecutive
orbits must be related by one cyclic-product move
    (A, B) -> (cycred(rot(A, i) * rot(B^{+-1}, j)), B)      (or with A and B exchanged)
up to rotation/inversion of each coordinate and a common signed letter permutation.
Each such move is a composition of AC moves (conjugations, one product, inversions); the signed
letter permutations are automorphisms, and AK(3) ~AC sigma(AK(3)) for each of them (Lean:
lean/ACResearch/Round27/CokernelAutCert.lean, generators swap, invx, invy).

Usage: python3 -B experiments/round27_cokernel_census_path.py QUEUE CAP TARGET_RELATOR
"""
import importlib.util
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('census', os.path.join(HERE, 'round27_cokernel_coord_census.py'))
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
INV = C.INV


def red(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    i, j = 0, len(out)
    while j - i >= 2 and out[i] == INV[out[j - 1]]:
        i += 1
        j -= 1
    return ''.join(out[i:j])


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def canon_pair(A, B):
    best = None
    for m in C.SYMS:
        a = C.canon_rot(''.join(m[c] for c in A))
        b = C.canon_rot(''.join(m[c] for c in B))
        p = tuple(sorted((a, b), key=lambda w: (len(w), w)))
        if best is None or p < best:
            best = p
    return best


def canon_rot(w):
    """Minimal rotation of w or w^{-1} (no letter permutations)."""
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best:
                best = r
    return best


C.canon_rot = canon_rot


def successors(A, B):
    for X, Y in ((A, B), (B, A)):
        for Yv in (Y, inv(Y)):
            for i in range(len(X)):
                Xr = X[i:] + X[:i]
                for j in range(len(Yv)):
                    Yr = Yv[j:] + Yv[:j]
                    P = red(Xr + Yr)
                    if P:
                        yield P, Y


def main():
    qpath, cap, target = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tc = C.canon(target)
    N3, order = C.setup_codes(cap)
    data = open(qpath, 'rb').read()
    n = len(data) // 12
    recs = [struct.unpack_from('<QI', data, 12 * i) for i in range(n)]
    hit = None
    for i, (k, par) in enumerate(recs):
        A, B = C.unkey(k, N3, order)
        if C.canon(A) == tc or C.canon(B) == tc:
            hit = i
            break
    assert hit is not None, 'target not in component'
    chain = []
    i = hit
    while True:
        k, par = recs[i]
        chain.append(C.unkey(k, N3, order))
        if par == 0xFFFFFFFF:
            break
        i = par
    chain.reverse()
    start = chain[0]
    assert canon_pair(*start) == canon_pair('xxxYYYY', 'xyxYXY'), start
    for s, t in zip(chain, chain[1:]):
        want = canon_pair(*t)
        ok = any(canon_pair(P, Y) == want for P, Y in successors(*s))
        assert ok, ('step not verified', s, t)
    print('verified path of %d moves from AK(3) to the orbit of (%s, %s)' % (len(chain) - 1, *chain[-1]))
    for A, B in chain:
        print('  ', A, B, ' Delta(A)=%s Delta(B)=%s' % (C.alexander(A), C.alexander(B)))


if __name__ == '__main__':
    main()
