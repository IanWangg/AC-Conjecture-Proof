#!/usr/bin/env python3
"""Round 43, track en: the B_n family test at the family-test cap L + 4 = 2n + 26 uniformly in n, by a TWO-parameter symbolic
computation (research/round-43-en.md, section 3).  Derived from experiments/round40_en_bnsym.py (Round 40, section 1.4), with
run lengths a*n + b*k + c, where k is an overlap offset ranging over the region R = {n >= N0, M <= k <= n - M}.

Changes against Round 40:
(1) lengths are triples (a, b, c) = a*n + b*k + c; every comparison must have the same sign on the whole region R (exact
    rational arithmetic: strict sign at the vertices of R and no sign change along its recession rays), else NonUniform;
(2) Case 2 of Lemma A for a pair of runs of DIFFERENT growth (a constant run c against a run n + e) no longer stops the
    program: the exact offset range -l2 < d < l1 is split as d = constant (|d| < M at the end where the constant run sits),
    d = -+k with k in R (the middle family; the resulting words carry the parameter k) and d = +-n + constant; the three sets
    are disjoint and cover the range exactly.  Only the pairs (constant, n + e) and (n + e, constant) occur; any other pair
    of different growth, or a different-growth overlap inside a word that already carries k (a second offset parameter),
    stops the program (NonUniform);
(3) canonical forms: the least rotation of the RUN SEQUENCE of w or w^-1 in the tuple order (letter, (a, b, c)); this
    needs no comparison of lengths (Round 40's letter-sequence order would compare k with n - k, not uniform on R).  Two
    words with the same canon are equal for all (n, k); different canons may coincide at special (n, k) -- harmless, the
    ball is a set of specialisations and every symbolic word is expanded;
(4) validation specialises every k-word at every integer k of R and compares with the brute-force balls of
    experiments/round40_en_bnball.py (no run structure).
The rest (Lemma A cases 1 and 2, B-move check, Lemma B torus test, R_n and W_E recognised literally) is Round 40's, applied
with region-uniform comparisons.
usage: python3 -B experiments/round43_en_bnsym2.py N0 M OFF [n values to validate ...]   (region: n >= N0, M <= k <= n - M;
       M = 0: Round 40's one-parameter run).  Result: N0 = 18, M = 9, OFF = 26 is uniform (results/round43_en_bnsym2.txt).

(Round 40 docstring follows.)
Round 40, track en: the frozen families of the bridge B_n for ALL n >= N0, by a symbolic computation that is uniform in n.

Words are cyclic sequences of runs (letter, a, b) of length a*n + b (n symbolic, a >= 0).  Every comparison of two lengths
a1*n + b1, a2*n + b2 made below is decided for all n >= N0 at once (if a1 != a2 the program asserts (a1 - a2) * (value of the difference at N0) > 0,
i.e. the sign of the difference at n = N0 is that of a1 - a2, so it is the same for every n >= N0); if a comparison is not
uniform the program stops (NonUniform).

Forward moves (proved, Lemma A of the report): for cyclic words u, W and e = +-1, the forward moves u -> cyc(rot_i(u) rot_j(W^e))
with non-empty cancellation are exactly t = cyc(inverse(U \\ S) . (V \\ S)), U = u^-1, V = W^e, where S runs over the maximal
common intervals of U and V on a cyclic alignment (diagonal); |t| = |u| + |W| - 2|S|.  Moves without cancellation have length
|u| + |W| > C here (guaranteed by the B-move check below: every word is longer than C - |W|).  Case split (Lemma A): either S contains a pair of runs of U and V that start at the same position
(Case 1: extend maximally to both sides from every start-aligned pair of runs with the same letter), or S is exactly the
overlap of one run of U and one run of V (Case 2: every non-start-aligned offset; an end-aligned offset only if the next letters
differ).  In Case 2 between runs of different growth a long enough overlap would give a family of moves indexed by an offset of
size ~n: the program stops (NonUniform); between runs of equal growth the qualifying offsets are constants, enumerated in
[-K, K] (an offset qualifying at +-K stops the program).  Results t are reduced by maximality of S (checked: strict mode).
B-moves need a word of length <= C - |W| in the ball; the program checks that none occurs.

Then the ball (component of s in the forward-move graph on words of length <= C = 2n + OFF) is computed symbolically.  Torus words:
strict Whitehead minimality (all 8 Whitehead moves of F2 lengthen the word, symbolic length changes from 2-letter counts,
Lemma B of the report) and more than two syllables => not torus (Whitehead's theorem); W' and R_n are torus (explicit).
Validation: the symbolic ball, specialised at several n, is compared with the concrete balls of experiments/round40_en_bnball.py.
usage (Round 40): python3 -B experiments/round40_en_bnsym.py N0 OFF [n values to validate ...]
"""
import sys

