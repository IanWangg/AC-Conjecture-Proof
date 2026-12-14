#!/usr/bin/env python3
"""Round 36, track family: second checks for the T(2,5)-side (f1) half of (E_n) (research/round-36-family.md §1).

Gbar = Z/5 * Z/2 (x -> a, y -> b).  f1 key cbar_n = 4.(332)^{n-2}.33.4.(322)^{n-2}.3 (a-syllables in Z/5).

  key     : the key formula against the Gbar-image of the f1 representative of round35_family_efam.py, n = 4..NK.
  christ  : Christoffel facts used in the proof for all slopes 2 < a/b <= 5/2, 2 <= b <= BCH:
            (C1) p = xwy = x w2 x y w1 y, q = x w1 y, q' = x w2 y, w1, w2 palindromes;
            (F1) lcp(q', p) = |q'|-1, (F2) lcs(q, p) = |q|-1;
            (R)  runs: r(q) = pref_{b_q} r(p), r(w1) = suff_{b_q} r(p), r(x w2 x) = pref_{b_q'} r(p);
            (I)  3-runs isolated in the cyclic run sequences of p, p^s q (s >= 1, slope != 5/2) and p^j q' (j >= 1);
            (T2) for 1 <= A <= 4, 2 <= m <= 5 the free cyclic reduction of p^A q p^-m q equals P'N' with
                 P' = x y w1 y p^{A-1} x, N'^-1 = y p^{m-2} x w2 x y, and its Gbar syllables are
                 [1, r(w1) r(p)^{A-1}, 1, neg rev(r(p)^{m-2} pref_{b_q'} r(p))];
            (G1) generic T(m) case (I.1): s >= 1, j = -(nu+s) >= 2: P' = x y w1 y p^{s-1} q (p^s q)^{m-3} p^s x,
                 N'^-1 = y p^{j-2} x w2 x y;
            (G2) generic T(m) case (II.1): k = nu+s >= 1, s <= -2: P' = x y w1 y p^{k-1} x,
                 N'^-1 = y p^{|s|-1} q' (p^{|s|-1} q')^{m-3} p^{|s|-2} x w2 x y.
  brute2  : all T(2,.) words gamma^A eta gamma^B eta at F-slopes with b <= B2, |A|,|B| <= R2, n = 4..N2: list all
            Gbar-solutions (expected: exactly u = (7,+-3), (A,B) in {(n-1,-n), (-n,n-1)}).
  bruteM  : all T(m,.) words gamma^{nu+s} eta (gamma^s eta)^{m-1}, 3 <= m <= MM, 3 <= |nu| <= NU, |s| <= SM, F-slopes
            with b <= BM, n = 4..N2 (expected: none).
  nongen  : the two non-generic T(m) shapes p^-j q^m and p^nu q'^-m (j, nu >= 3, m >= 3) at F-slopes with b <= BNG,
            all exponents up to the size of the target (expected: none).
usage: python3 -B experiments/round36_family_f1check.py [--nk 60] [--bch 300] [--b2 12] [--r2 22] [--n2 12]
                                                       [--mm 7] [--nu 14] [--sm 8] [--bm 7] [--bng 40]
"""
import argparse
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round28_finiteness_fp import FP, basis_for_slope, christoffel, left_parent  # noqa: E402
from round35_family_efam import families  # noqa: E402

G = FP(5, 2)


