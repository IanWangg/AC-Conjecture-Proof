#!/usr/bin/env python3
"""Round 35 (levels): root-coordinate reduction for coordinates with a Baumslag-Solitar BS(1,n) vertex group.

Setting (research/round-35-levels.md, section 2): u a coordinate of AK(3), normalized (round35_levels_widthscan.py)
so that its Reidemeister-Schreier word u^ in a_h = x^h y x^-h has width 1 and is a BS(1,n) relator
a_1^eps a_0 a_1^-eps = a_0^n (after index reversal and cyclic rotation/inversion if needed).  Then
  e_j := a_{j+1}^-eps a_j a_{j+1}^eps  satisfies  e_j^n = a_j,  and  K = <e_j | e_{j+1}^{n eps} e_j e_{j+1}^{-n eps} = e_j^n>.
The tower relator R rewrites to R^ in a_0, a_1, a_2 (width 2).  Amalgam reduction in V_0 *_{<a_1>} V_1
(V_0 = <a_0, a_1>, V_1 = <a_1, a_2>, both BS(1,n), affine models) decides whether R^ is conjugate into
<a_0, a_1, e_1>; if so R^ becomes a word R_e in e_0, e_1 (width 1), and K_m = ker(<x, y | u, R^m> -> Z) is the chain
amalgam of V'_m = <e_0, e_1 | e_1^{n eps} e_0 e_1^{-n eps} e_0^-n, R_e^m> (Theorem 2.1).
Output: tower u v twist n eps R_e (letters x = e_0, y = e_1)  -- one line per (tower, coordinate) where it applies.
Usage: python3 -B round35_levels_rootscan.py COORDS TOWERS OUT
"""
import sys
from fractions import Fraction as Fr
from itertools import product
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round35_levels_widthscan import normalize, subst, ev, rs, width, shift, inv, red

INVX = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def syllables(s):
    L = []
    for h, e in s:
        if L and L[-1][0] == h:
            L[-1] = (h, L[-1][1] + e)
        else:
            L.append((h, e))
    L = [t for t in L if t[1] != 0]
    if len(L) > 1 and L[0][0] == L[-1][0]:
        L[0] = (L[0][0], L[0][1] + L[-1][1]); L = L[:-1]
    return L


def bs_type(su):
    """su: RS word of width 1 on heights {0,1}. Return (rev, n, eps) if u^ is (cyclically, up to inversion) the
    BS(1,n) relator a_1^eps a_0 a_1^-eps a_0^-n after optional index reversal (rev); else None."""
    for rev in (False, True):
        s = [((1 - h) if rev else h, e) for h, e in su]
        S = syllables(s)
        if len(S) != 4:
            continue
        # rotate so that S = [(1,s1),(0,k),(1,s3),(0,l)]
        for r in range(4):
            T = S[r:] + S[:r]
            if [h for h, _ in T] != [1, 0, 1, 0]:
                continue
            (_, s1), (_, k), (_, s3), (_, l) = T
            if s1 != -s3 or abs(s1) != 1:
                continue
            # a_1^s1 a_0^k a_1^-s1 = a_0^-l
            if abs(k) == 1:
                n = -l * k          # a_1^s1 a_0 a_1^-s1 = a_0^(-l/k) ; k = +-1
                eps = s1
                return rev, n, eps
    return None


def amul(g, h):     # affine maps (scale, trans): z -> s z + t ; composition g o h
    return (g[0] * h[0], g[0] * h[1] + g[1])


