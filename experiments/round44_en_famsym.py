#!/usr/bin/env python3
"""Round 44, track en: the frozen families of EVERY component of the E(n) closure, uniformly in n, at the closure cap
L = 2n + 22 and at the family-test cap L + 4 = 2n + 26 (research/round-44-en.md, section 1).

Engine: experiments/round43_en_bnsym2.py (Round 43; Lemma A forward moves on run sequences with lengths a*n + b*k + c, every
comparison decided on the whole region R = {n >= N0, M <= k <= n - M}, Case 2 different-growth overlaps split into constants, the
middle family -+k and -+n + constants), imported unchanged.  New here:
  * words of ANY component (W, s) of the closure: both letters may carry long runs; a run of length L >= n0/2 in the dump at n0
    becomes a*n + b (-n0/2 < b <= n0/2), shorter runs stay constants; the symbolisation is checked by specialising back at n0 and at
    the other dumps (n0 - 1, n0 - 2): the specialised class word must be the closure's class word there literally;
  * the start word of the component is its least word minw (any word of a component generates it);
  * torus test, symbolic: two syllables => torus (x^p y^q); all 8 Whitehead length changes > 0 on R and > 2 syllables =>
    not torus (Lemma B of Round 40); otherwise a symbolic Whitehead reduction is attempted (only maps that substitute a letter
    all of whose runs are constants, so the run structure stays bounded); a word that cannot be decided is reported UNDECIDED;
  * B-moves impossible: every word longer than C - |W| on R;
  * output per component: region, symbolic ball size as a function of n (words without k count 1, a k-family counts n - 2M + 1),
    number of k-families, torus words (symbolic, with their specialisation at n0), undecided words; and, with --check N...,
    the specialised symbolic balls compared word for word with the brute-force balls of experiments/round44_en_bball.cpp (no run
    structure, all rotation pairs) at the listed n.
usage: python3 -B experiments/round44_en_famsym.py SIGDIR n0 OFF N0 M [--check n1,n2,...] [--only i,j,...] [--limit K]
       SIGDIR holds sig_en{n}_und.txt (closure signatures written by experiments/round40_en_run.sh ... und) for n0, n0-1, n0-2.
"""
import sys
import importlib.util
import subprocess
import time
from collections import Counter

EXP = '/home/user/ac-conjecture-proof/experiments'
_sp = importlib.util.spec_from_file_location('bn2', EXP + '/round43_en_bnsym2.py')
B = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(B)
INVL = B.INVL


def setup(N0, M):
    B.N0 = N0
    if M > 0:
        B.REGION = [(0, 1, -M), (1, -1, -M)]
        B.MREG = M
    else:
        B.REGION = []
        B.MREG = 0
    B.GEOM = B.region_geometry()


def parse_any(s, n0):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        L = j - i
        a, b = divmod(L, n0)
        if b > n0 // 2:
            a, b = a + 1, b - n0
        out.append((s[i], (a, 0, b)))
        i = j
    # merge the cyclic wrap (first and last run with the same letter)
    if len(out) > 1 and out[0][0] == out[-1][0]:
        c, l1 = out[0]
        _, l2 = out[-1]
        # recompute from the merged concrete length
        L = (l1[0] + l2[0]) * n0 + l1[2] + l2[2]
        a, b = divmod(L, n0)
        if b > n0 // 2:
            a, b = a + 1, b - n0
        out = [(c, (a, 0, b))] + out[1:-1]
    return B.norm_runs(out)


def conc_canon(w):
    INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
    wi = ''.join(INV[c] for c in reversed(w))
    n = len(w)
    return min(min(w[i:] + w[:i] for i in range(n)), min(wi[i:] + wi[:i] for i in range(n)))



