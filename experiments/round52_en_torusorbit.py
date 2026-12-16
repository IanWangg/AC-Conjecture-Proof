#!/usr/bin/env python3
"""Round 52 en §2.3 (research/round-52-en.md): the cyclic words of length <= LMAX in the Aut(F2)-orbits of x^5 y^2
(= Aut.W_E, Round 51 §3.1) and of x^P y^2 (= Aut.R_n, P = 2n - 1), up to rotation and inversion.
Method: Whitehead peak reduction -- every word of an Aut-orbit is joined to the minimal level by Whitehead moves that never
increase the length (in F2 the elementary Nielsen moves x -> x y^{+-1}, x -> y^{+-1} x, y -> y x^{+-1}, y -> x^{+-1} y and
the signed letter permutations generate, with inner automorphisms, all Whitehead automorphisms), so a breadth-first search
from the minimal word that applies these moves and keeps every cyclic word of length <= LMAX reaches every orbit word of
length <= LMAX.  Output lines: word, length, exponent sums.
usage: round52_en_torusorbit.py LMAX P [P ...]"""
import sys, os
from collections import deque
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round51_en_whitehead.py')).read().split("if __name__ == '__main__':")[0]
exec(src)
LMAX = int(sys.argv[1])
for P in [int(a) for a in sys.argv[2:]]:
    m0 = 'x' * P + 'yy'
    seen = {canon(m0): m0}; dq = deque([m0])
    moves = SPERMS + NIEL
    while dq:
        w = dq.popleft()
        for f in moves:
            v = app(f, w, True)
            if len(v) > LMAX: continue
            k = canon(v)
            if k not in seen: seen[k] = v; dq.append(v)
    print(f'# Aut-orbit of x^{P} y^2: {len(seen)} cyclic words (up to rotation, inversion) of length <= {LMAX}')
    for k in sorted(seen, key=lambda a: (len(a), a)):
        print(f'{k} {len(k)} {k.count("x") - k.count("X")} {k.count("y") - k.count("Y")} P={P}')
