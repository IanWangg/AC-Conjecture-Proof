#!/usr/bin/env python3
"""Round 50 en §1.6 (experiments/round50_en_insert.py): the exact f1 slice S(n) = Ins(S(n-1)) for every n >= 10
(Theorem 1.6 + Round 49 Corollary 2.3), computed by iterating the insertion map of Round 49 Lemma 2.2 (the same code as
`round49_en_f1checks.py ascent`): in every clean rotation W' of a word of S(n-1) insert x at an uncrossed period boundary
of the P+ stretch (b | a^3) and X at one of the P- stretch (a^2 | b), cyclically reduce.
usage: round50_en_insert.py n0 SLICE_n0 n1 OUTDIR      writes OUTDIR/slice_n{n}_ins.txt for n = n0+1..n1 (slice-file format:
representative with p - q = -1, least rotation in the order x < X < y < Y) and prints counts by length and by y-letters."""
import sys, os, time, importlib.util
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f1c', os.path.join(here, 'round49_en_f1checks.py'))
f1c = importlib.util.module_from_spec(spec); spec.loader.exec_module(f1c)
IMG, red_lows, cycred, canon_pq, words = f1c.IMG, f1c.red_lows, f1c.cycred, f1c.canon_pq, f1c.words


def ins(n, A):
    """Ins(A) for A = S(n-1): the set of canonical results (slice-file form) and the number of insertion pairs."""
    m1 = n - 1
    Pp, Pm, J1, J2 = IMG[0], IMG[1], [3, 5, 4, 5, 3, 5, 2], [5, 2, 5, 3, 5, 4, 5, 3, 5]
    T = Pp * (m1 - 2) + J1 + Pm * (m1 - 3) + J2; LT = len(T)
    rot, mid = {}, {}
    for p in range(LT):
        R = T[p:] + T[:p]; rot.setdefault(tuple(R), p)
        if R[0] != 5: mid.setdefault(tuple(R[1:]), p)
    xpos = set(6 * k for k in range(m1 - 2)) | {6 * (m1 - 2)}
    base = 6 * (m1 - 2) + 7; Xpos = set(base + 6 * k for k in range(m1 - 3)) | {base + 6 * (m1 - 3)}
    out = {}; nins = 0; unclean = 0
    for W in A:
        m = len(W); pairs = set(); found = False
        for r in range(m):
            V = W[r:] + W[:r]; st, h, low = red_lows(V); syl = tuple(st)
            if syl in rot: p = rot[syl]
            elif len(syl) == LT + 1 and syl[0] != 5 and syl[-1] != 5 and syl[1:-1] in mid and (syl[0] + syl[-1]) % 5 == T[mid[syl[1:-1]]]:
                p = mid[syl[1:-1]]
            else: continue
            found = True
            suf = [10 ** 9] * (m + 1)
            for j in range(m - 1, -1, -1): suf[j] = min(suf[j + 1], low[j])
            xb, Xb = [], []
            for i in range(1, m):
                k = h[i]
                if suf[i] < k or k == 0 or k >= len(st): continue
                t = (p + k) % LT
                if t in xpos and st[k - 1] == 5 and st[k] == 3: xb.append(i)
                if t in Xpos and st[k - 1] == 2 and st[k] == 5: Xb.append(i)
            for i in xb:
                for j in Xb:
                    if i != j: pairs.add(((r + i) % m, (r + j) % m))
        unclean += not found
        for i, j in pairs:
            U = ''.join((('x' if q == i else '') + ('X' if q == j else '') + W[q]) for q in range(m))
            Z = cycred(U); out.setdefault(f1c.key(Z), Z); nins += 1
    return set(canon_pq(Z) for Z in out.values()), nins, unclean


def main():
    n0, f0, n1, od = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    os.makedirs(od, exist_ok=True)
    A = words(f0)
    print(f'# start: S({n0}) = {len(A)} words ({f0})')
    for n in range(n0 + 1, n1 + 1):
        t0 = time.time()
        S, nins, unclean = ins(n, A)
        S = sorted(S, key=lambda w: (len(w), w))
        L = 2 * n + 22
        assert all(len(w) <= L for w in S)
        open(os.path.join(od, f'slice_n{n}_ins.txt'), 'w').write('\n'.join(S) + '\n')
        bylen = sorted(Counter(len(w) for w in S).items()); byy = sorted(Counter(sum(c in 'yY' for c in w) for w in S).items())
        print(f'n={n}: |S(n)| = {len(S)} (4904 + 500(n-9) = {4904 + 500 * (n - 9)}); insertion pairs {nins}; words of S(n-1) without '
              f'a clean rotation {unclean}; max length {max(len(w) for w in S)} <= L = {L}; {time.time() - t0:.0f} s')
        print(f'   by length: {" ".join(f"{a}:{b}" for a, b in bylen)}')
        print(f'   by y-letters: {" ".join(f"{a}:{b}" for a, b in byy)}')
        sys.stdout.flush()
        A = S


if __name__ == '__main__':
    main()
