#!/usr/bin/env python3
"""Round 36, track torus: independent check of exact torus-family membership.

Independent of experiments/round36_torus_open.cpp (own code, different reduction algorithm).

For G = <x,y | x^P y^Q> (z = x^P = y^-Q central), a cyclic word w lies in the frozen family Fam(x^P y^Q, [s]) iff
w ~ s^{+-1} in G (R30 Lemma D).  By R30 Lemma K (Lean) and the conjugacy theorem for the free product
Gbar = G/<z> = Z/P * Z/Q this holds iff the cyclically reduced Gbar normal forms of w and s^e agree up to rotation and
chi(w) = chi(s^e) for e = 1 or e = -1, chi = Q e_x - P e_y.

Input lines:  P Q s w [expect]   (expect = 1 member / 0 non-member; optional)
Output: one verdict per line and a summary; exit code 1 if an expectation fails.

Algorithm (deliberately different from the C++ syllable stack): run-length encode the cyclic word into syllables
(generator, exponent), reduce exponents modulo the generator order, delete zero syllables and merge equal neighbours
cyclically until stable (a fixed-point iteration over the whole cyclic list), then compare the necklaces of
residues by testing all rotations against the target.
"""
import sys


def runs(word):
    out = []
    for ch in word:
        g = 'x' if ch in 'xX' else 'y'
        e = 1 if ch in 'xy' else -1
        if out and out[-1][0] == g:
            out[-1][1] += e
        else:
            out.append([g, e])
    return out


def cyc_normal(word, P, Q):
    order = {'x': P, 'y': Q}
    syl = [[g, e % order[g]] for g, e in runs(word)]
    changed = True
    while changed:
        changed = False
        # delete zero syllables
        nz = [s for s in syl if s[1] % order[s[0]] != 0]
        if len(nz) != len(syl):
            changed = True
        syl = nz
        # merge equal neighbours (cyclically)
        if len(syl) >= 2:
            merged = []
            for s in syl:
                if merged and merged[-1][0] == s[0]:
                    merged[-1][1] = (merged[-1][1] + s[1]) % order[s[0]]
                    changed = True
                else:
                    merged.append([s[0], s[1]])
            if len(merged) >= 2 and merged[0][0] == merged[-1][0]:
                merged[0][1] = (merged[0][1] + merged[-1][1]) % order[merged[0][0]]
                merged.pop()
                changed = True
            syl = merged
    return [(g, e % order[g]) for g, e in syl if e % order[g] != 0]


def inverse(word):
    sw = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
    return ''.join(sw[c] for c in reversed(word))


def chi(word, P, Q):
    ex = word.count('x') - word.count('X')
    ey = word.count('y') - word.count('Y')
    return Q * ex - P * ey


def same_necklace(a, b):
    if len(a) != len(b):
        return False
    if not a:
        return True
    return any(a[k:] + a[:k] == b for k in range(len(a)))


def member(P, Q, s, w):
    nw, cw = cyc_normal(w, P, Q), chi(w, P, Q)
    for t in (s, inverse(s)):
        if cw == chi(t, P, Q) and same_necklace(nw, cyc_normal(t, P, Q)):
            return True
    return False


def main():
    n = bad = mem = 0
    for line in sys.stdin:
        f = line.split()
        if len(f) < 4 or line.startswith('#'):
            continue
        P, Q, s, w = int(f[0]), int(f[1]), f[2], f[3]
        r = member(P, Q, s, w)
        n += 1
        mem += r
        if len(f) > 4 and int(f[4]) != int(r):
            bad += 1
            print('MISMATCH', P, Q, s, w, 'expected', f[4], 'got', int(r))
    print(f'checked {n} words: members {mem}, non-members {n - mem}, mismatches with the expectation {bad}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
