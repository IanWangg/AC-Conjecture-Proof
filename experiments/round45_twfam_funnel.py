#!/usr/bin/env python3
"""Round 45 twfam: the Nielsen class of (a, b) in Gbar = Z/5 * Z/2 as core + funnel (Proposition F), and the
length function e -> ||rho0 Phi_e(w)|| on it (Corollary C', computed part).

Conventions as in round44_twfam_coset.py: mu(psi) has columns ab psi(x), ab psi(y); Gamma = <T_5, L_2, R_5> acts on
column vectors (m, n) from the left, on slopes q = m/n by Moebius maps.  The cosets Sigma psi <-> Gamma mu(psi)
(R43 Theorem 1), i.e. Gamma-orbits of ordered bases (v1, v2) of Z^2 (columns of mu(psi)).

Proposition F (checked here, proved in research/round-45-twfam.md section 2):
  Gamma is the reflection group of the region D = {0 <= Re z <= 5/2, |z - 1/2| >= 1/2} (mirrors q -> -q, q -> 5 - q,
  q -> q/(2q-1)).  Every ordered basis is Gamma-equivalent to one whose Farey edge is a core edge
  ({inf,0}, {inf,1}, {inf,2}, {0,1}, {2,3}) or a funnel edge (both slopes in [1, 5/2]); funnel edges are pairwise
  Gamma-inequivalent with trivial stabiliser.  A funnel edge e = {p/q < r/s} is the Christoffel basis
  Phi_e = (x -> c(p/q), y -> c(r/s)) (lower Christoffel words), and every coset with a funnel edge is
  Sigma Phi_e eps, eps one of the 8 signed permutations of (x, y).

Usage:
  python3 round45_twfam_funnel.py check [NRAND]          # Gamma-reduction vs exact Gamma membership, length lemma
  python3 round45_twfam_funnel.py scan WORDFILE D        # lengths on the funnel to depth D (all 8 eps, both tops)
  python3 round45_twfam_funnel.py core WORDFILE          # the 28 core cosets (deduplicated modulo Gamma), lengths, hits
"""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round36_peak_wh import red, cred, inv, apply, ab, ccanon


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


def gamma_word(lam, P):
    """(copied from round44_twfam_coset.py) syllables with chi * prod = lam, or None if lam not in chi Gamma"""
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
    """(copied from round44_twfam_coset.py) exact membership in Gamma = <T_P, L_2, R_P>"""
    w = gamma_word(rowmul((2, -P), Mx), P)
    if w is None:
        return False
    h = (1, 0, 0, 1)
    for ty, e in w:
        h = mmul(h, (1, e * P, 0, 1) if ty == 'T' else (1, 0, 2 * e, 1))
    return Mx == h or Mx == mmul((1, -P, 0, -1), h)

P = 5
REFL = {'m1': (1, 0, 0, -1), 'm2': (1, -5, 0, -1), 'm3': (1, 0, 2, -1)}   # q->-q, q->5-q, q->q/(2q-1)


def slope(v):
    m, n = v
    return None if n == 0 else Fr(m, n)          # None = infinity


def beyond(q1, q2):
    """which mirror the edge {q1, q2} lies beyond (None if the edge meets D)"""
    def le0(q):   # in [inf .. 0] through the negatives
        return q is None or q <= 0
    def ge52(q):
        return q is None or q >= Fr(5, 2)
    def in01(q):
        return q is not None and 0 <= q <= 1
    s = {q1, q2}
    if le0(q1) and le0(q2) and s != {None, Fr(0)}:
        return 'm1'
    if ge52(q1) and ge52(q2) and s != {None, Fr(5, 2)}:
        return 'm2'
    if in01(q1) and in01(q2) and s != {Fr(0), Fr(1)}:
        return 'm3'
    return None


def gamma_reduce(M):
    """N in Gamma (product of mirror reflections) with N M having its Farey edge in core or funnel"""
    N = (1, 0, 0, 1)
    for _ in range(100000):
        v1, v2 = (M[0], M[2]), (M[1], M[3])
        b = beyond(slope(v1), slope(v2))
        if b is None:
            return N, M
        R = REFL[b]
        M = mmul(R, M)
        N = mmul(R, N)
    raise RuntimeError('no termination')


