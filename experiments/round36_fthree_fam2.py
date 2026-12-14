#!/usr/bin/env python3
"""Round 36, track fthree: the second recurring relator family (the shape of F3's resistant cases 10-23).

W2_k = x^k y x^-1 y^-3 x y x^-k y^2 is met in F3 (k = 3, cases 10-23 and re-entry cases f3re_0-18), V20b (k = 5,
Round 35 cases r35_other_306-319) and V22 (k = 6, r35_other_104-117).  The partners met on it are, as functions of k,
  T+- = x^{k+1} y^{+-1} x^-k y^{+-1},  P(m,e) = x^k y^e x^-1 y^m x^-k y^e,
  Q = x^k y x^-1 y^-1 x^-1 y^3 x y^-1 x^-k y^-1,  Q' = x^k y^-1 x^-1 y x^-1 y^-3 x y x^-k y.
This script writes, for k = 1..KMAX, every pair shape that occurs in the case lists (33 pairs) plus two control pairs,
as a case file for round36_fthree_coversep.py, and the list of relators for round33_bridge4_lowindex.cpp.
Usage: python3 round36_fthree_fam2.py KMAX CASES.g W.txt
"""
import sys


def X(n): return ('x' * n) if n >= 0 else ('X' * (-n))
def Yp(n): return ('y' * n) if n >= 0 else ('Y' * (-n))
def W2(k): return X(k) + 'y' + 'X' + 'YYY' + 'x' + 'y' + X(-k) + 'yy'
def T(k, e): return X(k + 1) + Yp(e) + X(-k) + Yp(e)
def P(k, m, e): return X(k) + Yp(e) + 'X' + Yp(m) + X(-k) + Yp(e)
def Q(k): return X(k) + 'y' + 'X' + 'Y' + 'X' + 'yyy' + 'x' + 'Y' + X(-k) + 'Y'
def Qp(k): return X(k) + 'Y' + 'X' + 'y' + 'X' + 'YYY' + 'x' + 'y' + X(-k) + 'y'


assert W2(3) == 'xxxyXYYYxyXXXyy' and Q(3) == 'xxxyXYXyyyxYXXXY' and Qp(3) == 'xxxYXyXYYYxyXXXy'
assert P(3, 2, 1) == 'xxxyXyyXXXy' and P(3, -2, -1) == 'xxxYXYYXXXY' and W2(6) == 'xxxxxxyXYYYxyXXXXXXyy'
names = {'Tp': lambda k: T(k, 1), 'Tm': lambda k: T(k, -1), 'Q': Q, 'Qp': Qp}
for m, e in [(2, 1), (-5, 1), (-8, 1), (5, 1), (-2, -1), (5, -1), (8, -1), (-5, -1), (-3, 1), (3, -1)]:
    names['P%d%s' % (m, 'p' if e > 0 else 'm')] = (lambda m, e: (lambda k: P(k, m, e)))(m, e)
pairs = [('Tm', 'Tp'), ('Tp', 'P2p'), ('Tm', 'P2p'), ('Tp', 'P-5p'), ('Tm', 'P-5p'), ('Tp', 'Q'), ('P-2m', 'P2p'),
         ('P2p', 'P-5p'), ('P2p', 'Q'), ('P-2m', 'Q'), ('P5m', 'P-5p'), ('P-5p', 'Q'), ('P5m', 'Q'), ('Qp', 'Q'),
         ('Tp', 'P-8p'), ('Tm', 'P-8p'), ('Tp', 'P5p'), ('Tm', 'P5p'), ('P2p', 'P-8p'), ('P-2m', 'P-8p'), ('P2p', 'P5p'),
         ('P-2m', 'P5p'), ('P-5p', 'P-8p'), ('P5m', 'P-8p'), ('P-5p', 'P5p'), ('P5m', 'P5p'), ('Q', 'P-8p'),
         ('Qp', 'P-8p'), ('Q', 'P5p'), ('Qp', 'P5p'), ('P8m', 'P-8p'), ('P-8p', 'P5p'), ('P-5m', 'P5p'),
         ('P-3p', 'P2p'), ('P3m', 'P2p')]   # last two: controls (P(-3,+) ~ T+^-1 in G_W)
K = int(sys.argv[1])
cases = [('k%d_%s_%s' % (k, a, b), W2(k), names[a](k), names[b](k)) for k in range(1, K + 1) for a, b in pairs]
with open(sys.argv[2], 'w') as f:
    f.write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % c for c in cases) + '\n];;\n')
open(sys.argv[3], 'w').write('\n'.join(W2(k) for k in range(1, K + 1)) + '\n')
print('cases', len(cases))