# ---------------------------------------------------------------- moves: Round 43's Lemma A engine + the (D') moves
def moves2(u, W, C):
    """forward moves of u with W frozen, |t| <= C: Round 43's B.moves (Lemma A cases 1, 2) for every alignment whose maximal
    agreement interval S is shorter than |u|; the alignments with |S| >= |u| (u cancelled completely, case (D') of Round 38 Lemma 1;
    possible only when |u| < |W|) are skipped there and produced by dprime() below.  If |u| >= |W| the original exceptions stand."""
    U = B.inv_runs(list(u))
    lu, lw = B.total(U), B.total(W)
    if B.cmp_len(lu, lw) >= 0:
        return B.moves(list(u), W, C)
    saved = B.NonUniform

    class Skip(Exception):
        pass
    # run Round 43's code with the three 'S covers u' exceptions turned into a skip of that (i, j) pair
    res = set()
    res |= _moves_skip(u, W, C)
    res |= dprime(u, W, C)
    return res


def _moves_skip(u, W, C):
    U = B.inv_runs(list(u))
    res = set()
    lu, lw = B.total(U), B.total(W)
    lmn = B.lmin(lu, lw)
    tau2 = B.subl(B.add(lu, lw), C)
    K = B.K
    for e in (1, -1):
        V = list(W) if e == 1 else B.inv_runs(list(W))
        nU, nV = len(U), len(V)
        for i in range(nU):
            for j in range(nV):
                (c1, l1), (c2, l2) = U[i], V[j]
                if c1 != c2:
                    continue
                m2 = B.add(B.lmin(l1, l2), B.lmin(l1, l2))
                if B.cmp_len(m2, tau2) < 0:
                    continue
                same = (l1[0], l1[1]) == (l2[0], l2[1])
                if same:
                    offs = [(0, 0, d) for d in range(-K, K + 1)]
                else:
                    if B.has_k(U) or B.has_k(V):
                        raise B.NonUniform(('second offset parameter needed', c1, l1, l2, tau2))
                    if not B.REGION:
                        raise B.NonUniform(('runs of different growth may overlap in a family', c1, l1, l2, tau2))
                    e1, e2 = l1[2], l2[2]
                    MREG = B.MREG
                    if (l1[0], l1[1], l2[0], l2[1]) == (0, 0, 1, 0):
                        offs = [(0, 0, c) for c in range(-(MREG - 1), e1)] + [(0, -1, 0)] + [(-1, 0, c) for c in range(1 - e2, MREG)]
                    elif (l1[0], l1[1], l2[0], l2[1]) == (1, 0, 0, 0):
                        offs = [(0, 0, c) for c in range(1 - e2, MREG)] + [(0, 1, 0)] + [(1, 0, c) for c in range(-(MREG - 1), e1)]
                    else:
                        raise B.NonUniform(('growth pair not covered', l1, l2))
                rU, rV = B.rot(U, i), B.rot(V, j)
                rU2, rV2 = rU + rU, rV + rV
                for d in offs:
                    if d == (0, 0, 0):
                        continue
                    sS = B.lmax((0, 0, 0), d)
                    eS = B.lmin(l1, B.add(l2, d))
                    ov = B.subl(eS, sS)
                    if B.cmp_len(B.add(ov, ov), tau2) < 0:
                        continue
                    if d[0] == 0 and d[1] == 0 and same and abs(d[2]) == K:
                        raise B.NonUniform('offset range too small')
                    if B.add(l2, d) == l1 and U[(i + 1) % nU][0] == V[(j + 1) % nV][0]:
                        continue
                    RU = B.slice_lin(rU2, eS, B.add(lu, sS))
                    RV = B.slice_lin(rV2, B.subl(eS, d), B.subl(B.add(lw, sS), d))
                    t = B.norm_runs(B.inv_runs(RU) + RV, strict=True)
                    lt = B.total(t)
                    if lt != B.subl(B.add(lu, lw), B.add(ov, ov)):
                        raise B.NonUniform(('length mismatch (case 2)', lt, lu, lw, ov))
                    if B.cmp_len(lt, C) <= 0 and t:
                        res.add(B.canon(t))
        for i in range(nU):
            for j in range(nV):
                if U[i][0] != V[j][0]:
                    continue
                R = (0, 0, 0)
                k = 0
                skip = False
                while True:
                    if B.cmp_len(R, lmn) >= 0:
                        skip = True
                        break
                    (c1, l1), (c2, l2) = U[(i + k) % nU], V[(j + k) % nV]
                    if c1 != c2:
                        break
                    R = B.add(R, B.lmin(l1, l2))
                    if l1 != l2:
                        break
                    k += 1
                if skip:
                    continue
                L = (0, 0, 0)
                k = 1
                while True:
                    if B.cmp_len(B.add(L, R), lmn) >= 0:
                        skip = True
                        break
                    (c1, l1), (c2, l2) = U[(i - k) % nU], V[(j - k) % nV]
                    if c1 != c2:
                        break
                    L = B.add(L, B.lmin(l1, l2))
                    if l1 != l2:
                        break
                    k += 1
                if skip:
                    continue
                Sl = B.add(L, R)
                if B.cmp_len(Sl, lmn) >= 0:
                    continue
                if B.cmp_len(B.add(Sl, Sl), tau2) < 0:
                    continue
                RU = B.slice_lin(B.rot(U, i), R, B.subl(lu, L))
                RV = B.slice_lin(B.rot(V, j), R, B.subl(lw, L))
                t = B.norm_runs(B.inv_runs(RU) + RV, strict=True)
                lt = B.total(t)
                if lt != B.subl(B.add(lu, lw), B.add(Sl, Sl)):
                    raise B.NonUniform(('length mismatch', lt, lu, lw, Sl))
                if B.cmp_len(lt, C) <= 0 and t:
                    res.add(B.canon(t))
    return res


