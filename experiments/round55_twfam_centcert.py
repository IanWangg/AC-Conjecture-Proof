"""Round 55 twfam: certificates for Theorem C's side-2 test in Gt2 = Gbar5/[Gbar5, <<r>>] by 2x2 matrices over F_q, q = 1 mod 4.
A pair (A, B) in SL(2,q) with A^5 = +-I, B^2 = -I, r(A,B) = +-I (round55_twfam_cent.py) gives a^ = i^alpha A, b^ = i B in GL(2,q)
(i^2 = -1, alpha = 0 if A^5 = I, 2 if A^5 = -I) with a^^5 = b^^2 = I and r(a^, b^) scalar, so a -> a^, b -> b^ is a homomorphism
Gt2 -> GL(2,q); tr u(a^,b^) != tr v(a^,b^) proves u !~ v in Gt2 (u = D^eps3 r^k, v = C^e2: the row has no member).
usage: python3 experiments/round55_twfam_centcert.py QMAX t2 [t2 ...] > CERT    (lines: SEP t2 spec eps3 k e2 q a^ b^)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import image, C5, gmul
from round55_twfam_cent import specs, rows, primes, reps, ev, gpow, mm

def hat(A, B, alpha, q):
    i = next(x for x in range(2, q) if x * x % q == q - 1)
    ia = pow(i, alpha, q)
    return tuple(ia * v % q for v in A), tuple(i * v % q for v in B)

def evh(g, Ah, Bh, q):
    Ap = [(1, 0, 0, 1)]
    for _ in range(4): Ap.append(mm(Ap[-1], Ah, q))
    U = Ap[g[0] % 5]
    for k in g[1:]: U = mm(mm(U, Bh, q), Ap[k % 5], q)
    return U

if __name__ == '__main__':
    qmax = int(sys.argv[1])
    qs = [q for q in primes(qmax) if q % 4 == 1 and q % 5 in (1, 4)]
    Cn = image(C5, 'rho5')
    for t2 in sys.argv[2:]:
        r = image(t2, 'rho5phi')
        R = {q: reps(q, r) for q in qs}
        for spec in specs(t2):
            d2, rws = rows(spec)
            D = image(d2, 'rho5phi')
            for (e3, k, e1, e2) in rws:
                u = gmul(gpow(D, e3), gpow(r, k), 5); v = gpow(Cn, e2)
                done = False
                for q in qs:
                    for (A, B, alpha, rI) in R[q]:
                        Ah, Bh = hat(A, B, alpha, q)
                        U = evh(u, Ah, Bh, q); V = evh(v, Ah, Bh, q)
                        if (U[0] + U[3]) % q != (V[0] + V[3]) % q:
                            print(f'SEP {t2} {spec} {e3} {k} {e2} {q} {",".join(map(str, Ah))} {",".join(map(str, Bh))}')
                            done = True; break
                    if done: break
                if not done: print(f'NOSEP {t2} {spec} {e3} {k} {e2} q<={qmax}')