INVL = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
N0 = 20
K = 80        # range of constant offsets in Case 2 (checked to be large enough)


class NonUniform(Exception):
    pass


from fractions import Fraction

MREG = 0
REGION = []        # constraints (al, be, ga): al*n + be*k + ga >= 0, together with n >= N0


def region_geometry():
    cons = [(1, 0, -N0)] + list(REGION)
    pts = []
    for i in range(len(cons)):
        for j in range(i + 1, len(cons)):
            a1, b1, c1 = cons[i]
            a2, b2, c2 = cons[j]
            det = a1 * b2 - a2 * b1
            if det == 0:
                continue
            n = Fraction(-c1 * b2 + c2 * b1, det)
            k = Fraction(-a1 * c2 + a2 * c1, det)
            if all(a * n + b * k + c >= 0 for a, b, c in cons):
                pts.append((n, k))
    rays = []
    for a, b, c in cons:
        for r in ((b, -a), (-b, a)):
            if r != (0, 0) and all(x * r[0] + y * r[1] >= 0 for x, y, z in cons):
                rays.append(r)
    if not REGION:                       # k unused: the old one-parameter set-up
        pts, rays = [(Fraction(N0), Fraction(0))], [(1, 0)]
    return pts, rays


GEOM = None


def sign_on_region(f):
    """sign of f = (a, b, c) (a n + b k + c) on the region, if constant; else NonUniform"""
    a, b, c = f
    if a == 0 and b == 0:
        return (c > 0) - (c < 0)
    if b != 0 and not REGION:
        raise NonUniform(('k used outside a region', f))
    pts, rays = GEOM
    vals = [a * n + b * k + c for n, k in pts]
    ders = [a * r0 + b * r1 for r0, r1 in rays]
    if all(v > 0 for v in vals) and all(d >= 0 for d in ders):
        return 1
    if all(v < 0 for v in vals) and all(d <= 0 for d in ders):
        return -1
    raise NonUniform(('non-uniform sign', f))


def cmp_len(p, q):
    """sign of p - q on the whole region (uniform), else NonUniform"""
    return sign_on_region((p[0] - q[0], p[1] - q[1], p[2] - q[2]))


def add(p, q):
    return (p[0] + q[0], p[1] + q[1], p[2] + q[2])


def subl(p, q):
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def lmin(p, q):
    return p if cmp_len(p, q) <= 0 else q


def pos(p):
    """length > 0 on the region"""
    return cmp_len(p, (0, 0, 0)) > 0


def zero(p):
    return p == (0, 0, 0)


def norm_runs(runs, strict=False):
    """cyclic run list: drop zero runs, merge equal neighbours, free-reduce inverse neighbours (cyclically);
    strict: a cancellation is an error (move results are reduced by maximality of S)"""
    r = [(c, l) for c, l in runs if not zero(l)]
    for c, l in r:
        if not pos(l):
            raise NonUniform(('negative run', c, l))
    changed = True
    while changed and len(r) > 1:
        changed = False
        for i in range(len(r)):
            j = (i + 1) % len(r)
            if i == j:
                break
            c1, l1 = r[i]
            c2, l2 = r[j]
            if c1 == c2:
                r[i] = (c1, add(l1, l2))
                del r[j]
                changed = True
                break
            if c1 == INVL[c2]:
                if strict:
                    raise NonUniform(('unexpected cancellation', r))
                s = cmp_len(l1, l2)
                if s == 0:
                    for k in sorted({i, j}, reverse=True):
                        del r[k]
                elif s > 0:
                    r[i] = (c1, subl(l1, l2))
                    del r[j]
                else:
                    r[j] = (c2, subl(l2, l1))
                    del r[i]
                changed = True
                break
    return r


def inv_runs(runs):
    return [(INVL[c], l) for c, l in reversed(runs)]