def dprime(u, W, C):
    """(D') moves: rot_j(W^e) = P . Y with P a rotation of u^-1 (u cancelled completely), result cyc(Y).  P runs over all
    rotations of U = u^-1 as linear run lists (at run boundaries, and inside runs of constant length); an occurrence of P in the
    cyclic word V = W^e starts at the end of a V-run (first run of P a suffix of it), continues with V-runs equal to P's middle
    runs, and ends inside a V-run (last run of P a prefix of it).  A rotation P with a single run, or a split of a run of
    non-constant length, raises NonUniform."""
    U = B.inv_runs(list(u))
    res = set()
    nU = len(U)
    rots = []
    for i in range(nU):
        rots.append(B.rot(U, i))
        c, l = U[i]
        if l[0] != 0 or l[1] != 0:
            continue
        for a in range(1, l[2]):
            r = B.rot(U, i)
            rots.append([(c, (0, 0, l[2] - a))] + r[1:] + [(c, (0, 0, a))])
    for e in (1, -1):
        V = list(W) if e == 1 else B.inv_runs(list(W))
        nV = len(V)
        for P in rots:
            P = [x for x in P if x[1] != (0, 0, 0)]
            if len(P) < 2:
                raise B.NonUniform('dprime: single-run rotation')
            r = len(P)
            for j in range(nV):
                ok = True
                if V[j][0] != P[0][0] or B.cmp_len(V[j][1], P[0][1]) < 0:
                    continue
                for t in range(1, r - 1):
                    vv = V[(j + t) % nV]
                    if vv[0] != P[t][0] or vv[1] != P[t][1]:
                        ok = False
                        break
                if not ok:
                    continue
                last = V[(j + r - 1) % nV]
                if last[0] != P[-1][0] or B.cmp_len(last[1], P[-1][1]) < 0:
                    continue
                if r - 1 >= nV:
                    raise B.NonUniform('dprime: occurrence wraps')
                # Y: rest of last run, runs after it up to V[j - 1], then V[j] minus its suffix P[0]
                Y = [(last[0], B.subl(last[1], P[-1][1]))]
                idx = (j + r) % nV
                while idx != j:
                    Y.append(V[idx])
                    idx = (idx + 1) % nV
                Y.append((V[j][0], B.subl(V[j][1], P[0][1])))
                t = B.norm_runs(Y)
                if t and B.cmp_len(B.total(t), C) <= 0:
                    res.add(B.canon(t))
    return res