def red(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


def inv(w):
    return ''.join(c.swapcase() for c in reversed(w))


def cycred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == w[-1].swapcase():
        w = w[1:-1]
    return w


def key_syll(n):
    return [4] + [3, 3, 2] * (n - 2) + [3, 3, 4] + [3, 2, 2] * (n - 2) + [3]


def syl_to_core(s):
    core = []
    for e in s:
        core.append((0, e % 5))
        core.append((1, 1))
    return core


def neck(core):
    return G.necklace(core)


def gcore(word):
    _, c = G.cyc(G.word(word))
    return c


def runs(w):
    """x-run lengths of a positive word in x, y (y isolated), one per y, assuming w ends with y."""
    out, k = [], 0
    for ch in w:
        if ch == 'x':
            k += 1
        else:
            out.append(k)
            k = 0
    assert k == 0
    return out


def neg(seq):
    return [(-e) % 5 for e in seq]


def syllables_of_core(core):
    """a-exponents in order for a cyclic core alternating a^e, b."""
    return [e for f, e in core if f == 0]


def check_key(nk):
    bad = 0
    for n in range(4, nk + 1):
        rep1 = families(n)[1][3]
        if neck(gcore(rep1)) != neck(syl_to_core(key_syll(n))):
            bad += 1
            print('KEY MISMATCH n =', n)
        # not a proper power: two 4's at distance 3n-4 / 3n-5
    print(f'[key] n = 4..{nk}: formula 4.(332)^(n-2).33.4.(322)^(n-2).3 matches the f1 representative; '
          f'mismatches {bad}')
    return bad == 0


def lcp(a, b):
    k = 0
    while k < len(a) and k < len(b) and a[k] == b[k]:
        k += 1
    return k


def lcs(a, b):
    return lcp(a[::-1], b[::-1])


def isolated3(seq):
    n = len(seq)
    return all(not (seq[i] == 3 and seq[(i + 1) % n] == 3) for i in range(n))


def syl_seq_cyclic_of_word(w):
    """Gbar a-syllables of the cyclic word w (in Z/5) starting at a canonical point: returns list."""
    return syllables_of_core(gcore(w))


def cyc_eq(s, t):
    if len(s) != len(t):
        return False
    tt = t + t
    return any(tt[i:i + len(s)] == s for i in range(len(t))) if s else True


def check_christ(bch):
    nsl = 0
    bad = 0
    for b in range(2, bch + 1):
        for a in range(2 * b + 1, (5 * b) // 2 + 1):
            if math.gcd(a, b) != 1:
                continue
            nsl += 1
            p, q = basis_for_slope(a, b)
            qp = p[len(q):]
            ok = True
            w, w1, w2 = p[1:-1], q[1:-1], qp[1:-1]
            ok &= p == 'x' + w + 'y' and q == 'x' + w1 + 'y' and qp == 'x' + w2 + 'y'
            ok &= w == w1 + 'yx' + w2 == w2 + 'xy' + w1
            ok &= w1 == w1[::-1] and w2 == w2[::-1]
            ok &= lcp(qp, p) == len(qp) - 1 and lcs(q, p) == len(q) - 1
            rp, rq, rw1 = runs(p), runs(q), runs(w1 + 'y')
            bq, bqp = q.count('y'), qp.count('y')
            ok &= rq == rp[:bq] and rw1 == rp[len(rp) - bq:] and runs('x' + w2 + 'xy') == rp[:bqp]
            ok &= isolated3(rp) and isolated3(runs(p * 3 + qp))
            if (a, b) != (5, 2):
                ok &= isolated3(runs(p * 2 + q)) and isolated3(runs(p + q))
            # (T2) remnant formula
            for A in range(1, 5):
                for m in range(2, 6):
                    W = p * A + q + inv(p) * m + q
                    red_c = cycred(W)
                    Pp = 'xy' + w1 + 'y' + p * (A - 1) + 'x'
                    Ni = 'y' + p * (m - 2) + 'x' + w2 + 'xy'
                    cand = Pp + inv(Ni)
                    ok &= cyc_eq(list(red_c), list(cand))
                    syl = syl_seq_cyclic_of_word(W)
                    pred = [1] + rw1 + rp * (A - 1) + [1] + neg((rp * (m - 2) + rp[:bqp])[::-1])
                    ok &= cyc_eq(syl, pred)
            # (G1) generic T(m) case (I.1)
            for s in range(1, 3):
                for j in range(2, 4):
                    for m in range(3, 5):
                        W = (p * s + q) * (m - 1) + inv(p) * (j - 1) + inv(qp)
                        red_c = cycred(W)
                        Pp = 'xy' + w1 + 'y' + p * (s - 1) + q + (p * s + q) * (m - 3) + p * s + 'x'
                        Ni = 'y' + p * (j - 2) + 'x' + w2 + 'xy'
                        ok &= cyc_eq(list(red_c), list(Pp + inv(Ni)))
            # (G2) generic T(m) case (II.1)
            for k in range(1, 3):
                for s in range(2, 4):
                    for m in range(3, 5):
                        W = p * k + q + (inv(p) * (s - 1) + inv(qp)) * (m - 1)
                        red_c = cycred(W)
                        Pp = 'xy' + w1 + 'y' + p * (k - 1) + 'x'
                        Ni = 'y' + p * (s - 1) + qp + (p * (s - 1) + qp) * (m - 3) + p * (s - 2) + 'x' + w2 + 'xy'
                        ok &= cyc_eq(list(red_c), list(Pp + inv(Ni)))
            if not ok:
                bad += 1
                print('CHRIST FAIL', (a, b))
    print(f'[christ] {nsl} slopes 2 < a/b <= 5/2, 2 <= b <= {bch}: (C1),(F1),(F2),(R),(I),(T2),(G1),(G2) '
          f'failures {bad}')
    return bad == 0


def F_slopes(bmax):
    out = []
    for b in range(1, bmax + 1):
        for a in range(b, (5 * b) // 2 + 1):
            if math.gcd(a, b) == 1:
                out.append((a, b))
                out.append((a, -b))
    return out


def targets(n):
    return neck(syl_to_core(key_syll(n)))


def check_brute2(b2, r2, n2):
    tg = {n: targets(n) for n in range(4, n2 + 1)}
    L = {n: 2 * (6 * n - 7) for n in tg}
    sols = []
    ntest = 0
    for (a, b) in F_slopes(b2):
        p, q = basis_for_slope(a, b)
        pb, qb = G.word(p), G.word(q)
        pw = {k: G.pw(pb, k) for k in range(-r2, r2 + 1)}
        for A in range(-r2, r2 + 1):
            for B in range(-r2, r2 + 1):
                ntest += 1
                _, core = G.cyc(G.mul(pw[A], qb, pw[B], qb))
                for n in tg:
                    if len(core) == L[n] and neck(core) == tg[n]:
                        sols.append((n, (a, b), A, B))
    bad = [s for s in sols if not (abs(s[1][0]) == 7 and abs(s[1][1]) == 3 and
                                   (s[2], s[3]) in ((s[0] - 1, -s[0]), (-s[0], s[0] - 1)))]
    per_n = {n: sum(1 for s in sols if s[0] == n) for n in tg}
    print(f'[brute2] {ntest} words (b <= {b2}, |A|,|B| <= {r2}), n = 4..{n2}: solutions per n {per_n}; '
          f'unexpected {len(bad)}')
    for s in bad:
        print('  UNEXPECTED', s)
    return not bad and all(v == 4 for v in per_n.values())


def check_bruteM(mm, nu_max, sm, bm, n2):
    tg = {n: targets(n) for n in range(4, n2 + 1)}
    L = {n: 2 * (6 * n - 7) for n in tg}
    hits, ntest = [], 0
    for (a, b) in F_slopes(bm):
        p, q = basis_for_slope(a, b)
        pb, qb = G.word(p), G.word(q)
        blk = {k: G.mul(G.pw(pb, k), qb) for k in range(-(nu_max + sm), nu_max + sm + 1)}
        for m in range(3, mm + 1):
            for s in range(-sm, sm + 1):
                rest = G.pw(blk[s], m - 1)
                for nu in list(range(3, nu_max + 1)) + list(range(-nu_max, -2)):
                    ntest += 1
                    _, core = G.cyc(G.mul(blk[nu + s], rest))
                    for n in tg:
                        if len(core) == L[n] and neck(core) == tg[n]:
                            hits.append((n, (a, b), m, nu, s))
    print(f'[bruteM] {ntest} T(m>=3) words (b <= {bm}, m <= {mm}, 3 <= |nu| <= {nu_max}, |s| <= {sm}), '
          f'n = 4..{n2}: solutions {len(hits)}')
    for h in hits[:20]:
        print('  HIT', h)
    return not hits


def check_nongen(bng, n2):
    """p^-j q^m and p^nu q'^-m: exponents up to what the target length allows (each extra block adds >= 1
    syllable to the cyclically reduced word once j, m exceed 3, so a generous bound 6n is used)."""
    tg = {n: targets(n) for n in range(4, n2 + 1)}
    L = {n: 2 * (6 * n - 7) for n in tg}
    hits, ntest = [], 0
    for b in range(2, bng + 1):
        for a in range(2 * b + 1, (5 * b) // 2 + 1):
            if math.gcd(a, b) != 1:
                continue
            p, q = basis_for_slope(a, b)
            qp = p[len(q):]
            pb, qb, qpb = G.word(p), G.word(q), G.word(qp)
            lim = 6 * n2
            jmax = max(3, lim // max(1, b) + 3)
            mmax_q = max(3, lim // max(1, q.count('y')) + 3)
            mmax_qp = max(3, lim // max(1, qp.count('y')) + 3)
            for j in range(3, jmax + 1):
                pj = G.pw(pb, -j)
                for m in range(3, mmax_q + 1):
                    ntest += 1
                    _, core = G.cyc(G.mul(pj, G.pw(qb, m)))
                    for n in tg:
                        if len(core) == L[n] and neck(core) == tg[n]:
                            hits.append(('p^-j q^m', n, (a, b), j, m))
                for m in range(3, mmax_qp + 1):
                    ntest += 1
                    _, core = G.cyc(G.mul(G.pw(pb, j), G.pw(qpb, -m)))
                    for n in tg:
                        if len(core) == L[n] and neck(core) == tg[n]:
                            hits.append(('p^nu qp^-m', n, (a, b), j, m))
    print(f'[nongen] {ntest} words p^-j q^m, p^nu q\'^-m (2 < a/b <= 5/2, b <= {bng}), n = 4..{n2}: '
          f'solutions {len(hits)}')
    for h in hits[:20]:
        print('  HIT', h)
    return not hits


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--nk', type=int, default=60)
    ap.add_argument('--bch', type=int, default=300)
    ap.add_argument('--b2', type=int, default=12)
    ap.add_argument('--r2', type=int, default=22)
    ap.add_argument('--n2', type=int, default=12)
    ap.add_argument('--mm', type=int, default=7)
    ap.add_argument('--nu', type=int, default=14)
    ap.add_argument('--sm', type=int, default=8)
    ap.add_argument('--bm', type=int, default=7)
    ap.add_argument('--bng', type=int, default=40)
    ap.add_argument('--only', default='')
    a = ap.parse_args()
    ok = True
    parts = a.only.split(',') if a.only else ['key', 'christ', 'brute2', 'bruteM', 'nongen']
    if 'key' in parts:
        ok &= check_key(a.nk)
    if 'christ' in parts:
        ok &= check_christ(a.bch)
    if 'brute2' in parts:
        ok &= check_brute2(a.b2, a.r2, a.n2)
    if 'bruteM' in parts:
        ok &= check_bruteM(a.mm, a.nu, a.sm, a.bm, a.n2)
    if 'nongen' in parts:
        ok &= check_nongen(a.bng, a.n2)
    print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
