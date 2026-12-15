#!/usr/bin/env python3
"""Round 44, track en: closure of the symbolic E(n) closure under spawning, uniformly in n (research/round-44-en.md, section 1.3).

Input: the closure signatures sig_en{n}_und.txt (experiments/round40_en_run.sh ... und) at n0 and n0 - 1, n0 - 2.
For every non-torus class W of the closure at n0 (symbolised by experiments/round44_en_famsym.py: runs of length >= n0/2 become
a*n + b), its component Comp(W) is computed symbolically at the closure cap L = 2n + 22 (round44_en_famsym.sym_ball, uniform for
n >= N0).  Then, for every word w of every component:
  * torus words: their shape (two syllables, constant runs, or x^a y^e x^b y^e) and, for the last, that a + b is a constant
    (then the hidden reflection of w in its own frame, [[1, -(a+b)], [0, -1]] conjugated by a signed permutation, does not
    depend on n);
  * non-torus words: strictly Whitehead-minimal (all 8 changes > 0 on the region, Lemma B), so the minimal level of w is its orbit
    under the 8 signed letter permutations p and the class canonical form of the closure program (wcanon: least canon_cyc over the
    level, letter order x < X < y < Y) is K(w) = min_p least-rotation(p(w)^{+-1}); computed symbolically with region-uniform
    comparisons.  If |w| <= bwl = 2n + 20 (uniformly), the closure spawns the node (K(w), p(W)); the program checks that K(w) is
    the symbolic form of a class of the closure and that p(W) lies in that class's symbolic component, for EVERY p attaining
    the minimum (so the outcome does not depend on the program's choice among them); if |w| > bwl uniformly, no spawn;
  * component frames: the D-coset of every component is the same at n0 - 2, n0 - 1, n0 (constant matrices).
Everything is decided on the region n >= N0 (NonUniform otherwise).  Output: per-class lines (optional) and a summary.
usage: python3 -B experiments/round44_en_spawnsym.py SIGDIR n0 N0 [--verbose]
"""
import sys
import time
from collections import Counter, defaultdict

sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')
import round44_en_famsym as F

B = F.B
RANK = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}
INVL = B.INVL


def sp_maps():
    """the 8 signed letter permutations as dicts on letters"""
    out = []
    for sw in (0, 1):
        for ex in (0, 1):
            for ey in (0, 1):
                ix = 'y' if sw else 'x'
                iy = 'x' if sw else 'y'
                if ex:
                    ix = INVL[ix]
                if ey:
                    iy = INVL[iy]
                out.append({'x': ix, 'X': INVL[ix], 'y': iy, 'Y': INVL[iy]})
    return out


SPS = sp_maps()


def apply_sp(p, runs):
    return [(p[c], l) for c, l in runs]


def lex_cmp_rank(A, Bw):
    """lexicographic comparison of two linear run lists of equal total length, letter order x < X < y < Y (uniform)"""
    i = j = 0
    ar, br = A[0][1], Bw[0][1]
    while True:
        ca, cb = A[i][0], Bw[j][0]
        if ca != cb:
            return -1 if RANK[ca] < RANK[cb] else 1
        s = B.cmp_len(ar, br)
        if s == 0:
            i += 1
            j += 1
            if i == len(A) or j == len(Bw):
                if i == len(A) and j == len(Bw):
                    return 0
                raise B.NonUniform('lex: unequal lengths')
            ar, br = A[i][1], Bw[j][1]
        elif s < 0:
            br = B.subl(br, ar)
            i += 1
            if i == len(A):
                raise B.NonUniform('lex: end')
            ar = A[i][1]
        else:
            ar = B.subl(ar, br)
            j += 1
            if j == len(Bw):
                raise B.NonUniform('lex: end')
            br = Bw[j][1]


def least_rot(runs):
    """least rotation (letter order x < X < y < Y) of the cyclic word or its inverse; starts at a run of the least letter"""
    best = None
    for w in (list(runs), B.inv_runs(list(runs))):
        m = min(RANK[c] for c, l in w)
        for i in range(len(w)):
            if RANK[w[i][0]] != m:
                continue
            r = w[i:] + w[:i]
            if best is None or lex_cmp_rank(r, best) < 0:
                best = r
    return tuple(best)


