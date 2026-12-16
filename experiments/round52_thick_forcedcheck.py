#!/usr/bin/env python3
"""Round 52 (track thick): check of the forced-loop test of experiments/round52_thick_shapes.py (research/round-52-thick.md
section 3.1).  On every multiset of 2..7 labelled points (relator 0..2, sign +-) the dynamic-programming test
forced_loop() is compared with (a) an exhaustive search over all cyclic orders and (b) the closed condition of Lemma T
("some relator carries both signs and at most one point lies outside it").
Usage: python3 -I -B round52_thick_forcedcheck.py
"""
import itertools
import os

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'round52_thick_shapes.py')).read().replace("if __name__ == '__main__':", 'if False:')
ns = {}
exec(compile(src, 'round52_thick_shapes.py', 'exec'), ns)
forced_loop = ns['forced_loop']
cols = [(j, s) for j in range(3) for s in (True, False)]


def brute(labels):
    k = len(labels)
    first, rest = labels[0], labels[1:]
    for perm in set(itertools.permutations(rest)):
        seq = (first,) + perm
        if all(not (seq[i][0] == seq[(i + 1) % k][0] and seq[i][1] != seq[(i + 1) % k][1]) for i in range(k)):
            return False
    return True


def simple(labels):
    for j in range(3):
        sg = set(s for (jj, s) in labels if jj == j)
        out = sum(1 for (jj, s) in labels if jj != j)
        if len(sg) == 2 and out <= 1:
            return True
    return False


n = bad1 = bad2 = 0
for k in range(2, 8):
    for ms in itertools.combinations_with_replacement(cols, k):
        L = list(ms)
        d = forced_loop(L)
        n += 1
        bad1 += d != brute(L)
        bad2 += d != simple(L)
print('label multisets %d, DP vs exhaustive mismatches %d, DP vs Lemma T condition mismatches %d' % (n, bad1, bad2))
