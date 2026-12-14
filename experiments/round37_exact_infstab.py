#!/usr/bin/env python3
"""Round 37, track exact: decision procedure for frozen classes with infinite stabiliser.

Input: an INFSTAB file written by experiments/round37_exact_open.cpp (--infstab FILE): the reference group D, and for every
class W whose Stab(W) closure in GL2(Z) exceeds 96 elements, the McCool stabiliser generators (sequences of the program's
generators 0 x->xy, 1 x->xY, 2 y->yx, 3 y->yX, 4 swap, 5 x->X, 6 y->Y; mu(g_n ... g_1) = M_n ... M_1) and every component
(W, s_i) with its frame F_i.  The family test must decide, for all components i <= j and all tau in Stab(W), whether
tau(s_i) ~ s_j^{+-1} in G_W, and if so whether g = F_j mu(tau) F_i^-1 lies in D (research/round-37-exact.md, section 1).

Method (generalising research/round-36-torus.md section 4.2):
 1. Normalisation.  v = ab(W) is primitive.  A Euclid sequence theta gives mu(theta) v = (+-1, 0); then W' = theta(W) has
    e_y = 0, and the program checks that W' is (cyclically) a word W''(x0, x1) in x0 = x, x1 = y x y^-1.  Then phi_k : y -> y x^k
    fixes W' letter for letter, and Stab(W') = union over delta in Delta of delta U, U = {phi_k}, Delta = the sign automorphisms
    x -> x^{+-1}, y -> y^{+-1} that fix W' up to rotation and inversion (every element of Stab(W') fixes +-(1,0), so its matrix is
    [[e1, k], [0, e2]] = mu(delta phi_{e1 k}); Out(F2) = GL2(Z)).  The McCool generators are checked to lie in this group and to
    generate a group containing [[1,1],[0,1]] (independent check of the description).
 2. HNN splitting (Magnus-Moldavanskii): G = <x, y | W''(x, yxy^-1)> is the HNN extension of A = <x0, x1 | W''> with stable letter
    y, y x0 y^-1 = x1 (Freiheitssatz: <x0>, <x1> infinite cyclic in A).  psi: A -> Z with psi(W'') = 0, e0 = psi(x0),
    e1 = psi(x1), e0 - e1 = 1.  A basis (c, t) of F(x0, x1) with psi(c) = 0, psi(t) = 1 (Euclid); R(c, t) = W''; R' = R
    rewritten in c_i = t^i c t^-i, indices 0..M.  If c_0 and c_M occur once each, A = F_M x|_alpha Z (free-by-cyclic,
    alpha(c_i) = c_{i+1}); exact arithmetic in F_M x| Z decides the word problem in A.
 3. Alexander module: A/A'' = (Z[t^+-1]/(Delta)) x| Z, Delta = psi(dR/dc) (Fox), content 1 since Delta(1) = +-1.
    Homology obstruction: if B, C in A have psi(B) = psi(C) = N != 0 and (t^{N P} - 1)(z_B - z_C) != 0 mod Delta over Q, where
    P = lcm of the k with Phi_k | Delta (P = 1 without cyclotomic factor), then B^j != C^j for every j != 0.
 4. Components: each theta(s_i) is Britton-reduced cyclically.  For y-length 1, s ~ a y^eps, and (Collins' lemma, conjugation by
    <x0> after a word ending in y, by <x1> after y^-1):
      a y ~ b y      iff  b = x0^m a x1^-m  for some m;     a y^-1 ~ b y^-1  iff  b = x1^m a x0^-m  for some m.
    phi_k fixes A pointwise and phi_k(y) = y x0^k.  Fixed points: phi_k(s) ~ s iff B^j = C^j with j = +-k, where
    B = a x0^{e1} a^-1, C = x1^{e0} (eps = -1), B = a x1^{e0} a^-1, C = x0^{e1} (eps = +1).  If e0 e1 = 0 only k = 0 works;
    otherwise the obstruction of step 3 shows K_s = {k : phi_k(s) ~ s} = {0}.
 5. Cross pairs (i, j, delta): e_y decides the sign; phi_k(s_i) ~ t, t = delta(s_j)^sigma, is one equation in A per k with m
    fixed by psi.  K_{s_i} = {0} gives at most one solution k (two solutions k, k' give phi_{k-k'}(s_i) ~ s_i).  The solution
    is searched for |k| <= KMAX with the Alexander-module filter and verified exactly in F_M x| Z; if none is found, the absence of
    a solution for every k is proved by finite quotients: for a transitive permutation representation rho, rho o phi_k depends
    only on k mod ord(rho(x)) (rho(phi_k(y)) = rho(y) rho(x)^k), so a residue class is excluded when the cycle types of
    rho(phi_k(s_i)) and rho(t) differ.  If the excluded classes cover Z, no k exists.  Otherwise the triple is UNDECIDED.
 6. Every solution gives g = F_j' mu(delta phi_k) F_i'^-1 (F' = F mu(theta)^-1); g in D or not (an element outside D would be an
    element of S^(U) of infinite order or outside D: ESCAPE, to be certified).
Usage: python3 round37_exact_infstab.py INFSTABFILE [--lis LISFILE] [--kmax 80]
       (LISFILE: output of round33_bridge4_lowindex on the normalised words W', written by --writecls FILE first)
"""
import sys, math, itertools
from fractions import Fraction
import sympy as sp

INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y', 'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b', 'c': 'C', 'C': 'c', 't': 'T', 'T': 't',
       'p': 'P', 'P': 'p', 'q': 'Q', 'Q': 'q'}
def red(w):
    o = []
    for ch in w:
        if o and o[-1] == INV[ch]: o.pop()
        else: o.append(ch)
    return ''.join(o)
def cred(w):
    w = red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]: w = w[1:-1]
    return w
def inv(w): return ''.join(INV[c] for c in reversed(w))
def canon(w):
    w = cred(w)
    if not w: return ''
    c = []
    for v in (w, inv(w)): c += [v[i:] + v[:i] for i in range(len(v))]
    return min(c)
def rotcanon(w):   # rotation class only (no inversion)
    w = cred(w)
    return min(w[i:] + w[:i] for i in range(len(w))) if w else ''
GEN = [{'x': 'xy', 'X': 'YX', 'y': 'y', 'Y': 'Y'}, {'x': 'xY', 'X': 'yX', 'y': 'y', 'Y': 'Y'},
       {'x': 'x', 'X': 'X', 'y': 'yx', 'Y': 'XY'}, {'x': 'x', 'X': 'X', 'y': 'yX', 'Y': 'xY'},
       {'x': 'y', 'X': 'Y', 'y': 'x', 'Y': 'X'}, {'x': 'X', 'X': 'x', 'y': 'y', 'Y': 'Y'}, {'x': 'x', 'X': 'X', 'y': 'Y', 'Y': 'y'}]
GM = [((1, 0), (1, 1)), ((1, 0), (-1, 1)), ((1, 1), (0, 1)), ((1, -1), (0, 1)), ((0, 1), (1, 0)), ((-1, 0), (0, 1)), ((1, 0), (0, -1))]
def mmul(p, q): return ((p[0][0]*q[0][0] + p[0][1]*q[1][0], p[0][0]*q[0][1] + p[0][1]*q[1][1]),
                        (p[1][0]*q[0][0] + p[1][1]*q[1][0], p[1][0]*q[0][1] + p[1][1]*q[1][1]))
def mdet(m): return m[0][0]*m[1][1] - m[0][1]*m[1][0]
def minv(m):
    e = mdet(m); return ((e*m[1][1], -e*m[0][1]), (-e*m[1][0], e*m[0][0]))
I2 = ((1, 0), (0, 1))
def pnorm(m):
    f = [m[0][0], m[0][1], m[1][0], m[1][1]]; lead = next((z for z in f if z != 0), 1)
    return m if lead > 0 else tuple(tuple(-z for z in r) for r in m)
def mstr(m): return f'{m[0][0]},{m[0][1]},{m[1][0]},{m[1][1]}'
def parse_m(s): a, b, c, d = map(int, s.split(',')); return ((a, b), (c, d))
def app(g, w): return red(''.join(GEN[g][c] for c in w))
def appseq(seq, w):
    for g in seq: w = app(g, w)
    return cred(w)
def seqmat(seq):
    T = I2
    for g in seq: T = mmul(GM[g], T)
    return T
def ab(w): return (w.count('x') - w.count('X'), w.count('y') - w.count('Y'))

# ------------------------------------------------------------------ step 1: normalisation
def euclid_seq(v):
    a, b = v; seq = []
    while not (b == 0 and abs(a) == 1):
        if a == 0: seq.append(4); a, b = b, a; continue
        if b == 0: raise ValueError(f'ab(W) = {v} not primitive')
        if abs(a) <= abs(b):
            if (a > 0) == (b > 0): seq.append(1); b -= a
            else: seq.append(0); b += a
        else:
            if (a > 0) == (b > 0): seq.append(3); a -= b
            else: seq.append(2); a += b
    return seq
def x01_word(w):
    """w cyclic over xXyY with e_y = 0: the cyclic word in a = x0 = x, b = x1 = y x y^-1 (letters aAbB) if the x-letters lie at
    two consecutive heights, else None.  Also returns the height range."""
    h = 0; xs = []
    for ch in w:
        if ch in 'xX': xs.append((h, ch))
        elif ch == 'y': h += 1
        else: h -= 1
    assert h == 0
    hs = [z[0] for z in xs]; lo, hi = min(hs), max(hs)
    if hi - lo > 1: return None, (lo, hi)
    o = ''.join(('a' if ch == 'x' else 'A') if hh == lo else ('b' if ch == 'x' else 'B') for hh, ch in xs)
    return cred(o), (lo, hi)
