#!/usr/bin/env python3
"""Round 35 (levels): decide cyclicity of <x, y | u, R^m> for root coordinates (output of round35_levels_rootscan.py).

For a line  tower u v j,k n eps R_e  the kernel K_m of <x,y | u, R^m> -> Z is the chain amalgam of
V'_m = <e_0, e_1 | e_1^{n eps} e_0 e_1^{-n eps} e_0^-n, R_e^m> along e_1 ~ e_0 (Theorem 2.1).  Procedure:
 1. Felsch on V'_m (trivial subgroup, cap C).  If finite: orders of e_0, e_1 (index of <e_i>).
 2. Descent (Theorem 2.1): N = gcd(ord e_0, ord e_1); V <- V / <<e_0^N, e_1^N>> until ord e_0 = ord e_1 = N.
    K_m = 1 (G_m cyclic) iff the limit is trivial.
 3. Independent confirmation when the limit is trivial: with a = y in the normalized letters, a = e_0^n has finite
    order d | ord(e_0); Felsch on <x, y | alpha(u), alpha(R)^m, y^d> over <x> must give index 1.
Usage: python3 -B round35_levels_rootdecide.py FELSCH ROOTSCAN_OUT TOWERS m1,m2,... CAP OUT [maxlines]
"""
import sys, subprocess, re
from math import gcd
from itertools import product
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from round35_levels_widthscan import normalize, subst, ev

FEL = None


def felsch(rels, sub, cap):
    out = subprocess.run([FEL, str(cap), ','.join(rels), ','.join(sub)], capture_output=True, text=True).stdout
    m = re.search(r'INDEX (\d+)', out)
    return int(m.group(1)) if m else None


def pw(c, k):
    C = {'x': 'X', 'y': 'Y'}[c]
    return c * k if k >= 0 else C * (-k)


def decide(n, eps, Re, m, cap):
    vrel = pw('y', n * eps) + 'x' + pw('y', -n * eps) + pw('x', -n)
    rels = [vrel, Re * m]
    order = felsch(rels, [], cap)
    if order is None:
        return ('UNDECIDED', None)
    hist = [order]
    extra = []
    while True:
        o = felsch(rels + extra, [], cap)
        if o is None:
            return ('UNDECIDED-descent', hist)
        if o == 1:
            return ('TRIVIAL', hist)
        i0 = felsch(rels + extra, ['x'], cap); i1 = felsch(rels + extra, ['y'], cap)
        n0, n1 = o // i0, o // i1
        hist.append((o, n0, n1))
        if n0 == n1:
            return ('NONTRIVIAL', hist)
        N = gcd(n0, n1)
        extra = [pw('x', N), pw('y', N)]


def main():
    global FEL
    FEL = sys.argv[1]
    lines = [l.split() for l in open(sys.argv[2]) if l.strip()]
    towers = dict(l.split() for l in open(sys.argv[3]) if l.strip())
    ms = [int(t) for t in sys.argv[4].split(',')]
    cap = int(sys.argv[5])
    out = open(sys.argv[6], 'w')
    maxl = int(sys.argv[7]) if len(sys.argv) > 7 else len(lines)
    for name, u, v, jk, n, eps, Re in lines[:maxl]:
        n, eps = int(n), int(eps)
        j, k = map(int, jk.split(','))
        base = normalize(u)
        tw = (pw('y', j) + 'x' + pw('y', k), 'y')
        img = (subst(base[0], tw), subst(base[1], tw))
        uu, RR = subst(u, img), subst(towers[name], img)
        for m in ms:
            res, hist = decide(n, eps, Re, m, cap)
            conf = ''
            if res == 'TRIVIAL':
                o = hist[0]
                i0 = felsch([pw('y', n * eps) + 'x' + pw('y', -n * eps) + pw('x', -n), Re * m], ['x'], cap)
                ordx = o // i0
                d = ordx // gcd(ordx, abs(n))
                idx = felsch([uu, RR * m, 'y' * d], ['x'], 10 * cap)
                conf = 'confirm[<x,y|u,R^m,y^%d>:<x>]=%s' % (d, idx)
            line = '%s m=%d %s n=%d eps=%d Re=%s u=%s v=%s alpha=(%s,%s) %s %s' % (
                name, m, res, n, eps, Re, u, v, img[0], img[1], hist, conf)
            print(line, flush=True)
            out.write(line + '\n')
    out.close()


if __name__ == '__main__':
    main()
