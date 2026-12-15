#!/usr/bin/env python3
"""Round 44 twfam: computed checks of Theorem C (research/round-44-twfam.md section 2).

Theorem C (sharp form).  Fix w in C_P (P = 5) and a coset Sigma psi0 of the pure stabiliser Sigma of rho0: F2 -> Gbar.
The transporters psi in Sigma psi0 with psi(w) in C_P have chi mu(psi psi0^-1) = chi T_P^k N^-1 for one k at most
(u = mu(psi0) ab(w) = N u0, u0 in the region F); so they form at most one class {sigma, R_P sigma} and give at most one
second partner t = psi^-1(T) up to conjugacy and inversion.

Part A (lattice level, P = 5 and 7).  All reduced syllable words h in H = <T_P, L_2> with at most S syllables and
exponents |e| <= E; lambda = chi h by integer row arithmetic (independent of the slope formulas):
  A1  lambda = chi (mod 2P) and lambda_1 != 0;
  A2  the region invariant (last syllable L: |z| <= delta; last syllable T: within delta of kP (k != 0) or z = z0 + kP);
  A3  for every u0 = (m, n) in F with |m| <= B: every orbit point other than chi, chi T_P has
      2(P-1) |lambda . u0| >= (P-2) |lambda_1| |n| (the bound of coset_core, exact integers);
  A4  every orbit point on a line lambda . u0 = +-1 has lambda_1 = 2, i.e. lambda = chi T_P^k, and each line carries at
      most one orbit point; the found points agree with the prediction (eps - chi.u0) = 0 mod 2Pn.
Part B (automorphism level, P = 5).  BFS over Aut F2 (8 transvections, x -> X, x <-> y) to depth D from the identity.
For each node psi: the pair (rho0 psi(x), rho0 psi(y)) in Gbar = Z/5 * Z/2, the necklace of rho0 psi(w), and
chi(psi(w)) = chi . mu(psi) ab(w).  Coincidence: psi(w) in C_5 by Lemma K (necklace of rho0(c)^eps and chi = eps),
re-checked on the literal word psi(w) with R38's fullkey.  Coincidence nodes are grouped into cosets Sigma psi by the
exact Gamma-membership test of mu(psi') mu(psi)^-1 (slope reduction, R42/R43); per coset we check that all coincidence
matrices lie in {M, R_P M} and give one t-class, and that the coset satisfies the predicted condition (ii).
Usage: python3 round44_twfam_coset.py [S E B D DM] > out.txt   (defaults 6 3 30 5 4; D = BFS depth for c5, DM for the member)"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab, ccanon
from round38_twinf_partners import fullkey, KEY, c1, dleft, TH
from round36_peak_wh import mat as fmat

S = int(sys.argv[1]) if len(sys.argv) > 1 else 6
E = int(sys.argv[2]) if len(sys.argv) > 2 else 3
B = int(sys.argv[3]) if len(sys.argv) > 3 else 30
D = int(sys.argv[4]) if len(sys.argv) > 4 else 5
DM = int(sys.argv[5]) if len(sys.argv) > 5 else 4
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print('FAIL', msg)


def mmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def minv(m):
    a, b, c, d = m
    det = a * d - b * c
    return (det * d, -det * b, -det * c, det * a)


def rowmul(lam, m):
    a, b, c, d = m
    return (lam[0] * a + lam[1] * c, lam[0] * b + lam[1] * d)


def TP(P, k=1):
    return (1, k * P, 0, 1)


def L2(j=1):
    return (1, 0, 2 * j, 1)


def RP(P):
    return (1, -P, 0, -1)


def gen_words(S, E):
    """reduced syllable words: lists of (type, exp), type 'T' or 'L', alternating, exp != 0, |exp| <= E"""
    exps = [e for e in range(-E, E + 1) if e]
    out = [[]]
    frontier = [[]]
    for _ in range(S):
        nf = []
        for w in frontier:
            for ty in ('T', 'L'):
                if w and w[-1][0] == ty:
                    continue
                for e in exps:
                    nf.append(w + [(ty, e)])
        out.extend(nf)
        frontier = nf
    return out


def in_F(P, m, n):
    return n != 0 and abs(n) <= abs(m) and 2 * abs(m) <= P * abs(n)


# ---------------------------------------------------------------- Part A
def part_A(P):
    chi = (2, -P)
    delta = Fr(P, 2 * (P - 1))
    z0 = Fr(-P, 2)
    words = gen_words(S, E)
    pts = {}
    for w in words:
        lam = chi
        for ty, e in w:
            lam = rowmul(lam, TP(P, e) if ty == 'T' else L2(e))
        check((lam[0] - 2) % (2 * P) == 0 and (lam[1] + P) % (2 * P) == 0, f'A1 P={P} {w}')
        check(lam[0] != 0, f'A1 nonzero P={P} {w}')
        z = Fr(lam[1], lam[0])
        if not w:
            check(z == z0, 'A2 z0')
        elif w[-1][0] == 'L':
            check(abs(z) <= delta, f'A2 L-region P={P} {w}')
        else:
            k = round(z / P)
            ok = (k != 0 and abs(z - k * P) <= delta) or ((z - z0) % P == 0 and z != z0)
            check(ok, f'A2 T-region P={P} {w}')
        pts.setdefault(lam, w)
    lams = list(pts)
    print(f'P={P}: {len(words)} reduced words (S<={S}, |e|<={E}), {len(lams)} distinct orbit points; A1, A2 checked')
    import numpy as np
    check(max(max(abs(a), abs(b)) for a, b in lams) < 10 ** 12, 'A: entries too large for int64 arithmetic')
    L1 = np.array([a for a, b in lams], dtype=np.int64)
    L2v = np.array([b for a, b in lams], dtype=np.int64)
    exc = {chi, rowmul(chi, TP(P))}
    nonexc = np.array([lam not in exc for lam in lams])
    Fpts = [(m, n) for m in range(-B, B + 1) for n in range(-B, B + 1) if in_F(P, m, n)]
    nA3 = 0
    nlines = npred = nfound = 0
    minratio = None
    for (m, n) in Fpts:
        kap = L1 * m + L2v * n
        lhs = 2 * (P - 1) * np.abs(kap)
        rhs = (P - 2) * np.abs(L1) * abs(n)
        bad = nonexc & (lhs < rhs)
        nA3 += int(nonexc.sum())
        if bad.any():
            i = int(np.argmax(bad))
            check(False, f'A3 P={P} u0={(m, n)} lam={lams[i]}')
        ratio = np.where(nonexc & (kap != 0), np.abs(kap) / (np.abs(L1).astype(float) * abs(n)), np.inf)
        i = int(np.argmin(ratio))
        if np.isfinite(ratio[i]):
            r = Fr(abs(int(kap[i])), abs(int(L1[i])) * abs(n))
            if minratio is None or r < minratio:
                minratio = r
        for eps in (1, -1):
            nlines += 1
            idx = np.nonzero(kap == eps)[0]
            on = [lams[i] for i in idx]
            num = eps - (2 * m - P * n)
            pred = num % (2 * P * n) == 0
            npred += pred
            check(len(on) <= 1, f'A4 >1 point P={P} u0={(m, n)} eps={eps}: {on}')
            for lam in on:
                check(lam[0] == 2, f'A4 lam1!=2 P={P} u0={(m, n)} lam={lam}')
                check(pred, f'A4 unpredicted P={P} u0={(m, n)} lam={lam}')
            if pred:
                k = num // (2 * P * n)
                lam_pred = (2, -P + 2 * k * P)
                if abs(k) <= E:
                    check(on == [lam_pred], f'A4 predicted point missing P={P} u0={(m, n)} eps={eps}')
                    nfound += 1
    print(f'P={P}: |F cap box(B={B})| = {len(Fpts)}; A3 inequality checked on {nA3} (u0, lambda) pairs; '
          f'min |lambda.u0|/(|lambda_1||n|) over non-exceptional points with lambda.u0 != 0 = {minratio} '
          f'(bound 1-delta = {1 - delta})')
    print(f'P={P}: A4 {nlines} lines (u0, eps); predicted point on {npred} lines; {nfound} predicted points inside the '
          f'enumerated ball found exactly; no line carries two orbit points; all line points have lambda_1 = 2')


# ---------------------------------------------------------------- Gamma membership (exact, slope reduction)
def gamma_word(lam, P):
    """syllables (type, exp) with chi * prod = lam, or None if lam not in chi Gamma"""
    chi = (2, -P)
    delta = Fr(P, 2 * (P - 1))
    z0 = Fr(-P, 2)
    word = []
    for _ in range(10000):
        if lam == chi:
            return list(reversed(word))
        l1, l2 = lam
        if l1 == 0 or l2 == 0:
            return None
        z = Fr(l2, l1)
        if abs(z) <= delta:
            j = round(Fr(l1, l2) / 2)
            if j == 0:
                return None
            lam = (l1 - 2 * j * l2, l2)
            word.append(('L', j))
        elif abs(z) >= Fr(P, 2):
            if (z - z0) % P == 0:
                k = int((z - z0) / P)
                if k == 0:
                    return None
                lam = (l1, l2 - k * P * l1)
                word.append(('T', k))
            else:
                k = round(z / P)
                if k == 0 or abs(z - k * P) > delta:
                    return None
                lam = (l1, l2 - k * P * l1)
                word.append(('T', k))
        else:
            return None
    return None


def in_gamma(Mx, P):
    chi = (2, -P)
    w = gamma_word(rowmul(chi, Mx), P)
    if w is None:
        return False
    h = (1, 0, 0, 1)
    for ty, e in w:
        h = mmul(h, TP(P, e) if ty == 'T' else L2(e))
    return Mx == h or Mx == mmul(RP(P), h)


def selftest_gamma(P):
    import random
    rng = random.Random(44)
    gens = [TP(P), minv(TP(P)), L2(), minv(L2()), RP(P)]
    for _ in range(2000):
        Mx = (1, 0, 0, 1)
        for _ in range(rng.randint(0, 12)):
            Mx = mmul(Mx, rng.choice(gens))
        check(in_gamma(Mx, P), f'gamma selftest member {Mx}')
    # small matrices: compare with BFS of Gamma inside the box |entries| <= 12
    box = 12
    seen = {(1, 0, 0, 1)}
    fr = [(1, 0, 0, 1)]
    while fr:
        nf = []
        for Mx in fr:
            for g in gens:
                N = mmul(Mx, g)
                if max(map(abs, N)) <= 4 * box and N not in seen:
                    seen.add(N)
                    nf.append(N)
        fr = nf
    nmem = ntot = 0
    for a in range(-box, box + 1):
        for b in range(-box, box + 1):
            for c in range(-box, box + 1):
                for d in range(-box, box + 1):
                    if abs(a * d - b * c) != 1:
                        continue
                    ntot += 1
                    t = in_gamma((a, b, c, d), P)
                    nmem += t
                    if t:
                        check((a, b, c, d) in seen, f'gamma selftest: test says member, BFS disagrees {(a, b, c, d)}')
                    elif (a, b, c, d) in seen:
                        check(False, f'gamma selftest: BFS member rejected {(a, b, c, d)}')
    print(f'Gamma membership self-test P={P}: 2000 random words accepted; GL2(Z) box |entries|<={box}: {ntot} '
          f'matrices, {nmem} in Gamma, agreement with a BFS of Gamma (entries <= {4 * box})')


# ---------------------------------------------------------------- Part B
P5 = 5
MTH5 = None


def g_mul_push(stack, syl):
    """push one syllable (g, e) (g=0: a^e mod 5, g=1: b) onto a reduced stack"""
    g, e = syl
    m = P5 if g == 0 else 2
    e %= m
    if e == 0:
        return
    if stack and stack[-1][0] == g:
        ne = (stack[-1][1] + e) % m
        if ne == 0:
            stack.pop()
        else:
            stack[-1] = (g, ne)
    else:
        stack.append((g, e))


def g_mul(u, v):
    st = list(u)
    for s in v:
        g_mul_push(st, s)
    return tuple(st)


def g_inv(u):
    return tuple((g, (-e) % (P5 if g == 0 else 2)) for g, e in reversed(u))


def g_necklace(u):
    sy = list(u)
    while len(sy) >= 2 and sy[0][0] == sy[-1][0]:
        g = sy[0][0]
        m = P5 if g == 0 else 2
        e = (sy[0][1] + sy[-1][1]) % m
        mid = sy[1:-1]
        st = []
        if e:
            st.append((g, e))
        for s in mid:
            g_mul_push(st, s)
        sy = st
    return tuple(e for g, e in sy if g == 0)


def rot_canon(seq):
    if not seq:
        return seq
    return min(seq[i:] + seq[:i] for i in range(len(seq)))


def g_eval(w, gx, gy):
    imgs = {'x': gx, 'X': g_inv(gx), 'y': gy, 'Y': g_inv(gy)}
    st = []
    for ch in w:
        for s in imgs[ch]:
            g_mul_push(st, s)
    return tuple(st)


AX = ((0, 1),)
BY = ((1, 1),)
TWORD = 'xxxxxyy'
MOVES = {  # psi o nu, nu elementary; given (A, B) = (psi(x), psi(y)) returns (psi(nu(x)), psi(nu(y)))
    'x>xy': lambda A, B, m: (m(A, B), B), 'x>xY': lambda A, B, m: (m(A, ('inv', B)), B),
    'x>yx': lambda A, B, m: (m(B, A), B), 'x>Yx': lambda A, B, m: (m(('inv', B), A), B),
    'y>yx': lambda A, B, m: (A, m(B, A)), 'y>yX': lambda A, B, m: (A, m(B, ('inv', A))),
    'y>xy': lambda A, B, m: (A, m(A, B)), 'y>Xy': lambda A, B, m: (A, m(('inv', A), B)),
    'x>X': lambda A, B, m: (('inv', A), B), 'swap': lambda A, B, m: (B, A),
}
NU = {'x>xy': ('xy', 'y'), 'x>xY': ('xY', 'y'), 'x>yx': ('yx', 'y'), 'x>Yx': ('Yx', 'y'),
      'y>yx': ('x', 'yx'), 'y>yX': ('x', 'yX'), 'y>xy': ('x', 'xy'), 'y>Xy': ('x', 'Xy'),
      'x>X': ('X', 'y'), 'swap': ('y', 'x')}
NUINV = {'x>xy': ('xY', 'y'), 'x>xY': ('xy', 'y'), 'x>yx': ('Yx', 'y'), 'x>Yx': ('yx', 'y'),
         'y>yx': ('x', 'yX'), 'y>yX': ('x', 'yx'), 'y>xy': ('x', 'Xy'), 'y>Xy': ('x', 'xy'),
         'x>X': ('X', 'y'), 'swap': ('y', 'x')}


def fmul(u, v):
    if isinstance(u, tuple):
        u = inv(u[1])
    if isinstance(v, tuple):
        v = inv(v[1])
    return red(u + v)


def gmul2(u, v):
    if isinstance(u, tuple) and u and u[0] == 'inv':
        u = g_inv(u[1])
    if isinstance(v, tuple) and v and v[0] == 'inv':
        v = g_inv(v[1])
    return g_mul(u, v)


def fix_f(p):
    return tuple(inv(c[1]) if isinstance(c, tuple) else c for c in p)


def fix_g(p):
    return tuple(g_inv(c[1]) if (isinstance(c, tuple) and c and c[0] == 'inv') else c for c in p)


def ab_mat(A, B):
    a, c = ab(A)
    b, d = ab(B)
    return (a, b, c, d)


def reduce_vec(u, P):
    """u = N u0 with u0 on an axis or in F (R43 reduce, column moves); returns (u0, N)"""
    m, n = u
    N = (1, 0, 0, 1)
    for _ in range(100000):
        if m == 0 or n == 0 or in_F(P, m, n):
            return (m, n), N
        if P * abs(n) < 2 * abs(m):
            k = round(Fr(m, P * n))
            m = m - k * P * n
            N = mmul(N, TP(P, k))
        else:
            k = round(Fr(n, 2 * m))
            n = n - 2 * k * m
            N = mmul(N, L2(k))
    raise RuntimeError('reduce')


def part_B(wname, w, DW):
    P = P5
    cneck = g_necklace(g_eval(c1, AX, BY))
    keys = {1: rot_canon(cneck), -1: rot_canon(g_necklace(g_inv(g_eval(c1, AX, BY))))}
    check(keys[1] != keys[-1], 'rho0(c) conjugate to its inverse')
    abw = ab(w)
    check(fullkey(P, w) == KEY[P], f'{wname} not in C_5')
    root = (('x', 'y'), (AX, BY), ('x', 'y'))
    seen = {root[0]}
    frontier = [root]
    nodes = [root]
    for depth in range(DW):
        nf = []
        for (Fp, Gp, Ip) in frontier:
            for mv, fn in MOVES.items():
                F2 = fix_f(fn(Fp[0], Fp[1], fmul))
                if F2 in seen:
                    continue
                seen.add(F2)
                G2 = fix_g(fn(Gp[0], Gp[1], gmul2))
                # inverse: (psi nu)^-1 = nu^-1 psi^-1, as substitution: apply nu^-1 to the words psi^-1(x), psi^-1(y)
                I2 = (apply(NUINV[mv], Ip[0]), apply(NUINV[mv], Ip[1]))
                node = (F2, G2, I2)
                nf.append(node)
                nodes.append(node)
        frontier = nf
    print(f'[{wname}] |w| = {len(w)}, ab(w) = {abw}; BFS depth {DW}: {len(nodes)} automorphisms (distinct images)')
    n_i = 0
    coin = []
    cosets_i = []
    for (Fp, Gp, Ip) in nodes:
        M = ab_mat(*Fp)
        u = (M[0] * abw[0] + M[1] * abw[1], M[2] * abw[0] + M[3] * abw[1])
        chiv = 2 * u[0] - P * u[1]
        nk = rot_canon(g_necklace(g_eval(w, Gp[0], Gp[1])))
        eps = 1 if nk == keys[1] else (-1 if nk == keys[-1] else 0)
        if eps == 0:
            continue
        n_i += 1
        cosets_i.append((M, eps, u, Fp, Ip))
        if chiv == eps:
            coin.append((Fp, Ip, M, eps, u))
    print(f'[{wname}] condition (i) (necklace of rho0 psi(w) = that of rho0(c)^eps): {n_i} nodes; '
          f'coincidences (i) + chi = eps: {len(coin)}')
    # literal re-check of coincidences with R38 fullkey on the word psi(w) (and the partner t = psi^-1(T))
    for (Fp, Ip, M, eps, u) in coin:
        pw = cred(apply(Fp, w))
        check(fullkey(P, pw) == KEY[P], f'[{wname}] fullkey rejects coincidence {M}')
        check(ccanon(cred(apply(Fp, apply(Ip, 'xy')))) == ccanon('xy'), f'[{wname}] inverse bookkeeping {M}')
    # group coincidences into cosets Sigma psi (exact Gamma membership of M' M^-1)
    groups = []
    for item in coin:
        M = item[2]
        for gr in groups:
            if in_gamma(mmul(M, minv(gr[0][2])), P):
                gr.append(item)
                break
        else:
            groups.append([item])
    print(f'[{wname}] coincidence nodes fall into {len(groups)} cosets Sigma psi:')
    for gr in groups:
        M0 = gr[0][2]
        mats = sorted({it[2] for it in gr})
        ok = all(Mx == M0 or Mx == mmul(RP(P), M0) for Mx in mats)
        tcl = sorted({ccanon(cred(apply(it[1], TWORD))) for it in gr})
        check(ok, f'[{wname}] coset with matrices outside {{M, R_P M}}: {mats}')
        check(len(tcl) == 1, f'[{wname}] coset with several t-classes: {tcl}')
        u = gr[0][4]
        eps = gr[0][3]
        u0, N = reduce_vec(u, P)
        cond2 = in_F(P, *u0) and (eps - (2 * u0[0] - P * u0[1])) % (2 * P * u0[1]) == 0
        check(cond2, f'[{wname}] coincidence coset violates condition (ii): u={u} u0={u0}')
        print(f'   M = {M0}: {len(gr)} nodes, matrices {mats}, eps = {eps}, u = {u}, u0 = {u0}, '
              f'condition (ii) {cond2}, t = {tcl}')
    # cosets satisfying (i): how many distinct, and how many satisfy (ii) (prediction: coincidence in coset iff (ii))
    reps = []
    for item in cosets_i:
        M = item[0]
        for r in reps:
            if in_gamma(mmul(M, minv(r[0])), P):
                break
        else:
            reps.append(item)
    n2 = 0
    bad = 0
    found = []
    for (M, eps, u, Fp, Ip) in reps:
        u0, N = reduce_vec(u, P)
        check(mmul(N, (u0[0], 0, u0[1], 0))[0::2] == u, f'[{wname}] reduce_vec bookkeeping {u}')
        if not in_F(P, *u0):
            bad += 1
            continue
        num = eps - (2 * u0[0] - P * u0[1])
        if num % (2 * P * u0[1]) != 0:
            print(f'   coset M = {M}: eps = {eps}, u = {u}, u0 = {u0}: condition (ii) fails, no coincidence')
            continue
        n2 += 1
        # the predicted coincidence: lambda = chi T^k N^-1, sigma a lift of the Gamma-word of lambda, psi = sigma psi0
        k = num // (2 * P * u0[1])
        lam = rowmul(rowmul((2, -P), TP(P, k)), minv(N))
        word = gamma_word(lam, P)
        check(word is not None, f'[{wname}] predicted lambda not in chi Gamma {lam}')
        sig = ('x', 'y')
        h = (1, 0, 0, 1)
        tw = TWORD
        for ty, e in word:
            lift = ('x', 'x' * (e * P) + 'y' if e > 0 else 'X' * (-e * P) + 'y') if ty == 'T' else \
                   ('y' * (2 * e) + 'x' if e > 0 else 'Y' * (-2 * e) + 'x', 'y')
            liftinv = ('x', 'X' * (e * P) + 'y' if e > 0 else 'x' * (-e * P) + 'y') if ty == 'T' else \
                      ('Y' * (2 * e) + 'x' if e > 0 else 'y' * (-2 * e) + 'x', 'y')
            sig = (apply(sig, lift[0]), apply(sig, lift[1]))      # sigma = s1 o s2 o ... (s_i applied innermost last)
            tw = apply(liftinv, tw)                                 # sigma^-1(T) = s_r^-1(... s_1^-1(T))
            h = mmul(h, TP(P, e) if ty == 'T' else L2(e))
        check(ab_mat(*sig) == h and rowmul((2, -P), h) == lam, f'[{wname}] lift bookkeeping {lam}')
        psi = (cred(apply(sig, Fp[0])) if False else red(apply(sig, Fp[0])), red(apply(sig, Fp[1])))
        Mpsi = ab_mat(*psi)
        lit = fullkey(P, cred(apply(psi, w))) == KEY[P]
        check(lit, f'[{wname}] predicted coincidence fails the literal test, M = {M}')
        t = ccanon(cred(apply(Ip, tw)))
        check(ccanon(cred(apply(psi, t))) == ccanon(TWORD) or ccanon(cred(apply(psi, t))) == ccanon(inv(TWORD)),
              f'[{wname}] psi(t) is not T')
        fr = dleft(mmul(mmul(minv(MTH5), Mpsi), MTH5))
        found.append((t, fr))
        print(f'   coset M = {M}: eps = {eps}, u = {u}, u0 = {u0}, k = {k}, lambda = {lam}; predicted transporter '
              f'mu = {Mpsi} (literal psi(w) in C_5: {lit}); partner t = {t} (|t| = {len(t)}), frame {fr}'
              f'{" (allowed)" if fr == dleft((1, 0, 0, 1)) else ""}')
    check(bad == 0, f'[{wname}] a coset with (i) reduces to an axis (cusp): {bad}')
    print(f'[{wname}] distinct cosets with (i) among the BFS nodes: {len(reps)}; of these {n2} satisfy (ii) '
          f'(Theorem C: exactly these contain a coincidence); cosets with a coincidence node in the ball: {len(groups)}')
    print(f'[{wname}] distinct partners t (up to conjugacy and inversion): {len(set(t for t, f in found))}; '
          f'non-allowed frames: {sum(1 for t, f in found if f != dleft((1, 0, 0, 1)))}')


if __name__ == '__main__':
    MTH5 = fmat(TH[5])
    print(f'# python3 experiments/round44_twfam_coset.py {S} {E} {B} {D} {DM}')
    for P in (5, 7):
        part_A(P)
    for P in (5, 7):
        selftest_gamma(P)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', 'results', 'round41_twfam_short.txt')) as fh:
        lines = [ln.strip() for ln in fh if ln.strip() and not ln.startswith('#')]
    member = lines[0]
    part_B('c5', c1, D)
    part_B('member344', member, DM)
    print('ALL CHECKS PASSED' if not FAIL else f'{len(FAIL)} FAILURES')
