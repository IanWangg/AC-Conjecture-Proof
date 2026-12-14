#!/usr/bin/env python3
"""Round 37, track census: is the first bridge B_n = (x^(n-1) y x^(2-n) y^3 x y^3 x y^-1 x^-1 y^-3, x^n y^2 x^(2-n) y^3 x y^3 x y^-1 x^-1 y^-2)
met by the exact open closure?  Compares Aut(F2)-canonical forms (round37_census_eshift.autcanon) of both B_n relators
with every frozen class dumped by experiments/round37_census_open.cpp --dumpclasses (columns: word, WL, first depth, nodes).
usage: python3 -B experiments/round37_census_bnopen.py N CLASSFILE"""
import sys
sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
from round37_census_eshift import autcanon
n = int(sys.argv[1]); cls = sys.argv[2]
r1 = 'x'*(n-1) + 'y' + 'X'*(n-2) + 'yyyxyyyxYXYYY'
r2 = 'x'*n + 'yy' + 'X'*(n-2) + 'yyyxyyyxYXYY'
targets = {autcanon(r1): 'B1', autcanon(r2): 'B2'}
hits = []
for line in open(cls):
    w = line.split()[0]
    if len(w) not in (len(r1), len(r2)):
        continue
    c = autcanon(w)
    if c in targets:
        hits.append((targets[c], line.strip()))
print(f'E({n}): B_n relator classes {len(r1)},{len(r2)}; hits in open-closure frozen classes: {hits}')
