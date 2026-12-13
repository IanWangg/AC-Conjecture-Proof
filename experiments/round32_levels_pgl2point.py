#!/usr/bin/env python3
"""Round 32 (levels): explicit PSL(2, p^k) quotient of a flip cokernel M_m(W,c) = <x,y | Wc, c^m> from a
characteristic-p point of the PGL(2) variety (experiments/round32_levels_pgl2batch.py: basis {N, ...}, p | N).

1. Singular computes a lex Groebner basis over F_p of
      (rho(Wc) - eps I, f_m(tr c), 1 - T (X^2+Y^2+Z^2-XYZ-4))   in F_p[T,X,Y,Z]
   (same generators as experiments/round31_levels_sl2var.py); T is eliminated.
2. The triangular system in (X, Y, Z) is solved over F_q, q = p or p^2 (F_{p^2} = F_p[s]/(s^2 - n),
   n a non-residue): univariate polynomials are solved by trying all elements of F_q (p^2 <= LIMIT) or,
   if the leading variable occurs linearly, directly.
3. Explicit matrices: A = [[0,-1],[1,X]], B = [[a,b],[c,d]] with a + d = Y, ad - bc = 1, tr AB = Z
   (c chosen so that the quadratic for d has a root in F_q).  Checked directly by matrix products:
   W c = +-I, c^m = +-I, c^e != +-I for every proper divisor e of m, and tr[A,B] != 2.
   Then x -> A, y -> B induces M_m -> PSL(2, q) with c of order m: M_m is not cyclic (Lemma D1).
Usage: python3 -B round32_levels_pgl2point.py W c m p eps
"""
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round31_levels_sl2var import word, trace, fm, padd, const, ptostr


