#!/usr/bin/env python3
"""Round 36, track fthree: calibration of round36_fthree_coversep.py (positive controls).
For every case [name, W, u, v] of CASEFILE, writes NCONJ true conjugates u' = r u^e r^-1 (e = +-1, r random, with
random conjugates of W^{+-1} inserted at random places, then freely and cyclically reduced) as cases
[name_cK, W, u, u'].  coversep.py must answer NOSEP for every one of them (a SEP would be a soundness failure).
Usage: python3 round36_fthree_calib.py CASEFILE OUT.g [NCONJ] [SEED]"""
import sys
import re
import random

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def inv(w): return ''.join(INV[c] for c in reversed(w))


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cred(w):
    w = red(w)
    while len(w) > 1 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def rword(k):
    return red(''.join(random.choice('xXyY') for _ in range(k)))


cases = re.findall(r'\["([^"]+)", "(\w+)", "(\w+)", "(\w+)"\]', open(sys.argv[1]).read())
nconj = int(sys.argv[3]) if len(sys.argv) > 3 else 4
random.seed(int(sys.argv[4]) if len(sys.argv) > 4 else 36)
out = []
for name, W, u, v in cases:
    for k in range(nconj):
        e = random.choice([1, -1])
        w = u if e == 1 else inv(u)
        for _ in range(random.randint(1, 3)):          # insert conjugates of W^{+-1}
            pos = random.randint(0, len(w))
            c = rword(random.randint(0, 6)); R = W if random.random() < 0.5 else inv(W)
            w = w[:pos] + c + R + inv(c) + w[pos:]
        r = rword(random.randint(1, 10))
        w = cred(r + w + inv(r))
        out.append((name + '_c%d' % k, W, u, w))
with open(sys.argv[2], 'w') as f:
    f.write('CASES := [\n' + ',\n'.join('  ["%s", "%s", "%s", "%s"]' % c for c in out) + '\n];;\n')
print('controls', len(out))
