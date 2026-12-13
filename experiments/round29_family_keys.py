#!/usr/bin/env python3
"""Round 29, track `family`: parameter-c identities for the two source families of
F_c = (x^4 y X y, y^{c+1} x Y^c x), checked independently of the skeleton engine.

(1) Keys.  r_A = x^4 y X y = phi_1(x^5 y^2) and r_B = swap(phi_c(x^{2c+1} y^2)), phi_b : x -> x, y -> x^{-b} y.
    The key of the A-family is the image of phi_1^{-1}(r_B) in Gbar_A = Z/5 * Z/2, that of the B-family the image of
    phi_c^{-1}(swap(r_A)) in Gbar_B = Z/(2c+1) * Z/2.  Claimed (report, Lemma 3.1):
        key_A(c) = (a b)^{c+2} (a^{-1} b)^{c-1}      (cyclic length 4c+2)
        key_B(c) = (a^c b)^3 (a b)^2                 (cyclic length 10)
    Here the words are computed letter by letter and reduced in the free product (cyclic normal form: list of
    a-exponents mod P between consecutive b's), and compared with the formula up to rotation, reversal and
    a -> a^{-1}.  Optionally (--famdir DIR) the keys printed by the Round 26 skeleton engine (FAMILY lines of the
    .fam files written by round29_family_gsol_batch.py) are compared too.
(2) Reflections.  R_A = [[1,-3],[0,-1]], R_B = [[-1,0],[-1,1]] generate a group of order 12 containing -I (= D6),
    and the four computed partner reflections are R_B, R_A R_B R_A (A-family) and R_A, R_B R_A R_B (B-family).

usage: python3 -B experiments/round29_family_keys.py CMAX [--famdir DIR]
"""
import glob
import os
import re
import sys


def inv(w):
    return [(g, -e) for (g, e) in reversed(w)]


def apply_aut(word, imgs):
    """word: list of (gen, exp) with gen in 'xy'; imgs: dict gen -> word"""
    out = []
    for g, e in word:
        piece = imgs[g] if e > 0 else inv(imgs[g])
        for _ in range(abs(e)):
            out += piece
    return out


def W(s):
    """parse 'xxxxyXy' style words (capitals are inverses)"""
    return [(ch.lower(), 1 if ch.islower() else -1) for ch in s]


def gbar_cyclic(word, P):
    """image in Z/P * Z/2 (x -> a, y -> b) of a word, as the cyclic list of a-exponents (mod P, nonzero)
    between consecutive b's.  Returns the list (cyclically reduced)."""
    # linear normal form: alternate a^e (e != 0 mod P) and b
    nf = []  # entries: ('a', e) or ('b', 1)
    for g, e in word:
        if g == 'x':
            e %= P
            if nf and nf[-1][0] == 'a':
                e2 = (nf[-1][1] + e) % P
                nf.pop()
                if e2:
                    nf.append(('a', e2))
            elif e:
                nf.append(('a', e))
        else:
            if e % 2 == 0:
                continue
            if nf and nf[-1][0] == 'b':
                nf.pop()
            else:
                nf.append(('b', 1))
        # after a pop, adjacent a's can merge
        while len(nf) >= 2 and nf[-1][0] == 'a' and nf[-2][0] == 'a':
            e2 = (nf[-1][1] + nf[-2][1]) % P
            nf.pop(); nf.pop()
            if e2:
                nf.append(('a', e2))
    # cyclic reduction
    changed = True
    while changed and len(nf) >= 2:
        changed = False
        if nf[0][0] == 'b' and nf[-1][0] == 'b':
            nf = nf[1:-1]; changed = True
        elif nf[0][0] == 'a' and nf[-1][0] == 'a':
            e2 = (nf[0][1] + nf[-1][1]) % P
            mid = nf[1:-1]
            nf = ([('a', e2)] if e2 else []) + mid
            changed = True
    # rotate so that it starts with an a-syllable followed by b
    if not nf:
        return []
    if nf[0][0] == 'b':
        nf = nf[1:] + nf[:1]
    exps = []
    i = 0
    while i < len(nf):
        assert nf[i][0] == 'a' and nf[i + 1][0] == 'b', nf
        exps.append(nf[i][1])
        i += 2
    return exps