def total(runs):
    t = (0, 0, 0)
    for c, l in runs:
        t = add(t, l)
    return t


def lex_cmp(A, B):
    """lexicographic comparison of the letter sequences of two linear run lists of equal total length"""
    i = j = 0
    A = list(A)
    B = list(B)
    while i < len(A) and j < len(B):
        (c1, l1), (c2, l2) = A[i], B[j]
        if c1 != c2:
            return -1 if c1 < c2 else 1
        s = cmp_len(l1, l2)
        if s == 0:
            i += 1
            j += 1
            continue
        if s < 0:   # A's run ends first: next letter of A vs c1
            d = A[i + 1][0] if i + 1 < len(A) else None
            if d is None:
                raise NonUniform('lex end')
            B[j] = (c2, subl(l2, l1))
            return -1 if d < c1 else 1
        else:
            d = B[j + 1][0] if j + 1 < len(B) else None
            if d is None:
                raise NonUniform('lex end')
            return 1 if d < c2 else -1
    return 0


def canon(runs):
    """canonical cyclic word up to rotation and inversion: the least rotation of the RUN SEQUENCE of w or w^-1 in the
    tuple order of (letter, (a, b, c)).  Run sequences of reduced, merged cyclic words are unique up to rotation, so two
    symbolic words get the same canon iff they are the same cyclic word up to inversion as words in n, k; different canons
    may coincide at special (n, k) -- harmless: the ball is a set of specialisations and every symbolic word is expanded.
    (Round 40 compared letter sequences, which needs comparisons such as k against n - k, not uniform on the region.)"""
    best = None
    for w in (runs, inv_runs(runs)):
        for i in range(len(w)):
            r = tuple(w[i:] + w[:i])
            if best is None or r < best:
                best = r
    return best


def parse(s, n0):
    """concrete word -> runs; x-runs of length >= n0/2 become (1, L - n0) etc. (classification at n0)"""
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        L = j - i
        if s[i] in 'xX':
            a, b = divmod(L, n0)
            if b > n0 // 2:
                a, b = a + 1, b - n0
            out.append((s[i], (a, 0, b)))
        else:
            out.append((s[i], (0, 0, L)))
        i = j
    return norm_runs(out)


def spec(runs, n, k=0):
    return ''.join(c * (l[0] * n + l[1] * k + l[2]) for c, l in runs)


def has_k(runs):
    return any(l[1] != 0 for c, l in runs)


def lmax(p, q):
    return p if cmp_len(p, q) >= 0 else q


def slice_lin(runs, a, b):
    """linear subword [a, b) of a linear run list (0 <= a <= b <= total), symbolic positions"""
    out = []
    pos = (0, 0, 0)
    for c, l in runs:
        st, en = lmax(pos, a), lmin(add(pos, l), b)
        if cmp_len(en, st) > 0:
            out.append((c, subl(en, st)))
        pos = add(pos, l)
    return out


def rot(X, i):
    return list(X[i:]) + list(X[:i])