CORE = [frozenset(s) for s in ({None, Fr(0)}, {None, Fr(1)}, {None, Fr(2)}, {Fr(0), Fr(1)}, {Fr(2), Fr(3)})]


def edge_type(M):
    q1, q2 = slope((M[0], M[2])), slope((M[1], M[3]))
    s = frozenset({q1, q2})
    if s in CORE:
        return 'core'
    if q1 is not None and q2 is not None and Fr(1) <= q1 <= Fr(5, 2) and Fr(1) <= q2 <= Fr(5, 2):
        return 'funnel'
    return 'other'


# ---------------------------------------------------------------- Christoffel words and the funnel tree
def christoffel(p, q):
    """lower Christoffel word with p x's and q y's: letter i (1-based) is x iff (i q mod n) > ((i-1) q mod n), n = p + q"""
    n = p + q
    return ''.join('x' if (i * q) % n > ((i - 1) * q) % n else 'y' for i in range(1, n + 1))


TOPS = {'12': (('xy', (1, 1)), ('xxy', (2, 1))), '2_52': (('xxy', (2, 1)), ('xxxyxxy', (5, 2)))}


def funnel_edges(top, depth):
    """yield (path, (wL, vL), (wU, vU)) for all Stern-Brocot edges below the top edge, depth <= depth"""
    stack = [('', TOPS[top][0], TOPS[top][1])]
    while stack:
        path, L, U = stack.pop()
        yield path, L, U
        if len(path) < depth:
            Mw = (U[0] + L[0], (L[1][0] + U[1][0], L[1][1] + U[1][1]))   # c(mediant) = c(U) c(L)
            stack.append((path + 'R', Mw, U))
            stack.append((path + 'L', L, Mw))


# ---------------------------------------------------------------- Gbar = <a | a^5> * <b | b^2>
def g_push(st, g, e):
    m = 5 if g == 0 else 2
    e %= m
    if e == 0:
        return
    if st and st[-1][0] == g:
        ne = (st[-1][1] + e) % m
        if ne:
            st[-1] = (g, ne)
        else:
            st.pop()
    else:
        st.append((g, e))


def g_word(w):
    """image of an F2-word in Gbar as a reduced syllable list"""
    st = []
    for c in w:
        if c in 'xX':
            g_push(st, 0, 1 if c == 'x' else -1)
        else:
            g_push(st, 1, 1)
    return st


def g_inv(u):
    return [(g, (-e) % (5 if g == 0 else 2)) for g, e in reversed(u)]


def g_eval(w, G, H):
    imgs = {'x': G, 'X': g_inv(G), 'y': H, 'Y': g_inv(H)}
    st = []
    for c in w:
        for g, e in imgs[c]:
            g_push(st, g, e)
    return st


def g_cyc(st):
    """cyclic reduction; returns the tuple of a-exponents of the cyclic normal form (b's implicit), or ('ELL', ...)"""
    sy = list(st)
    while len(sy) >= 2 and sy[0][0] == sy[-1][0]:
        g = sy[0][0]
        m = 5 if g == 0 else 2
        e = (sy[0][1] + sy[-1][1]) % m
        mid = sy[1:-1]
        out = []
        if e:
            out.append((g, e))
        for s in mid:
            g_push(out, *s)
        sy = out
    if len(sy) <= 1:
        return ('ELL', tuple(sy))
    return tuple(e for g, e in sy if g == 0)


def rot_canon(seq):
    return min(seq[i:] + seq[:i] for i in range(len(seq))) if seq else seq


C5 = None


def keys_c5():
    from round38_twinf_partners import c1
    nk = g_cyc(g_word(c1))
    nki = g_cyc(g_word(inv(c1)))
    return rot_canon(nk), rot_canon(nki), c1


def eps_pairs(G, H):
    Gi, Hi = g_inv(G), g_inv(H)
    return {'x,y': (G, H), 'X,y': (Gi, H), 'x,Y': (G, Hi), 'X,Y': (Gi, Hi),
            'y,x': (H, G), 'Y,x': (Hi, G), 'y,X': (H, Gi), 'Y,X': (Hi, Gi)}


EPS_AUT = {'x,y': ('x', 'y'), 'X,y': ('X', 'y'), 'x,Y': ('x', 'Y'), 'X,Y': ('X', 'Y'),
           'y,x': ('y', 'x'), 'Y,x': ('Y', 'x'), 'y,X': ('y', 'X'), 'Y,X': ('Y', 'X')}


