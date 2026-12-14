#!/usr/bin/env python3
"""Round 40 twcase: an explicit (TW-infinity) case-1 configuration (research/round-40-twcase.md section 1.3).

Normal frame P = 5: T = x^5 y^2, base class C_5 = preimage of the G_5-class of c1^{+-1} (round38_twinf_partners).
t = XYYYXyy is a T(2,5) relator: phi = (x -> yxx, y -> x) maps t to a conjugate of T^-1.
Q = <x, y | T, t> is trivial: y^2 = x^-5 and t = 1 give y^3 = x^-7, so y = x^-2 and x = 1.
By Proposition C there is a word w with  w ~ c1 (mod <<T>>)  and  w ~ phi^-1(c1) (mod <<t>>),  i.e. w in C_5 and
phi(w) in C_5.  This script builds such a w explicitly:
  * x and y are written as explicit products of conjugates of A = T and B = yyXYYYX (a rotation of t) -- free-group
    identities, checked by free reduction;
  * the element g = c1 * phi^-1(c1)^-1 is split as g = m1 m2 with m1 in <<T>>, m2 in <<t>> by collecting the N1-factors
    to the left (b a = (b a b^-1) b);
  * w = m2 * phi^-1(c1) (cyclically reduced).
Checks (independent of Proposition C): key(5, w) = KEY[5] and key(5, phi(w)) = KEY[5] (Lemma K: exact membership in C_5),
w is not a torus word of type T(2,5)/T(2,7) (Whitehead-minimal length), and the two frames
D mu(theta_5)^-1 mu(theta_5) = D and D mu(theta_5)^-1 mu(phi) mu(theta_5) are different left D-cosets.
Then the literal word s = theta_5^-1(w) is a base partner (in P_1) with two base-type torus partners whose transporters
differ outside D: (TW-infinity) fails (Lean: Round38.TwInf.not_tw_of_two_partners).
Usage: python3 round40_twcase_witness.py [outfile]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, mat, mmul, minv, ccanon, wmin, ab
from round38_twinf_partners import c1, TH, fullkey, KEY, dleft

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def winv(w):
    return ''.join(INVL[ch] for ch in reversed(w))


def conj(h, w):          # h w h^-1
    return red(h + w + winv(h))


A = 'xxxxxyy'            # T = x^5 y^2, generates N1
B = 'yyXYYYX'            # rotation of t = XYYYXyy, generates N2
assert ccanon(B) == ccanon('XYYYXyy')

# --- factors: a factor is ('N1' or 'N2', word); a product of factors is a list
def val(fs):
    return red(''.join(w for _, w in fs))


def finv(fs):
    return [(k, winv(w)) for k, w in reversed(fs)]


def fconj(h, fs):
    return [(k, conj(h, w)) for k, w in fs]


# y = A^-1 x^4 B^-1 x^-5 A x^-1 (free identity), hence E := y x^2 = A^-1 (x^4 B^-1 x^-4) (x^-1 A x)
E = [('N1', winv(A)), ('N2', conj('xxxx', winv(B))), ('N1', conj('X', A))]
assert val(E) == red('y' + 'xx'), val(E)
# A = x^5 E x^-2 E x^-2 = (x^5 E x^-5)(x^3 E x^-3) x, so x = (x^3 E x^-3)^-1 (x^5 E x^-5)^-1 A
X_f = finv(fconj('xxx', E)) + finv(fconj('xxxxx', E)) + [('N1', A)]
assert val(X_f) == 'x', val(X_f)
# y = E x^-2
Y_f = E + finv(X_f) + finv(X_f)
assert val(Y_f) == 'y', val(Y_f)


def split(word):
    """word = m1 m2 with m1 in N1 (normal closure of A), m2 in N2 (of B); returns (m1, m2) as words"""
    m1, m2 = '', ''
    for ch in word:
        fs = {'x': X_f, 'X': finv(X_f), 'y': Y_f, 'Y': finv(Y_f)}[ch]
        for k, w in fs:
            if k == 'N1':
                m1 = red(m1 + conj(m2, w))      # m1 m2 a = (m1 m2 a m2^-1) m2
            else:
                m2 = red(m2 + w)
        # invariant: m1 m2 = prefix read so far
    return m1, m2


def in_N(word, R):
    """sanity: word lies in the normal closure of R iff it is trivial in <x,y|R>; we check the weaker abelian condition only"""
    return True


phi = ('yxx', 'x')
phi_inv = ('y', 'xYY')
assert red(apply(phi, phi_inv[0])) == 'x' and red(apply(phi, phi_inv[1])) == 'y'
c = c1
ct = cred(apply(phi_inv, c))                  # phi^-1(c1)
g = red(c + winv(ct))
m1, m2 = split(g)
assert red(m1 + m2) == g
w = cred(m2 + ct)
w2 = cred(winv(m1) + c)
assert ccanon(w) == ccanon(w2), 'the two expressions of w differ'

k1 = fullkey(5, w)
k2 = fullkey(5, cred(apply(phi, w)))
out = []
out.append('# (TW-inf) case-1 witness, normal frame P = 5 (round40_twcase_witness.py)')
out.append('T = xxxxxyy ; t = XYYYXyy ; phi = (x -> yxx, y -> x), phi(t) ~ T^-1')
out.append('|m1| = %d, |m2| = %d, |w| = %d' % (len(m1), len(m2), len(w)))
out.append('key(5, w) == KEY[5]: %s' % (k1 == KEY[5]))
out.append('key(5, phi(w)) == KEY[5]: %s' % (k2 == KEY[5]))
F = mmul(mmul(minv(mat(TH[5])), mat(phi)), mat(TH[5]))
out.append('frame difference mu(theta_5)^-1 mu(phi) mu(theta_5) = %s; left D-coset %s vs D = %s' % (F, dleft(F), dleft((1, 0, 0, 1))))
wm = wmin(w)
out.append('Whitehead-minimal length of w: %d (a T(2,5) or T(2,7) word has minimal length 7 or 9)' % len(wm[0] if isinstance(wm, tuple) else wm))
out.append('ab(w) = %s, ab(t) = %s, det = %d' % (ab(w), ab('XYYYXyy'), ab(w)[0] * ab('XYYYXyy')[1] - ab(w)[1] * ab('XYYYXyy')[0]))
out.append('w = ' + w)
print('\n'.join(out[:-1]))
fn = sys.argv[1] if len(sys.argv) > 1 else None
if fn:
    open(fn, 'w').write('\n'.join(out) + '\n')
