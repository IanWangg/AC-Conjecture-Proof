#!/usr/bin/env python3
"""Round 51 twfam (research/round-51-twfam.md, sections 1-2): Proposition PQ* (exact length of the FULL funnels) and a
block automaton that bounds the b-pair cancellations (zero chains and their cascades) uniformly over a whole funnel, so
that the {1,2}-funnel (P = 5), the {1,2}- and {2,3}-funnels (P = 7) and the inversion funnels are decided without
boxes.  (s(U) below is the number of sign-runs of the cyclic word U, i.e. the number of sign changes.)

Setting.  A full-funnel coset is rho_bar Phi_top S eps with Phi_top = (x -> c(lo), y -> c(hi)) for the top edge
{lo, hi} in {{1,2}, {2,3}}, S in {L, R}* (L = (x, yx), R = (yx, y)), eps one of the 8 orderings.  Its value is
||U(p, q)|| with U = S(eps w) (a cyclic word in x, y) and p = a^e1 b, q = a^e2 b, (e1, e2) = (lo, hi) mod P.
Proposition PQ*: after cancelling the (+,-) junctions, the cyclic word is prod_i b a^sigma_i with one segment per
inner letter of each sign-run of length >= 2 (its value val(letter): val x = e1, val y = e2, val X = -e1, val Y = -e2)
and one *chain segment* per transition between consecutive long runs (the sum of val over the chain letters: last
letter of the long run, the one-letter runs, first letter of the next long run).  So ||U(p,q)|| = 2(|U| - s(U)) iff no
chain segment is 0 mod P; otherwise ||U(p,q)|| = 2(|U| - s(U)) - 4 Z with Z the number of b-pair cancellations.

Block automaton (Lemma C; the commands bfsm, bcheck, bstepcheck; used by round51_twfam_member.py).  Under L and R a
cyclically reduced word changes run by run: every run maps to a run of the same sign, exactly one pair cancels at each
(+,-) junction under L (the positive run loses its last letter, the negative run its first) and at each (-,+) junction
under R (the negative run loses its last letter, the positive run its first), runs only vanish (then their two neighbours merge,
with no further cancellation) and a mixed run never gets shorter.  A run of length <= TT = 2K+1 is kept exactly
(('P', letter, n) pure, ('E', word) mixed); a longer mixed run is kept as ('M', sign, first K letters, last K letters),
and these 2K letters evolve on their own (L(u) always ends with x, R(u) always starts with y, L(U) always starts with
X, R(U) always ends with Y).  A *block* is the run list from one 'M' run to the next (inclusive); blocks evolve
independently.  Inside a block the PQ* segments are known except in the middle of the 'M' runs ('GAP') and beyond
the two bounding runs ('END'); the b-pair cancellations are simulated exactly and a cancellation that would need a
marker is flagged.  If no state reachable at depth > d0 is flagged, Z(U) = sum over blocks of Z_block, hence
  ||U(p,q)|| >= 2(n_min - s*) - 4 * max_{depth-d0 words} sum_{blocks} max_{reachable states} Z_block
for every funnel word of depth > d0 (|U| >= n_min, the Whitehead-minimal length; s(U) <= s(eps w) <= s*, R46 Lemma
S(a)); the words of depth <= d0 are evaluated exactly.  d0 is the smallest depth >= TWFAM_D0 at which every word has
an 'M' run.  The older window automaton (commands fsm, fsmcheck, stepcheck) is kept for reference; it flags cascades
and is superseded by the block automaton.

usage:
  python3 round51_twfam_fullfsm.py pqstar TAG P TOP NCASES SEED   PQ*: formula vs exact length on random funnel words
  python3 round51_twfam_fullfsm.py fsm TAG P TOP                  the automaton: flags, zero-chain bound, the funnel bound
  python3 round51_twfam_fullfsm.py fsmcheck TAG P TOP DEPTH       concrete words of depth <= DEPTH: exact length ==
                                                                   2(|U|-s(U)) - 4 #zero chains whenever no flag, and
                                                                   #zero chains <= the automaton's bound
  python3 round51_twfam_fullfsm.py stepcheck NWORDS SEED          the abstract step == concrete L, R on random windows
  python3 round51_twfam_fullfsm.py bfsm TAG P TOP                 the block automaton: funnel bound (TOP 12, 23 or inv)
  python3 round51_twfam_fullfsm.py bcheck TAG P TOP DEPTH         concrete funnel words of depth d0 < |S| <= DEPTH:
                                                                   exact Z <= the block bound (and the length bound)
  python3 round51_twfam_fullfsm.py bstepcheck NWORDS SEED         abstract block steps and block Z == concrete ones
TAG in m344, m504, w658, or FILE:path (last token of the first non-comment line of the file); TOP in 12, 23, inv.
Environment: TWFAM_K (K, default 3), TWFAM_D0 (smallest start depth, default 0)."""
import sys, os, random, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv
from round46_twfam_near52 import EPS, eps_word, member, phi_path
from round47_twfam_triple import runs_of, winv
import round49_twfam_p7theory as T7

