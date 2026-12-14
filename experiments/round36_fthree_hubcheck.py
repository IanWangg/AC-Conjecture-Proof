#!/usr/bin/env python3
"""Round 36, track fthree: classify the HUBOPEN lines (Lemma-S hub partner tests left undecided by round35_closure_open.cpp)
and check that each is covered by a Lean theorem.

A line  HUBOPEN <H> <s> <t> R ... asks whether s ~ t^{+-1} in G_H = <x,y | H>  (H the hub relator, t a T(2,.) partner).
  * H = x^6 y^2 x y^2, t = x y^2 x y^-1 (the tenth hub case): Lean ACResearch.Round36.FThreeHub.hub10_sep_general covers
    every s with x in <<H, s>> (true for every state of a closure of a presentation of the trivial group).  Checked here
    directly as well: the A5 representation x -> (1,2,5,3,4), y -> (1,2,3) (right action) kills H and t but not s.
  * H = x^{k+1} y x^{-k} y^-4, s = x y^-1 x y^-6, t in {x^k y^-1 x^{1-k} y^-1, x^{k+2} y^-1 x^{-k-1} y^-1, x^2 y^-5}:
    Lemma H, Lean ACResearch.Round35.FamilyHub.hub_sep (every k >= 1).
Usage: python3 round36_fthree_hubcheck.py FILE [FILE ...]
"""
import sys


def inv(w):
    return w[::-1].swapcase()


def same_cyclic(a, b):
    return len(a) == len(b) and (a == b or b in a + a)


def same_rel(a, b):
    return same_cyclic(a, b) or same_cyclic(a, inv(b))


def perm_from_cycles(cycles, n=5):
    p = list(range(n))
    for c in cycles:
        for i in range(len(c)):
            p[c[i] - 1] = c[(i + 1) % len(c)] - 1
    return p


A = perm_from_cycles([[1, 2, 5, 3, 4]])
B = perm_from_cycles([[1, 2, 3]])


def pinv(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


IMG = {'x': A, 'y': B, 'X': pinv(A), 'Y': pinv(B)}


def ev(w):
    p = list(range(5))
    for ch in w:  # right action: i -> i^g, letters left to right
        p = [IMG[ch][p[i]] for i in range(5)]
    return p


def main():
    ident = list(range(5))
    n = n10 = nH = bad = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            if not line.startswith('HUBOPEN'):
                continue
            n += 1
            H, s, t = line.split()[1:4]
            ok = False
            if same_rel(H, 'xxxxxxyyxyy') and same_rel(t, 'xyyxY'):
                ok = ev(H) == ident and ev(t) == ident and ev(s) != ident
                n10 += ok
                why = 'tenth hub: A5 kills H and t, rho(s) != 1 -> covered by hub10_sep_general'
            else:
                for k in range(1, 60):
                    hub = 'x' * (k + 1) + 'y' + 'X' * k + 'YYYY'
                    if same_rel(H, hub) and same_rel(s, 'xYxYYYYYY'):
                        ts = ['x' * k + 'Y' + 'X' * (k - 1) + 'Y', 'x' * (k + 2) + 'Y' + 'X' * (k + 1) + 'Y', 'xxYYYYY']
                        if any(same_rel(t, u) for u in ts):
                            ok = True
                            nH += 1
                            why = 'Lemma H, k = %d -> covered by Round35 FamilyHub.hub_sep' % k
                        break
            if not ok:
                bad += 1
                why = 'NOT COVERED'
            print(why, '|', ' '.join(line.split()[:4]))
    print('HUBOPEN lines %d: tenth-hub type %d, Lemma-H type %d, not covered %d' % (n, n10, nH, bad))


if __name__ == '__main__':
    main()
