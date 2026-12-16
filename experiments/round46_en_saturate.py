#!/usr/bin/env python3
"""Round 46, track en: one torus-saturation step (research/round-46-en.md, section 2.3).
Reads the signature of a closure run (C lines: class word and D-coset of the component frame; E lines: end state W|t in the
canonical frame of W), brings every end state by a signed letter permutation sigma to a fixed representative t* of its torus
word (frame F mu(sigma)^-1), groups the end states into undirected frozen balls of t* at cap C (experiments/round44_en_bball.cpp),
compares the D-cosets of all end states lying in one ball (a mismatch would be an element of S^ outside D: an elimination
candidate), and writes every ball word w as a seed line "t*,w F" (partner t*, frozen w) after the base seed lines.
usage: python3 -B round46_en_saturate.py SIG n C OUTSEEDS BASESEEDS BBALL"""
import sys, subprocess
from collections import Counter, defaultdict
sig, n, C, out, base, bball = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
def inv(s): return ''.join(INV[c] for c in reversed(s))
def canon(w):           # bball's canonical form: least rotation of w, w^-1 in ASCII order
    best = None
    for u in (w, inv(w)):
        for i in range(len(u)):
            r = u[i:] + u[:i]
            if best is None or r < best: best = r
    return best
PERMS = ['xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx']
def mu(p):   # columns = abelianised images of x, y
    ab = {'x': (1, 0), 'X': (-1, 0), 'y': (0, 1), 'Y': (0, -1)}
    cx, cy = ab[p[0]], ab[p[2]]
    return ((cx[0], cy[0]), (cx[1], cy[1]))
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def minv(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return ((A[1][1] * d, -A[0][1] * d), (-A[1][0] * d, A[0][0] * d))
REFC = "-2,1,-3,1;-2,1,-3,2;-1,0,-3,1;-1,0,0,-1;-1,1,-3,2;-1,1,0,1;1,-1,0,-1;1,-1,3,-2;1,0,0,1;1,0,3,-1;2,-1,3,-2;2,-1,3,-1"
D = [tuple(int(v) for v in s.split(',')) for s in REFC.split(';')]
D = [((a, b), (c, d)) for a, b, c, d in D]
def dcos(F): return min(mm(d, F) for d in D)
coset = {}
for l in open(sig):
    if l.startswith('C '):
        f = l.split(); c = f[f.index('coset') + 1].split(',')
        coset.setdefault(f[2], set()).add(((int(c[0]), int(c[1])), (int(c[2]), int(c[3]))))
ends = [l.split() for l in open(sig) if l.startswith('E ')]
reps = {}
todo = []
for e in ends:
    W, t = e[1].split('|')
    best = None
    for p in PERMS:
        tt = canon(t.translate(str.maketrans('xXyY', p)))
        if best is None or tt < best[0]: best = (tt, p)
    tstar, p = best
    w = canon(W.translate(str.maketrans('xXyY', p)))
    for F in coset[W]:
        todo.append((tstar, w, dcos(mm(F, minv(mu(p)))), W))
balls = defaultdict(dict)     # t* -> word -> (ball id, D-coset)
bl = []
mism = 0; inball = 0
for tstar, w, Fc, W in todo:
    if w in balls[tstar]:
        inball += 1
        if balls[tstar][w][1] != Fc:
            mism += 1; print('MISMATCH', tstar, w, balls[tstar][w][1], Fc)
        continue
    res = subprocess.run([bball, '--words'], input='%s %s %d\n' % (tstar, w, C), capture_output=True, text=True).stdout.split()
    words = res[4:]
    bid = len(bl); bl.append((tstar, w, Fc, len(words)))
    for u in words:
        if u in balls[tstar] and balls[tstar][u][1] != Fc:
            mism += 1; print('MISMATCH-ball', tstar, u)
        balls[tstar][u] = (bid, Fc)
lines = [l.rstrip('\n') for l in open(base) if l.strip()]
for tstar, d in balls.items():
    for u, (bid, Fc) in d.items():
        lines.append('%s,%s %d,%d,%d,%d' % (tstar, u, Fc[0][0], Fc[0][1], Fc[1][0], Fc[1][1]))
open(out, 'w').write('\n'.join(lines) + '\n')
print('n=%d C=%d: end states %d (states %d), torus reps %s; balls computed %d (sizes %s); end states inside an earlier ball %d; '
      'frame mismatches %d; seed lines %d' % (n, C, len(ends), len(todo), dict(Counter(t for t, _, _, _ in todo)), len(bl),
      sorted(Counter(s for _, _, _, s in bl).items())[:12], inball, mism, len(lines)))
