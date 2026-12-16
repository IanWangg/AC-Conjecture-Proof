#!/usr/bin/env python3
"""Round 52 twfam: independent membership check (second implementation, not using round38 fullkey).
u is conjugate to c^{+-1} modulo <<x^P y^2>>  iff  for some e = +-1:  det(ab u, (P,2)) = e det(ab c, (P,2))  and  the image of u in
Gbar_P = <x,y | x^P, y^2> = Z/P * Z/2 is conjugate to the image of c^e (complete invariant: the centre of the torus-knot group
G_P = <x,y | x^P y^2> is <x^P>, and det(ab x^{Pk}, (P,2)) = 2Pk detects the central part).  Conjugacy in Gbar_P: cyclic exponent
necklace (g7.py).
Frames: psi2 = (x -> yxxx, y -> x) for t2 = XYYYYXyyy, alpha = (x -> xy, y -> YYX) for t2' = XXYXXYXXYXXYXXYXyXY.
usage: python3 experiments/round52_twfam_check_keys.py WORDFILE [WORDFILE ...]   (last token of the first non-comment line)"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round52_twfam_g7 import mul, inv as ginv, cyc, necklace
C5 = 'YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx'
IV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def red(w):
    s = []
    for ch in w:
        if s and s[-1] == IV[ch]: s.pop()
        else: s.append(ch)
    return ''.join(s)
def winv(w): return ''.join(IV[ch] for ch in reversed(w))
def app(m, w):
    img = {'x': m[0], 'y': m[1], 'X': winv(m[0]), 'Y': winv(m[1])}
    return red(''.join(img[ch] for ch in w))
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))
def det(u, v): return u[0] * v[1] - u[1] * v[0]
def cls(w, P):
    im = {'x': (1,), 'X': (P - 1,), 'y': (0, 0), 'Y': (0, 0)}
    g = (0,)
    for ch in w: g = mul(g, im[ch], P)
    e, a = cyc(g, P)
    return (necklace(e), a if not e else None)
def member(u, c, P):
    out = []
    for e, cc in ((1, c), (-1, winv(c))):
        out.append(det(ab(u), (P, 2)) == e * det(ab(c), (P, 2)) and cls(u, P) == cls(cc, P))
    return any(out)
theta0 = ('x', 'yxxx'); r0, s0 = 'xxxxyXXXy', 'xyXYYYXYYYXyxyyy'
C7 = app(theta0, s0)
phi, psi2, alpha = ('yxx', 'x'), ('yxxx', 'x'), ('xy', 'YYX')
# sanity: c5 = theta1(r0), theta0(r0) ~ x^7 y^2, controls
theta1 = ('XXYXXXYXXXY', 'yxxx')
def cr(w):
    w = red(w)
    while len(w) > 1 and w[0] == IV[w[-1]]: w = w[1:-1]
    return w
assert cr(app(theta1, r0)) in C5 + C5 and len(cr(app(theta1, r0))) == len(C5), 'c5 ~ theta1(r0)'
print('# controls: c5 in C5', member(C5, C5, 5), '| T in C5', member('xxxxxyy', C5, 5), '| c5^-1 x^5y^2 in C5', member(red(winv(C5) + 'xxxxxyy'), C5, 5),
      '| x c5 X in C5', member(red('x' + C5 + 'X'), C5, 5), '| len c7', len(C7))
for f in sys.argv[1:]:
    w = None
    for ln in open(f):
        if ln.strip() and not ln.startswith('#'):
            w = ln.split()[-1]; break
    w = red(w)
    print(f'{f.split("/")[-1]}: |w| = {len(w)}, ab = {ab(w)}, w in C5: {member(w, C5, 5)}, phi(w) in C5: {member(app(phi, w), C5, 5)}, '
          f'psi2(w) in C7: {member(app(psi2, w), C7, 7)}, alpha(w) in C7: {member(app(alpha, w), C7, 7)}')
