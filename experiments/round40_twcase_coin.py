#!/usr/bin/env python3
"""Round 40 twcase: the coincidence criterion for (TW-infinity) case 1 (research/round-40-twcase.md section 1).

Proposition C (proved in the report).  Let pi: F2 -> G_P = <x,y | T>, T = x^P y^2, C_P = pi^-1(class of c_P^{+-1}) the base class
(normal frame P), and psi in Aut F2 with psi(t) ~ T' = x^P' y^2.  Then some w in C_P has psi(w) in C_P' iff, in
    Q = <x, y | T', psi(T)>,
the element psi(c_P) is conjugate to c_P'^{+-1}.  (Goursat: the image of F2 in G_P x G_P' under (pi, pi' psi) is the fibre
product over Q.)  So a T(2,P') relator t = psi^-1(T') is a possible second base-type partner of SOME base partner of type P
iff psi(c_P) ~ c_P'^{+-1} in Q_t.  It is an allowed partner iff mu(theta_P')^-1 mu(psi) mu(theta_P) lies in D.

For every T(2,P') word t with |t| <= L (P, P' in {7, 5}) this script decides "allowed", or tries to separate psi(c_P) from
c_P'^{+-1} in Q_t by (a) H_1(Q_t), (b) all transitive permutation actions of degree <= NMAX of G_P' that kill psi(T)
(cycle types), (c) SL(2,q) representations of G_P' that kill psi(T) up to sign (traces).  Unseparated non-allowed t are
reported (a candidate (TW-infinity) failure for some, possibly very long, base partner).
Output lines:  ALLOWED P P' t | SEPAB P P' t | SEPPERM P P' t n ximg yimg | SEPSL2 P P' t q a b | OPENC P P' t
Usage: python3 round40_twcase_coin.py L [NMAX] [QMAX]"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, apply, compose, mat, mmul, minv, ab, WH, ccanon
from round38_twinf_partners import c0, c1, TH, D, dleft, torus_list

CW = {7: c0, 5: c1}
MTH = {P: mat(TH[P]) for P in TH}
DL_I = dleft((1, 0, 0, 1))


def allowed(P, P2, phi):
    F = mmul(mmul(minv(MTH[P2]), mat(phi)), MTH[P])
    return dleft(F) == DL_I


def h1_sep(P2, rel2, a, b):
    """Is ab(a) - eps*ab(b) outside the lattice <ab(x^P2 y^2), ab(rel2)> for both eps?"""
    u = (P2, 2); v = ab(rel2)
    det = u[0] * v[1] - u[1] * v[0]
    if det == 0:
        return False
    for eps in (1, -1):
        A, B = ab(a), ab(b)
        d = (A[0] - eps * B[0], A[1] - eps * B[1])
        # solve d = s u + r v over Z
        s_num = d[0] * v[1] - d[1] * v[0]; r_num = u[0] * d[1] - u[1] * d[0]
        if s_num % det == 0 and r_num % det == 0:
            return False
    return True


def perm_ev(w, A, Ai, B, Bi):
    n = len(A); r = list(range(n))
    for ch in w:
        g = A if ch == 'x' else Ai if ch == 'X' else B if ch == 'y' else Bi
        r = [g[i] for i in r]
    return r


def ctype(p):
    n = len(p); seen = [False] * n; c = []
    for i in range(n):
        if not seen[i]:
            k = 0; j = i
            while not seen[j]:
                seen[j] = True; j = p[j]; k += 1
            c.append(k)
    return sorted(c)


def perm_quotients(P2, NMAX):
    """all transitive pairs (A, B) on n <= NMAX points with A^P2 B^2 = 1, up to the choice of A in a cycle-type class"""
    out = []
    for n in range(2, NMAX + 1):
        def parts(m, mx):
            if m == 0:
                yield []
                return
            for k in range(min(m, mx), 0, -1):
                for rest in parts(m - k, k):
                    yield [k] + rest
        for pt in parts(n, n):
            A = []; pos = 0
            for k in pt:
                A += [pos + (j + 1) % k for j in range(k)]; pos += k
            Ai = [0] * n
            for i, j in enumerate(A): Ai[j] = i
            AP = list(range(n))
            for _ in range(P2): AP = [A[i] for i in AP]
            for B in itertools.permutations(range(n)):
                B2 = [B[B[i]] for i in range(n)]
                if any(B2[AP[i]] != i for i in range(n)):
                    continue
                # transitive
                seen = {0}; st = [0]
                while st:
                    i = st.pop()
                    for j in (A[i], B[i], Ai[i]):
                        if j not in seen: seen.add(j); st.append(j)
                if len(seen) == n:
                    Bi = [0] * n
                    for i, j in enumerate(B): Bi[j] = i
                    out.append((A, Ai, list(B), Bi))
    return out


def sl2_quotients(P2, q):
    """pairs (a, b) in SL(2,q) with a^P2 b^2 = +-I, tr[a,b] != 2 (irreducible), up to trace triple"""
    def mul(X, Y):
        return ((X[0]*Y[0]+X[1]*Y[2]) % q, (X[0]*Y[1]+X[1]*Y[3]) % q, (X[2]*Y[0]+X[3]*Y[2]) % q, (X[2]*Y[1]+X[3]*Y[3]) % q)
    def inv(X):
        return (X[3], (-X[1]) % q, (-X[2]) % q, X[0])
    I = (1, 0, 0, 1); mI = (q - 1, 0, 0, q - 1)
    out = []; seen = set()
    areps = [(0, q - 1, 1, t) for t in range(q)]
    allm = [(a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a*d - b*c) % q == 1]
    for A in areps:
        AP = I
        for _ in range(P2): AP = mul(AP, A)
        for B in allm:
            R = mul(AP, mul(B, B))
            if R != I and R != mI: continue
            C = mul(mul(A, B), mul(inv(A), inv(B)))
            if (C[0] + C[3]) % q == 2 % q: continue
            key = ((A[0]+A[3]) % q, (B[0]+B[3]) % q, (mul(A, B)[0] + mul(A, B)[3]) % q)
            if key in seen: continue
            seen.add(key); out.append((A, B))
    return out, mul, inv


def mev(w, A, B, mul, inv):
    Ai, Bi = inv(A), inv(B); r = (1, 0, 0, 1)
    for ch in w:
        r = mul(r, A if ch == 'x' else Ai if ch == 'X' else B if ch == 'y' else Bi)
    return r


def main():
    L = int(sys.argv[1]); NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    QMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 13
    PQ = {P2: perm_quotients(P2, NMAX) for P2 in (7, 5)}
    SQ = {}
    for P2 in (7, 5):
        SQ[P2] = []
        for q in (3, 5, 7, 11, 13, 17, 19, 23, 29):
            if q > QMAX: break
            reps, mul, inv = sl2_quotients(P2, q)
            SQ[P2].append((q, reps, mul, inv))
    print('# permutation quotients of G_7 / G_5 (degree <= %d):' % NMAX, len(PQ[7]), len(PQ[5]))
    print('# SL(2,q) irreducible quotients (q <= %d):' % QMAX, [(q, len(r)) for q, r, _, _ in SQ[7]], [(q, len(r)) for q, r, _, _ in SQ[5]])
    stats = {}
    for P in (7, 5):
        T = 'x' * P + 'yy'
        for P2 in (7, 5):
            TL = torus_list(P2, L)
            for t, phi in sorted(TL.items(), key=lambda kv: (len(kv[0]), kv[0])):
                key = (P, P2)
                if allowed(P, P2, phi):
                    print('ALLOWED', P, P2, t); stats[key + ('allowed',)] = stats.get(key + ('allowed',), 0) + 1; continue
                rel2 = cred(apply(phi, T))           # psi(T), a T(2,P) relator in the P2-frame
                a = cred(apply(phi, CW[P]))           # psi(c_P)
                b = CW[P2]
                if h1_sep(P2, rel2, a, b):
                    print('SEPAB', P, P2, t); stats[key + ('ab',)] = stats.get(key + ('ab',), 0) + 1; continue
                done = False
                for (A, Ai, B, Bi) in PQ[P2]:
                    r = perm_ev(rel2, A, Ai, B, Bi)
                    if r != list(range(len(A))): continue
                    if ctype(perm_ev(a, A, Ai, B, Bi)) != ctype(perm_ev(b, A, Ai, B, Bi)):
                        print('SEPPERM', P, P2, t, len(A), ','.join(map(str, A)), ','.join(map(str, B))); done = True; break
                if not done:
                    for q, reps, mul, inv in SQ[P2]:
                        I = (1, 0, 0, 1); mI = (q - 1, 0, 0, q - 1)
                        for (A, B) in reps:
                            R = mev(rel2, A, B, mul, inv)
                            if R != I and R != mI: continue
                            ta = mev(a, A, B, mul, inv); tb = mev(b, A, B, mul, inv)
                            x1 = (ta[0] + ta[3]) % q; x2 = (tb[0] + tb[3]) % q
                            if x1 != x2 and x1 != (q - x2) % q:
                                print('SEPSL2', P, P2, t, q, A, B); done = True; break
                        if done: break
                if done:
                    stats[key + ('fq',)] = stats.get(key + ('fq',), 0) + 1
                else:
                    print('OPENC', P, P2, t, 'psiT=' + rel2, 'psic=' + a); stats[key + ('open',)] = stats.get(key + ('open',), 0) + 1
            sys.stdout.flush()
    for k in sorted(stats): print('#', k, stats[k])


if __name__ == '__main__':
    main()
