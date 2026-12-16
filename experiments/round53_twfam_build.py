"""Round 53 twfam: explicit type B member of W_t with the third partner t2'' = XXYXXYXXYXXYXyxxyXY (frame alpha'' = (xxy, YXYXX)).
Construction (Round 53, Section 1):  w = d2'' * tau * (atoms), where
  d2'' = alpha''^-1(c7)  (alpha''^-1 = (x -> xyx, y -> XYXXY)), so alpha''(d2'') = c7 exactly: condition (3) holds;
  tau  = g t2''^-1 g^-1 (g = XYXYX) in N3 = <<t2''>>: condition (3) still holds and ab w = (3, 1) (type B);
  (1) w in C5 (w = conj c5 mod N_T): steer rho5(w) with A1 = [n_t, n3a] in [N_t, N3]   (invisible mod N_t and mod N3);
  (2) phi(w) in C5 (w = conj d mod N_t): steer rho5phi(w) with A2 = [n_T, n3b] in [N_T, N3] (invisible mod N_T and mod N3).
Since A1 lies in N_t (killed by rho5phi) and A2 lies in N_T (killed by rho5), the two steerings are independent.
Ingredients (explicit words, each checked here): n_t = (x t X)(x^3 t X^3) in N_t with rho5-image a; n3a in N3 with rho5-image b a^2
(round53_twfam_nsearch.py S1, conjugated); n_T in N_T with rho5phi-image a^2 b (nsearch S2); n3b in N3 with rho5phi-image
b a^3 b a^2 (round53_twfam_pool.py).
usage: python3 experiments/round53_twfam_build.py OUTFILE [g]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import *
from round53_twfam_nsearch import lift, cyc_form
from round53_twfam_steer import steer, steer_fast
_ING = {}
for _ln in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'round53_twfam_ingredients.txt')):
    if _ln.strip() and not _ln.startswith('#'):
        _k, _v = _ln.split(); _ING[_k] = _v
S1, S2, N3B = _ING['S1'], _ING['S2'], _ING['N3B']
def ingredients(log=print):
    nt = red('x' + t + 'X' + 'xxx' + t + 'XXX')
    assert in_Nt(nt) and image(nt, 'rho5') == [1]
    assert in_N3(S1)
    q, C = cyc_form(image(S1, 'rho5'), 5); L = lift(q, 'rho5')
    n3a = red(inv(L) + S1 + L)
    assert in_N3(n3a) and image(n3a, 'rho5') == [0, 2]
    A1 = comm(nt, n3a)
    assert in_Nt(A1) and in_N3(A1) and image(A1, 'rho5') == [1, 4, 0]
    assert in_NT(S2) and image(S2, 'rho5phi') == [2, 0]
    assert in_N3(N3B) and image(N3B, 'rho5phi') == [0, 3, 2] and ab(N3B) == (0, 0)
    n3b = red('Y' + N3B + 'y')
    A2 = comm(S2, n3b)
    assert in_NT(A2) and in_N3(A2)
    e2, _ = cyc_exps(image(A2, 'rho5phi'), 5); assert len(e2) == 2
    log(f'ingredients: |n_t| = {len(nt)}, |n3a| = {len(n3a)}, |A1| = {len(A1)} (rho5 image {image(A1, "rho5")}); '
        f'|n_T| = {len(S2)}, |n3b| = {len(n3b)}, |A2| = {len(A2)} (rho5phi image {image(A2, "rho5phi")})')
    return A1, A2
def build(g='XYXYX', log=print):
    A1, A2 = ingredients(log)
    w0 = cred(D2PP + red(g + inv(T2PP) + inv(g)))
    log(f'base |w0| = {len(w0)}, ab = {ab(w0)}, keys (C5, phi C5, alpha\'\' C7) = {keys(w0)}')
    tg1 = cyc_exps(image(C5, 'rho5'), 5)[0]                 # det(ab w, (5,2)) = +1 = det(ab c5, (5,2)): target rho5(c5)
    tg2 = cyc_exps(image(inv(C5), 'rho5'), 5)[0]            # det(ab phi(w), (5,2)) = -1: target rho5(c5^-1)
    at1 = [(A1, image(A1, 'rho5')), (inv(A1), image(inv(A1), 'rho5'))]
    at2 = [(A2, image(A2, 'rho5phi')), (inv(A2), image(inv(A2), 'rho5phi'))]
    w1, h1 = steer_fast(w0, "rho5", at1, [tg1], log=log)
    log(f'after (1): |w| = {len(w1)}, keys = {keys(w1)}')
    w2, h2 = steer_fast(w1, "rho5phi", at2, [tg2], log=log)
    log(f'after (2): |w| = {len(w2)}, keys = {keys(w2)}, ab = {ab(w2)}')
    return w2, keys(w2)
if __name__ == '__main__':
    out = sys.argv[1]; g = sys.argv[2] if len(sys.argv) > 2 else 'XYXYX'
    t0 = time.time()
    w, k = build(g)
    print('time', round(time.time() - t0, 1), 's; member:', all(k), 'type B:', ab(w) in ((3, 1), (-3, -1)))
    open(out, 'w').write(w + '\n')
