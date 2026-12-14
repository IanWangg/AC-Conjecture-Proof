#!/usr/bin/env python3
"""Round 36, track torus: independent check that every reflection class R_U listed in the E lines of a signature
file lies in the local group D.  D is generated (as a subgroup of GL2(Z)) by the matrices given with --ref
(a,b,c,d = [[a,b],[c,d]], ';'-separated); the script closes them under multiplication and checks |D| = 12.
Usage: python3 round36_torus_dcheck.py REF SIG [SIG ...]"""
import sys
from collections import Counter

def mul(A, B):
    return (A[0]*B[0] + A[1]*B[2], A[0]*B[1] + A[1]*B[3], A[2]*B[0] + A[3]*B[2], A[2]*B[1] + A[3]*B[3])

gens = [tuple(int(t) for t in g.split(',')) for g in sys.argv[1].split(';')]
D = {(1, 0, 0, 1)}
frontier = list(D)
while frontier:
    new = []
    for A in frontier:
        for g in gens:
            C = mul(A, g)
            if C not in D:
                D.add(C); new.append(C)
    frontier = new
print(f"|D| = {len(D)}")
for fn in sys.argv[2:]:
    c, bad = Counter(), 0
    for ln in open(fn):
        if ln.startswith('E '):
            p = ln.split()
            M = tuple(int(t) for t in p[3].split(','))
            c[(p[2], p[3])] += 1
            if M not in D:
                bad += 1
                print('OUTSIDE D:', ln.strip())
    print(f"{fn}: E lines {sum(c.values())}, distinct (torus word, R) {len(c)}, outside D {bad}: " +
          ', '.join(f"{k[0]} {k[1]} x{v}" for k, v in sorted(c.items(), key=lambda kv: -kv[1])))