LIMG = {'x': 'x', 'y': 'yx', 'X': 'X', 'Y': 'XY'}
RIMG = {'x': 'yx', 'y': 'y', 'X': 'XY', 'Y': 'Y'}
TARGET = {5: 34, 7: 22}


def word(tag):
    if tag.startswith('FILE:'):
        for ln in open(tag[5:]):
            if ln.strip() and not ln.startswith('#'):
                return cred(ln.split()[-1])
    if tag == 'w658':
        for ln in open(os.path.join(HERE, '..', 'results', 'round40_twcase_witness.txt')):
            if ln.startswith('w = '):
                return cred(ln.split()[2])
    return cred(member(tag))


def letters(P, top):
    """(e1, e2) with p = a^e1 b, q = a^e2 b: top 12 -> (1, 2), 23 -> (2, 3), inv (the inversion funnel {m+1/2... },
    P = 2m + 1, words L(S'(eps w)) evaluated at p = a^m b, q = a^(m+1) b; R50: iota_top = L in the letters p, q)"""
    if top == 'inv':
        m = (P - 1) // 2
        return m % P, (m + 1) % P
    e1, e2 = (1, 2) if top == '12' else (2, 3)
    return e1 % P, e2 % P


def val(c, e1, e2):
    return {'x': e1, 'y': e2, 'X': -e1, 'Y': -e2}[c]


# ---------------------------------------------------------------- PQ*: segments of a concrete cyclic word
def segments(U, e1, e2, P):
    """round-1 segments (kind, letters, value mod P) in cyclic order: 'I' inner letter of a long run, 'C' chain"""
    rs = runs_of(U)
    n = len(rs)
    st = next(i for i in range(n) if len(rs[i]) >= 2)
    rs = rs[st:] + rs[:st]
    res = [('I', c, val(c, e1, e2) % P) for c in rs[0][1:-1]]
    chain = [rs[0][-1]]
    for t in range(1, n + 1):
        r = rs[t % n]
        if len(r) == 1:
            chain.append(r)
        else:
            chain.append(r[0])
            res.append(('C', ''.join(chain), sum(val(c, e1, e2) for c in chain) % P))
            if t < n:
                res += [('I', c, val(c, e1, e2) % P) for c in r[1:-1]]
                chain = [r[-1]]
    return res


def merges(vals, P):
    """number of b-pair cancellations in the cyclic reduction of prod_i b a^{v_i} in Z/P * Z/2"""
    T7.P = P
    st = []
    for s in vals:
        T7.push(st, 0)
        if s % P:
            T7.push(st, s % P)
    c = T7.cyc(st)
    return (len(vals) - sum(1 for s in c if s == 0)) // 2


def cmd_pqstar(tag, P, top, ncases, seed):
    T7.P = P
    e1, e2 = letters(P, top)
    A, B = [e1, 0], [e2, 0]
    w = word(tag)
    rnd = random.Random(seed)
    ok = bad = zc = 0
    mn = 10 ** 9
    for it in range(ncases):
        e = rnd.choice(list(EPS))
        S = ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 9)))
        U = phi_path(eps_word(w, e), S)
        exact = T7.tlen(T7.evalw(U, A, B))
        sg = segments(U, e1, e2, P)
        assert len(sg) == len(U) - len(runs_of(U))
        Z = merges([v for (_, _, v) in sg], P)
        formula = 2 * (len(U) - len(runs_of(U)))
        assert exact == formula - 4 * Z, (e, S, exact, formula, Z)      # the reduction of the segment word is exact
        nz = sum(1 for (k, _, v) in sg if v == 0)
        assert all(k == 'C' for (k, _, v) in sg if v == 0)               # inner segments never vanish
        if nz == 0:
            ok += (exact == formula)
            bad += (exact != formula)
        else:
            zc += 1
            assert exact < formula
        mn = min(mn, exact)
    print(f'# pqstar {tag} P={P} top={{{top[0]},{top[1]}}} (p,q)=(a^{e1}b,a^{e2}b) seed={seed}: {ncases} random funnel '
          f'words (|S| <= 9): no zero chain and formula exact {ok}, mismatches {bad}; with a zero chain {zc} (all strictly '
          f'below, and exact == 2(|U|-s(U)) - 4 Z with Z from the segment word); min length {mn}')


# ---------------------------------------------------------------- runs, abstraction, one step of L or R
def sign_of(r):
    return r[1].islower() if r[0] == 'P' else (r[1][0].islower() if r[0] == 'E' else r[1])


def classify(wd):
    if len(set(wd)) == 1:
        return ('P', wd[0], len(wd))
    if len(wd) <= 3:
        return ('E', wd)
    return ('M', wd[0].islower(), wd[0], wd[-1])


