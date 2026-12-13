"""Round 27 / cokernel: census of the coordinates (relators) in AK(3)'s free cyclic-AC component.

Step 1 (engine): the Round 26 BFS engine experiments/round26_qn_bfs.cpp run from AK(3) with a dummy
D8-symmetric relator S = (xyXY)^12 whose Dehn threshold K0 = 25 exceeds the cap (every product of
two coordinates has length <= cap <= 24, so the Dehn rule never fires: the search is the plain
cyclic-product AC search in F2, quotiented by the 8 signed letter permutations, which are
automorphisms; AK(3)'s class is Aut(F2)-closed).  Its queue file lists every visited orbit.

Step 2 (this script): decode the queue, collect the distinct relators (up to rotation, inversion
and signed letter permutations), and for each relator s compute
  * ev(s) = (p, q) and chi = (q, -p): F2 -> Z, the abelianization of G_s = <x,y | s> (= Z);
  * the Alexander polynomial Delta_s (from the abelianized Fox derivatives:
    Delta = D_y (t - 1)/(t^q - 1) if q != 0, else Delta = D_x (t - 1)/(t^{-p} - 1));
  * Brown's criterion (K. S. Brown, Invent. Math. 90 (1987)): ker chi = G_s' is finitely generated
    iff the minimum and the maximum of chi over the vertices of the cyclic word s are each attained
    exactly once; then G_s' is free of rank deg Delta (Stallings/Brown), so G_s'' is free and
    nontrivial when deg Delta >= 2, and the barrier (research/round-27-cokernel.md, Theorem 5)
    applies to the coordinate s.

Usage:
  QN=.../qn_bfs  (g++ -O2 -std=c++17 experiments/round26_qn_bfs.cpp)
  $QN --R xyXY --m 12 --cap 18 --symm D8 --dir DIR --time 600     # NOHIT = component exhausted
  python3 -B experiments/round27_cokernel_coord_census.py DIR/queue.bin 18
"""
import math
import struct
import sys
from collections import Counter

LET = 'xXyY'
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


# ---------------- decoding of the engine's keys (mirror of setup_codes / unkey / decode3) -------
def setup_codes(maxt):
    N3 = [1] + [4 * 3 ** (l - 1) for l in range(1, 80)]
    OFF = {}
    off = 0
    order = []
    for t in range(2, maxt + 1):
        for a in range(1, t // 2 + 1):
            b = t - a
            OFF[(a, b)] = off
            order.append((off, off + N3[a] * N3[b], a, b))
            off += N3[a] * N3[b]
    return N3, order


def decode3(c, l):
    if l == 0:
        return []
    d = [0] * l
    for i in range(l - 1, 0, -1):
        d[i] = c % 3
        c //= 3
    prev = c
    out = [prev]
    for i in range(1, l):
        forb = prev ^ 1
        x = d[i] if d[i] < forb else d[i] + 1
        out.append(x)
        prev = x
    return out


def unkey(k, N3, order):
    for lo, hi, a, b in order:
        if lo <= k < hi:
            r = k - lo
            ca, cb = divmod(r, N3[b])
            A = ''.join(LET[v] for v in decode3(ca, a))
            B = ''.join(LET[v] for v in decode3(cb, b))
            return A, B
    raise ValueError('bad key %d' % k)


def read_queue(path, maxt):
    N3, order = setup_codes(maxt)
    data = open(path, 'rb').read()
    n = len(data) // 12
    for i in range(n):
        k, _par = struct.unpack_from('<QI', data, 12 * i)
        yield unkey(k, N3, order)


# ---------------- canonical forms ----------------
SYMS = []
for swap in (False, True):
    for sx in (False, True):
        for sy in (False, True):
            m = {}
            for c in 'xXyY':
                d = c
                if (d in 'xX' and sx) or (d in 'yY' and sy):
                    d = INV[d]
                if swap:
                    d = {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}[d]
                m[c] = d
            SYMS.append(m)


def canon(w):
    best = None
    inv = ''.join(INV[c] for c in reversed(w))
    for u in (w, inv):
        for m in SYMS:
            v = ''.join(m[c] for c in u)
            for i in range(len(v)):
                r = v[i:] + v[:i]
                if best is None or r < best:
                    best = r
    return best


# ---------------- Laurent polynomials as dict exponent -> coefficient ----------------
def padd(P, e, c):
    P[e] = P.get(e, 0) + c
    if P[e] == 0:
        del P[e]


def ev(w):
    return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))