# ---------------------------------------------------------------- checks
def check(nrand):
    rng = random.Random(45)
    fails = 0
    # (1) Gamma-reduction: N in Gamma, result core/funnel; distinct funnel edges inequivalent
    cnt = {'core': 0, 'funnel': 0, 'other': 0}
    for _ in range(nrand):
        M = (1, 0, 0, 1)
        for _ in range(rng.randint(0, 25)):
            M = mmul(M, rng.choice([(1, 1, 0, 1), (1, -1, 0, 1), (1, 0, 1, 1), (1, 0, -1, 1), (0, 1, 1, 0), (-1, 0, 0, 1)]))
        N, M2 = gamma_reduce(M)
        t = edge_type(M2)
        cnt[t] += 1
        if t == 'other' or not in_gamma(N, P) or mmul(N, M) != M2:
            fails += 1
            print('FAIL reduce', M, N, M2, t)
    print(f'Gamma-reduction of {nrand} random bases: {cnt} (other must be 0); N in Gamma checked exactly')
    # (2) funnel edges to depth 9, both tops, 8 signed orderings: pairwise Gamma-inequivalent
    reps = []
    for top in TOPS:
        for path, L, U in funnel_edges(top, 9):
            Mb = (L[1][0], U[1][0], L[1][1], U[1][1])
            for e in [(1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
                      (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0)]:
                reps.append(mmul(Mb, e))
    # canonical invariant: gamma_reduce is the identity on them (they are already reduced), so equivalence would need a
    # nontrivial element of Gamma mapping one funnel edge to another; test all pairs with equal |det| and a sample
    import itertools
    sample = rng.sample(reps, min(len(reps), 1500))
    neq = 0
    for A, B in itertools.combinations(sample, 2):
        if in_gamma(mmul(A, minv(B)), P):
            neq += 1
            print('FAIL two funnel reps equivalent', A, B)
    fails += neq
    print(f'funnel representatives (depth <= 9, both tops, 8 orderings): {len(reps)}; '
          f'{len(sample)} sampled, all {len(sample) * (len(sample) - 1) // 2} pairs Gamma-inequivalent: {neq == 0}')
    # (3) Christoffel words: Phi_e is a basis with the right matrix, and rho0(c) has a-exponents in {1,2} or {2,3}
    nb = 0
    for top in TOPS:
        for path, L, U in funnel_edges(top, 12):
            for wd, v in (L, U):
                if wd != christoffel(*v):
                    fails += 1
                    print('FAIL christoffel', wd, v)
                nk = g_cyc(g_word(wd))
                if nk[0] == 'ELL' or len(nk) != v[1] or not set(nk) <= ({1, 2} if top == '12' else {2, 3}):
                    fails += 1
                    print('FAIL collapse', wd, nk)
            nb += 1
            # basis: commutator of the pair is conjugate to [x,y]^{+-1}
            cm = cred(L[0] + U[0] + inv(L[0]) + inv(U[0]))
            if ccanon(cm) != ccanon('xyXY'):
                fails += 1
                print('FAIL basis', path)
    print(f'Christoffel pairs below both tops (depth <= 12): {nb} edges; words = lower Christoffel words, '
          f'bases, rho0-images collapse-free with a-exponents in {{1,2}} resp. {{2,3}}')
    # (4) the length lemma for rho1 = rho0 o (x->xy, y->xxy): ||rho1(v)|| = 2(|v| - 2k) if v has a sign change,
    #     no subword xYx / XyX (cyclically); k = number of positive segments
    G0, H0 = g_word('xy'), g_word('xxy')
    nl = nskip = 0
    for _ in range(nrand):
        L = rng.randint(2, 30)
        v = ''.join(rng.choice('xXyY') for _ in range(L))
        v = cred(v)
        if len(v) < 2:
            continue
        vv = v + v[:2]
        if any(vv[i:i + 3] in ('xYx', 'XyX') for i in range(len(v))):
            nskip += 1
            continue
        signs = [c.islower() for c in v]
        k = sum(1 for i in range(len(v)) if signs[i] and not signs[(i + 1) % len(v)])
        nk = g_cyc(g_eval(v, G0, H0))
        ln = 0 if nk[0] == 'ELL' else 2 * len(nk)
        pred = 2 * len(v) if k == 0 else 2 * (len(v) - 2 * k)
        nl += 1
        if ln != pred:
            fails += 1
            print('FAIL length lemma', v, ln, pred)
    print(f'length lemma for rho1: {nl} random cyclic words checked ({nskip} skipped: contain xYx/XyX)')
    print('ALL CHECKS PASSED' if fails == 0 else f'{fails} FAILURES')


def load_words(fn):
    ws = []
    with open(fn) as fh:
        for ln in fh:
            ln = ln.strip()
            if ln and not ln.startswith('#'):
                ws.append(ln.split()[-1])
    return ws


def scan(wfile, D):
    kc, kci, c1 = keys_c5()
    words = load_words(wfile)
    for wi, w in enumerate(words):
        w = cred(w)
        print(f'# word {wi}: |w| = {len(w)}, ab = {ab(w)}')
        mins = {}
        hits = []
        for top in TOPS:
            for path, L, U in funnel_edges(top, D):
                G, H = g_word(L[0]), g_word(U[0])
                for en, (GG, HH) in eps_pairs(G, H).items():
                    nk = g_cyc(g_eval(w, GG, HH))
                    ln = 0 if nk[0] == 'ELL' else 2 * len(nk)
                    d = len(path)
                    key = (top, d)
                    if key not in mins or ln < mins[key][0]:
                        mins[key] = (ln, path, en)
                    if nk[0] != 'ELL' and len(nk) == len(kc):
                        r = rot_canon(nk)
                        if r == kc or r == kci:
                            hits.append((top, path, en, '+' if r == kc else '-'))
        for key in sorted(mins):
            print('min', key, mins[key])
        print('necklace hits (condition (i)):', len(hits))
        for h in hits:
            print('  hit', h)


CORE_WORDS = {'{inf,0}': ('x', 'y'), '{inf,1}': ('x', 'xy'), '{inf,2}': ('x', 'xxy'), '{0,1}': ('y', 'xy'),
              '{2,3}': ('xxy', 'xxxy')}


def ab_mat(Gw, Hw):
    a1, a2 = ab(Gw), ab(Hw)
    return (a1[0], a2[0], a1[1], a2[1])


def core(wfile):
    """lengths and condition-(i) hits on the core cosets (5 core edges x 8 orderings), deduplicated modulo Gamma"""
    kc, kci, c1 = keys_c5()
    words = load_words(wfile)
    reps = []      # (matrix, label) of distinct cosets Gamma M
    for name, (Lw, Uw) in CORE_WORDS.items():
        for en, (sx, sy) in EPS_AUT.items():
            Gw = Lw if sx in 'xX' else Uw
            Hw = Uw if sy in 'yY' else Lw
            if sx in 'Xy' and sx != 'x':
                pass
            # explicit automorphism: x -> image of sx, y -> image of sy (letters of eps applied to (Lw, Uw))
            imgx = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sx]
            imgy = {'x': Lw, 'X': inv(Lw), 'y': Uw, 'Y': inv(Uw)}[sy]
            M = ab_mat(imgx, imgy)
            if any(in_gamma(mmul(M, minv(R)), 5) for R, _ in reps):
                continue
            reps.append((M, (name, en, imgx, imgy)))
    print(f'# {len(reps)} distinct core cosets (of 40 edge/ordering pairs)')
    for wi, w in enumerate(words):
        w = cred(w)
        print(f'# word {wi}: |w| = {len(w)}, ab = {ab(w)}')
        for M, (name, en, imgx, imgy) in reps:
            G, H = g_word(imgx), g_word(imgy)
            nk = g_cyc(g_eval(w, G, H))
            ln = 0 if nk[0] == 'ELL' else 2 * len(nk)
            hit = ''
            if nk[0] != 'ELL' and len(nk) == len(kc):
                r = rot_canon(nk)
                hit = ' HIT+' if r == kc else (' HIT-' if r == kci else '')
            print(f'core {name} {en} x->{imgx} y->{imgy} M={M} len {ln}{hit}')


if __name__ == '__main__':
    if sys.argv[1] == 'core':
        core(sys.argv[2])
    elif sys.argv[1] == 'check':
        check(int(sys.argv[2]) if len(sys.argv) > 2 else 2000)
    elif sys.argv[1] == 'scan':
        scan(sys.argv[2], int(sys.argv[3]))
