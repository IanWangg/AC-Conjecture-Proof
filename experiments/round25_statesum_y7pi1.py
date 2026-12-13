#!/usr/bin/env python3
"""Round 25 `statesum`: write a GAP script computing pi_1 of the encoded
Fagan-McCammond fake surface Y7 (spanning-tree presentation of the 2-complex).
usage: python3 -B round25_statesum_y7pi1.py > y7.g && gap -q y7.g"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from round25_statesum_core import Poly, Y7  # noqa: E402

P = Poly(Y7())
tree, seen, stack = set(), {0}, [0]
while stack:
    u = stack.pop()
    for e in P.edges:
        a, b = P.vertex_of_end[(e, 0)], P.vertex_of_end[(e, 1)]
        for x, y in ((a, b), (b, a)):
            if x == u and y not in seen:
                seen.add(y)
                tree.add(e)
                stack.append(y)
free = [e for e in P.edges if e not in tree]
gen = {e: f"f.{k+1}" for k, e in enumerate(free)}
rels = []
for d in P.disks:
    w = [(gen[abs(x)] if x > 0 else gen[abs(x)] + "^-1") for x in d if abs(x) in gen]
    rels.append("*".join(w) if w else "One(f)")
print(f"f := FreeGroup({len(free)});;")
print("G := f / [" + ", ".join(rels) + "];;")
print('Print("Size of pi1(Y7): ", Size(G), "\\n");')
print("QUIT;")
