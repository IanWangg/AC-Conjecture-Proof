"""Round 53 twfam: explicit type A member of W_t with the third T(2,5)-partner t2 = XXXXYXXYXXYXXYXXY
(frame beta = (xxxxxy, YXXXXXYXXXXXX), beta^-1 = (YXX, xxyxxyxxyxxyxxyx)); constructive check of the criterion
(research/round-53-twfam.md, Section 4).  Base w0 = d2 = beta^-1(c5) (ab (-7,-3): type A, eps3 = 1, k = 0), so beta(w0) = c5.
(1) steer rho5(w) to rho5(c5) with A1 = [n_t, n3a] in [N_t, N3];  (2) steer rho5phi(w) to rho5(c5) (e2 = +1) with
A2 = [n_T, n3b] in [N_T, N3], N3 = <<t2>>.  n3a: element of N3 with a 1-b rho5 image (nsearch.search);
n3b: element of N3 with rho5phi image b a^i b a^i (pool search; H = rho5phi(N3) is the kernel of Gbar_5 -> D10).
usage: python3 experiments/round53_twfam_build5.py OUTFILE"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import *
from round53_twfam_nsearch import lift, cyc_form, search
from round53_twfam_steer import steer_fast
import round53_twfam_pool as POOL
T2N = 'XXXXYXXYXXYXXYXXY'
BETA, BETAINV = ('xxxxxy', 'YXXXXXYXXXXXX'), ('YXX', 'xxyxxyxxyxxyxxyx')
def in_N3n(u): return in_NT(cred(apply(BETA, u)))
def build(log=print):
    assert apply(BETA, BETAINV[0]) == 'x' and apply(BETA, BETAINV[1]) == 'y'
    d2 = red(apply(BETAINV, C5)); assert red(apply(BETA, d2)) == red(C5)
    w0 = cred(d2)
    log(f'base |w0| = {len(w0)}, ab = {ab(w0)}, keys (C5, phi C5) = {keys(w0)[:2]}, beta(w0) in C5: {member(cred(apply(BETA, w0)), C5, "rho5", None) if False else "exact (beta(d2) = c5)"}')
    nt = red('x' + t + 'X' + 'xxx' + t + 'XXX'); assert in_Nt(nt) and image(nt, 'rho5') == [1]
    t0 = time.time()
    W = search(T2N, 'rho5', lambda C: len(C) - 1 <= 1 and not (len(C) == 1 and C[0] % 5 == 0), 200, 10, verbose=False)
    assert W and in_N3n(W)
    q, Cc = cyc_form(image(W, 'rho5'), 5); Lq = lift(q, 'rho5'); n3a = red(inv(Lq) + W + Lq)
    assert in_N3n(n3a)
    A1 = comm(nt, n3a); assert in_Nt(A1) and in_N3n(A1)
    log(f'n3a: |n3a| = {len(n3a)}, rho5 image {image(n3a, "rho5")}; A1: |A1| = {len(A1)}, rho5 image {image(A1, "rho5")} ({time.time() - t0:.1f}s)')
    S2 = 'xYYxxxxyyxyyyxyXYYxyXYYYXyy'; assert in_NT(S2) and image(S2, 'rho5phi') == [2, 0]
    def good(C):
        return POOL.nbC(C) == 2 and (C[1] - C[2]) % 5 == 0 and C[1] % 5 != 0
    pool = POOL.beam_pool(T2N, 'rho5phi', 150, 6, 400)
    found = []
    for g in range(3):
        newpool, fnd = POOL.combine(pool, 'rho5phi', good, 400)
        found += fnd
        if found: break
        merged = {tuple(st[2]): st for st in pool}
        for st in newpool:
            k = tuple(st[2])
            if k not in merged or len(merged[k][0]) > len(st[0]): merged[k] = st
        pool = sorted(merged.values(), key=lambda st: (POOL.nbC(st[2]), len(st[0])))[:400]
    if not found:
        log('no n3b found'); return None
    ln, Wn, qq, Cn = sorted(found)[0]
    n3b = POOL.realize_C(Wn, qq, 'rho5phi') if False else Wn
    assert in_N3n(n3b)
    log(f'n3b: |n3b| = {len(n3b)}, rho5phi image {image(n3b, "rho5phi")} ({time.time() - t0:.1f}s)')
    A2 = comm(S2, n3b); assert in_NT(A2) and in_N3n(A2)
    log(f'A2: |A2| = {len(A2)}, rho5phi image {image(A2, "rho5phi")}')
    tg = cyc_exps(image(C5, 'rho5'), 5)[0]
    at1 = [(A1, image(A1, 'rho5')), (inv(A1), image(inv(A1), 'rho5'))]
    # extra (1)-atoms: [t2^{+-1}, g] (in N3, ab 0; they move rho5phi(w) only inside [Gbar_5, H], which step (2) absorbs)
    for e in (T2N, inv(T2N)):
        for g in ('x', 'y', 'X', 'Y', 'xy', 'yx'):
            a_ = comm(e, g); at1.append((a_, image(a_, 'rho5'))); at1.append((inv(a_), image(inv(a_), 'rho5')))
    at2 = [(A2, image(A2, 'rho5phi')), (inv(A2), image(inv(A2), 'rho5phi'))]
    w1, _ = steer_fast(w0, 'rho5', at1, [tg], log=log)
    log(f'after (1): |w| = {len(w1)}, keys = {keys(w1)[:2]}')
    if not keys(w1)[0]:
        log('(1)-steering failed'); return None
    w2, _ = steer_fast(w1, 'rho5phi', at2, [tg], log=log)
    log(f'after (2): |w| = {len(w2)}, keys = {keys(w2)[:2]}, ab = {ab(w2)}, in N3-coset of d2: {in_N3n(red(w2 + inv(w0)))}')
    return w2
if __name__ == '__main__':
    t0 = time.time()
    w = build()
    if w:
        k = keys(w)
        print('time', round(time.time() - t0, 1), 's; W_t member:', k[0] and k[1], 'ab', ab(w))
        open(sys.argv[1], 'w').write(w + '\n')
