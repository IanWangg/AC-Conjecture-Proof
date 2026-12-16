#!/usr/bin/env python3
"""Round 52 en §1.4: second, independent check of the f0-slice pumping statement (written separately from round52_en_pump.py;
own canonical form, deletion instead of insertion).  For word lists S(n), S(n+1) (Round 47's exact f0 slices, one cyclic
word per line, up to rotation and inversion), report the words of S(n+1) that have NO depumping into S(n), i.e. no way to
delete one letter x and one letter X (each from some maximal cyclic run) and land in S(n) up to rotation and inversion.
usage: round52_en_f0depump.py n S_n S_n+1 [n S S ...]"""
import sys
SW = str.maketrans('xXyY', 'XxYy')
def inv(w): return w[::-1].translate(SW)
def canon(w):
    v = inv(w); n = len(w)
    return min(min(w[i:] + w[:i] for i in range(n)), min(v[i:] + v[:i] for i in range(n)))
def run_starts(w):
    """one position in every maximal cyclic run of equal letters"""
    n = len(w)
    return [i for i in range(n) if w[i] != w[i - 1]] or [0]
def depumps(w):
    st = run_starts(w); out = set()
    for i in st:
        if w[i] != 'x': continue
        for j in st:
            if w[j] != 'X': continue
            out.add(canon(''.join(c for k, c in enumerate(w) if k not in (i, j))))
    return out
a = sys.argv[1:]
for k in range(0, len(a), 3):
    n = int(a[k]); S0 = {canon(l.strip()) for l in open(a[k + 1]) if l.strip() and not l.startswith('#')}
    S1 = [l.strip() for l in open(a[k + 2]) if l.strip() and not l.startswith('#')]
    bad = [w for w in S1 if not (depumps(w) & S0)]
    print(f'n={n} -> {n + 1}: |S(n)| = {len(S0)}, |S(n+1)| = {len(S1)}, difference {len(S1) - len(S0)}; '
          f'words of S(n+1) without a depumping into S(n): {len(bad)}', *bad[:4])
