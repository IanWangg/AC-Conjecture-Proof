#!/usr/bin/env python3
"""Round 57 twfam: insertions for fresh member runs (input of experiments/round57_twfam_escal.c).
Every insertion n is a conjugate of an iterated commutator of atoms a = u T^e u^-1 in N_T, b = v t^f v^-1 in N_t and (when
the base has a third partner t2) c = z t2^h z^-1 in N3, in one of the shapes
    [[a, b], c], [c, [a, b]], [[a, c], b], [[b, c], a]   (third partner)   or   [a, b], [a, b]^2, [a, b][a', b']   (none),
so n lies in N_T cap N_t (cap N3) cap [F2, F2] (proved: a commutator of elements of two normal subgroups lies in both), and
w' = cred(w n) is a member with the same partners, frames and keys as w (Round 56, Lemma K).  The conjugators u, v, z, g are
random reduced words of length <= LMAX; K insertions are multiplied per member.  Every insertion is re-checked to lie in
N_T cap N_t (and in N3 in every frame SPEC) with the Round 53 library, as in round56_twfam_scale.py.
usage: python3 experiments/round57_twfam_insgen.py T2|- N SEED LMAX K OUTFILE [--frames SPEC ...] [--nocheck]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, PHI, in_normal

T = 'xxxxxyy'; t = 'XYYYXyy'


def comm(a, b): return red(a + b + inv(a) + inv(b))


def rword(rng, lmax):
    L = rng.randint(0, lmax)
    w = ''
    while len(w) < L:
        w = red(w + rng.choice('xXyY'))
    return w


def conj(rng, r, lmax):
    u = rword(rng, lmax)
    if rng.random() < 0.5:
        r = inv(r)
    return red(u + r + inv(u))


def insertion(rng, t2, lmax):
    a, b = conj(rng, T, lmax), conj(rng, t, lmax)
    if t2:
        c = conj(rng, t2, lmax)
        s = rng.randrange(4)
        n = [comm(comm(a, b), c), comm(c, comm(a, b)), comm(comm(a, c), b), comm(comm(b, c), a)][s]
    else:
        s = rng.randrange(3)
        if s == 0:
            n = comm(a, b)
        elif s == 1:
            n = red(comm(a, b) * 2)
        else:
            n = red(comm(a, b) + comm(conj(rng, T, lmax), conj(rng, t, lmax)))
    g = rword(rng, lmax)
    return red(g + n + inv(g))


def main():
    a = sys.argv[1:]
    t2, N, seed, lmax, K, outf = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4]), a[5]
    t2 = '' if t2 == '-' else t2
    specs = [s for s in a[a.index('--frames') + 1:] if not s.startswith('--')] if '--frames' in a else []
    check = '--nocheck' not in a
    rng = random.Random(seed)
    with open(outf, 'w') as f:
        for i in range(N):
            n = ''
            for _ in range(K):
                n = red(n + insertion(rng, t2, lmax))
            if check:
                assert in_normal(n, 5) and in_normal(apply(PHI, n), 5), 'insertion not in N_T cap N_t'
                for sp in specs:
                    _, X, Y, IX, IY, Pp = sp.split(':')
                    assert in_normal(cred(apply((X, Y), n)), int(Pp)), 'insertion not in N3'
            f.write(f'INS {i} {n}\n')
    print(f'{N} insertions written to {outf} (checked: {check})')


if __name__ == '__main__':
    main()
