"""Round 55 twfam: Theorem C's side conditions tested in SL(2,q)-central products (a quotient of Gt_i = Gbar5/[Gbar5, H_i]).
For a side map m (rho5phi = side 2, rho5 = side 1), r = m(t2), D = m(d2), C = rho5(c5): look for A, B in SL(2,q) with
A^5 = +-I (A != +-I), B^2 = -I and r(A,B) = +-I.  Then a -> [(A, alpha)], b -> [(B, 1)] defines a homomorphism of Gbar5 into
Q = (SL(2,q) x Z/4) / <(-I, 2)> (alpha = 0 if A^5 = I, 2 if A^5 = -I) in which r is central, so it factors through
Gt = Gbar5/[Gbar5, <<r>>].  In Q, [(U,mu)] ~ [(V,nu)] iff (mu = nu mod 4 and U ~ V) or (mu = nu + 2 mod 4 and U ~ -V);
for tr != +-2 conjugacy in SL(2,q) is equality of traces.  Theorem C (Round 53) needs D^eps3 r^k ~ C^e in Gt for the row
(eps3, k) with e = e2 (side 2) or e1 (side 1); a pair (A, B) with U ~/~ V proves that the row has no member.
usage: python3 experiments/round55_twfam_cent.py QMAX SIDE t2 [t2 ...]      (SIDE = 1 or 2; frames from Round 53's files)
Prints one line per (frame, row, q, rep): SEP (certificate) or same; and a summary per row."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round53_twfam_lib import red, cred, inv, apply, ab, det, image, PHI, C5, C7
HERE = os.path.dirname(os.path.abspath(__file__))

def specs(t2):
    out = []
    for ln in open(os.path.join(HERE, '..', 'results', 'round53_twfam_frames9.txt')):
        if ln.startswith('SPEC ') and ln.split()[1].split(':')[0] == t2:
            out.append(ln.split()[1])
    if not out:
        for sp in open(os.path.join(HERE, '..', 'results', 'round53_twfam_p5specs.txt')).read().split():
            if sp.split(':')[0] == t2: out.append(sp + ':5')
    return out

def rows(spec):
    t2, X, Y, IX, IY, Pp = spec.split(':')
    c = C5 if Pp == '5' else C7
    d2 = red(apply((IX, IY), c))
    out = []
    for e in (1, -1):
        for k in range(-6, 7):
            w0 = cred((d2 if e == 1 else inv(d2)) + (t2 * k if k >= 0 else inv(t2) * (-k)))
            e1 = det(ab(w0), (5, 2)); e2 = det(ab(apply(PHI, w0)), (5, 2))
            if abs(e1) == 1 and abs(e2) == 1:
                out.append((e, k, e1, e2))
    return d2, out

def primes(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

def mm(X, Y, q):
    return ((X[0] * Y[0] + X[1] * Y[2]) % q, (X[0] * Y[1] + X[1] * Y[3]) % q,
            (X[2] * Y[0] + X[3] * Y[2]) % q, (X[2] * Y[1] + X[3] * Y[3]) % q)
I2 = (1, 0, 0, 1)
def neg(X, q): return tuple((-v) % q for v in X)
def mpow(X, n, q):
    R = I2
    for _ in range(n): R = mm(R, X, q)
    return R

def ev(g, A, B, alpha, q):
    """normal form g = [k0, k1, .., kn] (a^k0 b a^k1 ... b a^kn) -> (matrix, mu mod 4)"""
    Ap = [mpow(A, k, q) for k in range(5)]
    U = Ap[g[0] % 5]
    for k in g[1:]:
        U = mm(mm(U, B, q), Ap[k % 5], q)
    mu = (alpha * sum(g) + (len(g) - 1)) % 4
    return U, mu

def gpow(g, n, P=5):
    from round53_twfam_lib import gmul, ginv
    out = [0]
    h = g if n >= 0 else ginv(g, P)
    for _ in range(abs(n)): out = gmul(out, h, P)
    return out

def reps(q, r):
    """irreducible (A, B, alpha) up to conjugacy with A^5 = +-I, A != +-I, B^2 = -I, r(A,B) = +-I"""
    out = []
    for s in range(q):
        A = (0, q - 1, 1, s)
        A5 = mpow(A, 5, q)
        if A5 == I2: alpha = 0
        elif A5 == neg(I2, q): alpha = 2
        else: continue
        if A in (I2, neg(I2, q)): continue
        seen = set()
        for x in range(q):
            for y in range(q):
                if y == 0:
                    if (x * x + 1) % q: continue
                    zs = range(q)
                else:
                    zs = [(-(1 + x * x) * pow(y, q - 2, q)) % q]
                for z in zs:
                    B = (x, y, z, (-x) % q)
                    p = (mm(A, B, q)[0] + mm(A, B, q)[3]) % q
                    if p in seen: continue
                    if (s * s + p * p - 4) % q == 0: continue      # reducible (tr [A,B] = 2)
                    seen.add(p)
                    R, mu = ev(r, A, B, alpha, q)
                    if R == I2 or R == neg(I2, q):
                        out.append((A, B, alpha, R == I2))
    return out

def conj_test(U, mu, V, nu, q):
    """True: conjugate in Q; False: not conjugate; None: undecided (trace +-2, non-central)"""
    if (mu - nu) % 2: return False
    W = V if (mu - nu) % 4 == 0 else neg(V, q)
    tu = (U[0] + U[3]) % q; tw = (W[0] + W[3]) % q
    if tu != tw: return False
    if tu in (2 % q, (q - 2) % q):
        if U in (I2, neg(I2, q)) or W in (I2, neg(I2, q)): return U == W
        return None
    return True

if __name__ == '__main__':
    qmax = int(sys.argv[1]); side = int(sys.argv[2]); t2s = sys.argv[3:]
    name = 'rho5phi' if side == 2 else 'rho5'
    Cn = image(C5, 'rho5')
    qs = [q for q in primes(qmax) if q == 5 or q % 5 in (1, 4)]
    for t2 in t2s:
        r = image(t2, name)
        print(f'# t2 = {t2}, side {side}, r = {name}(t2) = {r}', flush=True)
        R = {q: reps(q, r) for q in qs}
        print('# reps (A, B) with r central: ' + ', '.join(f'q={q}:{len(R[q])}' for q in qs if R[q]), flush=True)
        for spec in specs(t2):
            d2, rws = rows(spec)
            D = image(d2, name)
            for (e3, k, e1, e2) in rws:
                e = e2 if side == 2 else e1
                left = gpow(D, e3)
                from round53_twfam_lib import gmul
                left = gmul(left, gpow(r, k), 5)
                right = gpow(Cn, e)
                nsep = 0; nund = 0; first = None
                for q in qs:
                    for (A, B, alpha, rI) in R[q]:
                        U, mu = ev(left, A, B, alpha, q); V, nu = ev(right, A, B, alpha, q)
                        c = conj_test(U, mu, V, nu, q)
                        if c is False:
                            nsep += 1
                            if first is None:
                                first = (q, A, B, alpha, (U[0] + U[3]) % q, mu, (V[0] + V[3]) % q, nu, rI)
                        elif c is None: nund += 1
                ntot = sum(len(R[q]) for q in qs)
                print(f'ROW {spec} (eps3,k,e1,e2)=({e3},{k},{e1},{e2}) reps {ntot} separating {nsep} undecided {nund} first {first}', flush=True)
