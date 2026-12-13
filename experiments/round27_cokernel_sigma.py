"""Round 27 / cokernel: one-sided Brown / Magnus test for census coordinates of AK(3).

For a relator s with ev(s) primitive, let chi: G_s -> Z be the abelianization (unique up to sign).
Apply an automorphism (Euclid's algorithm on ev(s) by x -> x y^k / y -> y x^k) so that ev = (+-1, 0)
or (0, +-1); then one generator (the "flat" letter, chi = 0) rewrites as a_i = t^-i a t^i and the
relator becomes a word in the a_i (Magnus-Moldavanskii).  If the top index M occurs exactly once,
a_M can be eliminated: G_s is an ascending HNN extension of the free group F(a_m..a_{M-1})
(Freiheitssatz), hence residually finite (external: Borisov-Sapir, Invent. Math. 160 (2005)), and
barrier Theorem 6 of research/round-27-cokernel.md applies.  Same for the bottom index m (the
other direction).  Both sides <=> G_s' free of finite rank (fibered; external: Brown 1987).

Usage: python3 -B experiments/round27_cokernel_sigma.py QUEUE.bin CAP
Prints, for all relators and for those with Alexander polynomial 1: counts of
(both sides = fibered, exactly one side = ascending non-fibered, neither side), the cross-check
against the vertex criterion of round27_cokernel_coord_census.py, and the shortest relators with
Delta = 1 and neither side (candidates for non-residually-finite coordinates such as BG).
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, canon, alexander, brown_fibered, ev  # noqa: E402
from round27_cokernel_whitehead import apply, cycred  # noqa: E402


def flatten(w):
    """Return an automorphic image of w (cyclically reduced) with ev in {(+-1,0),(0,+-1)}."""
    w = cycred(w)
    p, q = ev(w)
    while p != 0 and q != 0:
        if abs(p) >= abs(q):
            k = -(p // q) if (p % q == 0 or abs(p - (p // q) * q) <= abs(q) // 2) else -(p // q) - 1
            # x -> x, y -> y x^k   : (p, q) -> (p + k q, q)
            img = 'y' + ('x' * k if k > 0 else 'X' * (-k))
            w = apply(('x', img), w)
        else:
            k = -(q // p) if (q % p == 0 or abs(q - (q // p) * p) <= abs(p) // 2) else -(q // p) - 1
            img = 'x' + ('y' * k if k > 0 else 'Y' * (-k))
            w = apply((img, 'y'), w)
        p2, q2 = ev(w)
        assert abs(p2) + abs(q2) < abs(p) + abs(q), (p, q, p2, q2)
        p, q = p2, q2
    return w


def sides(w):
    f = flatten(w)
    p, q = ev(f)
    if q == 0:      # x flat (chi(x) = 0), y moves by -p
        flat, step = 'xX', {'y': -p, 'Y': p}
    else:           # y flat, x moves by q
        flat, step = 'yY', {'x': q, 'X': -q}
    h = 0
    hs = []
    for c in f:
        if c in flat:
            hs.append(h)
        else:
            h += step[c]
    assert h == 0
    if not hs:
        return True, True
    return hs.count(max(hs)) == 1, hs.count(min(hs)) == 1


def selftest():
    assert sides('xyxYXY') == (True, True)            # trefoil: fibered
    assert sides('XyyyxYYYY') == (False, False)       # BS(3,4)
    assert sides('YXyXYxyxx') == (False, False)       # BG
    assert sides('XXXYYxyyxY') in ((True, False), (False, True))   # ascending HNN of F2
    assert sides('xyyXYYY') == (False, False)       # BS(2,3): not ascending
    assert sides('xyXYY') in ((True, False), (False, True))        # BS(1,2): ascending
    print('selftest ok')


def main():
    selftest()
    path, cap = sys.argv[1], int(sys.argv[2])
    rel = set()
    for A, B in read_queue(path, cap):
        rel.add(canon(A))
        rel.add(canon(B))
    tally = Counter()
    tally_unit = Counter()
    mismatch = 0
    neither_unit = []
    for s in rel:
        a, b = sides(s)
        kind = 'fibered' if (a and b) else ('ascending' if (a or b) else 'neither')
        tally[kind] += 1
        if brown_fibered(s) and kind != 'fibered':
            mismatch += 1
        if alexander(s) == (1,):
            tally_unit[kind] += 1
            if kind == 'neither':
                neither_unit.append(s)
    print('relators: %d  %s' % (len(rel), dict(tally)))
    print('vertex-criterion fibered but not fibered here (should be 0): %d' % mismatch)
    print('Delta = 1: %s' % dict(tally_unit))
    neither_unit.sort(key=lambda w: (len(w), w))
    print('shortest Delta = 1 relators with neither side (non-ascending; candidates like BG):')
    for s in neither_unit[:40]:
        print('   %s  ev=%s  flat form %s' % (s, ev(s), flatten(s)))


if __name__ == '__main__':
    main()
