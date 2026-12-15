#!/usr/bin/env python3
"""Round 45, track en: the T(2,5) Lemma E margin of the E(n) closure for EVERY n >= 12 (research/round-45-en.md, section 2.1).

Round 44 (torussym.py t25) computed, at 15 values of n, the Lemma E lower bound of the 356 T(2,5) re-entry families
(x^5 y^2, nu(W)) of the E(n) closure (nu: a fixed automorphism with nu(t) = x^5 y^2, t the constant T(2,5) end-state word, W the
symbolic frozen word with x-runs a*n + c) and found bound - L = 16n - 45.  Here the bound is computed for all n at once.

Gbar = Z/5 * Z/2 (x of order 5, y of order 2).  An element is a reduced syllable list [(f, r)], f = 0 (x) or 1 (y), r a non-zero
residue.  The image of a long run x^(a n + c) is g^(a n + c), g = nu(x) in Gbar, written g = p h p^-1 with h cyclically reduced.
  * h of syllable length >= 2 ("hyperbolic"): h^N is the literal repetition of h (reduced, cyclically reduced);
  * h of syllable length <= 1 ("elliptic"): h^N depends only on N modulo 5 or 2, so each residue class of n mod 10 is treated
    separately and the block becomes a constant.
After folding conjugators and short runs, the cyclic word is  H_1^(N_1) C_1 H_2^(N_2) C_2 ... H_k^(N_k) C_k  (H_i hyperbolic, C_i
fixed, N_i = a_i n + c_i).  JUNCTION CERTIFICATE for (H, C, H') and m >= 1:  J = red(H^m C H'^m) and
    red(H^(m+1) C H'^m) = H + J,   red(H^m C H'^(m+1)) = J + H',   red(H^(m+1) C H'^(m+1)) = H + J + H'   (literal concatenations).
LEMMA (proved in the report): if the certificate holds then red(H^M C H'^M') = H^(M-m) J H'^(M'-m) for all M, M' >= m, and if every
junction of the cyclic word has a certificate and N_i >= 2m for all i, the cyclic normal form of the word is the cyclic
concatenation  J_1 H_2^(N_2 - 2m) J_2 ... (literal, cyclically reduced).  Hence the Lemma E weight
    sum over syllables of min(r, m_f - r)        (m_0 = 5, m_1 = 2)
is EXACTLY  sum_i wt(J_i) + sum_i (N_i - 2m) wt(H_i),  an affine function A n + B on the residue class, for n >= n_1.
For 12 <= n < n_1 the bound is computed concretely.  Output per end state: A, B, n_1, minimum margin over n >= 12.
Second check (independent of the symbolic derivation): the concrete bound (Round 44's gbar_bound_conc on nu(W_n) reduced in F_2)
equals A n + B at every n in a test range.
usage: python3 -B experiments/round45_en_t25nf.py SIGDIR [NMAX_CHECK [n0 [OFF]]]
  SIGDIR holds sig_en{n0-2,n0-1,n0}_und.txt (default n0 = 17: the Round 40 closures of results/round44_en_closure_inputs.tar.gz);
  OFF (default 22) is the cap offset, L = 2n + OFF (OFF = 24 for the cap-raised closures Cl(n, 2))
"""
import sys
import time
from collections import Counter

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_famsym as F          # noqa: E402  (parse_any, spec)
import round44_en_torussym as T        # noqa: E402  (find_nu, mu, csubst, ccyc, gbar_bound_conc)

B = F.B
MOD = (5, 2)


def red(seq):
    """reduce a list of syllables (f, r) in Z/5 * Z/2"""
    st = []
    for f, r in seq:
        r %= MOD[f]
        if r == 0:
            continue
        if st and st[-1][0] == f:
            r2 = (st[-1][1] + r) % MOD[f]
            st.pop()
            if r2:
                st.append((f, r2))
        else:
            st.append((f, r))
    return st


def word_syl(w):
    return red([(0, 1) if c == 'x' else (0, -1) if c == 'X' else (1, 1) if c == 'y' else (1, -1) for c in w])


def inv(s):
    return [(f, (-r) % MOD[f]) for f, r in reversed(s)]


def power(s, N):
    if N < 0:
        s, N = inv(s), -N
    return red(s * N)


def conj_decomp(g):
    """g = p h p^-1 with h cyclically reduced (len(h) <= 1, or first and last syllables in different factors)"""
    s = list(g)
    p = []
    while len(s) >= 2 and s[0][0] == s[-1][0]:
        a, b = s[0], s[-1]
        if (a[1] + b[1]) % MOD[a[0]] == 0:
            p.append(a)
            s = s[1:-1]
        else:
            p.append(a)
            s = s[1:-1] + [(a[0], (a[1] + b[1]) % MOD[a[0]])]
            break
    assert red(p + s + inv(p)) == list(g), 'conjugation decomposition failed'
    return p, s


def wt(s):
    return sum(min(r, MOD[f] - r) for f, r in s)


