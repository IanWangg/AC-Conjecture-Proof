"""Round 55 twfam: characters of Gbar5/<<r>> = <a, b | a^5, b^2, r> in characteristic 0 (trace algebra over Q(s)[p],
s = tr A, tr B = 0, p = tr AB), and the rotation-number test of Theorem C's side condition D^eps3 r^k ~ C^e in
Gt = Gbar5/[Gbar5, <<r>>] at every SL(2,R) character, through the N-fold covers of PSL(2,R) (N coprime to 10).
Invariant: J = (Theta(u~) - Theta(v~))/pi - alpha0*dsa/5 - beta0*dsb/2, where u = D^eps3 r^k, v = C^e (normal-form words),
~ = evaluation in the universal cover of SL(2,R) with fixed lifts of A, B, Theta = lifted rotation at a fixed point,
a~^5 = z^alpha0, b~^2 = z^beta0 (z = (-I, pi)), dsa / dsb = a-exponent / b-count differences of the words.
J != 0 proves D^eps3 r^k !~ C^e in Gt (a homomorphism Gt -> SL~/<z^N> separates for every prime N not dividing 10 J).
usage: python3 experiments/round55_twfam_rot.py SIDE t2 [t2 ...]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
from round53_twfam_lib import image, C5, gmul, ginv
from round55_twfam_cent import specs, rows, gpow
mp.mp.dps = 60

def padd(P, Q):
    n = max(len(P), len(Q)); return [(P[i] if i < len(P) else 0) + (Q[i] if i < len(Q) else 0) for i in range(n)]
def pscale(P, c): return [c * x for x in P]
def pmul(P, Q):
    out = [0] * (len(P) + len(Q) - 1)
    for i, x in enumerate(P):
        for j, y in enumerate(Q): out[i + j] += x * y
    return out
PX = [0, 1]   # the polynomial p

def table(s):
    """products e_i e_j in the basis (1, A, B, AB), coefficients polynomials in p"""
    one = [1]; z = [0]
    T = {}
    E = lambda c0, c1, c2, c3: (c0, c1, c2, c3)
    T[(1, 1)] = E([-1], [s], z, z)
    T[(1, 2)] = E(z, z, z, one)
    T[(1, 3)] = E(z, z, [-1], [s])
    T[(2, 1)] = E(PX, z, [s], [-1])
    T[(2, 2)] = E([-1], z, z, z)
    T[(2, 3)] = E([-s], one, PX, z)
    T[(3, 1)] = E(z, PX, one, z)
    T[(3, 2)] = E(z, [-1], z, z)
    T[(3, 3)] = E([-1], z, z, PX)
    return T

def amul(X, Y, T):
    out = [[0], [0], [0], [0]]
    for i in range(4):
        for j in range(4):
            if all(c == 0 for c in X[i]) or all(c == 0 for c in Y[j]): continue
            c = pmul(X[i], Y[j])
            if i == 0: prod = [[0]] * 4; prod = [[0], [0], [0], [0]]; prod[j] = [1]
            elif j == 0: prod = [[0], [0], [0], [0]]; prod[i] = [1]
            else: prod = list(T[(i, j)])
            for k in range(4): out[k] = padd(out[k], pmul(c, prod[k]))
    return out

def word_alg(g, s):
    T = table(s)
    A = [[0], [1], [0], [0]]; B = [[0], [0], [1], [0]]; I = [[1], [0], [0], [0]]
    Ap = [I]
    for k in range(4): Ap.append(amul(Ap[-1], A, T))
    X = Ap[g[0] % 5]
    for k in g[1:]:
        X = amul(amul(X, B, T), Ap[k % 5], T)
    return X

def trim(P, eps):
    P = list(P)
    while len(P) > 1 and abs(P[-1]) < eps: P.pop()
    return P

def characters(r):
    """list of (s, p, sign) with r(A,B) = sign*I, A^5 = +-I (A != +-I), B^2 = -I, irreducible"""
    out = []
    for j in (1, 2, 3, 4):
        s = 2 * mp.cos(2 * mp.pi * j / 10)
        X = word_alg(r, s)
        P3 = trim(X[3], mp.mpf(10) ** -40)
        if len(P3) == 1: continue
        roots = mp.polyroots(list(reversed(P3)), maxsteps=200, extraprec=200)
        for p in roots:
            vals = [sum(c * p ** i for i, c in enumerate(X[k])) for k in range(4)]
            if max(abs(vals[1]), abs(vals[2]), abs(vals[3])) < mp.mpf(10) ** -30:
                if abs(s * s + p * p - 4) < mp.mpf(10) ** -20: continue   # reducible
                out.append((s, p, int(mp.nint(mp.re(vals[0])))))
    return out

# universal cover of SL(2,R): (M, phi), phi = continuous arg of j(M, i) = c i + d
def mob(M, w): return (M[0] * w + M[1]) / (M[2] * w + M[3])
def umul(X, Y):
    M1, f1 = X; M2, f2 = Y
    M = (M1[0] * M2[0] + M1[1] * M2[2], M1[0] * M2[1] + M1[1] * M2[3], M1[2] * M2[0] + M1[3] * M2[2], M1[2] * M2[1] + M1[3] * M2[3])
    w = mob(M2, mp.mpc(0, 1))
    corr = mp.arg((M1[2] * w + M1[3]) / (M1[2] * mp.mpc(0, 1) + M1[3])) if M1[2] != 0 else mp.mpf(0)
    return (M, f1 + f2 + corr)
def lift(M): return (M, mp.arg(M[2] * mp.mpc(0, 1) + M[3]))
def theta(X):
    """lifted rotation Theta at a fixed point (elliptic: in H; otherwise on the boundary)"""
    M, f = X
    a, b, c, d = M
    tr = a + d
    if c == 0:
        z0 = None
        return f + 0, tr      # j constant = d; Theta = phi
    disc = (a - d) ** 2 + 4 * b * c
    if disc < 0:
        z0 = ((a - d) + mp.sqrt(mp.mpc(disc))) / (2 * c)
        if mp.im(z0) < 0: z0 = mp.conj(z0)
    else:
        z0 = mp.mpc(((a - d) + mp.sqrt(disc)) / (2 * c), mp.mpf(10) ** -45)   # boundary fixed point (approached from H)
    return f + mp.arg((c * z0 + d) / (c * mp.mpc(0, 1) + d)), tr
def ueval(g, Al, Bl):
    Ap = [lift((mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)))]
    for k in range(4): Ap.append(umul(Ap[-1], Al))
    X = Ap[g[0] % 5]
    for k in g[1:]: X = umul(umul(X, Bl), Ap[k % 5])
    return X

def real_pair(s, p):
    """real A, B in SL(2,R) with tr A = s, tr B = 0, tr AB = p (requires p^2 > 4 - s^2)"""
    A = (mp.mpf(0), mp.mpf(-1), mp.mpf(1), s)
    u = s * p / (4 - s * s)
    S = p + s * u; disc = S * S - 4 * (1 + u * u)
    v = (S + mp.sqrt(disc)) / 2; w = -(1 + u * u) / v
    B = (u, v, w, -u)
    assert abs(B[0] * B[3] - B[1] * B[2] - 1) < 1e-40 and abs((A[0] * B[0] + A[1] * B[2] + A[2] * B[1] + A[3] * B[3]) - p) < 1e-40
    return A, B

if __name__ == '__main__':
    side = int(sys.argv[1]); name = 'rho5phi' if side == 2 else 'rho5'
    Cn = image(C5, 'rho5')
    for t2 in sys.argv[2:]:
        r = image(t2, name)
        chars = characters(r)
        print(f'# t2 = {t2} side {side}: {len(chars)} irreducible characters (s = tr A, p = tr AB, r = sign*I)')
        for (s, p, sg) in chars:
            kind = 'complex'
            if abs(mp.im(p)) < 1e-30:
                p = mp.re(p)
                kind = 'SL2R' if p * p > 4 - s * s else 'SU2'
            print(f'CHAR s = {mp.nstr(s, 8)} p = {mp.nstr(p, 12)} r = {sg:+d}I {kind}')
            if kind != 'SL2R': continue
            A, B = real_pair(s, p)
            Al, Bl = lift(A), lift(B)
            a5 = Al
            for _ in range(4): a5 = umul(a5, Al)
            b2 = umul(Bl, Bl)
            alpha0 = theta(a5)[0] / mp.pi; beta0 = theta(b2)[0] / mp.pi
            rt = theta(ueval(r, Al, Bl))[0] / mp.pi
            print(f'   alpha0 = {mp.nstr(alpha0, 10)}, beta0 = {mp.nstr(beta0, 10)}, r~ = z^{mp.nstr(rt, 10)}')
            for spec in specs(t2):
                d2, rws = rows(spec)
                D = image(d2, name)
                for (e3, k, e1, e2) in rws:
                    e = e2 if side == 2 else e1
                    u = gmul(gpow(D, e3), gpow(r, k), 5); v = gpow(Cn, e)
                    tu, tru = theta(ueval(u, Al, Bl)); tv, trv = theta(ueval(v, Al, Bl))
                    dsa = sum(u) - sum(v); dsb = (len(u) - 1) - (len(v) - 1)
                    J = (tu - tv) / mp.pi - alpha0 * dsa / 5 - beta0 * dsb / 2
                    print(f'   ROW {spec.split(":")[1]}:{spec.split(":")[2]} (eps3,k,e)=({e3},{k},{e}) tr u = {mp.nstr(tru, 10)} tr v = {mp.nstr(trv, 10)} J = {mp.nstr(J, 15)}')