def pair_level(w, Wr, cap=2000):
    """orbit of the pair (w, W) under the automorphisms of the minimal level of w: change-0 Whitehead maps of w (applied to both
    words symbolically) and the 8 signed letter permutations.  w must be Whitehead-minimal (no change < 0 on the region).
    Returns the list of states (u, V) (u in the level of w, V the image of W under the same automorphism)."""
    start = (list(w), list(Wr))
    key = lambda st: (B.canon(st[0]), B.canon(st[1]))
    seen = {key(start)}
    out = [start]
    q = [start]
    while q:
        u, V = q.pop()
        sg = F.signs(u)
        if any(x is None for x in sg):
            raise B.NonUniform('level: non-uniform Whitehead change')
        if any(x == -1 for x in sg):
            raise B.NonUniform('level: word not minimal')
        imgs = []
        for idx, x in enumerate(sg):
            if x == 0:
                a, kind = F.WH_ORDER[idx]
                r1 = F.apply_wh(u, a, kind)
                r2 = F.apply_wh(V, a, kind)
                if r1 is None or r2 is None:
                    raise B.NonUniform('level: change-0 map not applicable symbolically')
                imgs.append((r1, r2))
        for pm in SPS:
            imgs.append((apply_sp(pm, u), apply_sp(pm, V)))
        for st in imgs:
            k = key(st)
            if k not in seen:
                seen.add(k)
                out.append(st)
                q.append(st)
                if len(seen) > cap:
                    raise B.NonUniform('level too large')
    return out


def class_canon(runs, Wr):
    """class canonical form of the closure program (least canon_cyc over the minimal level, letter order x < X < y < Y) and the
    images of W under every level automorphism attaining it"""
    # greedy reduction first (any length-decreasing Whitehead map, applied to w and W alike); by peak reduction every
    # automorphism taking w to a minimal word differs from the one used here by level moves (and inner automorphisms), so the
    # pair orbit below contains every (canonical class word, partner) pair the closure program can produce
    u, V = list(runs), list(Wr)
    for _ in range(200):
        sg = F.signs(u)
        if any(x is None for x in sg):
            raise B.NonUniform('reduction: non-uniform Whitehead change')
        neg = [i for i, x in enumerate(sg) if x == -1]
        if not neg:
            break
        a, kind = F.WH_ORDER[neg[0]]
        r1, r2 = F.apply_wh(u, a, kind), F.apply_wh(V, a, kind)
        if r1 is None or r2 is None:
            raise B.NonUniform('reduction: map not applicable symbolically')
        u, V = r1, r2
    else:
        raise B.NonUniform('reduction too long')
    states = pair_level(u, V)
    best = None
    for u, V in states:
        c = least_rot(u)
        if best is None or lex_cmp_rank(list(c), list(best)) < 0:
            best = c
    att = [V for u, V in states if least_rot(u) == best]
    return best, att, len(states)


def read_sig(path):
    comps, cos = [], {}
    for ln in open(path):
        if ln.startswith('C '):
            f = ln.split()
            comps.append((int(f[1]), f[2], f[3], int(f[5]), f[9]))
    return comps