def moves(u, W, C):
    """all forward-move results of length <= C (symbolic), Lemma A cases 1 and 2; returns a set of canonical words"""
    U = inv_runs(list(u))
    res = set()
    lu, lw = total(U), total(W)
    lmn = lmin(lu, lw)
    tau2 = subl(add(lu, lw), C)                    # |t| <= C  <=>  2|S| >= tau2
    for e in (1, -1):
        V = list(W) if e == 1 else inv_runs(list(W))
        nU, nV = len(U), len(V)
        # Case 2 of Lemma A: S is the overlap of a single pair of runs (same letter) that is not start-aligned.
        for i in range(nU):
            for j in range(nV):
                (c1, l1), (c2, l2) = U[i], V[j]
                if c1 != c2:
                    continue
                m2 = add(lmin(l1, l2), lmin(l1, l2))
                if cmp_len(m2, tau2) < 0:
                    continue                    # no overlap of these two runs is long enough
                same = (l1[0], l1[1]) == (l2[0], l2[1])
                if same:
                    offs = [(0, 0, d) for d in range(-K, K + 1)]   # equal growth: the offsets that matter are constants
                else:
                    if has_k(U) or has_k(V):
                        raise NonUniform(('second offset parameter needed', c1, l1, l2, tau2))
                    if not REGION:
                        raise NonUniform(('runs of different growth may overlap in a family', c1, l1, l2, tau2))
                    # different growth: the exact offset range -l2 < d < l1, split at the region parameter k
                    # (constants near the ends, the middle family +-k with M <= k <= n - M, +-n + constants)
                    e1, e2 = l1[2], l2[2]
                    if (l1[0], l1[1], l2[0], l2[1]) == (0, 0, 1, 0):      # U-run constant e1, V-run n + e2
                        offs = [(0, 0, c) for c in range(-(MREG - 1), e1)] + [(0, -1, 0)] + \
                               [(-1, 0, c) for c in range(1 - e2, MREG)]
                    elif (l1[0], l1[1], l2[0], l2[1]) == (1, 0, 0, 0):    # U-run n + e1, V-run constant e2
                        offs = [(0, 0, c) for c in range(1 - e2, MREG)] + [(0, 1, 0)] + \
                               [(1, 0, c) for c in range(-(MREG - 1), e1)]
                    else:
                        raise NonUniform(('growth pair not covered', l1, l2))
                rU, rV = rot(U, i), rot(V, j)
                rU2, rV2 = rU + rU, rV + rV
                for d in offs:
                    if d == (0, 0, 0):
                        continue                # start-aligned: Case 1
                    sS = lmax((0, 0, 0), d)
                    eS = lmin(l1, add(l2, d))   # min(l1, d + l2)
                    ov = subl(eS, sS)
                    if cmp_len(add(ov, ov), tau2) < 0:
                        continue
                    if d[0] == 0 and d[1] == 0 and same and abs(d[2]) == K:
                        raise NonUniform('offset range too small')
                    if add(l2, d) == l1 and U[(i + 1) % nU][0] == V[(j + 1) % nV][0]:
                        continue                # end-aligned and S extends into the next (start-aligned) runs: Case 1
                    RU = slice_lin(rU2, eS, add(lu, sS))
                    RV = slice_lin(rV2, subl(eS, d), subl(add(lw, sS), d))
                    t = norm_runs(inv_runs(RU) + RV, strict=True)
                    lt = total(t)
                    if lt != subl(add(lu, lw), add(ov, ov)):
                        raise NonUniform(('length mismatch (case 2)', lt, lu, lw, ov))
                    if cmp_len(lt, C) <= 0 and t:
                        res.add(canon(t))
        # Case 1 of Lemma A: S contains a start-aligned pair of runs with the same letter.
        for i in range(nU):
            for j in range(nV):
                if U[i][0] != V[j][0]:
                    continue
                R = (0, 0, 0)
                k = 0
                while True:
                    if cmp_len(R, lmn) >= 0:
                        raise NonUniform('wrap right')
                    (c1, l1), (c2, l2) = U[(i + k) % nU], V[(j + k) % nV]
                    if c1 != c2:
                        break
                    R = add(R, lmin(l1, l2))
                    if l1 != l2:
                        break
                    k += 1
                L = (0, 0, 0)
                k = 1
                while True:
                    if cmp_len(add(L, R), lmn) >= 0:
                        raise NonUniform('wrap left')
                    (c1, l1), (c2, l2) = U[(i - k) % nU], V[(j - k) % nV]
                    if c1 != c2:
                        break
                    L = add(L, lmin(l1, l2))
                    if l1 != l2:
                        break
                    k += 1
                Sl = add(L, R)
                if cmp_len(Sl, lmn) >= 0:
                    raise NonUniform('S covers a word')
                if cmp_len(add(Sl, Sl), tau2) < 0:
                    continue
                RU = slice_lin(rot(U, i), R, subl(lu, L))
                RV = slice_lin(rot(V, j), R, subl(lw, L))
                t = norm_runs(inv_runs(RU) + RV, strict=True)
                lt = total(t)
                if lt != subl(add(lu, lw), add(Sl, Sl)):
                    raise NonUniform(('length mismatch', lt, lu, lw, Sl))
                if cmp_len(lt, C) <= 0 and t:
                    res.add(canon(t))
    return res


