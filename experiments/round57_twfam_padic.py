#!/usr/bin/env python3
"""Round 57 twfam: p-adic lifting of a smooth SL(2, F_p)-point of G_w = <x, y | w> and recognition of its character.

Input: a member word w and one PT line of experiments/round57_twfam_census.c (prime p, A = [[0, -1], [1, s]], B), at which
the Fox rank is 3.  Unknowns X = (s, three entries of B; the fourth entry is fixed as a gauge), equations
F(X) = (det B - 1, W_12, W_21, W_11 - W_22) with W = w(A, B) (B^-1 read as adj B, which equals B^-1 on det B = 1).
Newton's method over Z / p^k (precision doubling) converges when the 4 x 4 Jacobian is invertible mod p (Hensel's lemma);
the limit is a representation G_w -> SL(2, Z_p) reducing to the given point.  The script asserts F(X) = 0 mod p^N at the
end, prints x = tr A, y = tr B, z = tr AB and the traces of the pair words mod p^N, and (with --gp) asks PARI/GP for the
minimal polynomials (algdep), their Galois groups and discriminants.
usage: python3 experiments/round57_twfam_padic.py WORDFILE INSFILE|- PTFILE LINE_INDEX N [--gp DEG] [u ...]"""
import sys, os, subprocess
sys.set_int_max_str_digits(0)

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def readword(f):
    for ln in open(f):
        if ln.strip() and not ln.startswith('#'):
            return ln.split()[-1]


def dmul(P, Q, m, k):
    """P, Q: 2x2 matrices of dual vectors (value + k partials) mod m"""
    R = []
    for i in range(2):
        for j in range(2):
            a, b = P[2 * i], P[2 * i + 1]
            c, d = Q[j], Q[2 + j]
            v = [(a[0] * c[0] + b[0] * d[0]) % m]
            for t in range(1, k + 1):
                v.append((a[0] * c[t] + a[t] * c[0] + b[0] * d[t] + b[t] * d[0]) % m)
            R.append(v)
    return R


def letters(s, B, gauge, m, k=4):
    """dual matrices of x, X, y, Y; variables: s, then the three free entries of B (gauge = fixed index)"""
    free = [e for e in range(4) if e != gauge]
    def dv(val, grads):
        v = [val % m] + [0] * k
        for (t, g) in grads: v[t] = g % m
        return v
    A = [dv(0, []), dv(-1, []), dv(1, []), dv(s, [(1, 1)])]
    Ai = [dv(s, [(1, 1)]), dv(1, []), dv(-1, []), dv(0, [])]
    Bd = [dv(B[e], [(2 + free.index(e), 1)] if e in free else []) for e in range(4)]
    # adj B = [[b3, -b1], [-b2, b0]]
    def g(e, sign):
        return dv(sign * B[e], [(2 + free.index(e), sign)] if e in free else [])
    Bi = [g(3, 1), g(1, -1), g(2, -1), g(0, 1)]
    return {'x': A, 'X': Ai, 'y': Bd, 'Y': Bi}


def F_and_J(w, s, B, gauge, m):
    L = letters(s, B, gauge, m)
    M = [[1, 0, 0, 0, 0], [0] * 5, [0] * 5, [1, 0, 0, 0, 0]]
    for c in w:
        M = dmul(M, L[c], m, 4)
    free = [e for e in range(4) if e != gauge]
    # det B - 1 and its gradient
    detv = (B[0] * B[3] - B[1] * B[2] - 1) % m
    dgrad = {0: B[3], 3: B[0], 1: -B[2], 2: -B[1]}
    Fv = [detv, M[1][0], M[2][0], (M[0][0] - M[3][0]) % m]
    J = [[0] + [dgrad[e] % m for e in free],
         M[1][1:], M[2][1:], [(M[0][t] - M[3][t]) % m for t in range(1, 5)]]
    return Fv, J, M