def sym_ball(Wr, sr, C):
    s0 = B.canon(sr)
    seen = {s0}
    q = [s0]
    k = 0
    while k < len(q):
        for t in moves2(list(q[k]), Wr, C):
            if t not in seen:
                seen.add(t)
                q.append(t)
        k += 1
        if len(q) > 20000:
            raise B.NonUniform('ball too large')
    return seen


# ---------------------------------------------------------------- symbolic Whitehead reduction (bounded run structure)
def apply_wh(runs, a, kind):
    """Whitehead map with multiplier letter a (in xXyY): kind 0: b -> b a (B -> A B); kind 1: b -> a^-1 b (B -> B a).
    Only allowed if every run of the substituted letter b (and B) is a constant; returns the reduced cyclic run list."""
    b = 'y' if a in 'xX' else 'x'
    Bc = INVL[b]
    A = INVL[a]
    out = []
    for c, l in runs:
        if c in (b, Bc):
            if l[0] != 0 or l[1] != 0:
                return None
            m = l[2]
            if c == b:
                piece = [(b, (0, 0, 1)), (a, (0, 0, 1))] if kind == 0 else [(A, (0, 0, 1)), (b, (0, 0, 1))]
            else:
                piece = [(A, (0, 0, 1)), (Bc, (0, 0, 1))] if kind == 0 else [(Bc, (0, 0, 1)), (a, (0, 0, 1))]
            out.extend(piece * m)
        else:
            out.append((c, l))
    try:
        return B.norm_runs(out)
    except B.NonUniform:
        return None


WH_ORDER = [(a, kind) for a in 'xXyY' for kind in (0, 1)]     # the order of B.wh_deltas


def signs(wl):
    out = []
    for d in B.wh_deltas(wl):
        try:
            out.append(B.cmp_len(d, (0, 0, 0)))
        except B.NonUniform:
            out.append(None)
    return out


def four_syllable_type(wl):
    """x^a y^e x^b y^f with |e| = |f| = 1 (or x, y exchanged): if e = f the map y -> x^-b y (a power of a Whitehead map, so the
    cyclic length changes by |a - b| + 2 - |a| - |b| - 2 <= 0) gives x^(a-b) y^2, a T(2, |a - b|) relator; returns the symbolic
    P = |a - b| (as a length triple) or None."""
    if len(wl) != 4:
        return None
    for big, small in (('x', 'y'), ('y', 'x')):
        if wl[0][0].lower() == big:
            r = wl
        else:
            r = wl[1:] + wl[:1]
        if [c.lower() for c, l in r] != [big, small, big, small]:
            continue
        if r[1][1] != (0, 0, 1) or r[3][1] != (0, 0, 1) or r[1][0] != r[3][0]:
            continue           # (round 44 fix: try the other choice of the big letter instead of giving up)
        a = r[0][1] if r[0][0] == big else (-r[0][1][0], -r[0][1][1], -r[0][1][2])
        b = r[2][1] if r[2][0] == big else (-r[2][1][0], -r[2][1][1], -r[2][1][2])
        P = B.subl(a, b)
        if B.cmp_len(P, (0, 0, 0)) < 0:
            P = (-P[0], -P[1], -P[2])
        return P
    return None


