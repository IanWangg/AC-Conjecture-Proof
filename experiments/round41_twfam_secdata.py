#!/usr/bin/env python3
"""Round 41 twfam: data for the start coincidence t = XYYYXyy (P = P2 = 5).
Writes results/round41_twfam_t1data.txt with the words T, t, c (= c_5), d (= phi^{-1}(c_5)), the sections a, b
(a = x mod N1, a in N2; b = y mod N1, b in N2; from round40_twcase_witness.split) and the Round 40 witness w.
usage: python3 experiments/round41_twfam_secdata.py"""
import sys
import os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location('wit', os.path.join(HERE, 'round40_twcase_witness.py'))
wit = importlib.util.module_from_spec(spec)
sys.argv = ['x']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(wit)
from round36_peak_wh import red, cred, inv, apply, ab
from round38_twinf_partners import c1, fullkey, KEY
m1x, m2x = wit.split('x'); m1y, m2y = wit.split('y')
a, b = m2x, m2y
print('len a, b', len(a), len(b))
phi_inv = ('y', 'xYY'); phi = ('yxx', 'x')
d = cred(apply(phi_inv, c1))
# sanity: a in N2 means phi(a) trivial in G_5? check a mod N1 == x : a x^-1 in N1 -> key-free check via abelian + perm reps later
print('c', len(c1), 'd', len(d))
open(os.path.join(REPO, 'results', 'round41_twfam_t1data.txt'), 'w').write('\n'.join(['T xxxxxyy', 't XYYYXyy', 'c ' + c1, 'd ' + d, 'a ' + a, 'b ' + b, 'w ' + wit.w]) + '\n')
print('w', len(wit.w))