def concrete(r):
    return r[1] * r[2] if r[0] == 'P' else (r[1] if r[0] == 'E' else None)


def first(r):
    return r[1] if r[0] == 'P' else (r[1][0] if r[0] == 'E' else r[2])


def last(r):
    return r[1] if r[0] == 'P' else (r[1][-1] if r[0] == 'E' else r[3])


def rlen(r):
    """represented length (a lower bound for bounding runs); M means >= 4"""
    return r[2] if r[0] == 'P' else (len(r[1]) if r[0] == 'E' else 4)


def merge(A, B):
    ca, cb = concrete(A), concrete(B)
    if ca is not None and cb is not None:
        return classify(ca + cb)
    return ('M', sign_of(A), first(A), last(B))


def run_image(r, op):
    pos = sign_of(r)
    if r[0] == 'M':
        return r
    m = LIMG if op == 'L' else RIMG
    img = ''.join(m[c] for c in concrete(r))
    if (op == 'L') == pos:      # L: positive runs lose their last letter; R: negative runs lose their last letter
        img = img[:-1]
    else:                       # L: negative runs lose their first letter; R: positive runs lose their first letter
        img = img[1:]
    return classify(img) if img else None


def step(runs, op):
    img = [run_image(r, op) for r in runs]
    assert img[0] is not None and img[-1] is not None, 'a bounding run vanished'
    out = []
    for r in img:
        if r is None:
            out.append(None)
        elif out and out[-1] is None:
            out.pop()
            out.append(merge(out.pop(), r))
        else:
            out.append(r)
    return tuple(out)


def abstract_runs(V):
    return [classify(r) for r in runs_of(V)]


def windows(V):
    """x/Y windows: maximal blocks of pure x/Y runs with their two bounding runs (always mixed), as linear lists"""
    A = abstract_runs(V)
    r = len(A)
    pure = [a[0] == 'P' and a[1] in 'xY' for a in A]
    if all(pure):
        return [('cyc', tuple(A))]
    out, i, seen = [], next(i for i in range(r) if not pure[i]), 0
    while seen < r:
        j, cnt = i + 1, 0
        while pure[j % r]:
            j += 1
            cnt += 1
        if cnt:
            out.append(('lin', tuple(A[(i + t) % r] for t in range(cnt + 2))))
        seen += cnt + 1
        i = j
    return out


# ---------------------------------------------------------------- zero chains of a window state and the check
def window_segments(runs, e1, e2, P):
    """segment list of a linear window: items (kind, values, owner) where values is a frozenset of possible values
    mod P; kind 'C' chain, 'I' inner segment.  Only the inner segment of each bounding run next to the window is
    listed (and none if its represented length is 2).  Returns (segments, info) with info[i] = (left flank index,
    right flank index) for chain segments."""
    n = len(runs)
    longs = [i for i in range(n) if rlen(runs[i]) >= 2 or runs[i][0] != 'P']
    segs = []

    def inner(i, which):
        r = runs[i]
        if r[0] == 'M':
            vs = frozenset(v % P for v in ((e1, e2) if r[1] else (-e1, -e2)))
            return [('I', vs, i)] if which != 'all' else [('I', vs, i), ('I', vs, i)]
        wd = concrete(r)
        inn = wd[1:-1]
        if which == 'last':
            inn = inn[-1:]
        elif which == 'first':
            inn = inn[:1]
        return [('I', frozenset([val(c, e1, e2) % P]), i) for c in inn]
    segs += inner(0, 'last')
    for a, b in zip(longs, longs[1:]):
        ch = [last(runs[a])] + [concrete(runs[t]) for t in range(a + 1, b)] + [first(runs[b])]
        ch = ''.join(ch)
        segs.append(('C', frozenset([sum(val(c, e1, e2) for c in ch) % P]), (a, b, ch)))
        if b != n - 1:
            segs += inner(b, 'all')
    segs += inner(n - 1, 'first')
    return segs


def check_window(runs, e1, e2, P):
    """(number of zero chains, flags) for a linear window state"""
    segs = window_segments(runs, e1, e2, P)
    n = len(runs)
    zidx = [k for k, s in enumerate(segs) if s[0] == 'C' and s[1] == frozenset([0])]
    flags = set()
    nb_owner = {}
    for k in zidx:
        a, b, ch = segs[k][2]
        for f in (a, b):
            if f in (0, n - 1) and runs[f][0] == 'E' and len(runs[f][1]) == 3:
                flags.add('b3')          # a bounding run of length 3 might also flank a zero chain outside
        if k == 0 or k == len(segs) - 1:
            flags.add('out')             # a neighbour lies outside the window
            continue
        L, R = segs[k - 1], segs[k + 1]
        if L[1] == frozenset([0]) or R[1] == frozenset([0]):
            flags.add('adj')
            continue
        for nb in (k - 1, k + 1):
            if nb in nb_owner:
                flags.add('share')
            nb_owner[nb] = k
        if any((x + y) % P == 0 for x in L[1] for y in R[1]):
            flags.add('casc')
    return len(zidx), flags


