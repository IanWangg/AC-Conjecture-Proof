#!/usr/bin/env python3
"""Round 25 (towers track): Aut(F)-orbits of Fricke trace triples mod p and a "generic" marking in each.

A marked PSL_2 quotient x -> a, y -> b is determined (absolutely irreducible case) by the trace
triple (t1, t2, t3) = (tr a, tr b, tr ab), up to sign changes of two entries (PSL_2).  Precomposing
the marking with an automorphism of F acts on triples by the Nielsen moves
    swap:     (t1, t2, t3) -> (t2, t1, t3)              (a, b) -> (b, a)
    invert:   (t1, t2, t3) -> (t1, t2, t1 t2 - t3)      (a, b) -> (a^-1, b)
    multiply: (t1, t2, t3) -> (t1, t3, t1 t3 - t2)      (a, b) -> (a, ab)
    sign:     (t1, t2, t3) -> (-t1, t2, -t3)            a -> -a in SL_2
The kernel of F -> Q_n = <x,y | [x,y]^n> is characteristic, so every triple in the orbit of a
Q_n-image is again a marked quotient of Q_n.  We list the orbits and, in each, the triples whose three
entries are "generic": not 0, +-1, +-2 and not the trace of an element of order 4 or 6 (t^2 != 2, 3),
i.e. a, b and ab have order >= 5 in PSL_2(F_p).  Integer lifts of such t1, t2 (kept fixed by
round25_towers_lift.py) have infinite order in PSL_2(Z_p), unlike t = 0 or 1 (orders 2 and 3).
Usage: python3 round25_towers_generic.py p t1 t2 t3 [t1 t2 t3 ...]
Output: one line per orbit: size, whether it contains each input triple, and the lexicographically
first generic triple with 2 t3 - t1 t2 a unit mod p (Hensel-liftable in t3).
"""
import sys


def orbit(p, t):
    seen = {t}
    todo = [t]
    while todo:
        a, b, c = todo.pop()
        for u in ((b, a, c), (a, b, (a * b - c) % p), (a, c, (a * c - b) % p), ((-a) % p, b, (-c) % p)):
            if u not in seen:
                seen.add(u)
                todo.append(u)
    return seen


def main():
    p = int(sys.argv[1])
    vals = list(map(int, sys.argv[2:]))
    triples = [tuple(v % p for v in vals[i:i + 3]) for i in range(0, len(vals), 3)]
    bad = {0, 1, p - 1, 2, p - 2} | {t for t in range(p) if (t * t - 2) % p == 0 or (t * t - 3) % p == 0}
    orbits = []
    for t in triples:
        if any(t in o for o in orbits):
            continue
        orbits.append(orbit(p, t))
    for o in orbits:
        members = [t for t in triples if t in o]
        gen = sorted(u for u in o if u[0] not in bad and u[1] not in bad and u[2] not in bad
                     and (2 * u[2] - u[0] * u[1]) % p != 0)
        print("ORBIT size %d inputs %s generic %d first %s" % (
            len(o), " ".join("(%d,%d,%d)" % m for m in members), len(gen),
            "%d %d %d" % gen[0] if gen else "none"))


if __name__ == "__main__":
    main()
