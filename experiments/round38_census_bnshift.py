#!/usr/bin/env python3
"""Round 38, track census: the first bridge B_n under the n-shift map sigma_n of round38_census_eshift2.py.
Checks for n = 9..12 that both relators of B_n are frozen classes of the exact open closure of E(n) and that
sigma_n maps them literally to the relators of B_{n+1}.  Usage: python3 -B round38_census_bnshift.py DIR
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import round38_census_eshift2 as E
from round37_census_eshift import autcanon
E.MODE = 'x'
d = sys.argv[1]  # directory with the round-37 en{n}_open.cls files
def bn(n):
    r1 = 'x' * (n - 1) + 'y' + 'X' * (n - 2) + 'yyy' + 'x' + 'yyy' + 'x' + 'Y' + 'X' + 'YYY'
    r2 = 'x' * n + 'yy' + 'X' * (n - 2) + 'yyy' + 'x' + 'yyy' + 'x' + 'Y' + 'X' + 'YY'
    return r1, r2
for n in range(9, 13):
    can = {}
    for ln in open('%s/en%d_open.cls' % (d, n)):
        p = ln.split()
        can[autcanon(p[0])] = (p[0], p[1], p[2])
    r1, r2 = bn(n)
    out = []
    for r in (r1, r2):
        c = autcanon(r)
        out.append(can.get(c))
    s = (E.sigma(r1, n)[0] == bn(n + 1)[0], E.sigma(r2, n)[0] == bn(n + 1)[1])
    print('n=%d: B_n relators frozen classes of E(n): %s; sigma_n(B_n) = B_{n+1} literally: %s' % (n, out, s))
