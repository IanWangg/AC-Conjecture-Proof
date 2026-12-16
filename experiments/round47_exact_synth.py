#!/usr/bin/env python3
"""Round 47, track exact (research/round-47-exact.md section 2.3): synthetic inputs for the random-descent test of Theorem S.
Random cyclically reduced relators W (length NMIN..NMAX, not a proper power) with C(7) (P6 < n), not P3 (2 P3 >= n) and 2 P2 < n;
for each, up to K words u built as products of random pieces of W (so that ladders / strips can exist), cyclically reduced,
strongly reduced (Dehn-reduced, no 3-site), 6 <= |u| < 3(n - P3).  Output lines "W u" for round47_exact_randdesc.py.
Usage: python3 round47_exact_synth.py SEED NREL K NMIN NMAX
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round47_exact_wordlib import Rel, cyc_red, inv

LET = 'xXyY'
BAD = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def rand_cyc(rng, n):
    while True:
        w = [rng.choice(LET)]
        while len(w) < n:
            c = rng.choice(LET)
            if c != BAD[w[-1]]:
                w.append(c)
        if w[-1] != BAD[w[0]]:
            return ''.join(w)


def proper_power(w):
    n = len(w)
    return any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))


def main():
    seed, nrel, K, nmin, nmax = map(int, sys.argv[1:6])
    rng = random.Random(seed)
    got = 0; tried = 0
    while got < nrel and tried < 200000:
        tried += 1
        W = rand_cyc(rng, rng.randint(nmin, nmax))
        if proper_power(W) or ('x' not in W.lower() or 'y' not in W.lower()):
            continue
        R = Rel(W)
        if not (R.c7() and not R.p3() and 2 * R.P[2] < R.n):
            continue
        LM = 3 * (R.n - R.P[3]) - 1
        pieces = sorted({p for p, c in R.pref.items() if c >= 2 and len(p) >= 2}, key=len)
        if not pieces:
            continue
        us = set()
        for _ in range(400):
            if len(us) >= K:
                break
            k = rng.randint(2, 6)
            u = cyc_red(''.join(rng.choice(pieces) for _ in range(k)))
            if 6 <= len(u) <= LM and R.strongly_reduced(u):
                us.add(u)
        if not us:
            continue
        got += 1
        for u in sorted(us):
            print(W, u)
    print(f"# synth seed {seed} relators {got} tried {tried}", file=sys.stderr)


if __name__ == '__main__':
    main()
