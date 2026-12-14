#!/usr/bin/env python3
"""Round 36, track fthree: independent check of the case questions posed by the FAMOPEN lines of round35_closure_open.cpp.

A line  FAMOPEN W <W> s1 <s1> tau <seq> -> <u> s2 <v> g <g> ...  asks whether u ~ v^{+-1} in G_W.  The separation
certificates (certificates/round36_fthree_*_famsep.txt) answer that question for (W, u, v).  This script checks, without
using the program's tables, that the question is the right one:
  * tau = '-' : u equals s1 as a cyclic word;
  * tau = digits (each digit one generator, applied in the order written, as in the program's gen_subst:
    0: x -> xy, 1: x -> xY, 2: y -> yx, 3: y -> yX (Whitehead maps), 4 = swap x<->y, 5 = x -> x^-1, 6 = y -> y^-1;
    free reduction after each step, cyclic reduction at the end): the composite automorphism sigma maps W to a cyclic
    permutation of W or W^-1 (so sigma lies in Stab(W) and induces an automorphism of G_W) and maps s1 to a cyclic
    permutation of u.  (Digits 0-3 occur from the bwl 21 run on: Stab(W) is not always a signed-permutation group.)
Usage: python3 round36_fthree_taucheck.py FILE [FILE ...]
"""
import sys

GEN = {'0': {'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'},
       '1': {'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'},
       '2': {'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'},
       '3': {'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'},
       '4': {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'},
       '5': {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'},
       '6': {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}}


def inv(w):
    return w[::-1].swapcase()


def free_reduce(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def cyc_reduce(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    s = ''.join(out)
    while len(s) >= 2 and s[0] == s[-1].swapcase():
        s = s[1:-1]
    return s


def same_cyclic(a, b):
    return len(a) == len(b) and (a == b or b in a + a)


def main():
    nl = nid = nsp = bad = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            if not line.startswith('FAMOPEN'):
                continue
            p = line.split()
            if len(p) < 11 or p[5] != 'tau' or p[7] != '->' or p[9] != 's2':
                continue
            nl += 1
            W, s1, tau, u = p[2], p[4], p[6], p[8]
            if tau == '-':
                ok = same_cyclic(cyc_reduce(s1), u)
                nid += 1
            else:
                img, Wi = s1, W
                for d in tau:
                    img = free_reduce(''.join(GEN[d][c] for c in img))
                    Wi = free_reduce(''.join(GEN[d][c] for c in Wi))
                Wi = cyc_reduce(Wi)
                ok = same_cyclic(cyc_reduce(img), u) and (same_cyclic(Wi, W) or same_cyclic(Wi, inv(W)))
                nsp += 1
            if not ok:
                bad += 1
                print('BAD', line.strip())
    print('FAMOPEN lines %d (tau identity %d, tau nontrivial %d): question confirmed %d, not confirmed %d'
          % (nl, nid, nsp, nl - bad, bad))


if __name__ == '__main__':
    main()
