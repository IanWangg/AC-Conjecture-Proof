#!/usr/bin/env python3
"""Round 31 (levels): Reidemeister-Schreier form of a flip relator W c (c a single letter) and its
reduction modulo m-th powers (Proposition S1 of research/round-31-levels.md).

For c = g^{+-1}, {g, t} = {x, y}, put a_i = t^i g t^-i.  The kernel K_m of M_m = <x,y | W c, c^m> -> Z
(t -> 1, g -> 0) is <a_i | a_i^m, shifts of S>, where S is W c rewritten in the a_i (shifted so that the
least index is 0).  Modulo m-th powers the exponents of S are reduced to (-m/2, m/2] and S is cyclically
re-reduced.  If the top index s (or the bottom index 0) then occurs in exactly one syllable a_s^e with
e = +-1, S solves to a recursion a_{i+s} = F(a_i, ..., a_{i+s-1}) (or the reverse) and Proposition S1
applies.  Prints the raw and reduced cyclic relators and, if it exists, the recursion.

Usage: python3 -B round31_levels_rsrec.py W c m [m2 ...]
Example: python3 -B round31_levels_rsrec.py XXYxyXyxYxyXYYXyxyXYxyxY Y 2     (L24_53: a2 = (a1 a0)^4)
"""
import sys


def rewrite(W, c):
    """Syllables (index, exponent) of W c in a_i = t^i g t^-i (least index shifted to 0)."""
    g = c.lower()
    t = 'y' if g == 'x' else 'x'
    p, out = 0, []
    for ch in W + c:
        if ch.lower() == t:
            p += 1 if ch == t else -1
        else:
            out.append((p, 1 if ch == g else -1))
    if p != 0:
        raise ValueError('W c must have t-exponent sum 0')
    mn = min(i for i, _ in out)
    return t, g, [(i - mn, e) for i, e in out]


def cyc_reduce(syl, m=None):
    """Merge equal adjacent indices (cyclically), reduce exponents mod m, drop zeros; repeat."""
    def rm(e):
        if m is None:
            return e
        r = e % m
        return r - m if r > m // 2 else r
    s = [(i, rm(e)) for i, e in syl]
    changed = True
    while changed:
        changed = False
        out = []
        for i, e in s:
            if e == 0:
                changed = True
                continue
            if out and out[-1][0] == i:
                out[-1] = (i, rm(out[-1][1] + e))
                if out[-1][1] == 0:
                    out.pop()
                changed = True
            else:
                out.append((i, e))
        while len(out) >= 2 and out[0][0] == out[-1][0]:
            i, e = out[-1]
            out.pop()
            out[0] = (i, rm(out[0][1] + e))
            if out[0][1] == 0:
                out.pop(0)
            changed = True
        s = out
    return s


def show(syl):
    return ' '.join('a%d^%d' % (i, e) for i, e in syl) if syl else '1'


def inv(syl):
    return [(i, -e) for i, e in reversed(syl)]


def recursion(syl):
    """If some extreme index occurs once with exponent +-1, return a text form of the recursion."""
    if not syl:
        return None
    idx = [i for i, _ in syl]
    lo, hi = min(idx), max(idx)
    res = []
    for tgt in (hi, lo):
        pos = [k for k, (i, _) in enumerate(syl) if i == tgt]
        if len(pos) == 1 and abs(syl[pos[0]][1]) == 1:
            k = pos[0]
            rot = syl[k + 1:] + syl[:k]          # S = a_tgt^e * rot (cyclically)  =>  a_tgt^e = rot^-1
            e = syl[k][1]
            rhs = inv(rot) if e == 1 else rot
            sh = lo
            res.append('a%d = %s' % (tgt - sh, show([(i - sh, f) for i, f in rhs])))
    return res or None


def main():
    W, c = sys.argv[1], sys.argv[2]
    ms = [int(a) for a in sys.argv[3:]] or [None]
    t, g, syl = rewrite(W, c)
    print('W c = %s%s, t = %s, a_i = %s^i %s %s^-i' % (W, c, t, t, g, t))
    print('raw relator   :', show(cyc_reduce(syl)))
    for m in ms:
        r = cyc_reduce(syl, m)
        print('mod m = %s    :' % m, show(r), '| recursion:', recursion(r))


if __name__ == '__main__':
    main()
