"""Round 53 twfam: explicit type B member of W_t that also lies in C_7 (third partner t2 = XXXXXXXYY = (y^2 x^7)^-1 with the
identity frame, P' = 7), following the proof of Theorem C (research/round-53-twfam.md, Section 4):
  base w0 = c7 * t2^-1 (eps3 = 1, k = -1, ab (3,1)), so w0 is congruent to c7 mod N3 = <<x^7 y^2>>: condition (3);
  step (1): steer rho5(w) to rho5(c5) (e1 = +1) with A1 = [n_t', T7] in [N_t, N3]  (rho5(N3) = <<a>>, Gbar_5/H_1 = C2);
  step (2): steer rho5phi(w) to rho5(c5^-1) (e2 = -1) with A2 = [n_T, n3b] in [N_T, N3] (Gbar_5/H_2 = 1).
usage: python3 experiments/round53_twfam_build7.py OUTFILE"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import *
from round53_twfam_nsearch import lift, cyc_form, search
from round53_twfam_steer import steer_fast
T7 = 'xxxxxxxyy'; T2N = 'XXXXXXXYY'
def in_N3s(u): return in_normal(cred(u), 7)
def build(log=print):
    t0 = time.time()
    w0 = cred(C7 + inv(T2N))
    log(f'base |w0| = {len(w0)}, ab = {ab(w0)}, w0 in C7: {member(w0, C7, "rho7")}, keys (C5, phi C5) = {keys(w0)[:2]}')
    # n_t' in N_t with rho5-image a single b (times a power of a)
    W = search(t, 'rho5', lambda C: len(C) - 1 == 1, 200, 10, verbose=False)
    assert W and in_Nt(W)
    q, Cc = cyc_form(image(W, 'rho5'), 5); Lq = lift(q, 'rho5'); ntp = red(inv(Lq) + W + Lq)
    assert in_Nt(ntp)
    A1 = comm(ntp, T7); assert in_Nt(A1) and in_N3s(A1)
    log(f"n_t': |n_t'| = {len(ntp)}, rho5 image {image(ntp, 'rho5')}; A1: |A1| = {len(A1)}, rho5 image {image(A1, 'rho5')} ({time.time() - t0:.1f}s)")
    S2 = 'xYYxxxxyyxyyyxyXYYxyXYYYXyy'; assert in_NT(S2) and image(S2, 'rho5phi') == [2, 0]
    W = search(T7, 'rho5phi', lambda C: len(C) - 1 == 1, 200, 10, verbose=False)
    assert W and in_N3s(W)
    q, Cc = cyc_form(image(W, 'rho5phi'), 5); Lq = lift(q, 'rho5phi'); n3b = red(inv(Lq) + W + Lq)
    assert in_N3s(n3b)
    A2 = comm(S2, n3b); assert in_NT(A2) and in_N3s(A2)
    log(f'n3b: |n3b| = {len(n3b)}, rho5phi image {image(n3b, "rho5phi")}; A2: |A2| = {len(A2)}, rho5phi image {image(A2, "rho5phi")} ({time.time() - t0:.1f}s)')
    tg1 = cyc_exps(image(C5, 'rho5'), 5)[0]; tg2 = cyc_exps(image(inv(C5), 'rho5'), 5)[0]
    at1 = [(A1, image(A1, 'rho5')), (inv(A1), image(inv(A1), 'rho5'))]
    at2 = [(A2, image(A2, 'rho5phi')), (inv(A2), image(inv(A2), 'rho5phi'))]
    # step (1) needs more b's than the base has (11 < 17): first insert a few conjugates of A1^{+-1}, then steer down
    import itertools
    w1 = None
    for m in (2, 3, 4):
        for gs in itertools.product(['', 'x', 'y', 'xy', 'yx', 'xx', 'Y'], repeat=m):
            for sg in itertools.product((1, -1), repeat=m):
                ws = w0
                for g, e in zip(gs, sg): ws = cred(ws + red(g + (A1 if e == 1 else inv(A1)) + inv(g)))
                n = len(cyc_exps(image(ws, 'rho5'), 5)[0])
                if n < 19: continue
                try:
                    cand, _ = steer_fast(ws, 'rho5', at1, [tg1], log=lambda *a: None)
                except Exception:
                    continue
                if cand and keys(cand)[0]:
                    w1 = cand; log(f'(1): pre-insertions {list(zip(gs, sg))}, n = {n}; steered |w| = {len(w1)}'); break
            if w1: break
        if w1: break
    if w1 is None: log('(1)-steering failed'); return None
    log(f'after (1): |w| = {len(w1)}, keys = {keys(w1)[:2]}')
    w2, _ = steer_fast(w1, 'rho5phi', at2, [tg2], log=log)
    log(f'after (2): |w| = {len(w2)}, keys = {keys(w2)[:2]}, ab = {ab(w2)}, w in C7: {member(cred(w2), C7, "rho7")}')
    return w2
if __name__ == '__main__':
    t0 = time.time()
    w = build()
    if w:
        k = keys(w)
        print('time', round(time.time() - t0, 1), 's; W_t member:', k[0] and k[1], 'ab', ab(w), 'in C7:', member(cred(w), C7, 'rho7'))
        open(sys.argv[1], 'w').write(w + '\n')