def explore(start, e1, e2, P, limit=10 ** 6):
    """all states reachable from start by words of length >= 1 in L, R; returns (#states, max zero chains, flags,
    a witness path for every flag)"""
    seen = {}
    todo = []
    for op in 'LR':
        t = step(start, op)
        if t not in seen:
            seen[t] = op
            todo.append(t)
    mz, flags, wit = 0, set(), {}
    while todo:
        s = todo.pop()
        z, fl = check_window(s, e1, e2, P)
        mz = max(mz, z)
        for f in fl:
            if f not in flags:
                wit[f] = seen[s]
            flags.add(f)
        for op in 'LR':
            t = step(s, op)
            if t not in seen:
                seen[t] = op + seen[s]
                todo.append(t)
                if len(seen) > limit:
                    return len(seen), mz, flags | {'LIMIT'}, wit
    return len(seen), mz, flags, wit


def sstar(w):
    return max(sign_changes(eps_word(w, e)) for e in EPS)


def sign_changes(V):
    s = [c.islower() for c in V]
    return sum(1 for i in range(len(V)) if s[i] != s[(i + 1) % len(V)])


def cmd_fsm(tag, P, top, verbose=True):
    e1, e2 = letters(P, top)
    T7.P = P
    w = word(tag)
    n = len(w)
    ss = sstar(w)
    A, B = [e1, 0], [e2, 0]
    total_states, allflags, wits = 0, set(), {}
    bound_total = 0
    d0 = []
    per_eps = {}
    for e in EPS:
        V = eps_word(w, e)
        d0.append(T7.tlen(T7.evalw(V, A, B)))
        zsum = 0
        for Wd in (V, winv(V)):
            for kind, win in windows(Wd):
                if kind == 'cyc':
                    allflags.add('cyclic-window')
                    continue
                nst, mz, fl, wit = explore(win, e1, e2, P)
                total_states += nst
                zsum += mz
                for f in fl:
                    wits.setdefault(f, (e, wit.get(f)))
                allflags |= fl
        per_eps[e] = zsum
        bound_total = max(bound_total, zsum)
    lb = 2 * (n - ss) - 4 * bound_total
    ok = not allflags and lb > TARGET[P] and min(d0) > TARGET[P]
    print(f'# fsm {tag} P={P} top={{{top[0]},{top[1]}}}: n={n} s*={ss}; {total_states} reachable window states (depth >= 1, '
          f'both sides, 8 orderings); flags {sorted(allflags) if allflags else "none"}'
          f'{" witnesses " + str(wits) if allflags else ""}')
    print(f'#   max over orderings of sum_windows max #zero chains: {bound_total} (per ordering {per_eps}); '
          f'depth >= 1 bound 2(n - s*) - 4*{bound_total} = {lb}; depth 0 exact lengths {sorted(d0)}; target {TARGET[P]}: '
          f'{"FUNNEL EXCLUDED (no (i)-coset)" if ok else "NOT DECIDED"}')
    return ok, allflags, bound_total, lb, min(d0)


def cmd_fsmcheck(tag, P, top, depth):
    e1, e2 = letters(P, top)
    T7.P = P
    w = word(tag)
    A, B = [e1, 0], [e2, 0]
    bad = cnt = 0
    for e in EPS:
        V = eps_word(w, e)
        # automaton bound per ordering
        zsum, fl_all = 0, set()
        for Wd in (V, winv(V)):
            for kind, win in windows(Wd):
                nst, mz, fl, wit = explore(win, e1, e2, P)
                zsum += mz
                fl_all |= fl
        for d in range(1, depth + 1):
            for S in itertools.product('LR', repeat=d):
                S = ''.join(S)
                U = phi_path(V, S)
                exact = T7.tlen(T7.evalw(U, A, B))
                sg = segments(U, e1, e2, P)
                nz = sum(1 for (k, _, v) in sg if v == 0)
                formula = 2 * (len(U) - len(runs_of(U)))
                cnt += 1
                if (not fl_all and exact != formula - 4 * nz) or nz > zsum:
                    bad += 1
                    print('MISMATCH', e, S, exact, formula, nz, zsum, fl_all)
    print(f'# fsmcheck {tag} P={P} top={{{top[0]},{top[1]}}}: {cnt} concrete funnel words (1 <= |S| <= {depth}, 8 orderings):'
          f' exact == 2(|U|-s(U)) - 4 #zero chains and #zero chains <= automaton bound; violations {bad}')


def img_word(wd, op):
    """the image of one concrete sign-run under L or R inside a cyclic word (junction letters removed)"""
    m = LIMG if op == 'L' else RIMG
    img = ''.join(m[c] for c in wd)
    return img[:-1] if (op == 'L') == wd[0].islower() else img[1:]