def conc_torus(w):
    """concrete torus test (all runs constant): Whitehead reduction + level BFS; returns (P, Q) or None"""
    import itertools
    INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}

    def cyc(s):
        st = []
        for c in s:
            if st and st[-1] == INV[c]:
                st.pop()
            else:
                st.append(c)
        i, j = 0, len(st)
        while j - i >= 2 and st[i] == INV[st[j - 1]]:
            i += 1
            j -= 1
        return ''.join(st[i:j])

    def maps(s):
        for a in 'xXyY':
            b = 'y' if a in 'xX' else 'x'
            Bc, A = INV[b], INV[a]
            for kind in (0, 1):
                d = {b: b + a, Bc: A + Bc} if kind == 0 else {b: A + b, Bc: Bc + a}
                yield cyc(''.join(d.get(c, c) for c in s))

    s = w
    while True:
        best = min(maps(s), key=len)
        if len(best) < len(s):
            s = best
        else:
            break
    level = {s}
    q = [s]
    while q:
        u = q.pop()
        runs = [len(list(g)) for _, g in itertools.groupby(u + u[0] if False else u)]
        if len(set(u.lower())) < 2:
            return None
        # syllables (cyclic)
        syl = 1 + sum(1 for i in range(len(u)) if u[i] != u[i - 1]) - (1 if u[0] == u[-1] and len(u) > 1 else 0)
        syl = sum(1 for i in range(len(u)) if u[i] != u[i - 1])
        if syl <= 2:
            return (u.lower().count('x'), u.lower().count('y'))
        for t in maps(u):
            if len(t) == len(u) and t not in level:
                level.add(t)
                q.append(t)
        if len(level) > 5000:
            return 'big'
    return None


def sym_level(w, cap=400):
    """the minimal Whitehead level of a strictly non-reducible symbolic word w (no change < 0 on the region): closure under the
    Whitehead maps of change 0 (applied symbolically; a change-0 map substituting a letter with non-constant runs raises
    NonUniform) and the 8 signed letter permutations; returns the set of run tuples (B.canon keys) and the raw words."""
    start = list(w)
    seen = {B.canon(start)}
    out = [start]
    q = [start]
    while q:
        u = q.pop()
        sg = signs(u)
        if any(x is None for x in sg):
            raise B.NonUniform('level: non-uniform Whitehead change')
        if any(x == -1 for x in sg):
            raise B.NonUniform('level: word not minimal')
        imgs = []
        for idx, x in enumerate(sg):
            if x == 0:
                a, kind = WH_ORDER[idx]
                r = apply_wh(u, a, kind)
                if r is None:
                    raise B.NonUniform('level: change-0 map not applicable symbolically')
                imgs.append(r)
        for sw in (0, 1):
            for ex in (0, 1):
                for ey in (0, 1):
                    ix = 'y' if sw else 'x'
                    iy = 'x' if sw else 'y'
                    if ex:
                        ix = INVL[ix]
                    if ey:
                        iy = INVL[iy]
                    pm = {'x': ix, 'X': INVL[ix], 'y': iy, 'Y': INVL[iy]}
                    imgs.append([(pm[c], l) for c, l in u])
        for r in imgs:
            k = B.canon(r)
            if k not in seen:
                seen.add(k)
                out.append(list(k))
                q.append(list(k))
                if len(seen) > cap:
                    raise B.NonUniform('level too large')
    return seen, out


def torus_test(w, depth=0):
    """('torus', info) / ('nontorus', None) / ('undecided', None) for a symbolic cyclic word (tuple of runs)."""
    wl = list(w)
    if len(wl) <= 2:
        return 'torus', ('2-syllable', [l for c, l in wl])
    sg = signs(wl)
    if all(s == 1 for s in sg):
        return 'nontorus', None
    if depth > 60:
        return 'undecided', None
    for idx, s in enumerate(sg):
        if s == -1:
            a, kind = WH_ORDER[idx]
            r = apply_wh(wl, a, kind)
            if r is not None:
                return torus_test(tuple(r), depth + 1)
    if all(l[0] == 0 and l[1] == 0 for c, l in wl):
        conc = ''.join(c * l[2] for c, l in wl)
        res = conc_torus(conc)
        if res is None:
            return 'nontorus', None
        if res == 'big':
            return 'undecided', None
        return 'torus', ('constant', res)
    P = four_syllable_type(wl)
    if P is not None:
        return 'torus', ('x^P y^2 with P', P)
    # minimal with a change-0 map: explore the level symbolically (Whitehead: the minimal words of an orbit are joined by
    # change-0 Whitehead maps and letter permutations; x^p y^q would lie in the level)
    try:
        seen, words = sym_level(wl)
    except B.NonUniform:
        return 'undecided', None
    for u in words:
        if len(u) <= 2:
            return 'torus', ('level 2-syllable', [l for c, l in u])
        P = four_syllable_type(u)
        if P is not None:
            return 'torus', ('level x^P y^2 with P', P)
    return 'nontorus-level', len(seen)


