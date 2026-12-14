#!/usr/bin/env python3
"""Round 35, track family: family files for the two source families of E(n) = (x^n y x^{1-n} y, W), W = xyXYYYXYYYXyxyyy,
in the canonical frame, for experiments/round28_finiteness_gsol.py (T(2,.) junctions, R28 Theorem A) and
experiments/round30_family_tmsol.py (T(m>=3,.) junctions with cusp lifting, R29 Theorem A_m).

  f0 = T(2,2n-1) family of x^n y x^{1-n} y = phiZ(n-1)(x^{2n-1} y^2), phiZ(b): x -> x, y -> x^-b y; frame (1,-(n-1),0,1);
       rep = phiZ(n-1)^-1 (W)  (y -> x^{n-1} y).
  f1 = T(2,5) family of W: theta' = theta o iota, theta: x -> xyyy, y -> YYYXYYYXY (Lean Round34.E562Family.thetaW:
       theta(x^5 y^2) = k W^-1 k^-1), so theta'(x^5 y^2) ~ W; frame mu(theta') = (-1,2,-3,7);
       rep = theta'^-1 (x^n y x^{1-n} y), theta^-1: x -> xxxyxxyxxy, y -> YXX.
Every rep is checked: frame(x^P y^2) is conjugate to the source relator (cyclic words), and the image of the other
relator under frame^-1 is rep.
Usage: python3 -B experiments/round35_family_efam.py N1 N2 > efam.fam
"""
import sys


def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(c.swapcase() for c in reversed(w))


def subst(w, m):
    return red(''.join(m[c] if c.islower() else inv(m[c.lower()]) for c in w))


def cyc(w):
    w = red(w)
    while len(w) >= 2 and w[0] == w[-1].swapcase():
        w = w[1:-1]
    return w


def conj_cyc(u, v):
    u, v = cyc(u), cyc(v)
    return len(u) == len(v) and u in v + v


W = 'xyXYYYXYYYXyxyyy'


def relE(n):
    return 'x' * n + 'y' + 'X' * (n - 1) + 'y'


def families(n):
    b = n - 1
    phi = {'x': 'x', 'y': 'X' * b + 'y'}
    phii = {'x': 'x', 'y': 'x' * b + 'y'}
    assert conj_cyc(subst('x' * (2 * n - 1) + 'yy', phi), relE(n))
    rep0 = cyc(subst(W, phii))
    assert conj_cyc(subst(rep0, phi), W)
    th = {'x': 'xyyy', 'y': 'YYYXYYYXY'}
    thi = {'x': 'xxxyxxyxxy', 'y': 'YXX'}
    thp = {'x': inv(th['x']), 'y': inv(th['y'])}          # theta o iota
    thpi = {'x': thi['x'].swapcase(), 'y': thi['y'].swapcase()}  # iota o theta^-1 (letterwise inversion)
    assert subst(subst('x', thpi), thp) == 'x' and subst(subst('y', thpi), thp) == 'y'
    assert conj_cyc(subst('xxxxxyy', thp), W)
    rep1 = cyc(subst(relE(n), thpi))
    assert conj_cyc(subst(rep1, thp), relE(n))
    return [('E%d_f0_T2_%d' % (n, 2 * n - 1), 2 * n - 1, 2, rep0, '1,%d,0,1' % (-b)),
            ('E%d_f1_T2_5' % n, 5, 2, rep1, '-1,2,-3,7')]


if __name__ == '__main__':
    n1, n2 = int(sys.argv[1]), int(sys.argv[2])
    for n in range(n1, n2 + 1):
        for (name, P, Q, rep, fr) in families(n):
            print('FAMILY %s %d %d %s %s' % (name, P, Q, rep, fr))