def cmd_stepcheck(nw, seed):
    """the run rule used by step() (image of each run minus one junction letter, vanished runs merge their
    neighbours) == the runs of the concrete cyclic images L(V), R(V); and the abstraction (classify) commutes with
    it for runs of length <= 3 and keeps (sign, first, last) and length >= 4 for longer mixed runs"""
    rnd = random.Random(seed)
    bad = tot = 0
    for it in range(nw):
        n = rnd.randint(4, 40)
        V = cred(''.join(rnd.choice('xyXY') for _ in range(n)))
        if len(V) < 4 or len(set(c.islower() for c in V)) < 2:
            continue
        for op in 'LR':
            rs = runs_of(V)
            imgs = [img_word(r, op) for r in rs]
            # cyclic merge of vanished runs
            k = len(imgs)
            st = next(i for i in range(k) if imgs[i])
            imgs = imgs[st:] + imgs[:st]
            out = []
            for r in imgs:
                if not r:
                    out.append(None)
                elif out and out[-1] is None:
                    out.pop()
                    out.append(out.pop() + r)
                else:
                    out.append(r)
            if out and out[-1] is None:
                out.pop()
                lastr = out.pop()
                out = [lastr + out[0]] + out[1:] if out else [lastr]
            W = cred(phi_path(V, op))
            tot += 1
            if len(set(c.islower() for c in W)) < 2:
                continue
            conc = runs_of(W)
            # compare as cyclic sequences
            joined = ''.join(out)
            ok = len(conc) == len(out) and any(conc == out[i:] + out[:i] for i in range(len(out))) and cred(joined) == joined
            # abstraction checks on each run
            for r in rs:
                a = classify(r)
                ia = run_image(a, op)
                ic = img_word(r, op)
                if ia is None or not ic:
                    ok &= (ia is None) == (not ic)
                    continue
                if a[0] == 'M':
                    ok &= (ia == a and classify(ic)[0] == 'M' and ic[0] == a[2] and ic[-1] == a[3])
                else:
                    ok &= (ia == classify(ic))
            if not ok:
                bad += 1
                if bad < 4:
                    print('STEP MISMATCH', V, op, out, conc)
    print(f'# stepcheck seed={seed}: {tot} (random cyclic word, op) pairs: run images + merges == runs of the concrete '
          f'image, abstraction commutes (M keeps sign, first, last, length >= 4): mismatches {bad}')


# ---------------------------------------------------------------- the block automaton (exact cascades)
# Long mixed runs (length > TT) are kept as ('M', sign, prefix_k, suffix_k); shorter runs exactly.  A *block* is the
# list of runs from one long mixed run to the next (inclusive).  Blocks evolve independently (Lemma P: runs only
# vanish or merge, mixed runs never shrink, and the k end letters of a long run evolve from themselves).  Inside a
# block the round-1 segments are known except the middle of every long run ('GAP') and the outside ('END').  The
# reduction is simulated exactly; a cancellation that would merge a GAP or END marker is flagged 'unc'.  Long runs
# keep >= 2(k-1) + 2 inner segments, so two blocks never touch the same segment.
KK = int(os.environ.get('TWFAM_K', '3'))           # end letters kept for long runs
TT = 2 * KK + 1
MIND0 = int(os.environ.get('TWFAM_D0', '0'))        # smallest start depth (words of depth <= d0 are evaluated exactly)
SIG = {'L': {'x': 'x', 'y': 'yx', 'X': 'X', 'Y': 'XY'}, 'R': {'x': 'yx', 'y': 'y', 'X': 'XY', 'Y': 'Y'}}


def bclassify(wd):
    if len(set(wd)) == 1:
        return ('P', wd[0], len(wd))
    if len(wd) <= TT:
        return ('E', wd)
    return ('M', wd[0].islower(), wd[:KK], wd[-KK:])


def bconc(r):
    return r[1] * r[2] if r[0] == 'P' else (r[1] if r[0] == 'E' else None)


def bpre(r):
    c = bconc(r)
    return c[:KK] if c is not None else r[2]


def bsuf(r):
    c = bconc(r)
    return c[-KK:] if c is not None else r[3]


def bsign(r):
    return r[1].islower() if r[0] == 'P' else (r[1][0].islower() if r[0] == 'E' else r[1])


def bmerge(A, B):
    ca, cb = bconc(A), bconc(B)
    if ca is not None and cb is not None:
        return bclassify(ca + cb)
    pre = A[2] if ca is None else (ca + bpre(B))[:KK]
    suf = B[3] if cb is None else (bsuf(A) + cb)[-KK:]
    return ('M', bsign(A), pre, suf)