def wh_deltas(runs):
    """length changes of the 8 Whitehead moves (b -> b a, b -> a^-1 b), symbolic"""
    r = list(runs)
    cnt = {}
    tot = {c: (0, 0, 0) for c in 'xXyY'}
    for k, (c, l) in enumerate(r):
        tot[c] = add(tot[c], l)
        d = r[(k + 1) % len(r)][0]
        cnt[c + d] = cnt.get(c + d, 0) + 1
    out = []
    for a in 'xXyY':
        b = 'y' if a in 'xX' else 'x'
        B, A = b.upper(), INVL[a]
        nb = add(tot[b], tot[B])
        out.append(subl(nb, (0, 0, 2 * cnt.get(b + A, 0) + 2 * cnt.get(a + B, 0))))
        out.append(subl(nb, (0, 0, 2 * cnt.get(a + b, 0) + 2 * cnt.get(B + A, 0))))
    return out


def main():
    global N0, GEOM, REGION, MREG
    N0 = int(sys.argv[1])
    M = int(sys.argv[2])
    OFF = int(sys.argv[3])
    val = [int(x) for x in sys.argv[4:]]
    if M > 0:
        assert M <= K and N0 >= 2 * M
        REGION = [(0, 1, -M), (1, -1, -M)]     # M <= k <= n - M
        MREG = M
    GEOM = region_geometry()
    print('region: n >= %d%s; vertices %s, rays %s' % (N0, (', %d <= k <= n - %d' % (M, M)) if M > 0 else '',
                                                    [(str(a), str(b)) for a, b in GEOM[0]], GEOM[1]), flush=True)
    n0 = N0
    r1 = 'x' * (n0 - 1) + 'y' + 'X' * (n0 - 2) + 'yyyxyyyxYXYYY'
    r2 = 'x' * n0 + 'yy' + 'X' * (n0 - 2) + 'yyyxyyyxYXYY'
    C = (2, 0, OFF)
    WP = 'XYYYXYYYXyxyyyxy'
    out = {}
    for name, Ws, ss in (('W=r1', r1, r2), ('W=r2', r2, r1)):
        W = parse(Ws, n0)
        s0 = canon(parse(ss, n0))
        seen = {s0}
        q = [s0]
        k = 0
        while k < len(q):
            for t in moves(q[k], W, C):
                if t not in seen:
                    seen.add(t)
                    q.append(t)
            k += 1
        # B-moves impossible: every word longer than C - |W|
        lw = total(W)
        bmove = all(cmp_len(total(list(w)), subl(C, lw)) > 0 for w in seen)
        # torus test
        torus, nontorus, undecided = [], 0, []
        for w in seen:
            wl = list(w)
            nsyl = len(wl)
            cw = spec(wl, 50, 25)
            if canon(parse(WP, n0)) == w:
                torus.append(('T(2,5) = W\'', cw[:40]))
                continue
            if nsyl == 4 and [c for c, l in wl] in (['X', 'Y', 'x', 'Y'], ['X', 'y', 'x', 'y']) and \
               sorted([l for c, l in wl]) == sorted([(1, 0, 0), (0, 0, 1), (1, 0, -1), (0, 0, 1)]):
                torus.append(('T(2,2n-1) = R_n', cw[:40]))
                continue
            ds = wh_deltas(wl)
            if all(cmp_len(d, (0, 0, 0)) > 0 for d in ds) and nsyl > 2:
                nontorus += 1
            else:
                undecided.append((spec(wl, n0, n0 // 2), ds))
        nk = sum(1 for w in seen if has_k(list(w)))
        print(f'{name}, cap 2n+{OFF}, uniform on the region: ball {len(seen)} symbolic words ({nk} with k); B-moves impossible: {bmove}; '
              f'torus words {torus}; strictly Whitehead-minimal non-torus words {nontorus}; undecided {len(undecided)}', flush=True)
        for u in undecided[:10]:
            print('   undecided:', u)
        out[name] = (W, seen, ss, Ws)
    if val:
        sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
        import round40_en_bnball as BB
        for n in val:
            r1n, r2n = BB.bn(n)
            for name, Wn, sn in (('W=r1', r1n, r2n), ('W=r2', r2n, r1n)):
                conc = BB.ball(Wn, sn, 2 * n + OFF)
                symb = set()
                for w in out[name][1]:
                    if has_k(list(w)):
                        symb |= set(BB.canon(spec(list(w), n, kk)) for kk in range(M, n - M + 1))
                    else:
                        symb.add(BB.canon(spec(list(w), n)))
                print(f'validation n = {n} {name}: concrete ball {len(conc)}, specialised symbolic ball {len(symb)}, equal: {conc == symb}', flush=True)


if __name__ == '__main__':
    main()
