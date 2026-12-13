"""Round 28 (towers).  Usage: python3 -B experiments/round28_towers_inqueue.py QUEUE_FILE CAP A1,B1 [A2,B2 ...]
Is a given pair (up to rotation/inversion of each word, unordered; no letter symmetries) in a qbfs queue?"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue
INV = {'x':'X','X':'x','y':'Y','Y':'y'}
def inv(w): return ''.join(INV[c] for c in reversed(w))
def canon(w):
    wi = inv(w)
    return min([w[i:]+w[:i] for i in range(len(w))] + [wi[i:]+wi[:i] for i in range(len(wi))])
qf, cap = sys.argv[1], int(sys.argv[2])
targets = {}
for t in sys.argv[3:]:
    a, b = t.split(',')
    targets[tuple(sorted((canon(a), canon(b))))] = t
n = 0; found = set()
for A, B in read_queue(qf, cap):
    n += 1
    k = tuple(sorted((canon(A), canon(B))))
    if k in targets: found.add(targets[k])
print('states', n)
for t in sys.argv[3:]:
    print(t, 'FOUND' if t in found else 'not in component')