def bimage(r, op):
    pos = bsign(r)
    m = SIG[op]
    if r[0] != 'M':
        wd = bconc(r)
        img = ''.join(m[c] for c in wd)
        img = img[:-1] if (op == 'L') == pos else img[1:]
        return bclassify(img) if img else None
    pre, suf = r[2], r[3]
    ip, isf = ''.join(m[c] for c in pre), ''.join(m[c] for c in suf)
    if op == 'L' and pos:          # L(u) always ends with x; the last letter is cut
        suf2, pre2 = ('x' + isf)[:-1][-KK:], ip[:KK]
    elif op == 'R' and pos:        # R(u) always starts with y; the first letter is cut
        suf2, pre2 = isf[-KK:], (ip + 'y')[1:][:KK]
    elif op == 'L':                # negative under L: L(U) always starts with X; the first letter is cut
        suf2, pre2 = isf[-KK:], (ip + 'X')[1:][:KK]
    else:                          # negative under R: R(U) always ends with Y; the last letter is cut
        suf2, pre2 = ('Y' + isf)[:-1][-KK:], ip[:KK]
    return ('M', pos, pre2, suf2)


def bstep(runs, op):
    img = [bimage(r, op) for r in runs]
    assert img[0] is not None and img[-1] is not None
    out = []
    for r in img:
        if r is None:
            out.append(None)
        elif out and out[-1] is None:
            out.pop()
            out.append(bmerge(out.pop(), r))
        else:
            out.append(r)
    return tuple(out)


def blocks(V):
    """linear blocks of the cyclic run list of V between consecutive long mixed runs; [] if V has no long run"""
    A = [bclassify(r) for r in runs_of(V)]
    idx = [i for i, a in enumerate(A) if a[0] == 'M']
    if not idx:
        return None
    out = []
    r = len(A)
    for t in range(len(idx)):
        i, j = idx[t], idx[(t + 1) % len(idx)]
        span = (j - i) % r or r
        out.append(tuple(A[(i + u) % r] for u in range(span + 1)))
    return out


def block_items(runs, e1, e2, P):
    """round-1 segment items of a block: ints (values mod P, chains tagged by a tuple) or markers 'GAP' / 'END'"""
    n = len(runs)
    longs = [i for i in range(n) if not (runs[i][0] == 'P' and runs[i][2] == 1)]
    items = ['END']

    def inner_vals(i, part):
        r = runs[i]
        c = bconc(r)
        if c is not None:
            return [val(ch, e1, e2) % P for ch in c[1:-1]]
        vp = [val(ch, e1, e2) % P for ch in r[2][1:]]
        vs = [val(ch, e1, e2) % P for ch in r[3][:-1]]
        if part == 'right':
            return vs
        if part == 'left':
            return vp
        return vp + ['GAP'] + vs
    items += inner_vals(0, 'right')
    for a, b in zip(longs, longs[1:]):
        ch = bsuf(runs[a])[-1] + ''.join(bconc(runs[t]) for t in range(a + 1, b)) + bpre(runs[b])[0]
        items.append(('C', sum(val(c, e1, e2) for c in ch) % P))
        items += inner_vals(b, 'left' if b == n - 1 else 'all')
    items.append('END')
    return items


def block_reduce(items, P):
    """number of b-pair cancellations, the number of zero chains, and 'unc' if a cancellation reaches a marker"""
    seq = [(x[1] if isinstance(x, tuple) else x) for x in items]
    nz = sum(1 for x in items if isinstance(x, tuple) and x[1] == 0)
    Z = 0
    while True:
        k = next((i for i, x in enumerate(seq) if x == 0), None)
        if k is None:
            return Z, nz, False
        if k == 0 or k == len(seq) - 1:
            return Z, nz, True
        a, b = seq[k - 1], seq[k + 1]
        if not isinstance(a, int) or not isinstance(b, int):
            return Z, nz, True
        seq = seq[:k - 1] + [(a + b) % P] + seq[k + 2:]
        Z += 1


def bexplore(start, e1, e2, P, limit=300000, inv=False):
    """states reachable from start by words of length >= 1 (inv: their L-images, i.e. the words L(S'(.)), |S'| >= 1);
    returns (#states, max Z_block, max #zero chains, flagged?, witness)"""
    seen = {}
    todo = []
    for op in 'LR':
        t = bstep(start, op)
        if t not in seen:
            seen[t] = op
            todo.append(t)
    mz, mzc, unc, wit = 0, 0, False, None
    while todo:
        s = todo.pop()
        Z, nz, u = block_reduce(block_items(bstep(s, 'L') if inv else s, e1, e2, P), P)
        mz, mzc = max(mz, Z), max(mzc, nz)
        if u and not unc:
            unc, wit = True, (seen[s], s)
        for op in 'LR':
            t = bstep(s, op)
            if t not in seen:
                seen[t] = op + seen[s]
                todo.append(t)
                if len(seen) > limit:
                    return len(seen), mz, mzc, True, ('LIMIT', None)
    return len(seen), mz, mzc, unc, wit


