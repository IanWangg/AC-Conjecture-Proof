#!/usr/bin/env python3
"""Round 41, track kfree: independent check of the periodic blindness of Q8 (K = 1) and Q9 (K = 0).

Lean: ACResearch.Round41.KFreePeriodic (Q8_periodic, Q9_periodic, Q8_K1_conj, Q9_K0_conj).
Here, independently of Lean:
  1. the specialised relator W_r (z = x^r, r = 1 for Q8, r = 0 for Q9) is cyclically a conjugate of x y^-2 x^-1 y,
     so G_r = <x, y | x y^2 x^-1 = y> = BS(1,2);
  2. in the faithful affine representation of BS(1,2), x -> diag(1/2, 1), y -> [[1, 1], [0, 1]] (exact rationals),
     g u g^-1 v = 1 with g = y^-11, i.e. u ~ v^-1 in G_r;
  3. the representation satisfies W_r = 1 (sanity) and does NOT satisfy W_K for K = 2..6 (so the collapse is special
     to the residue class, as it must be).
Usage: python3 experiments/round41_kfree_periodic.py
"""
from fractions import Fraction as F

QS = {  # id: (W, u, v, r)
    'Q8': ('zTTXtttZxTT', 'tzXTTTTZ', 'tzXTTTxTTTTZx', 1),
    'Q9': ('zTTZxTTXttt', 'TZxTTXTzX', 'TZxTTTTTTz', 0),
}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def expand(w, K):
    out = []
    for c in w:
        if c == 'z':
            out.append('x' * K if K >= 0 else 'X' * (-K))
        elif c == 'Z':
            out.append('X' * K if K >= 0 else 'x' * (-K))
        elif c == 't':
            out.append('y')
        elif c == 'T':
            out.append('Y')
        else:
            out.append(c)
    return red(''.join(out))


def red(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]:
            st.pop()
        else:
            st.append(c)
    return ''.join(st)


def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def inv(w):
    return ''.join(INV[c] for c in reversed(w))


def mul(A, B):
    return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]


MAT = {'x': [[F(1, 2), F(0)], [F(0), F(1)]], 'X': [[F(2), F(0)], [F(0), F(1)]],
       'y': [[F(1), F(1)], [F(0), F(1)]], 'Y': [[F(1), F(-1)], [F(0), F(1)]]}
I = [[F(1), F(0)], [F(0), F(1)]]


def ev(w):
    M = I
    for c in w:
        M = mul(M, MAT[c])
    return M


def main():
    ok = True
    target = 'xYYXy'
    for q, (W, u, v, r) in QS.items():
        Wr = cred(expand(W, r))
        rots = {Wr[i:] + Wr[:i] for i in range(len(Wr))} | {inv(Wr)[i:] + inv(Wr)[:i] for i in range(len(Wr))}
        bs = target in rots
        ur, vr = expand(u, r), expand(v, r)
        g = 'Y' * 11
        word = g + ur + inv(g) + vr
        conj = ev(word) == I
        relok = ev(Wr) == I
        others = [K for K in range(2, 7) if ev(expand(W, K)) == I]
        print('%s r=%d: W_r = %s (cyclically) ; BS(1,2) relator x y^-2 x^-1 y: %s ; rep satisfies W_r: %s ;'
              ' y^-11 u y^11 v = 1 in BS(1,2): %s ; rep satisfies W_K for K in 2..6: %s'
              % (q, r, Wr, bs, relok, conj, others))
        ok = ok and bs and relok and conj and not others
    print('ALL OK' if ok else 'FAILED')


if __name__ == '__main__':
    main()
