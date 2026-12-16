#!/usr/bin/env python3
"""Round 52 en §2.3: candidate torus partners of the non-torus frozen classes of a closure signature.
For every C line (class word W = frozen relator, least partner s of its component) and every word t of the torus-orbit list
(round52_en_torusorbit.py output: Aut.x^5y^2 and Aut.x^Py^2 words of length <= LMAX) with det(ab W, ab t) = +-1, t is
  FOUND  if (W, t) is an end state of the closure (an E line 'E W|t'; then t is in Fam(W, [s]) by the closure's AC paths),
  CAND   otherwise (t is in Fam(W, [s]) iff t ~ s^{+-1} in G_W; the closure did not meet it).
Writes two permsep input files: OUT.cand (W s t ...) and OUT.ctrl (W s t_found ...; positive controls: never separable).
usage: round52_en_famcand.py SIG ORBITFILE OUT"""
import sys, os
from collections import defaultdict
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round51_en_whitehead.py')).read().split("if __name__ == '__main__':")[0]
exec(src)
sig, orb, out = sys.argv[1:4]
tor = []
for l in open(orb):
    if l.startswith('#'): continue
    f = l.split(); tor.append((f[0], int(f[2]), int(f[3])))
cls = {}; found = defaultdict(set)
for l in open(sig):
    if l.startswith('C '):
        f = l.split()
        if f[2] not in cls: cls[f[2]] = f[3]
    elif l.startswith('E '):
        W, t = l.split()[1].split('|'); found[W].add(canon(t))
nc = nf = ncls = 0
with open(out + '.cand', 'w') as fc, open(out + '.ctrl', 'w') as fk:
    for W, s in cls.items():
        ex, ey = W.count('x') - W.count('X'), W.count('y') - W.count('Y')
        cands = [t for t, a, b in tor if abs(ex * b - ey * a) == 1]
        cand = [t for t in cands if t not in found[W]]
        ctrl = [t for t in cands if t in found[W]]
        nc += len(cand); nf += len(ctrl); ncls += 1
        if cand: fc.write(W + ' ' + s + ' ' + ' '.join(cand) + '\n')
        if ctrl: fk.write(W + ' ' + s + ' ' + ' '.join(ctrl) + '\n')
print(f'{sig}: classes {ncls}; candidate torus partners (det +-1, not met) {nc}; met torus partners in the list (controls) {nf}')
