#!/usr/bin/env python3
"""Round 44 twfam: Alexander polynomials of the three known members of W_t (R40 witness, R41 344- and 504-words) and
divisibility Delta_w | Delta_g against the J_g table |g| <= 7 (results/round44_twfam_jg7.txt).
If T ~ t in G_w via g then G_w is a quotient of J_g with the same H_1 = Z, so Delta_w | Delta_g.
Usage: python3 experiments/round44_twfam_members.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys, re
sys.argv = ['x', '1', '/dev/null']
import importlib.util
spec = importlib.util.spec_from_file_location('jg7', os.path.join(HERE, 'round44_twfam_jg7.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import sympy as sp
sys.path.insert(0, HERE)
from round36_peak_wh import cred
s = sp.symbols('s')
R = os.path.join(HERE, '..', 'results') + os.sep
lines = [l.strip() for l in open(R + 'round41_twfam_short.txt') if l.strip() and not l.startswith('#')]
wit = [l for l in open(R + 'round40_twcase_witness.txt') if l.startswith('w = ')][0].split()[2]
mem = [('member344', lines[0]), ('member504', lines[1]), ('witness658', wit)]
Dw = {}
print('# python3 experiments/round44_twfam_members.py')
for name, w in mem:
    cf = m.alex_coeffs(cred(w))
    Dw[name] = sp.Poly(list(reversed(cf)), s)
    print(name, '|w| =', len(cred(w)), 'Brown fibred =', m.brown(cred(w)), 'deg =', Dw[name].degree(),
          'monic =', abs(cf[0]) == 1 and abs(cf[-1]) == 1, 'Delta(1) =', sum(cf),
          'irreducible =', len(sp.factor_list(Dw[name].as_expr())[1]) == 1 and sp.factor_list(Dw[name].as_expr())[1][0][1] == 1)
cnt = {name: 0 for name, _ in mem}
ncl = 0
maxdeg = 0
for line in open(R + 'round44_twfam_jg7.txt'):
    if not line.startswith('g='):
        continue
    ncl += 1
    u = re.search(r'u_g=([xXyY]+)', line).group(1)
    Dg = sp.Poly(list(reversed(m.alex_coeffs(u))), s)
    maxdeg = max(maxdeg, Dg.degree())
    for name in Dw:
        if Dg.degree() >= Dw[name].degree() and sp.rem(Dg, Dw[name]).is_zero:
            cnt[name] += 1
print('classes', ncl, 'max deg Delta_g', maxdeg)
for name, w in mem:
    print(name, 'deg Delta_w', Dw[name].degree(), 'classes g (|g| <= 7) with Delta_w | Delta_g:', cnt[name])
