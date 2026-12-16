#!/usr/bin/env python3
"""Round 50 twfam (research/round-50-twfam.md section 4): explicit members of W_t of both homology types from Round 41's
sections (results/round41_twfam_t1data.txt: c = c_5, d = phi^-1(c_5), a, b in N2 with a = x, b = y mod N1).
c' = x a^-1, d' = y b^-1 lie in N1 with c' = x, d' = y mod N2, so
  type A: u_A = c(a,b) d(c',d')     (w = c mod N1, w = d mod N2),
  type B: u_B = c(a,b) d(c',d')^-1  (w = c mod N1, w = d^-1 mod N2).
Checks: |u|, ab(u), R41's independent key test (u in C_5 and phi(u) in C_5, phi = (yxx, x)), Whitehead-minimal length.
usage: python3 experiments/round50_twfam_typeB.py [OUTFILE]"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv, apply, ab, wmin
from round38_twinf_partners import fullkey, KEY
D = dict(l.split() for l in open(os.path.join(HERE, '..', 'results', 'round41_twfam_t1data.txt')) if l.strip())
c, d, a, b = D['c'], D['d'], D['a'], D['b']
cp, dp = red('x' + inv(a)), red('y' + inv(b))
uA = cred(red(apply((a, b), c) + apply((cp, dp), d)))
uB = cred(red(apply((a, b), c) + inv(apply((cp, dp), d))))
phi = ('yxx', 'x')
out = ['# Round 50 twfam: explicit members of W_t of type A and type B (python3 experiments/round50_twfam_typeB.py)',
       f'# |c| = {len(c)}, |d| = {len(d)}, |a| = {len(a)}, |b| = {len(b)}']
for name, u in (('A', uA), ('B', uB)):
    m = wmin(u)
    out.append(f'# type {name}: |u| = {len(u)}, ab(u) = {ab(u)}, u in C_5: {fullkey(5, u) == KEY[5]}, '
               f'phi(u) in C_5: {fullkey(5, cred(apply(phi, u))) == KEY[5]}, Whitehead-minimal length {len(m[0])}')
out.append('uA ' + uA)
out.append('uB ' + uB)
txt = '\n'.join(out) + '\n'
print('\n'.join(out[:4]))
if len(sys.argv) > 1:
    open(sys.argv[1], 'w').write(txt)