def to_e(sR, n, eps):
    """sR: RS word (list of (h, e)) with heights in {0,1,2}.  Return the word in e_0 (x), e_1 (y) or None."""
    N = Fr(n)
    sc = N ** eps
    # V0: a_0 -> translation 1, a_1 -> scaling n^eps  (a_1^eps a_0 a_1^-eps = a_0^n)
    # V1: a_1 -> translation 1, a_2 -> scaling n^eps
    V0 = {0: (Fr(1), Fr(1)), 1: (sc, Fr(0))}
    V1 = {1: (Fr(1), Fr(1)), 2: (sc, Fr(0))}

    def val(seg, model):
        v = (Fr(1), Fr(0))
        for h, e in seg:
            g = model[h]
            if e < 0:
                g = (1 / g[0], -g[1] / g[0])
            for _ in range(abs(e)):
                v = amul(v, g)
        return v

    # cyclic segments: type 0 contains a_0 letters (and a_1), type 1 contains a_2 letters (and a_1)
    s = list(sR)
    if not any(h == 2 for h, _ in s):
        segs = [(0, s)]
    elif not any(h == 0 for h, _ in s):
        segs = [(1, s)]
    else:
        # rotate to start at an a_0 letter right after a non-a_0... simply build blocks
        i0 = next(i for i, (h, _) in enumerate(s) if h == 0)
        s = s[i0:] + s[:i0]
        segs = []
        cur_t, cur = 0, []
        for h, e in s:
            if h == 1:
                cur.append((h, e))
            else:
                t = 0 if h == 0 else 1
                if t != cur_t:
                    # a_1 letters at the end of cur are shared; keep them in cur
                    segs.append((cur_t, cur)); cur_t, cur = t, []
                cur.append((h, e))
        segs.append((cur_t, cur))
    # reduce: segments with value in <a_1> become a_1^k and merge with neighbours
    changed = True
    while changed and len(segs) > 1:
        changed = False
        for i, (t, seg) in enumerate(segs):
            v = val(seg, V0 if t == 0 else V1)
            k = None
            if t == 0 and v[1] == 0:
                for cand in range(-60, 61):          # v = scaling sc^cand  <=>  a_1^cand
                    if sc ** cand == v[0]:
                        k = cand
                        break
            elif t == 1 and v[0] == 1 and v[1].denominator == 1:
                k = int(v[1])
            if k is not None:
                a1 = [(1, 1 if k > 0 else -1)] * abs(k)
                j = (i + 1) % len(segs)
                tj, segj = segs[j]
                segs[j] = (tj, a1 + segj)
                del segs[i]
                # merge equal-type neighbours
                merged = []
                for tt, ss in segs:
                    if merged and merged[-1][0] == tt:
                        merged[-1] = (tt, merged[-1][1] + ss)
                    else:
                        merged.append((tt, ss))
                if len(merged) > 1 and merged[0][0] == merged[-1][0]:
                    merged[0] = (merged[0][0], merged[-1][1] + merged[0][1]); merged = merged[:-1]
                segs = merged
                changed = True
                break
    out = []
    for t, seg in segs:
        if t == 1:
            v = val(seg, V1)
            if v[0] != 1:
                return None
            q = v[1] * N             # translation j/n  =>  e_1^j
            if q.denominator != 1:
                return None
            j = int(q)
            out.append('y' * j if j > 0 else 'Y' * (-j))
        else:
            for h, e in seg:
                c = 'x' if h == 0 else 'y'
                w = (c * n) if n > 0 else (INVX[c] * (-n))   # a_h = e_h^n
                if e < 0:
                    w = inv(w)
                out.append(w * abs(e))
    w = red(''.join(out))
    # cyclic reduction
    while len(w) >= 2 and w[0] == INVX[w[-1]]:
        w = w[1:-1]
    return w


def main():
    coords = [l.split() for l in open(sys.argv[1]) if l.strip()]
    towers = [l.split() for l in open(sys.argv[2]) if l.strip()]
    out = open(sys.argv[3], 'w')
    for name, R in towers:
        found = 0
        seenkey = set()
        for u, v in coords:
            base = normalize(u)
            if base is None:
                continue
            for j, k in product(range(-2, 3), repeat=2):
                tw = (('y' * j if j > 0 else 'Y' * (-j)) + 'x' + ('y' * k if k > 0 else 'Y' * (-k)), 'y')
                img = (subst(base[0], tw), subst(base[1], tw))
                uu = subst(u, img); RR = subst(R, img)
                if ev(uu)[0] != 0:
                    continue
                su = rs(uu)
                if width(su) != 1:
                    continue
                su = shift(su)
                bt = bs_type(su)
                if bt is None:
                    continue
                rev, n, eps = bt
                sR = rs(RR)
                if width(sR) > 2:
                    continue
                sR = shift(sR)
                if rev:
                    wR = width(sR)
                    sR = [(wR - h, e) for h, e in sR]
                    if width(sR) == 1:
                        sR = [(h - min(hh for hh, _ in sR), e) for h, e in sR]
                Re = to_e(sR, n, eps)
                if Re is None:
                    continue
                key = (u, n, eps, Re)
                if key in seenkey:
                    continue
                seenkey.add(key)
                found += 1
                out.write('%s %s %s %d,%d %d %d %s\n' % (name, u, v, j, k, n, eps, Re))
                break
        print(name, 'coordinates with BS(1,n) vertex group and R conjugate into the root window:', found, flush=True)
    out.close()


if __name__ == '__main__':
    main()