def canon(P, exps):
    cands = []
    for s in (exps, [(-e) % P for e in exps]):
        for t in (s, s[::-1]):
            for i in range(len(t)):
                cands.append(tuple(t[i:] + t[:i]))
    return min(cands)


def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))


def main():
    cmax = int(sys.argv[1])
    famdir = sys.argv[sys.argv.index('--famdir') + 1] if '--famdir' in sys.argv else None
    rA = W('xxxxyXy')
    ok = True
    for c in range(1, cmax + 1):
        rB = W('y' * (c + 1) + 'x' + 'Y' * c + 'x')
        # A-family key: phi_1^{-1} : x -> x, y -> x y
        kA = gbar_cyclic(apply_aut(rB, {'x': W('x'), 'y': W('xy')}), 5)
        predA = [1] * (c + 2) + [4] * (c - 1)
        # B-family key: phi_c^{-1}(swap(r_A)), phi_c^{-1} : x -> x, y -> x^c y
        swA = [('y' if g == 'x' else 'x', e) for g, e in rA]
        kB = gbar_cyclic(apply_aut(swA, {'x': W('x'), 'y': W('x' * c + 'y')}), 2 * c + 1)
        predB = [c] * 3 + [1, 1]
        gA = canon(5, kA) == canon(5, predA)
        gB = canon(2 * c + 1, kB) == canon(2 * c + 1, predB)
        LA, LB = 2 * len(kA), 2 * len(kB)
        ok = ok and gA and gB and LA == 4 * c + 2 and LB == 10
        if not (gA and gB):
            print(f'c={c} MISMATCH keyA={kA} keyB={kB}')
    print(f'(1) direct free-product computation, c = 1..{cmax}: key_A = (ab)^(c+2)(a^-1 b)^(c-1) with L = 4c+2 and '
          f'key_B = (a^c b)^3 (ab)^2 with L = 10: {ok}')
    if famdir:
        n = 0
        okf = True
        for f in glob.glob(os.path.join(famdir, 'F*.fam')):
            mt = re.fullmatch(r'F(\d+)\.fam', os.path.basename(f))
            if not mt:
                continue
            c = int(mt.group(1))
            for line in open(f):
                p = line.split()
                if not p or p[0] != 'FAMILY' or not ('_f0_' in p[1] or '_f1_' in p[1]):
                    continue
                key = [int(t) for t in p[-1].split(',')]
                P = key[0]
                syl = key[4:]
                exps = [syl[i] % P for i in range(0, len(syl), 2)]
                pred = [1] * (c + 2) + [4] * (c - 1) if '_f0_' in p[1] else [c] * 3 + [1, 1]
                good = canon(P, exps) == canon(P, pred) and all(syl[i + 1] == 1 for i in range(0, len(syl), 2))
                okf = okf and good
                n += 1
        print(f'    skeleton-engine keys in {famdir}: {n} source keys compared, all equal to the formula: {okf}')
        ok = ok and okf
    RA = ((1, -3), (0, -1))
    RB = ((-1, 0), (-1, 1))
    grp = {((1, 0), (0, 1))}
    frontier = list(grp)
    while frontier:
        new = []
        for g in frontier:
            for h in (RA, RB):
                k = mm(g, h)
                if k not in grp:
                    grp.add(k)
                    new.append(k)
        frontier = new
    d6 = len(grp) == 12 and ((-1, 0), (0, -1)) in grp
    p1 = mm(mm(RA, RB), RA) == ((2, -3), (1, -2))
    p2 = mm(mm(RB, RA), RB) == ((-2, 3), (-1, 2))
    print(f'(2) |<R_A, R_B>| = {len(grp)}, contains -I: {d6}; R_A R_B R_A = [[2,-3],[1,-2]]: {p1}; '
          f'R_B R_A R_B = [[-2,3],[-1,2]]: {p2}')
    ok = ok and d6 and p1 and p2
    print(f'ALL CHECKS PASSED: {ok}')


if __name__ == '__main__':
    main()
