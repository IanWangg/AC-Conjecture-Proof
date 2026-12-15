#!/usr/bin/env python3
"""Round 44 twfam: statistics of the J_g table for |g| <= 7 (research/round-44-twfam.md section 1).

Input: the Python table of round44_twfam_jg7.py (results/round44_twfam_jg7.txt) and, optionally, the independent GAP check
(results/round44_twfam_jgcheck7.txt, produced by experiments/round43_twfam_jgcheck.g on results/round44_twfam_jg7_ug.g).
1. Compares the two tables line by line on (u_g, fibred, deg, monic, verdict).
2. J_1 = <x, y | x^7 y^3> (the class g = 1, u_1 ~ x^-7 y^-3).  J_g maps onto J_1 (identity on x, y) iff u_g = 1 in J_1.
   Since f(u_g) = 0 for f = 3 e_x - 7 e_y (f(x^7 y^3) = 0, f(x^7) = 21) and J_1 / <x^7> = Z/7 * Z/3, this holds iff the
   image of u_g in Z/7 * Z/3 (x -> a, y -> b^-1) is trivial.  If J_g maps onto J_1 then Phi_21 = Delta_{J_1} divides
   Delta_g.  The script tabulates verdict x (Phi_21 | Delta_g) x (u_g = 1 in J_1) and lists the inconsistent classes
   (u_g = 1 in J_1 but Phi_21 does not divide Delta_g: impossible by the proved direction) and the converse failures.
Usage: python3 round44_twfam_j1stats.py results/round44_twfam_jg7.txt [results/round44_twfam_jgcheck7.txt]"""
import sys
import re
from collections import Counter

PHI21 = 's**12-s**11+s**9-s**8+s**6-s**4+s**3-s+1'


def j1_trivial(u):
    st = []
    for c in u:
        g = 'a' if c in 'xX' else 'b'
        e = {'x': 1, 'X': -1, 'y': -1, 'Y': 1}[c]
        n = 7 if g == 'a' else 3
        if st and st[-1][0] == g:
            e2 = (st[-1][1] + e) % n
            st.pop()
            if e2:
                st.append((g, e2))
        else:
            st.append((g, e % n))
    return len(st) == 0


rows = []
for line in open(sys.argv[1]):
    if not line.startswith('g='):
        continue
    m = re.search(r'\|g\|=(\d+) .*u_g=([xXyY]+) fibred=(\d) monic=(\d) deg=(\d+) .* (CLOSED|fibred-open|not-fibred) '
                  r'Delta=(\S+)', line)
    lg, u, fib, mon, deg, v, D = (int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5)),
                                  m.group(6), m.group(7))
    rows.append(dict(lg=lg, u=u, fib=fib, mon=mon, deg=deg, v=v, phi=('(' + PHI21 + ')') in D, j1=j1_trivial(u)))
print(f'# python3 experiments/round44_twfam_j1stats.py {" ".join(sys.argv[1:])}')
print(f'{len(rows)} classes read')
if len(sys.argv) > 2:
    gap = []
    for line in open(sys.argv[2]):
        if line.startswith('CHK '):
            p = line.split()
            gap.append((p[1], int(p[2].split('=')[1]), int(p[3].split('=')[1]), int(p[4].split('=')[1]), p[6]))
    py = [(r['u'], r['fib'], r['deg'], r['mon'], r['v']) for r in rows]
    diff = [(a, b) for a, b in zip(py, gap) if a != b]
    print(f'GAP check: {len(gap)} lines; differences from the Python table on (u_g, fibred, deg, monic, verdict): '
          f'{len(diff) + abs(len(py) - len(gap))}')
c = Counter((r['v'], r['phi'], r['j1']) for r in rows)
for k in sorted(c):
    print('verdict=%-12s Phi21|Delta=%d  u_g=1 in J1=%d  classes %d' % (k[0], k[1], k[2], c[k]))
print('inconsistent (u_g = 1 in J1 but Phi21 does not divide Delta_g):', sum(1 for r in rows if r['j1'] and not r['phi']))
print('Phi21 | Delta_g but u_g != 1 in J1:', sum(1 for r in rows if r['phi'] and not r['j1']))
for L in range(8):
    sub = [r for r in rows if r['lg'] <= L]
    if not sub:
        continue
    fo = [r for r in sub if r['v'] == 'fibred-open']
    print(f'|g| <= {L}: fibred-open {len(fo)}, of which J1-type (Phi21 | Delta_g) {sum(1 for r in fo if r["phi"])}; '
          f'not-fibred {sum(1 for r in sub if r["v"] == "not-fibred")}, of which J1-type '
          f'{sum(1 for r in sub if r["v"] == "not-fibred" and r["phi"])}')
# 3. Cyclotomic proper factors (Phi_n with n not a prime power, so Phi_n(1) = 1) among the fibred-open classes.
import sympy as sp
s = sp.symbols('s')
CYC = {str(sp.Poly(sp.cyclotomic_poly(n, s), s).as_expr()).replace(' ', ''): n for n in range(2, 400)}
tot = Counter()
withc = 0
nfo = 0
for line in open(sys.argv[1]):
    if not line.startswith('g=') or 'fibred-open' not in line:
        continue
    nfo += 1
    pf = line.split('proper_factors=')[1].split()[0].split(',')
    ns = {CYC[k] for k in (str(sp.Poly(sp.sympify(f), s).as_expr()).replace(' ', '') for f in pf) if k in CYC}
    withc += bool(ns)
    for n in ns:
        tot[n] += 1
print(f'fibred-open classes {nfo}: with a cyclotomic proper factor {withc}, without {nfo - withc}')
print('cyclotomic proper factors Phi_n (n: number of classes):', sorted(tot.items()))