def run_singular(W, c, m, p, eps):
    u = word(W + c)
    f = fm(trace(word(c)), m)
    gens = [ptostr(padd(u[0], const(-eps))), ptostr(u[1]), ptostr(u[2]), ptostr(u[3]), ptostr(f),
            '1-T*(X^2+Y^2+Z^2-X*Y*Z-4)']
    fd, path = tempfile.mkstemp(suffix='.sing')
    with os.fdopen(fd, 'w') as fh:
        fh.write('ring r = %d, (T,X,Y,Z), lp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\n' % (p, ', '.join(gens)))
        fh.write('int i; for (i = 1; i <= size(G); i++) { print(G[i]); print("@@"); }\nquit;\n')
    r = subprocess.run(['Singular', '-q', path], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    os.unlink(path)
    return [t.strip() for t in r.stdout.split('@@') if t.strip()]


def parse_poly(s, p):
    """Singular polynomial (variables T,X,Y,Z, integer coefficients mod p) -> {(t,x,y,z): coeff}"""
    s = s.replace(' ', '').replace('\n', '')
    terms = re.findall(r'[+-]?[^+-]+', s)
    poly = {}
    for t in terms:
        sign = -1 if t.startswith('-') else 1
        t = t.lstrip('+-')
        ex = {'T': 0, 'X': 0, 'Y': 0, 'Z': 0}
        # Singular prints either "33*Z^2" or (short output) "33Z2": strip '*' and '^' first
        t = t.replace('*', '').replace('^', '')
        mm = re.fullmatch(r'(\d*)((?:[TXYZ]\d*)*)', t)
        if not mm:
            raise ValueError('cannot parse term %r' % t)
        coef = int(mm.group(1)) if mm.group(1) else 1
        for v, e in re.findall(r'([TXYZ])(\d*)', mm.group(2)):
            ex[v] += int(e) if e else 1
        k = (ex['T'], ex['X'], ex['Y'], ex['Z'])
        poly[k] = (poly.get(k, 0) + sign * coef) % p
    return {k: v for k, v in poly.items() if v}


class Fq:
    def __init__(self, p):
        self.p = p
        self.n = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1) if p > 2 else None

    def add(self, a, b): return ((a[0] + b[0]) % self.p, (a[1] + b[1]) % self.p)
    def sub(self, a, b): return ((a[0] - b[0]) % self.p, (a[1] - b[1]) % self.p)
    def mul(self, a, b):
        p, n = self.p, self.n
        return ((a[0] * b[0] + n * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    def inv(self, a):
        p = self.p
        nn = (a[0] * a[0] - self.n * a[1] * a[1]) % p
        ni = pow(nn, p - 2, p)
        return ((a[0] * ni) % p, (-a[1] * ni) % p)
    def const(self, k): return (k % self.p, 0)
    def elements(self, ext):
        p = self.p
        for u in range(p):
            for v in (range(p) if ext else [0]):
                yield (u, v)


def ev_poly(F, poly, vals):
    """vals: dict var index -> Fq element; poly over (T,X,Y,Z) with T absent"""
    tot = (0, 0)
    for (t, x, y, z), cf in poly.items():
        term = F.const(cf)
        for i, e in ((1, x), (2, y), (3, z)):
            for _ in range(e):
                term = F.mul(term, vals[i])
        tot = F.add(tot, term)
    return tot


def solve(F, polys, ext, limit):
    """triangular solve in variables Z (3), then Y (2), then X (1)."""
    sols = [dict()]
    for var in (3, 2, 1):
        newsols = []
        for sol in sols:
            rel = [q for q in polys if any(k[var] for k in q) and all(k[w] == 0 for k in q for w in range(1, var))]
            # rel: polynomials whose variables are among var..3 and involve var
            if not rel:
                return None
            # linear case
            q = rel[0]
            if max(k[var] for k in q) == 1:
                a = {}
                b = {}
                for k, cf in q.items():
                    tgt = a if k[var] == 1 else b
                    kk = list(k); kk[var] = 0
                    tgt[tuple(kk)] = cf
                av, bv = ev_poly(F, a, sol), ev_poly(F, b, sol)
                if av == (0, 0):
                    continue
                val = F.mul(F.sub((0, 0), bv), F.inv(av))
                cand = [val]
            else:
                if F.p ** (2 if ext else 1) > limit:
                    return None
                cand = []
                for e in F.elements(ext):
                    s2 = dict(sol); s2[var] = e
                    if all(ev_poly(F, qq, s2) == (0, 0) for qq in rel):
                        cand.append(e)
            for e in cand:
                s2 = dict(sol); s2[var] = e
                if all(ev_poly(F, qq, s2) == (0, 0) for qq in rel):
                    newsols.append(s2)
        sols = newsols
        if not sols:
            return []
    return sols


def sqrt_fp(a, p):
    a %= p
    if a == 0: return 0
    if pow(a, (p - 1) // 2, p) != 1: return None
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = next(t for t in range(2, p) if pow(t, (p - 1) // 2, p) == p - 1)
    mm, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (mm - i - 1), p)
        mm, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r


def sqrt_fq(F, w):
    p, n = F.p, F.n
    u, v = w
    if v == 0:
        r = sqrt_fp(u, p)
        if r is not None: return (r, 0)
        r = sqrt_fp(u * pow(n, p - 2, p), p)
        return (0, r) if r is not None else None
    nn = sqrt_fp(u * u - n * v * v, p)
    if nn is None: return None
    for sg in (1, -1):
        x0 = sqrt_fp((u + sg * nn) * pow(2, p - 2, p), p)
        if x0:
            y0 = v * pow(2 * x0, p - 2, p) % p
            return (x0, y0)
    return None


def matrices(F, X, Y, Z, ext):
    two_inv = F.inv(F.const(2))
    for c in F.elements(ext):
        # d^2 - (Y + X c) d + (c^2 + Z c + 1) = 0
        B1 = F.add(Y, F.mul(X, c))
        C0 = F.add(F.add(F.mul(c, c), F.mul(Z, c)), F.const(1))
        disc = F.sub(F.mul(B1, B1), F.mul(F.const(4), C0))
        r = sqrt_fq(F, disc) if ext or True else None
        if r is None or (not ext and r[1] != 0):
            continue
        d = F.mul(F.add(B1, r), two_inv)
        a = F.sub(Y, d)
        b = F.sub(F.add(Z, c), F.mul(X, d))
        A = [[(0, 0), F.const(-1)], [F.const(1), X]]
        B = [[a, b], [c, d]]
        return A, B
    return None


def main():
    W, c, m, p, eps = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    limit = int(sys.argv[6]) if len(sys.argv) > 6 else 4 * 10 ** 6
    if p == 2:
        print('p = 2 not handled'); return
    G = run_singular(W, c, m, p, eps)
    polys = [parse_poly(g, p) for g in G]
    if polys == [{(0, 0, 0, 0): 1}]:
        print('RESULT no point over F_%d-bar (lex basis {1})' % p); return
    noT = [q for q in polys if all(k[0] == 0 for k in q)]
    F = Fq(p)
    for ext in (False, True):
        sols = solve(F, noT, ext, limit)
        if sols:
            break
    if not sols:
        print('RESULT could not solve', sols, G[:6]); return
    X, Y, Z = sols[0][1], sols[0][2], sols[0][3]
    mats = matrices(F, X, Y, Z, True)
    A, B = mats
    def mm(P, Q):
        return [[F.add(F.mul(P[i][0], Q[0][j]), F.mul(P[i][1], Q[1][j])) for j in range(2)] for i in range(2)]
    def minv(P):
        return [[P[1][1], F.sub((0, 0), P[0][1])], [F.sub((0, 0), P[1][0]), P[0][0]]]
    def det(P): return F.sub(F.mul(P[0][0], P[1][1]), F.mul(P[0][1], P[1][0]))
    gens = {'x': A, 'X': minv(A), 'y': B, 'Y': minv(B)}
    def ev(w):
        R = [[(1, 0), (0, 0)], [(0, 0), (1, 0)]]
        for ch in w:
            R = mm(R, gens[ch])
        return R
    def scalar(R):
        return R[0][1] == (0, 0) and R[1][0] == (0, 0) and R[0][0] == R[1][1] and R[0][0] in ((1, 0), (p - 1, 0))
    comm = ev('xyXY')
    trc = F.add(comm[0][0], comm[1][1])
    ok = (det(A) == (1, 0) and det(B) == (1, 0) and trc != F.const(2) and scalar(ev(W + c)) and scalar(ev(c * m))
          and all(not scalar(ev(c * e)) for e in range(1, m) if m % e == 0))
    q = p * p if any(t[1] for t in (X, Y, Z) + tuple(A[0] + A[1] + B[0] + B[1])) else p
    print('RESULT %s W=%s c=%s m=%d p=%d eps=%d q=%d (n=%s) X=%s Y=%s Z=%s A=%s B=%s' % (
        'VERIFIED' if ok else 'FAILED', W, c, m, p, eps, q, F.n, X, Y, Z, A, B))


if __name__ == '__main__':
    main()