def solve_mod(J, F, m):
    """solve J X = F mod m (J invertible mod the prime)"""
    n = len(J)
    A = [J[i][:] + [F[i]] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] % P_ != 0)
        A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], -1, m)
        A[c] = [(v * iv) % m for v in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [(A[r][t] - f * A[c][t]) % m for t in range(n + 1)]
    return [A[i][n] for i in range(n)]


def ev(word, s, B, m):
    A = (0, m - 1, 1, s); Ai = (s, 1, m - 1, 0); Bi = (B[3], -B[1] % m, -B[2] % m, B[0])
    d = {'x': A, 'X': Ai, 'y': tuple(B), 'Y': Bi}
    r = (1, 0, 0, 1)
    for c in word:
        g = d[c]
        r = ((r[0] * g[0] + r[1] * g[2]) % m, (r[0] * g[1] + r[1] * g[3]) % m, (r[2] * g[0] + r[3] * g[2]) % m, (r[2] * g[1] + r[3] * g[3]) % m)
    return r


def main():
    global P_
    a = sys.argv[1:]
    wf, insf, ptf, li, N = a[0], a[1], a[2], int(a[3]), int(a[4])
    gpdeg = int(a[a.index('--gp') + 1]) if '--gp' in a else 0
    extra = [z for z in a[5:] if all(c in 'xXyY' for c in z)]
    w = readword(wf)
    pts = [ln.split() for ln in open(ptf) if ln.startswith('PT ')]
    t = pts[li]
    mid, p = int(t[1]), int(t[2])
    P_ = p
    if insf != '-':
        for ln in open(insf):
            tk = ln.split()
            if tk and tk[0] == 'INS' and int(tk[1]) == mid:
                w = w + (tk[2] if len(tk) > 2 else '')
    A0 = [int(z) for z in t[t.index('A') + 1].split(',')]
    B0 = [int(z) for z in t[t.index('B') + 1].split(',')]
    s, B = A0[3], B0[:]
    print(f'# member {mid}, |w| = {len(w)}, p = {p}, start: x y z = {t[4]} {t[5]} {t[6]}, sign {t[3]}, A = {A0}, B = {B0}')
    gauge = None
    for gch in (3, 0, 1, 2):
        Fv, J, M = F_and_J(w, s, B, gch, p)
        det = (J[0][0] * 0)
        # invertibility mod p by elimination
        try:
            solve_mod(J, [0, 0, 0, 0], p)
            gauge = gch
            break
        except StopIteration:
            continue
    assert gauge is not None, 'Jacobian singular mod p for every gauge'
    prec = 1
    while prec < N:
        prec = min(2 * prec, N)
        m = p ** prec
        Fv, J, M = F_and_J(w, s, B, gauge, m)
        dX = solve_mod(J, Fv, m)
        free = [e for e in range(4) if e != gauge]
        s = (s - dX[0]) % m
        for i, e in enumerate(free):
            B[e] = (B[e] - dX[1 + i]) % m
    m = p ** N
    W = ev(w, s, B, m)
    detB = (B[0] * B[3] - B[1] * B[2]) % m
    sign = 1 if W == (1, 0, 0, 1) else (-1 if W == (m - 1, 0, 0, m - 1) else 0)
    assert detB == 1 and sign != 0, 'lift failed'
    x = s; y = (B[0] + B[3]) % m
    AB = ev('xy', s, B, m); z = (AB[0] + AB[3]) % m
    print(f'# lifted to p^{N}: W(A, B) = {"I" if sign == 1 else "-I"}, det B = 1 (checked), gauge entry {gauge}')
    vals = {'x': x, 'y': y, 'z': z}
    for u in extra:
        U = ev(u, s, B, m); vals['tr ' + u] = (U[0] + U[3]) % m
    for k, v in vals.items():
        print(f'VAL {k} {v}')
    if gpdeg:
        cmds = [f'p={p}; N={N};']
        for k, v in vals.items():
            nm = k.replace('tr ', 'tr_')
            cmds.append(f'f=algdep({v}+O(p^N),{gpdeg}); print("POLY {nm} ", f, "  height ", vecmax(abs(Vec(f))), "  deg ", poldegree(f), "  irreducible ", polisirreducible(f), "  check ", valuation(subst(f, x, {v}+O(p^N)), p));')
            cmds.append(f'if(poldegree(f)<=11 && polisirreducible(f), print("  galois ", polgalois(f), "  disc ", factor(poldisc(f)), "  polredabs ", polredabs(f)));')
        out = subprocess.run(['gp', '-q', '-f'], input='\n'.join(cmds) + '\nquit\n', capture_output=True, text=True, timeout=600)
        print(out.stdout, out.stderr)


if __name__ == '__main__':
    main()