def fox_ab(w, chi):
    """Abelianized Fox derivatives D_x, D_y of w under chi = (cx, cy)."""
    Dx, Dy = {}, {}
    h = 0
    step = {'x': chi[0], 'X': -chi[0], 'y': chi[1], 'Y': -chi[1]}
    for c in w:
        if c == 'x':
            padd(Dx, h, 1)
        elif c == 'X':
            padd(Dx, h - chi[0], -1)
        elif c == 'y':
            padd(Dy, h, 1)
        else:
            padd(Dy, h - chi[1], -1)
        h += step[c]
    assert h == 0
    return Dx, Dy


def to_list(P):
    """Laurent dict -> (shift, coefficient list low..high)."""
    if not P:
        return 0, []
    lo, hi = min(P), max(P)
    return lo, [P.get(e, 0) for e in range(lo, hi + 1)]


def poly_divexact(num, den):
    """Exact division of integer polynomials (lists low..high); raises if not exact."""
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        if c % den[-1]:
            raise ArithmeticError('not exact')
        c //= den[-1]
        q[i] = c
        for j, d in enumerate(den):
            num[i + j] -= c * d
    if any(num):
        raise ArithmeticError('remainder')
    return q


def alexander(w):
    p, q = ev(w)
    assert math.gcd(p, q) == 1, (w, p, q)
    chi = (q, -p)
    Dx, Dy = fox_ab(w, chi)
    # D_x (t^q - 1) + D_y (t^{-p} - 1) = 0 ; Delta = D_y (t-1)/(t^q-1) = -D_x (t-1)/(t^{-p}-1)
    if q != 0:
        D, e = Dy, q
    else:
        D, e = Dx, -p
    lo, coeffs = to_list(D)
    # (t - 1)/(t^e - 1) : multiply by (t - 1), divide by (t^|e| - 1) (sign/units ignored)
    num = [0] + coeffs
    for i, c in enumerate(coeffs):
        num[i] -= c
    den = [-1] + [0] * (abs(e) - 1) + [1]
    Q = poly_divexact(num, den)
    while Q and Q[0] == 0:
        Q.pop(0)
    while Q and Q[-1] == 0:
        Q.pop()
    if Q and Q[-1] < 0:
        Q = [-c for c in Q]
    return tuple(Q)


def brown_fibered(w):
    p, q = ev(w)
    chi = {'x': q, 'X': -q, 'y': -p, 'Y': p}
    hs = []
    h = 0
    for c in w:
        hs.append(h)
        h += chi[c]
    return hs.count(min(hs)) == 1 and hs.count(max(hs)) == 1


def fmt(D):
    return ' '.join('%+d' % c for c in D)


def selftest():
    assert alexander('XyyyxYYYY') == (-4, 3)          # BS(3,4): 3t - 4
    assert alexander('xyxYXY') == (1, -1, 1)
    assert brown_fibered('xyxYXY') and not brown_fibered('XyyyxYYYY')
    assert alexander('xxxYYYY') == (1, -1, 0, 1, 0, -1, 1)
    assert brown_fibered('xxxYYYY')


def main():
    selftest()
    path, cap = sys.argv[1], int(sys.argv[2])
    rel = Counter()
    npairs = 0
    unit_pairs = []
    for A, B in read_queue(path, cap):
        npairs += 1
        rel[canon(A)] += 1
        rel[canon(B)] += 1
        for u, v in ((A, B), (B, A)):
            if len(alexander(u)) == 1:
                unit_pairs.append((len(u) + len(v), u, v))
    print('pairs (orbits) decoded: %d; distinct relators up to rotation/inversion/signed permutations: %d'
          % (npairs, len(rel)))
    types = Counter()
    examples = {}
    for s in sorted(rel, key=lambda w: (len(w), w)):
        D = alexander(s)
        fib = brown_fibered(s)
        key = (D, fib)
        types[key] += 1
        examples.setdefault(key, s)
    print('%-34s %-8s %7s  %s' % ('Alexander polynomial', 'fibered', 'count', 'shortest example'))
    for key, cnt in sorted(types.items(), key=lambda kv: (-kv[1], kv[0])):
        D, fib = key
        print('%-34s %-8s %7d  %s' % (fmt(D), fib, cnt, examples[key]))
    nf = sum(c for (D, f), c in types.items() if f)
    unit = sum(c for (D, f), c in types.items() if len(D) == 1)
    print('fibered (G_s\' free of rank deg Delta; barrier certified): %d of %d' % (nf, len(rel)))
    print('Delta = unit (G_s\' perfect; barrier argument does not apply): %d' % unit)
    unit_pairs.sort()
    print('shortest pairs (s, t) in the component with Delta_s = 1 (engine canonical words):')
    for tot, u, v in unit_pairs[:12]:
        print('   %2d  s=%s  t=%s  ev(s)=%s ev(t)=%s' % (tot, u, v, ev(u), ev(v)))


if __name__ == '__main__':
    main()