def main():
    sigdir, n0, N0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    verbose = '--verbose' in sys.argv
    F.setup(N0, 0)
    t0 = time.time()
    comps = read_sig('%s/sig_en%d_und.txt' % (sigdir, n0))
    others = {}
    for m in (n0 - 1, n0 - 2):
        others[m] = {c[1]: c for c in read_sig('%s/sig_en%d_und.txt' % (sigdir, m))}
    C = (2, 0, 22)
    BWL = (2, 0, 20)
    classkey = {}          # symbolic class tuple -> component index
    balls = {}
    st = Counter()
    for idx, Wc, minw, size, coset in comps:
        Wr = F.parse_any(Wc, n0)
        if len(Wr) <= 2:
            st['torus classes (exact torus families, not treated here)'] += 1
            continue
        key = tuple(Wr)
        if least_rot(Wr) != key:
            st['class word not in least-rotation form (symbolic)'] += 1
        classkey[key] = idx
        # frames: the same D-coset at n0 - 1, n0 - 2
        for m, d in others.items():
            wm = B.spec(Wr, m)
            if wm not in d:
                st['class not literal at n=%d' % m] += 1
            elif d[wm][4] != coset:
                st['coset differs at n=%d' % m] += 1
        try:
            balls[idx] = (Wr, F.sym_ball(Wr, F.parse_any(minw, n0), C), coset)
        except B.NonUniform as e:
            st['component NONUNIFORM'] += 1
            print('NONUNIFORM component', idx, Wc, e)
    print('# components computed: %d in %.1fs' % (len(balls), time.time() - t0), flush=True)
    edges = 0
    for idx, (Wr, ball, coset) in balls.items():
        for w in ball:
            wl = list(w)
            r, info = F.torus_test(w)
            if r == 'torus':
                st['torus words'] += 1
                kind = info[0]
                if kind == 'x^P y^2 with P':
                    # a + b constant?
                    rr = wl
                    big = 'x' if any(c in 'xX' and l[0] > 0 for c, l in wl) else 'y'
                    if rr[0][0].lower() != big:
                        rr = rr[1:] + rr[:1]
                    a = rr[0][1] if rr[0][0] == big else tuple(-v for v in rr[0][1])
                    b = rr[2][1] if rr[2][0] == big else tuple(-v for v in rr[2][1])
                    sab = B.add(a, b)
                    if sab[0] == 0 and sab[1] == 0:
                        st['torus 4-syllable, a+b constant'] += 1
                    else:
                        st['torus 4-syllable, a+b NOT constant'] += 1
                        print('TORUS a+b not constant', idx, B.spec(wl, n0))
                else:
                    st['torus %s' % kind] += 1
                continue
            if r not in ('nontorus', 'nontorus-level'):
                st['UNDECIDED word'] += 1
                print('UNDECIDED', idx, B.spec(wl, n0))
                continue
            try:
                K, att, nst = class_canon(wl, Wr)
            except B.NonUniform as e:
                st['class canon NONUNIFORM'] += 1
                print('CANON-NONUNIFORM', idx, B.spec(wl, n0), e)
                continue
            try:
                s = B.cmp_len(B.total(list(K)), BWL)      # WL(w) = length of the minimal level
            except B.NonUniform:
                st['WL vs bwl NONUNIFORM'] += 1
                continue
            if s > 0:
                st['non-torus, WL > bwl (no spawn)'] += 1
                continue
            if B.total(list(K)) != B.total(wl):
                st['spawning words that are not Whitehead-minimal'] += 1
            if K not in classkey:
                st['SPAWNED CLASS NOT IN THE LIST'] += 1
                print('MISSING CLASS', idx, B.spec(wl, n0), B.spec(list(K), n0))
                continue
            tgt = classkey[K]
            tb = balls.get(tgt)
            ok = True
            for V in att:
                pw = B.canon(V)
                if tb is None or pw not in tb[1]:
                    ok = False
            edges += 1
            if ok:
                st['spawn edges: partner in the target component (every attaining level automorphism)'] += 1
            else:
                st['SPAWN PARTNER NOT IN TARGET COMPONENT'] += 1
                print('PARTNER-MISSING', idx, B.spec(wl, n0), '->', tgt)
            st['level states %d, attaining %d' % (nst, len(att))] += 1
    # seeds (experiments/round40_en_seeds.py, affine in n): (W', s) with s non-torus starts the node (K(s), image of W')
    seedf = '%s/en%d_s12.seeds' % (sigdir, n0)
    nseed = 0
    for ln in open(seedf):
        pair = ln.split()[0]
        r, sw = pair.split(',')
        if r != 'xxxyxxxyXYXXXYXy':
            continue
        sr = F.parse_any(sw, n0)
        Wp = F.parse_any(r, n0)
        res, info = F.torus_test(tuple(sr))
        if res == 'torus':
            st['seed partner torus (skipped by the closure)'] += 1
            continue
        try:
            K, att, nst = class_canon(sr, Wp)
        except B.NonUniform as e:
            st['SEED canon NONUNIFORM'] += 1
            print('SEED-NONUNIFORM', sw, e)
            continue
        tgt = classkey.get(K)
        ok = tgt is not None and all(B.canon(V) in balls[tgt][1] for V in att)
        st['seed nodes: class in the list and partner in its component' if ok else 'SEED NODE NOT MATCHED'] += 1
        nseed += 1
    print('# summary: classes %d, spawn edges checked %d, seed nodes checked %d, %s; time %.1fs' % (len(classkey), edges, nseed, dict(st), time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
