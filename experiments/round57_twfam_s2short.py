#!/usr/bin/env python3
"""Round 57 twfam: shorter N3 elements for survivor 2 (t2 = XXXYXXXYXXYXXYXXYXXYXXY, frame beta = (Xy, YxYxx), P' = 5).

Observation (proved): beta^-1 = (xxy, xxyx), so with P5 = (xxy)^5 and Q2 = (xxyx)^2 (beta(P5) = x^5, beta(Q2) = y^2) every word
        m = g P5^e g^-1 . h Q2^e h^-1   (e = +-1)      and every commutator [g, P5^e], [g, Q2^e]
lies in N3 = <<t2>>: beta(m) has trivial image in Gbar5 = Z/5 * Z/2 and abelianisation in Z (5, 2), which is exactly the
membership test of N_T = <<x^5 y^2>> (Round 53 library in_normal), and N3 = beta^-1(N_T).  Their rho5phi-images lie in
H2 = rho5phi(N3), free on gamma_1..gamma_4 (Round 56, section 1.1; round56_twfam_h2fold.to_h2 rewrites).  A tracked Nielsen
reduction that keeps, for every element of H2 reached, the expression of least TOTAL LETTER LENGTH (Round 56 minimised the
number of conjugates) writes the targets (a^j b)^2 (nf j.j.0, j = 1..4) as products of these short elements; the lifted
product m is asserted to lie in N3 and to have exactly the target image.
usage: [EXTRA=FILE] [WITHT2=1] python3 experiments/round57_twfam_s2short.py OUTFILE R [cap]   (R: radius of the conjugator
       ball; EXTRA: further N3 words, e.g. the 'S' lines of certificates/round56_twfam_s2_n3.txt; WITHT2: conjugates of t2)
output: lines "M rho5phi nf len word" (the format read by round55_twfam_build.py --mw2)"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, image, apply, in_normal
from round54_twfam_exact import fmul, finv, fred
from round56_twfam_h2fold import to_h2

BETA = ('Xy', 'YxYxx')
P5 = 'xxy' * 5
Q2 = 'xxyx' * 2


def ball(R):
    out = ['']
    fr = ['']
    for _ in range(R):
        nf = []
        for w in fr:
            for c in 'xXyY':
                v = red(w + c)
                if len(v) == len(w) + 1:
                    nf.append(v)
        out += nf
        fr = nf
    return out


def comm(a, b): return red(a + b + inv(a) + inv(b))


def in_N3(m): return in_normal(cred(apply(BETA, m)), 5)


def main():
    outf, R = sys.argv[1], int(sys.argv[2])
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 800
    t0 = time.time()
    gens = {}
    B = ball(R)
    cands = []
    for g in B:
        for e in (1, -1):
            Pe = P5 if e == 1 else inv(P5)
            Qe = Q2 if e == 1 else inv(Q2)
            cands.append(comm(g, Pe)); cands.append(comm(g, Qe))
            for h in B:
                cands.append(red(g + Pe + inv(g) + h + Qe + inv(h)))
    if os.environ.get('EXTRA'):      # further N3 words (lines 'S|M rho5phi nf len word'), conjugated by the ball
        for ln in open(os.environ['EXTRA']):
            tk = ln.split()
            if len(tk) == 5 and tk[0] in 'SM' and tk[1] == 'rho5phi':
                assert in_N3(tk[4])
                for g in B:
                    cands.append(red(g + tk[4] + inv(g)))
    if os.environ.get('WITHT2'):
        for g in B:
            cands.append(red(g + 'XXXYXXXYXXYXXYXXYXXYXXY' + inv(g)))
    for m in cands:
        if not m:
            continue
        cw = to_h2(image(m, 'rho5phi'))
        assert cw is not None
        k = tuple(cw)
        if not k:
            continue
        ki = tuple(finv(list(cw)))
        if k in gens and len(gens[k]) <= len(m):
            continue
        if ki in gens and len(gens[ki]) <= len(m):
            continue
        gens[k] = m
    print(f'# {len(cands)} candidate N3 words, {len(gens)} distinct images in H2 ({time.time() - t0:.1f}s); '
          f'shortest gamma-lengths {sorted(len(k) for k in gens)[:12]}')
    # weighted Nielsen: pool[cw] = (weight, F-word)
    pool = {}
    for k, m in gens.items():
        pool[k] = (len(m), m)
        ki = tuple(finv(list(k)))
        if ki not in pool or pool[ki][0] > len(m):
            pool[ki] = (len(m), inv(m))
    best = {}
    for it in range(40):
        items = sorted(pool.items(), key=lambda kv: (len(kv[0]), kv[1][0]))[:cap]
        new = {}
        for (ci, (wi, mi)) in items:
            for (cj, (wj, mj)) in items:
                if ci == cj:
                    continue
                pr = fmul(list(ci), list(cj))
                if 0 < len(pr) < max(len(ci), len(cj)) or (len(pr) == 1 and len(ci) + len(cj) > 1):
                    k = tuple(pr)
                    if (k in pool and pool[k][0] <= wi + wj // 4) or (k in new and new[k][0] <= wi + wj // 4):
                        continue
                    mm = red(mi + mj)
                    wgt = len(mm)
                    if (k not in pool or pool[k][0] > wgt) and (k not in new or new[k][0] > wgt):
                        new[k] = (wgt, mm)
        changed = False
        for k, v in new.items():
            if k not in pool or pool[k][0] > v[0]:
                pool[k] = v; changed = True
                ki = tuple(finv(list(k)))
                if ki not in pool or pool[ki][0] > v[0]:
                    pool[ki] = (v[0], inv(v[1]))
        lets = {l: pool[(l,)] for l in (1, -1, 2, -2, 3, -3, 4, -4) if (l,) in pool}
        if len(lets) == 8:
            cur = {l: len(lets[l][1]) for l in (1, 2, 3, 4)}
            if cur == best:
                break
            best = cur
            print(f'#   pass {it + 1}: basis letters reached, reduced lengths {cur} ({time.time() - t0:.1f}s)')
        if not changed:
            break
    assert len(lets) == 8, 'basis not reached'
    with open(outf, 'w') as f:
        for j in (1, 2, 3, 4):
            h = [j, j, 0]
            cw = to_h2(h)
            m = red(''.join(lets[l][1] for l in cw))
            assert image(m, 'rho5phi') == [k % 5 for k in h], 'wrong image'
            assert in_N3(m), 'not in N3'
            print(f'  target {j}.{j}.0: |m| = {len(m)} (Round 56: {[644, 1314, 2000, 2630][j - 1]})')
            f.write(f'M rho5phi {j}.{j}.0 {len(m)} {m}\n')
    print('wrote', outf)


if __name__ == '__main__':
    main()