def cyc_red(s):
    s = red(s)
    while len(s) >= 2 and s[0][0] == s[-1][0]:
        r = (s[0][1] + s[-1][1]) % MOD[s[0][0]]
        s = s[1:-1] if r == 0 else [(s[0][0], r)] + s[1:-1]
    return s


def certificate(H, C, H2, m):
    J = red(H * m + C + H2 * m)
    ok = (red(H * (m + 1) + C + H2 * m) == H + J and red(H * m + C + H2 * (m + 1)) == J + H2
          and red(H * (m + 1) + C + H2 * (m + 1)) == H + J + H2)
    return ok, J


def symbolic_bound(Wr, nu, rho):
    """the cyclic word nu(W) in Gbar on the residue class n = rho (mod 10): returns (A, B, n1, details) or (None, reason)"""
    gx, gy = word_syl(nu['x']), word_syl(nu['y'])
    dec = {0: conj_decomp(gx), 1: conj_decomp(gy)}
    items = []                       # ('C', syllables) or ('H', h, a, c)
    for ch, l in Wr:
        a, kk, c = l
        assert kk == 0
        f = 0 if ch in 'xX' else 1
        sg = 1 if ch in 'xy' else -1
        g = gx if f == 0 else gy
        if a == 0:
            items.append(('C', power(g, sg * c)))
            continue
        p, h = dec[f]
        if len(h) >= 2:
            hh = h if sg > 0 else inv(h)
            items.append(('C', p))
            items.append(('H', hh, a, c))
            items.append(('C', inv(p)))
        else:                              # elliptic: depends on N mod order, N = a n + c with n = rho mod 10
            N = a * rho + c
            items.append(('C', red(p + power(h, sg * N) + inv(p))))
    # fold constants; rotate to start with a hyperbolic block
    hs = [i for i, it in enumerate(items) if it[0] == 'H']
    if not hs:
        return None, 'no hyperbolic block'
    items = items[hs[0]:] + items[:hs[0]]
    blocks, consts = [], []
    for it in items:
        if it[0] == 'H':
            blocks.append(it)
            consts.append([])
        else:
            consts[-1] = red(consts[-1] + it[1])
    k = len(blocks)
    for m in range(1, 40):
        Js, ok = [], True
        for i in range(k):
            H, H2 = blocks[i][1], blocks[(i + 1) % k][1]
            good, J = certificate(H, consts[i], H2, m)
            if not good:
                ok = False
                break
            Js.append(J)
        if ok:
            break
    else:
        return None, 'no junction certificate with m < 40'
    A = sum(b[2] * wt(b[1]) for b in blocks)
    Bc = sum(wt(J) for J in Js) + sum((b[3] - 2 * m) * wt(b[1]) for b in blocks)
    # n1: smallest n (any residue) with a_i n + c_i >= 2m for all blocks
    n1 = max(-(-(2 * m - b[3]) // b[2]) for b in blocks)
    # the explicit normal form at a given n (for the self-check)
    def nf(n):
        out = []
        for i in range(k):
            out += Js[i]
            b2 = blocks[(i + 1) % k]
            out += b2[1] * (b2[2] * n + b2[3] - 2 * m)
        return out
    return (A, Bc, n1, m, k, nf), None


def main():
    sigdir = sys.argv[1]
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    n0 = int(sys.argv[3]) if len(sys.argv) > 3 else 17
    OFF = int(sys.argv[4]) if len(sys.argv) > 4 else 22
    F.setup(12, 0)
    t0 = time.time()
    ends = {}
    for n in (n0 - 2, n0 - 1, n0):
        ends[n] = Counter()
        for ln in open('%s/sig_en%d_und.txt' % (sigdir, n)):
            if ln.startswith('E ') and ' T(2,5) ' in ln:
                wt_ = ln.split()[1]
                W, t = wt_.split('|')
                ends[n][(W, t)] += 1
    lst = sorted(ends[n0])
    print('# T(2,5) end states (W, t) at n = %d, %d, %d: %d, %d, %d' % (n0 - 2, n0 - 1, n0, len(ends[n0 - 2]), len(ends[n0 - 1]), len(ends[n0])))
    sym = []
    bad_spec = 0
    for W, t in lst:
        Wr = F.parse_any(W, n0)
        for n in (n0 - 2, n0 - 1):
            if (B.spec(Wr, n), t) not in ends[n]:
                bad_spec += 1
        sym.append((Wr, t))
    print('# symbolic W (runs >= 9 become a*n + c at n0 = %d): specialisations at n = %d, %d missing from the closure: %d' % (n0, n0 - 2, n0 - 1, bad_spec))
    st = Counter()
    worst = None
    slopes = Counter()
    nus = {}
    conc_mismatch = 0
    shape = Counter()
    for Wr, t in sym:
        if t not in nus:
            nus[t] = T.find_nu(t, 5)
        nu = nus[t]
        if nu is None:
            st['nu not found'] += 1
            continue
        assert T.ccanon(T.ccyc(T.csubst(nu, t))) == T.ccanon('xxxxxyy'), 'nu(t) is not x^5 y^2'
        assert all(l[0] == 0 for ch, l in Wr if ch in 'yY'), 'long y-run'
        minmargin = None
        for rho in range(10):
            res, why = symbolic_bound(Wr, nu, rho)
            if res is None:
                st['FAIL ' + why] += 1
                continue
            A, Bc, n1, m, k, nf = res
            # margin for n >= max(12, n1), n = rho mod 10: A n + B - (2n + OFF)
            nstart = max(12, n1)
            while nstart % 10 != rho:
                nstart += 1
            if A < 2 or (A == 2 and Bc <= OFF):
                st['FAIL slope'] += 1
                continue
            mg_sym = (A - 2) * nstart + Bc - OFF          # increasing in n since A >= 2
            # small n of this residue class below n1: concrete
            mg_conc = None
            for n in range(12, nstart):
                if n % 10 != rho:
                    continue
                s = T.ccyc(T.csubst(nu, B.spec(Wr, n)))
                lb, _ = T.gbar_bound_conc(s, 5, 2)
                v = lb - (2 * n + OFF)
                mg_conc = v if mg_conc is None else min(mg_conc, v)
            mg = mg_sym if mg_conc is None else min(mg_sym, mg_conc)
            minmargin = mg if minmargin is None else min(minmargin, mg)
            slopes[(A, rho)] += 1
            shape[(A, Bc, m, k, n1)] += 1
            # second check: concrete bound = A n + B on the residue class (n1 <= n <= nmax), and the explicit symbolic normal form
            # is a cyclic rotation of the concrete cyclic normal form (up to inversion)
            for n in range(nstart, nmax + 1, 10):
                s = T.ccyc(T.csubst(nu, B.spec(Wr, n)))
                lb, _ = T.gbar_bound_conc(s, 5, 2)
                if lb != A * n + Bc:
                    conc_mismatch += 1
                cn = cyc_red(word_syl(s))
                sn = nf(n)
                if cyc_red(sn) != sn or not same_necklace(cn, sn):
                    conc_mismatch += 1
            st['residue classes certified'] += 1
        if minmargin is not None:
            worst = minmargin if worst is None else min(worst, minmargin)
            st['end states with margin > 0 for all n >= 12' if minmargin > 0 else 'END STATE WITH MARGIN <= 0'] += 1
    print('# %s' % dict(st))
    print('# slopes A (Lemma E weight per unit of n) by count: %s' % dict(Counter(a for a, r in slopes.elements())))
    print('# minimum over the end states and all n >= 12 of (Lemma E bound - L), L = 2n + %d: %s' % (OFF, worst))
    print('# second check: concrete bound != A n + B, or symbolic normal form != concrete one (n <= %d, every residue): %d' % (nmax, conc_mismatch))
    print('# (A, B, m, hyperbolic blocks k, n1) over the (end state, residue) pairs: %s' % sorted(shape.items()))
    for t, nu in sorted(nus.items()):
        print('# nu for t = %s: x -> %s, y -> %s' % (t, nu['x'], nu['y']))
    # the base family f1 = Fam(W_E, [R_n]) itself: key = cyclic normal form of nu(R_n), R_n = x^n y x^(1-n) y, nu(W_E) = x^5 y^2
    WE = 'xyXYYYXYYYXyxyyy'
    nu = nus.get(WE) or T.find_nu(WE, 5)
    Rn = [('x', (1, 0, 0)), ('y', (0, 0, 1)), ('X', (1, 0, -1)), ('y', (0, 0, 1))]
    fb = Counter()
    for rho in range(10):
        res, why = symbolic_bound(Rn, nu, rho)
        if res is None:
            fb['FAIL ' + why] += 1
            continue
        A, Bc, n1, m, k, nf = res
        fb[(A, Bc, n1)] += 1
        for n in range(max(n1, 3), nmax + 1):
            if n % 10 != rho:
                continue
            s_ = T.ccyc(T.csubst(nu, B.spec(Rn, n)))
            lb, _ = T.gbar_bound_conc(s_, 5, 2)
            if lb != A * n + Bc or not same_necklace(cyc_red(word_syl(s_)), nf(n)):
                fb['second check mismatch'] += 1
    print('# base family f1 (key of nu(R_n)): (A, B, n1) over the 10 residues: %s' % dict(fb))
    print('# distinct nu: %d; time %.1fs' % (len(nus), time.time() - t0))


def same_necklace(a, b):
    if len(a) != len(b):
        return False
    if not a:
        return True
    bb = b + b
    ib = inv(b)
    ibb = ib + ib
    n = len(a)
    return any(bb[i:i + n] == a for i in range(n)) or any(ibb[i:i + n] == a for i in range(n))


if __name__ == '__main__':
    main()