def size_fn(ball, M):
    c0 = sum(1 for w in ball if not B.has_k(list(w)))
    ck = sum(1 for w in ball if B.has_k(list(w)))
    return c0, ck          # size(n) = c0 + ck * (n - 2M + 1)


def specialise(ball, n, M):
    out = set()
    for w in ball:
        wl = list(w)
        if B.has_k(wl):
            for kk in range(M, n - M + 1):
                out.add(conc_canon(B.spec(wl, n, kk)))
        else:
            out.add(conc_canon(B.spec(wl, n)))
    return out


def read_sig(path):
    comps = []
    for ln in open(path):
        if ln.startswith('C '):
            f = ln.split()
            comps.append((int(f[1]), f[2], f[3], int(f[5])))
    return comps


def main():
    sigdir, n0, OFF, N0, M = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    args = sys.argv[6:]
    check = [int(x) for x in args[args.index('--check') + 1].split(',')] if '--check' in args else []
    only = set(int(x) for x in args[args.index('--only') + 1].split(',')) if '--only' in args else None
    limit = int(args[args.index('--limit') + 1]) if '--limit' in args else None
    setup(N0, M)
    print('# region: n >= %d%s, cap 2n+%d' % (N0, (', %d <= k <= n - %d' % (M, M)) if M else '', OFF), flush=True)
    comps = read_sig('%s/sig_en%d_und.txt' % (sigdir, n0))
    other = {}
    for m in (n0 - 1, n0 - 2):
        try:
            other[m] = {c[1]: c for c in read_sig('%s/sig_en%d_und.txt' % (sigdir, m))}
        except FileNotFoundError:
            pass
    C = (2, 0, OFF)
    stats = Counter()
    t0 = time.time()
    todo = []
    for idx, Wc, minw, size in comps:
        if only is not None and idx not in only:
            continue
        if limit is not None and len(todo) >= limit:
            break
        todo.append((idx, Wc, minw, size))
    bb_lines = []
    results = []
    for idx, Wc, minw, size in todo:
        Wr = parse_any(Wc, n0)
        sr = parse_any(minw, n0)
        rec = {'idx': idx, 'W': Wc, 's': minw, 'size': size}
        if B.spec(Wr, n0) != Wc and conc_canon(B.spec(Wr, n0)) != conc_canon(Wc):
            rec['status'] = 'PARSEFAIL'
            stats['PARSEFAIL'] += 1
            results.append(rec)
            continue
        # torus classes (x^P y^2) are handled exactly by the torus-family theory (Lemma E/K), not here
        if len(Wr) <= 2:
            rec['status'] = 'TORUSCLASS'
            stats['TORUSCLASS'] += 1
            results.append(rec)
            continue
        # symbolisation check against the other dumps
        okm = True
        for m, d in other.items():
            wm = B.spec(Wr, m)
            if wm not in d:
                okm = False
                rec.setdefault('notes', []).append('class not literal at n=%d' % m)
            else:
                rec.setdefault('sizes', {})[m] = d[wm][3]
        rec['sizes'] = dict(rec.get('sizes', {}))
        rec['sizes'][n0] = size
        try:
            ball = sym_ball(Wr, sr, C)
            lw = B.total(Wr)
            bmove = all(B.cmp_len(B.total(list(w)), B.subl(C, lw)) > 0 for w in ball)
            tor, und = [], []
            for w in ball:
                r, info = torus_test(w)
                if r == 'torus':
                    tor.append((w, info))
                elif r == 'undecided':
                    und.append(w)
                elif r == 'nontorus-level':
                    rec.setdefault('levelwords', 0)
                    rec['levelwords'] = rec.get('levelwords', 0) + 1
            c0, ck = size_fn(ball, M)
            rec.update(status='UNIFORM', c0=c0, ck=ck, bmove=bmove, torus=tor, undecided=und, ball=ball)
            stats['UNIFORM'] += 1
            if not bmove:
                stats['BMOVE_POSSIBLE'] += 1
            if und:
                stats['UNDECIDED_WORDS'] += 1
            stats['torus words'] += len(tor)
            if ck:
                stats['with k-families'] += 1
        except B.NonUniform as e:
            rec['status'] = 'NONUNIFORM'
            rec['reason'] = str(e)[:200]
            stats['NONUNIFORM'] += 1
        results.append(rec)
        for m in check:
            bb_lines.append((idx, m, B.spec(Wr, m), B.spec(sr, m), 2 * m + OFF))
    print('# symbolic part: %d components in %.1fs: %s' % (len(todo), time.time() - t0, dict(stats)), flush=True)
    # brute-force comparison
    bres = {}
    if bb_lines:
        inp = ''.join('%s %s %d\n' % (W, s, Cc) for _, _, W, s, Cc in bb_lines)
        out = subprocess.run([sigdir + '/../bball', '--words'], input=inp, capture_output=True, text=True).stdout.split('\n')
        for (idx, m, W, s, Cc), ln in zip(bb_lines, out):
            f = ln.split()
            bres[(idx, m)] = (int(f[1]), int(f[2]), set(f[4:]))
    nchk = Counter()
    for rec in results:
        line = 'COMP %d %s s %s status %s' % (rec['idx'], rec['W'], rec['s'], rec['status'])
        if rec['status'] == 'UNIFORM':
            line += ' size(n) = %d%s; closure sizes %s; B-moves impossible %s; torus words %d %s; undecided %d' % (
                rec['c0'], (' + %d(n - %d)' % (rec['ck'], 2 * M - 1)) if rec['ck'] else '', sorted(rec['sizes'].items()),
                rec['bmove'], len(rec['torus']), sorted((B.spec(list(w), n0, n0 // 2), str(info)) for w, info in rec['torus']), len(rec['undecided']))
            if rec['undecided']:
                line += ' UNDECIDED-WORDS %s' % [B.spec(list(w), n0, n0 // 2) for w in rec['undecided']]
            # closure size check (cap L only, OFF == 22): specialised size must equal the closure component size
            if OFF == 22:
                for m, sz in rec['sizes'].items():
                    if m >= N0 or not rec['ck']:
                        spsz = rec['c0'] + rec['ck'] * (m - 2 * M + 1)
                        ok = spsz == sz
                        nchk['closure size %s' % ('OK' if ok else 'MISMATCH')] += 1
                        if not ok:
                            line += ' CLOSURE-SIZE-MISMATCH n=%d sym %d closure %d' % (m, spsz, sz)
            for m in check:
                if (rec['idx'], m) in bres:
                    bs, bmin, bw = bres[(rec['idx'], m)]
                    sp = specialise(rec['ball'], m, M)
                    ok = sp == bw
                    nchk['bruteforce %s' % ('OK' if ok else 'MISMATCH')] += 1
                    line += ' | n=%d brute %d %s' % (m, bs, 'EQUAL' if ok else 'DIFFERENT(sym %d)' % len(sp))
        elif rec['status'] == 'NONUNIFORM':
            line += ' reason ' + rec['reason']
        print(line, flush=True)
    print('# summary: %s; checks %s; time %.1fs' % (dict(stats), dict(nchk), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