def ordering_bound(V, e1, e2, P, cache, maxd0=8, inv=False):
    """for one ordering: the smallest d0 such that every Phi_S0(V), |S0| = d0, has a long run; the exact lengths of all
    words of depth <= d0 (min), and the block bound for depth > d0: max over S0 of sum over its blocks of the largest
    Z_block over all states reachable from the block by words of length >= 1.  Returns (d0, min exact, bound, unc,
    witness, #states)."""
    A, B = [e1, 0], [e2, 0]
    mn = 10 ** 9
    for d0 in range(maxd0 + 1):
        words = [phi_path(V, ''.join(S)) for S in itertools.product('LR', repeat=d0)]
        if d0 < MIND0:
            for U in words:
                mn = min(mn, T7.tlen(T7.evalw(phi_path(U, 'L') if inv else U, A, B)))
            continue
        for U in words:
            mn = min(mn, T7.tlen(T7.evalw(phi_path(U, 'L') if inv else U, A, B)))
        bls = [blocks(U) for U in words]
        if all(b is not None for b in bls):
            break
    else:
        return None, mn, None, True, 'no long run up to depth %d' % maxd0, 0
    bound, unc, wit, nst = 0, False, None, 0
    for bl in bls:
        tot = 0
        for b in bl:
            if b not in cache:
                cache[b] = bexplore(b, e1, e2, P, inv=inv)
                nst += cache[b][0]
            k, mz, mzc, u, wt = cache[b]
            tot += mz
            if u and not unc:
                unc, wit = True, wt
        bound = max(bound, tot)
    return d0, mn, bound, unc, wit, nst


def cmd_bfsm(tag, P, top, quiet=False):
    inv = top == 'inv'
    e1, e2 = letters(P, top)
    T7.P = P
    w = word(tag)
    from round36_peak_wh import wmin
    n = min(len(w), len(wmin(w)[0]))    # |U| >= the Whitehead-minimal length of w for every U = S(eps w)
    ss = sstar(w)
    cache = {}
    nst, worst, unc_any, wits, mins, d0s = 0, 0, False, [], [], {}
    per = {}
    for e in EPS:
        V = eps_word(w, e)
        d0, mn, bound, u, wit, k = ordering_bound(V, e1, e2, P, cache, inv=inv)
        nst += k
        mins.append(mn)
        d0s[e] = d0
        if u:
            unc_any = True
            wits.append((e, wit))
        if bound is not None:
            per[e] = bound
            worst = max(worst, bound)
    lb = 2 * (n - ss) - 4 * worst
    ok = (not unc_any) and lb > TARGET[P] and min(mins) > TARGET[P]
    tname = 'inversion funnel (words L S\'(eps w))' if inv else f'top={{{top[0]},{top[1]}}}'
    print(f'# bfsm {tag} P={P} {tname} (k = {KK}, exact runs <= {TT} letters): n={n} s*={ss}; start depths '
          f'd0 {d0s}; {nst} reachable block states; uncontrolled cascades: {"none" if not unc_any else wits[:3]}')
    print(f'#   depth <= d0: exact, min length {min(mins)}; depth > d0: Z <= {worst} (per ordering {per}), so '
          f'||.|| >= 2(n - s*) - 4*{worst} = {lb}; target {TARGET[P]}: {"FUNNEL EXCLUDED (no (i)-coset)" if ok else "NOT DECIDED"}')
    return ok, lb, min(mins)


def cmd_bcheck(tag, P, top, depth):
    """concrete words, d0 < |S| <= depth: exact length >= 2(|U|-s(U)) - 4 * (block bound) and the exact Z <= bound
    (inv: the words L(S'(eps w)))"""
    inv = top == 'inv'
    e1, e2 = letters(P, top)
    T7.P = P
    w = word(tag)
    A, B = [e1, 0], [e2, 0]
    cnt = bad = 0
    mnslack = 10 ** 9
    for e in EPS:
        V = eps_word(w, e)
        d0, mn0, bound, u0, wt0, k0 = ordering_bound(V, e1, e2, P, {}, inv=inv)
        for d in range(d0 + 1, depth + 1):
            for S in itertools.product('LR', repeat=d):
                U = phi_path(V, ('L' if inv else '') + ''.join(S))
                exact = T7.tlen(T7.evalw(U, A, B))
                formula = 2 * (len(U) - len(runs_of(U)))
                Z = (formula - exact) // 4
                cnt += 1
                mnslack = min(mnslack, bound - Z)
                if Z > bound or (formula - exact) % 4:
                    bad += 1
                    print('VIOLATION', e, ''.join(S), exact, formula, Z, bound)
    print(f'# bcheck {tag} P={P} top={top}: {cnt} concrete funnel words (1 <= |S| <= {depth}): exact Z <= block '
          f'bound in all (violations {bad}; min slack {mnslack})')