def x01_to_xy(w01): return red(w01.replace('a', 'x').replace('A', 'X').replace('b', '1').replace('B', '2').replace('1', 'yxY').replace('2', 'yXY'))
SIGNAUT = {(1, 1): [], (-1, 1): [5], (1, -1): [6], (-1, -1): [5, 6]}

# ------------------------------------------------------------------ Laurent polynomials (dict exp -> int) and Z[t^+-1] x| Z
def padd(p, q, s=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + s*c
        if r[e] == 0: del r[e]
    return r
def pshift(p, n): return {e + n: c for e, c in p.items()}
def mb_mul(g, h): return (padd(g[0], pshift(h[0], g[1])), g[1] + h[1])
def mb_inv(g): return ({e - g[1]: -c for e, c in g[0].items()}, -g[1])
MB1 = ({}, 0)
def mb_pow(g, n):
    r = MB1; b = g if n >= 0 else mb_inv(g)
    for _ in range(abs(n)): r = mb_mul(r, b)
    return r
TS = sp.Symbol('t')
def to_poly(p):
    if not p: return sp.Poly(0, TS, domain='QQ')
    lo = min(p); return sp.Poly(sum(c*TS**(e - lo) for e, c in p.items()), TS, domain='QQ')

# ------------------------------------------------------------------ free group over integer letters (i>=1: c_{i-1}, -i: inverse)
def fred(w):
    o = []
    for l in w:
        if o and o[-1] == -l: o.pop()
        else: o.append(l)
    return o
def finv(w): return [-l for l in reversed(w)]

class Model:
    """A = <x0, x1 | W''> with the data of steps 2-3."""
    def __init__(self, w01):
        self.w01 = w01
        p0 = w01.count('a') - w01.count('A'); q0 = w01.count('b') - w01.count('B'); sg = p0 + q0
        if abs(sg) != 1: raise ValueError('exponent sums of W\'\' do not add to +-1')
        self.e0, self.e1 = sg*q0, -sg*p0
        assert self.e0 - self.e1 == 1
        # Euclid on (psi(beta0), psi(beta1)) with basis words beta (over aAbB) and expressions of a, b over pPqQ (p = beta0, q = beta1)
        beta = ['a', 'b']; u, v = self.e0, self.e1; ex = {'a': 'p', 'b': 'q'}
        def subst(e, mp): return red(''.join(mp.get(ch, ch) for ch in e))
        while u != 0 and v != 0:
            if abs(u) >= abs(v):
                eps = -1 if (u > 0) == (v > 0) else 1
                beta[0] = red(beta[0] + (beta[1] if eps == 1 else inv(beta[1]))); u += eps*v
                mp = {'p': 'p' + ('Q' if eps == 1 else 'q'), 'P': ('q' if eps == 1 else 'Q') + 'P'}
            else:
                eps = -1 if (u > 0) == (v > 0) else 1
                beta[1] = red(beta[1] + (beta[0] if eps == 1 else inv(beta[0]))); v += eps*u
                mp = {'q': 'q' + ('P' if eps == 1 else 'p'), 'Q': ('p' if eps == 1 else 'P') + 'Q'}
            ex = {k: subst(e, mp) for k, e in ex.items()}
        if v == 0:
            beta = [beta[1], beta[0]]; u, v = v, u; ex = {k: subst(e, {'p': 'q', 'P': 'Q', 'q': 'p', 'Q': 'P'}) for k, e in ex.items()}
        if v == -1:
            beta[1] = inv(beta[1]); v = 1; ex = {k: subst(e, {'q': 'Q', 'Q': 'q'}) for k, e in ex.items()}
        assert (u, v) == (0, 1)
        self.cword, self.tword = beta              # c, t as words in a, b
        self.xa = ex['a'].replace('p', 'c').replace('P', 'C').replace('q', 't').replace('Q', 'T')
        self.xb = ex['b'].replace('p', 'c').replace('P', 'C').replace('q', 't').replace('Q', 'T')
        # check: substituting c, t (words in a, b) into the expressions gives back a, b
        back = lambda e: red(''.join({'c': self.cword, 'C': inv(self.cword), 't': self.tword, 'T': inv(self.tword)}[ch] for ch in e))
        assert back(self.xa) == 'a' and back(self.xb) == 'b', (back(self.xa), back(self.xb))
        R = cred(''.join({'a': self.xa, 'A': inv(self.xa), 'b': self.xb, 'B': inv(self.xb)}[ch] for ch in w01))
        assert R.count('t') == R.count('T')
        self.R = R
        # rewrite in c_i
        h = 0; seq = []
        for ch in R:
            if ch == 't': h += 1
            elif ch == 'T': h -= 1
            else: seq.append((h, 1 if ch == 'c' else -1))
        lo = min(z[0] for z in seq); seq = [(hh - lo, e) for hh, e in seq]
        # cyclic free reduction of the c_i word
        changed = True
        while changed and len(seq) >= 2:
            changed = False
            for i in range(len(seq)):
                j = (i + 1) % len(seq)
                if seq[i][0] == seq[j][0] and seq[i][1] == -seq[j][1]:
                    seq = [seq[k] for k in range(len(seq)) if k not in (i, j)]; changed = True; break
        self.Rp = seq; self.M = max(z[0] for z in seq); lo2 = min(z[0] for z in seq)
        assert lo2 == 0
        self.n_lo = sum(1 for z in seq if z[0] == 0); self.n_hi = sum(1 for z in seq if z[0] == self.M)
        # Alexander polynomial Delta(t) = psi(dR/dc)
        D = {}
        for hh, e in seq: D[hh] = D.get(hh, 0) + e
        self.Delta = {k: c for k, c in D.items() if c != 0}
        self.DeltaPoly = to_poly(self.Delta)
        self.Delta1 = sum(self.Delta.values())
        cyc = []
        deg = self.DeltaPoly.degree()
        for k in range(1, 4*deg*deg + 30):
            if sp.totient(k) > deg: continue
            if sp.rem(self.DeltaPoly, sp.Poly(sp.cyclotomic_poly(k, TS), TS, domain='QQ')).is_zero: cyc.append(k)
        self.cyclo = cyc; self.Pcyc = 1
        for k in cyc: self.Pcyc = self.Pcyc*k // math.gcd(self.Pcyc, k)
        self.fbc = (self.M >= 1 and self.n_lo == 1 and self.n_hi == 1)
        # metabelian images of x0, x1
        self.mb_a = self.mb_word(self.xa); self.mb_b = self.mb_word(self.xb)
        assert self.mb_a[1] == self.e0 and self.mb_b[1] == self.e1
        r = MB1
        for ch in w01: r = mb_mul(r, {'a': self.mb_a, 'A': mb_inv(self.mb_a), 'b': self.mb_b, 'B': mb_inv(self.mb_b)}[ch])
        assert r[1] == 0 and self.mb_zero(r[0]), 'W\'\' not trivial in A/A\'\''
        if self.fbc: self.build_fbc()
    def mb_word(self, w):   # word over cCtT -> (Fox derivative, psi)
        r = MB1
        for ch in w: r = mb_mul(r, {'c': ({0: 1}, 0), 'C': ({0: -1}, 0), 't': ({}, 1), 'T': ({}, -1)}[ch])
        return r
    def mb_zero(self, z):   # z == 0 in Q[t^+-1]/(Delta)
        if not z: return True
        return sp.rem(to_poly(z), self.DeltaPoly).is_zero
    def mb_elem(self, w01):  # word over aAbB -> metabelian image
        r = MB1
        for ch in w01: r = mb_mul(r, {'a': self.mb_a, 'A': mb_inv(self.mb_a), 'b': self.mb_b, 'B': mb_inv(self.mb_b)}[ch])
        return r
    def obstruction(self, Bw, Cw):
        """B, C words over aAbB with psi(B) = psi(C) = N != 0: True if B^j != C^j for all j != 0 (Alexander-module obstruction)."""
        B = self.mb_elem(Bw); C = self.mb_elem(Cw); N = B[1]
        assert N == C[1] and N != 0
        z = padd(B[0], C[0], -1)
        zz = padd(pshift(z, N*self.Pcyc), z, -1)   # (t^{N P} - 1) z
        return not self.mb_zero(zz), z
    # ---------------- exact free-by-cyclic model F_M x| Z, basis c_0 .. c_{M-1} (letters 1..M, negatives inverse)
    def build_fbc(self):
        M = self.M; seq = self.Rp
        def solve_for(idx, s):   # s: list of (index, eps) with exactly one occurrence of index idx; return word for c_idx
            k = next(i for i, z in enumerate(s) if z[0] == idx); rot = s[k:] + s[:k]
            eps = rot[0][1]; rest = [(i + 1) * e for i, e in rot[1:]]
            # c_idx^eps * rest = 1  ->  c_idx = rest^-1 (eps = 1) or rest (eps = -1)
            return fred(finv(rest)) if eps == 1 else fred(rest)
        self.alpha = {i: [i + 2] for i in range(M - 1)}     # c_i -> c_{i+1}  (letter of c_i is i+1)
        self.alpha[M - 1] = solve_for(M, seq)
        down = [(i - 1, e) for i, e in seq]                  # R' shifted down: indices -1..M-1
        sol = solve_for(-1, down)
        self.ainv = {i: [i] for i in range(1, M)}            # c_i -> c_{i-1}
        self.ainv[0] = sol
        for i in range(M):
            assert self.aut([i + 1], 1, ) is not None
            assert self.aut(self.aut([i + 1], 1), -1) == [i + 1] and self.aut(self.aut([i + 1], -1), 1) == [i + 1]
        self.x0 = self.fbc_word(self.xa); self.x1 = self.fbc_word(self.xb)
        r = (list(), 0)
        for ch in self.w01: r = self.fmul(r, {'a': self.x0, 'A': self.finvel(self.x0), 'b': self.x1, 'B': self.finvel(self.x1)}[ch])
        assert r == ([], 0), 'W\'\' does not map to 1 in F_M x| Z'
    def aut(self, w, k):
        for _ in range(abs(k)):
            mp = self.alpha if k > 0 else self.ainv; o = []
            for l in w: o += mp[l - 1] if l > 0 else finv(mp[-l - 1])
            w = fred(o)
        return w
    def fmul(self, p, q): return (fred(p[0] + self.aut(q[0], p[1])), p[1] + q[1])
    def finvel(self, p): return (self.aut(finv(p[0]), -p[1]), -p[1])
    def fbc_word(self, w):  # word over cCtT
        r = ([], 0)
        for ch in w: r = self.fmul(r, {'c': ([1], 0), 'C': ([-1], 0), 't': ([], 1), 'T': ([], -1)}[ch])
        return r
    def felem(self, w01):
        r = ([], 0)
        for ch in w01: r = self.fmul(r, {'a': self.x0, 'A': self.finvel(self.x0), 'b': self.x1, 'B': self.finvel(self.x1)}[ch])
        return r
    def fpow(self, g, n):
        r = ([], 0); b = g if n >= 0 else self.finvel(g)
        for _ in range(abs(n)): r = self.fmul(r, b)
        return r
    def in_cyclic(self, g, gen):   # exact: g in <gen> ?  returns exponent or None
        if gen[1] != 0:
            if g[1] % gen[1]: return None
            n = g[1] // gen[1]
            return n if self.fpow(gen, n) == (g[0], g[1]) else None
        if g[1] != 0: return None
        if not g[0]: return 0
        u = gen[0]
        # u = w r w^-1 with r cyclically reduced
        k = 0
        while 2*k + 2 <= len(u) and u[k] == -u[len(u) - 1 - k]: k += 1
        r = u[k:len(u) - k]
        if not r: return None
        if (len(g[0]) - 2*k) % len(r): return None
        n = (len(g[0]) - 2*k) // len(r)
        for cand in (n, -n):
            if self.fpow(gen, cand) == (g[0], 0): return cand
        return None

# ------------------------------------------------------------------ step 4: cyclic Britton reduction (free-by-cyclic model)
def britton(model, s):
    """s: cyclic word over xXyY (x = x0, y = stable letter).  Returns list of (A-element as word over aAbB, eps) or None."""
    s = cred(s)
    ys = [i for i, ch in enumerate(s) if ch in 'yY']
    if not ys: return None
    s = s[ys[0] + 1:] + s[:ys[0] + 1]          # rotate: ends with a y-letter
    segs = []; cur = ''
    for ch in s:
        if ch in 'xX': cur += 'a' if ch == 'x' else 'A'
        else: segs.append([cur, 1 if ch == 'y' else -1]); cur = ''
    # segs[i] = (g_i, eps_i): word g_i followed by y^eps_i, cyclically
    changed = True
    while changed and len(segs) >= 2:
        changed = False
        n = len(segs)
        for i in range(n):
            j = (i + 1) % n
            e1, e2 = segs[i][1], segs[j][1]
            if e1 == -e2:
                g = segs[j][0]                      # between y^e1 and y^e2
                gen = model.x0 if e1 == 1 else model.x1
                m = model.in_cyclic(model.felem(g), gen)
                if m is not None:
                    piece = ('b' * m if m >= 0 else 'B' * (-m)) if e1 == 1 else ('a' * m if m >= 0 else 'A' * (-m))
                    k = (j + 1) % n
                    if n == 2:
                        segs = None; return None   # would give y-length 0
                    newg = red(segs[i][0] + piece + segs[k][0])
                    newseg = [newg, segs[k][1]]
                    keep = [segs[q] for q in range(n) if q not in (i, j, k)]
                    # rebuild cyclic order: ..., seg before i, newseg, after k ...
                    order = [q for q in range(n)]
                    pos = order.index(i)
                    rot = order[pos:] + order[:pos]       # i, j, k, rest
                    segs = [newseg] + [segs[q] for q in rot[3:]]
                    changed = True; break
    return [(red(g), e) for g, e in segs]

# ------------------------------------------------------------------ finite-quotient exclusion of residues
def perm_mul(p, q): return [q[p[i]] for i in range(len(p))]       # right action: first p then q
def perm_inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return r
def perm_pow(p, n):
    r = list(range(len(p))); b = p if n >= 0 else perm_inv(p)
    for _ in range(abs(n)): r = perm_mul(r, b)
    return r
def perm_word(w, X, Y):
    Xi, Yi = perm_inv(X), perm_inv(Y); r = list(range(len(X)))
    for ch in w: r = perm_mul(r, {'x': X, 'X': Xi, 'y': Y, 'Y': Yi}[ch])
    return r
def ctype(p):
    seen = [False]*len(p); t = []
    for i in range(len(p)):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            t.append(l)
    return tuple(sorted(t))
def perm_order(p):
    o = 1
    for l in ctype(p): o = o*l // math.gcd(o, l)
    return o
def quotient_exclusion(reps, s, t, maxlcm=10**6):
    """True (with data) if for every k some rep rho has cycle type of rho(phi_k(s)) != that of rho(t)."""
    allowed = []
    for (X, Y) in reps:
        n = perm_order(X); tt = ctype(perm_word(t, X, Y)); ok = set()
        for r in range(n):
            Yr = perm_mul(Y, perm_pow(X, r))
            if ctype(perm_word(s, X, Yr)) == tt: ok.add(r)
        allowed.append((n, ok))
        if not ok: return True, (len(X), n, 'all residues excluded by one representation')
    # combine
    L = 1
    for n, _ in allowed:
        L = L*n // math.gcd(L, n)
        if L > maxlcm: return False, ('lcm too large', L)
    for k in range(L):
        if all((k % n) in ok for n, ok in allowed): return False, ('residue k = %d mod %d not excluded' % (k, L),)
    return True, (L, 'all residues mod lcm excluded')

# ------------------------------------------------------------------ main decision
def decide(block, REF, reps_by_w=None, KMAX=80, log=print):
    W = cred(block['W']); comps = block['comps']; stabs = block['stabs']
    res = {'W': W, 'status': None, 'solutions': [], 'undecided': [], 'notes': []}
    v = ab(W); th = euclid_seq(v); T = seqmat(th)
    Wt = appseq(th, W)
    log(f'  W = {W} (WL {len(W)}), ab = {v}; theta = {"".join(map(str, th)) or "-"}, mu(theta) = {mstr(T)}, theta(W) = {Wt}')
    assert ab(Wt)[1] == 0
    w01, hr = x01_word(Wt)
    if w01 is None:
        res['status'] = 'UNDECIDED'; res['undecided'].append(f'theta(W) has x-letters at heights {hr}: not in <x0, x1> (twist not y -> yx)'); return res
    log(f'  theta(W) = W\'\'(x0, x1) with W\'\' = {w01} (letters a = x0, b = x1 = yxy^-1)')
    # step 1: stabiliser
    phi_fix = canon(app(2, Wt)) == canon(Wt)
    Delta = [d for d, sq in SIGNAUT.items() if canon(appseq(sq, Wt)) == canon(Wt)]
    log(f'  phi_1 (y -> yx) fixes theta(W): {phi_fix}; sign automorphisms in Stab: {Delta}')
    assert phi_fix
    # McCool consistency
    Ti = minv(T); qimg = {}; ok_mc = True; kgcd = 0
    gens = []
    for sq, m in stabs:
        mm = mmul(mmul(T, m), Ti)
        if mm[1][0] != 0 or abs(mm[0][0]) != 1 or abs(mm[1][1]) != 1 or (mm[0][0], mm[1][1]) not in Delta: ok_mc = False
        gens.append(mm)
    # Schreier generators of the McCool group intersected with U
    reps = {(1, 1): I2}; frontier = [(1, 1)]
    while frontier:
        q = frontier.pop()
        for g in gens:
            p = mmul(reps[q], g); key = (p[0][0], p[1][1])
            if key not in reps: reps[key] = p; frontier.append(key)
    for q, r in reps.items():
        for g in gens:
            p = mmul(r, g); key = (p[0][0], p[1][1]); u = mmul(p, minv(reps[key]))
            assert u[0][0] == 1 and u[1][1] == 1 and u[1][0] == 0
            kgcd = math.gcd(kgcd, u[0][1])
    log(f'  McCool generators ({len(stabs)}) in adapted coordinates: {[mstr(g) for g in gens]}; all in the described group: {ok_mc}; '
        f'sign classes reached {sorted(reps)}; McCool group meets U in <[[1,{kgcd}],[0,1]]>')
    res['notes'].append(f'McCool consistency {ok_mc and kgcd == 1 and sorted(reps) == sorted(Delta)}')
    # step 2-3: model
    Mo = Model(w01)
    log(f'  A = <x0, x1 | W\'\'>: psi(x0), psi(x1) = {Mo.e0}, {Mo.e1}; c = {Mo.cword}, t = {Mo.tword}; R(c,t) = {Mo.R}')
    log(f'  R\' in c_i: {" ".join(("c%d" % i) + ("" if e == 1 else "^-1") for i, e in Mo.Rp)}; M = {Mo.M}; occurrences of c_0, c_M: {Mo.n_lo}, {Mo.n_hi}; '
        f'free-by-cyclic: {Mo.fbc}')
    log(f'  Alexander polynomial Delta(t) = {sp.expand(to_poly(Mo.Delta).as_expr())} (Delta(1) = {Mo.Delta1}); cyclotomic factors Phi_k, k in {Mo.cyclo or "none"}; P = {Mo.Pcyc}')
    if not Mo.fbc:
        res['status'] = 'UNDECIDED'; res['undecided'].append('A is not free-by-cyclic (extreme letters of R\' occur more than once)'); return res
    # <x0> cap <x1> = 1
    if Mo.e0 * Mo.e1 == 0: cap_ok = True; why = 'e0 e1 = 0'
    else:
        cap_ok, _ = Mo.obstruction('a' * Mo.e1 if Mo.e1 > 0 else 'A' * (-Mo.e1), 'b' * Mo.e0 if Mo.e0 > 0 else 'B' * (-Mo.e0)); why = 'Alexander obstruction for x0^{e1} vs x1^{e0}'
    log(f'  <x0> cap <x1> = 1 in A: {cap_ok} ({why})')
    if not cap_ok: res['status'] = 'UNDECIDED'; res['undecided'].append('<x0> cap <x1> not shown trivial'); return res
    # step 4: components
    Fp = []; CS = []
    for c in comps:
        st = appseq(th, c['s']); F = mmul(c['F'], Ti); Fp.append(F)
        br = britton(Mo, st)
        CS.append((st, br))
        ey = ab(st)[1]
        log(f'  component {c["idx"]}: s = {c["s"]}, theta(s) = {st}, e_y = {ey}, frame F\' = F mu(theta)^-1 = {mstr(F)}, Britton form: '
            + (' '.join(f'[{g}] y^{e}' for g, e in br) if br else 'None'))
    ylen1 = all(br is not None and len(br) == 1 for _, br in CS)
    if not ylen1:
        res['status'] = 'UNDECIDED'; res['undecided'].append('a component has y-length != 1 (general Collins system not implemented)'); return res
    def a_of(br): return br[0][0], br[0][1]
    def pw(ch, n): return (ch if n >= 0 else INV[ch]) * abs(n)
    # step 4b: fixed points
    Kzero = []
    for idx, (st, br) in enumerate(CS):
        a, eps = a_of(br)
        if Mo.e0 * Mo.e1 == 0: Kzero.append(True); log(f'  K(s{idx}) = {{0}}: e0 e1 = 0'); continue
        if eps == -1: Bw = red(a + pw('a', Mo.e1) + inv(a)); Cw = pw('b', Mo.e0)
        else: Bw = red(a + pw('b', Mo.e0) + inv(a)); Cw = pw('a', Mo.e1)
        okz, z = Mo.obstruction(Bw, Cw)
        Kzero.append(okz)
        log(f'  K(s{idx}) = {{0}} by the Alexander obstruction: {okz} (B = {Bw}, C = {Cw}, z_B - z_C = {sp.expand(to_poly(z).as_expr()) if z else 0} '
            f'(shifted), N = {Mo.e0 * Mo.e1})')
    if not all(Kzero):
        res['status'] = 'UNDECIDED'; res['undecided'].append('a component fixed by a twist not excluded by the obstruction'); return res
    # step 5: cross pairs
    REFN = set(pnorm(m) for m in REF)
    reps_list = reps_by_w.get(canon(Wt)) if reps_by_w else None
    for i in range(len(comps)):
        si, bri = CS[i]; a, eps_i = a_of(bri); eyi = ab(si)[1]
        for j in range(i, len(comps)):
            sj = CS[j][0]
            for d in Delta:
                dsq = SIGNAUT[d]
                tj = appseq(dsq, sj); eyt = ab(tj)[1]
                sigma = 1 if eyt == eyi else -1
                tgt = tj if sigma == 1 else inv(tj)
                brt = britton(Mo, tgt)
                assert brt is not None and len(brt) == 1
                b, eps_t = a_of(brt)
                assert eps_t == eps_i
                A_el = Mo.felem(a); B_el = Mo.felem(b)
                psa, psb = A_el[1], B_el[1]
                sols = []
                mbA = Mo.mb_elem(a); mbB = Mo.mb_elem(b)
                for k in range(-KMAX, KMAX + 1):
                    if eps_i == -1:
                        m = -(psb - psa + k * Mo.e0)
                        lhs_mb = mb_mul(mb_mul(mb_pow(Mo.mb_b, m), mbA), mb_pow(Mo.mb_a, -k - m))
                    else:
                        m = psb - psa - k * Mo.e0
                        lhs_mb = mb_mul(mb_mul(mb_pow(Mo.mb_a, m + k), mbA), mb_pow(Mo.mb_b, -m))
                    assert lhs_mb[1] == mbB[1]
                    if not Mo.mb_zero(padd(lhs_mb[0], mbB[0], -1)): continue
                    # exact check in F_M x| Z
                    if eps_i == -1: lhs = Mo.fmul(Mo.fmul(Mo.fpow(Mo.x1, m), A_el), Mo.fpow(Mo.x0, -k - m))
                    else: lhs = Mo.fmul(Mo.fmul(Mo.fpow(Mo.x0, m + k), A_el), Mo.fpow(Mo.x1, -m))
                    exact = lhs == B_el
                    log(f'    pair ({i},{j}) delta {d}: k = {k}, m = {m} passes the Alexander filter; exact identity in F_M x| Z: {exact}')
                    if exact: sols.append((k, m))
                tau_m = mmul(((d[0], 0), (0, d[1])), ((1, 0), (0, 1)))
                if len(sols) > 1:
                    res['undecided'].append(f'pair ({i},{j}) delta {d}: {len(sols)} solutions contradict uniqueness'); continue
                if sols:
                    k, m = sols[0]
                    mu_tau = mmul(((d[0], 0), (0, d[1])), ((1, k), (0, 1)))      # delta o phi_k
                    g = mmul(mmul(Fp[j], mu_tau), minv(Fp[i]))
                    inD = pnorm(g) in REFN
                    res['solutions'].append((i, j, d, k, sigma, mstr(g), inD))
                    log(f'  SOLUTION pair ({i},{j}) tau = delta{d} o phi_{k}: tau(s{i}) ~ s{j}^{sigma}; g = F\'_j mu(tau) F\'_i^-1 = {mstr(g)}; in D: {inD}')
                    continue
                # no solution with |k| <= KMAX: finite quotients
                if reps_list is None:
                    res['undecided'].append(f'pair ({i},{j}) delta {d}: no solution with |k| <= {KMAX}, no representations given'); continue
                okq, info = quotient_exclusion(reps_list, si, tgt)
                if okq:
                    log(f'  pair ({i},{j}) delta {d}: no k (finite quotients: {info})')
                else:
                    res['undecided'].append(f'pair ({i},{j}) delta {d}: no solution with |k| <= {KMAX}; quotients do not exclude all k ({info})')
                    log(f'  pair ({i},{j}) delta {d}: UNDECIDED (no solution with |k| <= {KMAX}; {info})')
    if res['undecided']: res['status'] = 'UNDECIDED'
    elif all(s[6] for s in res['solutions']): res['status'] = 'DECIDED: no element outside D'
    else: res['status'] = 'ESCAPE (element outside D)'
    return res

def parse(fn):
    REF = []; blocks = []; cur = None
    for line in open(fn):
        line = line.strip()
        if not line or line.startswith('#'): continue
        f = line.split()
        if f[0] == 'REF': REF = [parse_m(z) for z in f[1:]]
        elif f[0] == 'INFSTAB': cur = {'W': f[2], 'stabs': [], 'comps': []}
        elif f[0] == 'STAB': cur['stabs'].append(([int(ch) for ch in f[1]] if f[1] != '-' else [], parse_m(f[2])))
        elif f[0] == 'COMP': cur['comps'].append({'idx': int(f[1]), 's': f[3], 'F': parse_m(f[5])})
        elif f[0] == 'END': blocks.append(cur); cur = None
    return REF, blocks

def main():
    args = sys.argv[1:]
    fn = args[0]; lis = None; KMAX = 80; writecls = None
    if '--lis' in args: lis = args[args.index('--lis') + 1]
    if '--kmax' in args: KMAX = int(args[args.index('--kmax') + 1])
    if '--writecls' in args: writecls = args[args.index('--writecls') + 1]
    REF, blocks = parse(fn)
    if writecls:
        with open(writecls, 'w') as fo:
            for b in blocks:
                W = cred(b['W']); Wt = appseq(euclid_seq(ab(W)), W); fo.write(Wt + '\n')
        print(f'wrote {len(blocks)} normalised class words to {writecls}'); return
    reps = None
    if lis:
        reps = {}
        for line in open(lis):
            f = line.split()
            if len(f) < 3 or f[0].startswith('#'): continue
            w, n = f[0], int(f[1]); X = list(map(int, f[2:2 + n])); Y = list(map(int, f[2 + n:2 + 2*n]))
            assert perm_word(w, X, Y) == list(range(n))
            reps.setdefault(canon(w), []).append((X, Y))
    print(f'# round37_exact_infstab: {len(blocks)} classes, |D| = {len(REF)}, KMAX = {KMAX}, representations: '
          f'{sum(len(v) for v in reps.values()) if reps else 0}')
    summary = []
    for nb, b in enumerate(blocks):
        print(f'## class {nb + 1}: {b["W"]} ({len(b["comps"])} components)')
        r = decide(b, REF, reps, KMAX)
        print(f'  STATUS {r["status"]}; solutions {len(r["solutions"])}; undecided {len(r["undecided"])}')
        for u in r['undecided']: print('  UNDECIDED-ITEM', u)
        summary.append((b['W'], r['status']))
    print('# summary')
    for w, s in summary: print(f'RESULT {w} : {s}')

if __name__ == '__main__':
    main()
