#!/usr/bin/env python3
"""Round 41 twfam: independent membership check for W_t: |w|, ab(w), w in C_P (Lemma K key of round38_twinf_partners) and
phi(w) in C_P2, and the Whitehead-minimal length.  usage: python3 experiments/round41_twfam_checkW.py FILE P phi_x,phi_y P2
(e.g. python3 experiments/round41_twfam_checkW.py results/round41_twfam_short.txt 5 yxx,x 5 for t = XYYYXyy)"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab, wmin
from round38_twinf_partners import c0, c1, fullkey, KEY
ws = [l.split()[0] for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
w = ws[int(sys.argv[5]) if len(sys.argv) > 5 else 0]   # optional 5th argument: index of the word (comment lines skipped)
P = int(sys.argv[2]); phi = tuple(sys.argv[3].split(',')); P2 = int(sys.argv[4])
print('|w| =', len(w), 'ab', ab(w))
print('w in C_P:', fullkey(P, cred(w)) == KEY[P])
print('phi(w) in C_P2:', fullkey(P2, cred(apply(phi, w))) == KEY[P2])
m = wmin(w)
print('Whitehead-minimal length:', len(m[0]))