def cmd_bstepcheck(nw, seed):
    """(1) bimage/bmerge: the abstract image of a long mixed run (sign, k-prefix, k-suffix) == the first and last k
    letters of the concrete image, on random runs; (2) block_reduce on the blocks of a concrete cyclic word == the
    exact number of cancellations whenever nothing is flagged; (3) random walks: the automaton state of every block ==
    the abstraction of the corresponding runs of the concrete image (interior runs exactly, bounding runs on their
    inner-facing side)."""
    rnd = random.Random(seed)
    bad1 = n1 = 0
    for it in range(nw):
        pos = rnd.random() < 0.5
        al = 'xy' if pos else 'XY'
        wd = ''.join(rnd.choice(al) for _ in range(rnd.randint(TT + 1, 30)))
        if len(set(wd)) < 2:
            continue
        for op in 'LR':
            m = SIG[op]
            img = ''.join(m[c] for c in wd)
            img = img[:-1] if (op == 'L') == pos else img[1:]
            a = bimage(bclassify(wd), op)
            n1 += 1
            if a != ('M', pos, img[:KK], img[-KK:]):
                bad1 += 1
        wd2 = ''.join(rnd.choice(al) for _ in range(rnd.randint(1, 12)))
        r1, r2 = bclassify(wd), bclassify(wd2)
        for A_, B_, c in ((r1, r2, wd + wd2), (r2, r1, wd2 + wd)):
            n1 += 1
            if bmerge(A_, B_) != bclassify(c):
                bad1 += 1
    bad2 = n2 = unc2 = 0
    for it in range(nw):
        P = rnd.choice([5, 7])
        top = rnd.choice(['12', '23'] if P == 7 else ['12'])
        e1, e2 = letters(P, top)
        V = cred(''.join(rnd.choice(rnd.choice(['xxxy', 'xyyy', 'xXyY', 'xxyY', 'XXyy'])) for _ in range(rnd.randint(30, 120))))
        if len(set(c.islower() for c in V)) < 2:
            continue
        bl = blocks(V)
        if bl is None:
            continue
        sg = segments(V, e1, e2, P)
        Zex = merges([v for (_, _, v) in sg], P)
        tot, unc = 0, False
        for b in bl:
            Z, nz, u = block_reduce(block_items(b, e1, e2, P), P)
            tot += Z
            unc |= u
        n2 += 1
        if unc:
            unc2 += 1
        elif tot != Zex:
            bad2 += 1
            print('BLOCK-Z MISMATCH', V, P, top, tot, Zex)
    bad3 = n3 = 0
    for it in range(nw // 10):
        V = cred(''.join(rnd.choice(rnd.choice(['xxxy', 'xyyy', 'xXyY', 'xxyY', 'XXyy', 'xxyyX'])) for _ in range(rnd.randint(30, 100))))
        if len(set(c.islower() for c in V)) < 2:
            continue
        bl = blocks(V)
        if bl is None:
            continue
        path = ''.join(rnd.choice('LR') for _ in range(rnd.randint(1, 5)))
        states = list(bl)
        U = V
        for op in path:
            U = cred(phi_path(U, op))
            states = [bstep(st, op) for st in states]
        if len(set(c.islower() for c in U)) < 2:
            continue
        conc = [bclassify(r) for r in runs_of(U)]
        r = len(conc)
        for st in states:
            if len(st) < 2:
                continue                 # the block collapsed into one long run (its two bounds merged)
            n3 += 1
            inter = st[1:-1]
            ok = False
            for i in range(r):
                seg = [conc[(i + t) % r] for t in range(len(inter) + 2)]
                if tuple(seg[1:-1]) == inter and bsuf(seg[0]).endswith(bsuf(st[0])[-2:]) and \
                        bpre(seg[-1]).startswith(bpre(st[-1])[:2]) and bsign(seg[0]) == bsign(st[0]):
                    ok = True
                    break
            if not ok:
                bad3 += 1
                if bad3 < 3:
                    print('WALK MISMATCH', V, path, st)
    print(f'# bstepcheck seed={seed}: (1) {n1} abstract images/merges of long runs vs concrete: mismatches {bad1}; '
          f'(2) {n2} random cyclic words: sum of block Z == exact Z ({unc2} flagged and skipped): mismatches {bad2}; '
          f'(3) {n3} block states after random walks == concrete runs: mismatches {bad3}')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'pqstar':
        cmd_pqstar(sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]))
    elif cmd == 'fsm':
        cmd_fsm(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif cmd == 'fsmcheck':
        cmd_fsmcheck(sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]))
    elif cmd == 'bfsm':
        cmd_bfsm(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    elif cmd == 'bcheck':
        cmd_bcheck(sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]))
    elif cmd == 'bstepcheck':
        cmd_bstepcheck(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'stepcheck':
        cmd_stepcheck(int(sys.argv[2]), int(sys.argv[3]))
    else:
        print(__doc__)
