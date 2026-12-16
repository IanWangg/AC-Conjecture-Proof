#!/usr/bin/env python3
"""Round 47 twfam: alternating triples never occur in the {2,5/2}-funnel words of the members
(research/round-47-twfam.md, section 2: Lemmas P, T and Proposition A).

Setting (research/round-46-twfam.md, Lemma N').  V = Phi_S'(eps w), W_k(V) = V(g^k p, g^(k+1) p).  An alternating triple
at k >= 1 is three cyclically consecutive degenerate blocks with values (0,-1,0) or (-1,0,-1).

Runs.  A sign-run of a cyclic word is *pure* if it is a power of one letter, *mixed* otherwise.  For the positive
automorphisms L = (x, yx), R = (yx, y) (applied to a cyclic word, then cyclically reduced):
  * every (+,-) junction loses one letter on each side under L, every (-,+) junction under R, nothing else cancels;
    so a run of length r becomes a run of length r + #y - 1 (L) or r + #x - 1 (R); runs of length 0 ("vanished":
    x, X under L; y, Y under R) merge their two neighbours;
  * mixed runs stay mixed and keep their first and last letters; pure runs: x^a -L-> x^(a-1), x^a -R-> x (a = 1) or
    mixed (a >= 2), and symmetrically.
Lemma T (pattern).  W_k(V) has an alternating triple at some k >= 1 iff V or V^-1 contains, as consecutive runs,
    B_l Y (x Y)^(q1-1) xx Y (x Y)^(q2-1) xx Y (x Y)^(q3-1) B_r,   (q1, q2, q3) in {(k,k+1,k), (k+1,k,k+1)},
with B_l a positive run of length >= 2 ending in x and B_r one starting with x.
Lemma P (stretches).  Pure runs of L V, R V come only from pure runs of V, so every maximal sequence of consecutive pure
x- and Y-runs ("x/Y-stretch") of an image comes from one x/Y-stretch of V, bounded by the same mixed runs.  A stretch
together with its two bounding mixed runs evolves on its own; abstracting mixed runs to (sign, first, last), the set of
images of a stretch under all words in L, R is finite and is enumerated exactly (explore()).
Proposition A.  For both members and all 8 orderings, no stretch of eps w or (eps w)^-1 can reach the pattern; hence no
Phi_S'(eps w) has an alternating triple, for any S' and any k >= 1.

usage:
  python3 round47_twfam_triple.py stretch TAG             (TAG in c5, m344, m504, wmin: runs, pure runs, longest stretches)
  python3 round47_twfam_triple.py fsm TAG                 (Proposition A: exhaustive search of all stretches)
  python3 round47_twfam_triple.py fsmcheck NWORDS SEED    (abstract one-step rules == concrete L, R on random words;
                                                         length rule |L V| = |V| + #y - s(V), |R V| = |V| + #x - s(V))
  python3 round47_twfam_triple.py control NWORDS SEED     (pattern detector == block-sequence triples (independent
                                                         reference); positive controls: hidden patterns are found)
  python3 round47_twfam_triple.py tree TAG DEPTH          (brute force: all S' with |S'| <= DEPTH, concrete words:
                                                         stretch counts monotone, no alternating triple at 1 <= k < k1)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred
from round46_twfam_near52 import (EPS, subst, phi_path, eps_word, blocks, block_seq, member, sign_changes)

WMIN = 'xYXXXYxxx'
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def word(tag):
    return WMIN if tag == 'wmin' else cred(member(tag))


def winv(V):
    return cred(red(''.join(INV[c] for c in reversed(V))))


def two_signed(V):
    return len(V) >= 2 and len(set(c.islower() for c in V)) == 2


def runs_of(V):
    """cyclic list of sign-runs of a cyclically reduced two-signed word, starting at a sign change"""
    n = len(V)
    st = next(i for i in range(n) if V[i].islower() != V[i - 1].islower())
    W = V[st:] + V[:st]
    out, i = [], 0
    while i < n:
        j = i
        while j + 1 < n and W[j + 1].islower() == W[i].islower():
            j += 1
        out.append(W[i:j + 1])
        i = j + 1
    return out


# ---------------------------------------------------------------- abstract runs and one step of L or R
def abstract_runs(V):
    return [('P', r[0], len(r)) if len(set(r)) == 1 else ('M', r[0].islower(), r[0], r[-1]) for r in runs_of(V)]


def a_sign(run):
    return run[1].islower() if run[0] == 'P' else run[1]


def a_merge(A, B):
    if A[0] == 'P' and B[0] == 'P' and A[1] == B[1]:
        return ('P', A[1], A[2] + B[2])
    return ('M', a_sign(A), A[1] if A[0] == 'P' else A[2], B[1] if B[0] == 'P' else B[3])


def a_step(runs, op, cyclic):
    img = []
    for run in runs:
        if run[0] == 'M':
            img.append(run)
            continue
        _, c, n = run
        if (c in 'xX') if op == 'L' else (c in 'yY'):          # shrinking letter of this step
            img.append(('P', c, n - 1) if n > 1 else None)
        elif n == 1:
            img.append(run)
        else:
            img.append(('M', c.islower(), c, c))
    if cyclic:
        if all(r is None for r in img):
            return []
        st = next(j for j in range(len(img)) if img[j] is not None)
        img = img[st:] + img[:st]
    out = []
    for r in img:
        if r is None:
            out.append(None)
        elif len(out) >= 2 and out[-1] is None:
            out.pop()
            out.append(a_merge(out.pop(), r))
        else:
            out.append(r)
    if cyclic and out and out[-1] is None:
        out.pop()
        last = out.pop()
        out = [a_merge(last, out[0])] + out[1:] if out else [last]
    assert None not in out, 'vanished run at a window end'
    return out


# ---------------------------------------------------------------- Lemma T: the run pattern of an alternating triple
def a_pattern(runs, cyclic):
    """set of k >= 1 for which the sigma = + pattern of Lemma T occurs among consecutive runs"""
    r = len(runs)
    found = set()
    Y1, x1, xx = ('P', 'Y', 1), ('P', 'x', 1), ('P', 'x', 2)

    def lb(x):
        return (x[0] == 'P' and x[1] == 'x' and x[2] >= 2) or (x[0] == 'M' and x[1] and x[3] == 'x')

    def rb(x):
        return (x[0] == 'P' and x[1] == 'x' and x[2] >= 2) or (x[0] == 'M' and x[1] and x[2] == 'x')

    def at(t):
        if cyclic:
            return runs[t % r]
        return runs[t] if t < r else None

    for i in range(r):
        if not lb(runs[i]):
            continue
        t, qs = i + 1, []
        while len(qs) < 3 and t - i <= 2 * r + 2:
            q = 0
            while at(t) == Y1:
                q += 1
                if at(t + 1) == x1:
                    t += 2
                else:
                    break
            if q == 0 or at(t) != Y1:
                break
            nxt = at(t + 1)
            if nxt is None:
                break
            qs.append(q)
            if len(qs) < 3:
                if nxt != xx:
                    break
                t += 2
            elif not rb(nxt):
                qs = []
        if len(qs) == 3 and qs[0] == qs[2] and abs(qs[1] - qs[0]) == 1:
            found.add(min(qs[0], qs[1]))
    return found


def pattern_ks(V):
    """Lemma T on a concrete cyclic word: k-set of the pattern in V (sigma = +) or V^-1 (sigma = -)"""
    out = set()
    for W in (V, winv(V)):
        if two_signed(W):
            out |= a_pattern(abstract_runs(W), True)
    return out


def triple_ks(V):
    """independent reference: k-set (1 <= k < k1(V)) of alternating triples read off the block sequence of W_k(V)
    (round46 near52.block_seq), periodic interpretation (indices mod r, also for r <= 2)"""
    if not two_signed(V):
        return set()
    B = blocks(V)
    if B['degenerate']:
        return set()
    bs = block_seq(V)
    r = len(bs)
    out = set()
    for k in range(1, B['k1']):
        deg = [(k + b[2]) if (b[0] == 'long' and k + b[2] in (0, -1)) else None for b in bs]
        if any(deg[i] is not None and deg[(i + 1) % r] is not None and deg[(i + 2) % r] is not None
               and deg[i] == deg[(i + 2) % r] != deg[(i + 1) % r] for i in range(r)):
            out.add(k)
    return out


# ---------------------------------------------------------------- Lemma P: stretches and their exhaustive evolution
def windows(V):
    """maximal x/Y-stretches of V with their two bounding runs (linear windows), or the whole cyclic list"""
    A = abstract_runs(V)
    r = len(A)
    pure = [a[0] == 'P' and a[1] in 'xY' for a in A]
    if all(pure):
        return [('cyc', A)]
    out, i, seen = [], next(i for i in range(r) if not pure[i]), 0
    while seen < r:
        j, cnt = i + 1, 0
        while pure[j % r]:
            j += 1
            cnt += 1
        if cnt:
            out.append(('lin', [A[(i + t) % r] for t in range(cnt + 2)]))
        seen += cnt + 1
        i = j
    return out


def explore(win, cyclic, limit=10 ** 6):
    """all abstract states reachable from a window under words in L, R (finite); pattern hits with a witness path"""
    start = tuple(win)
    seen = {start: ''}
    todo = [start]
    hits = {}
    while todo:
        s = todo.pop()
        for k in a_pattern(list(s), cyclic):
            hits.setdefault(k, seen[s])
        for op in 'LR':
            t = tuple(a_step(list(s), op, cyclic))
            if t not in seen:
                seen[t] = op + seen[s]       # path S' written outermost-first: Phi_S'(U) = s1(s2(...))
                todo.append(t)
                if len(seen) > limit:
                    return len(seen), hits, True
    return len(seen), hits, False


# ---------------------------------------------------------------- commands
def cmd_stretch(tag):
    w = word(tag)
    print(f"# {tag}: |w| = {len(w)}")
    for e in EPS:
        U = eps_word(w, e)
        rs = runs_of(U)
        npure = sum(1 for x in rs if len(set(x)) == 1)
        mp = max([len(x[1]) - (2 if x[0] == 'lin' else 0) for x in windows(U)] or [0])
        mm = max([len(x[1]) - (2 if x[0] == 'lin' else 0) for x in windows(winv(U))] or [0])
        print(f"# stretch {tag} eps={e}: |U|={len(U)} s(U)={sign_changes(U)} runs={len(rs)} pure runs={npure} "
              f"longest x/Y-stretch {mp}, longest X/y-stretch {mm} (a pattern needs >= 7 consecutive pure runs)")


def cmd_fsm(tag):
    w = word(tag)
    tot_hits = tot_states = 0
    for e in EPS:
        U = eps_word(w, e)
        for side, W in (('sigma=+ (eps w)', U), ('sigma=- (eps w)^-1', winv(U))):
            wins = windows(W)
            big = [x for x in wins if x[0] == 'cyc' or len(x[1]) - 2 >= 7]
            nst, hit = 0, {}
            for kind, win in big:
                n, h, lim = explore(win, kind == 'cyc')
                nst += n
                if lim:
                    print('STATE LIMIT', tag, e, side)
                    tot_hits += 1
                for k, S in h.items():
                    hit.setdefault(k, S)
            tot_hits += len(hit)
            tot_states += nst
            detail = ' '.join('[' + ' '.join(f"{a[1]}{a[2]}" if a[0] == 'P' else f"M{a[2]}..{a[3]}" for a in x[1]) + ']'
                              for x in big)
            print(f"# fsm {tag} eps={e} {side}: {len(wins)} stretches, {len(big)} with >= 7 pure runs {detail}; "
                  f"reachable abstract states {nst}; patterns reachable: {'none' if not hit else sorted(hit.items())}")
    print(f"# fsm {tag}: {tot_states} abstract states in all; (ordering, side, k) with a reachable pattern: {tot_hits}"
          f"{'  => PROPOSITION A holds for ' + tag if tot_hits == 0 else ''}")


def rand_word(rnd, n):
    while True:
        V = ''
        runs = rnd.randint(2, n)
        runs += runs % 2
        for t in range(runs):
            l = rnd.choices([1, 2, 3, 4], [0.5, 0.3, 0.12, 0.08])[0]
            bias = rnd.random()
            for _ in range(l):
                V += ('x' if rnd.random() < bias else 'y') if t % 2 == 0 else ('Y' if rnd.random() < bias else 'X')
        V = cred(V)
        if two_signed(V):
            return V


def cmd_fsmcheck(nw, seed):
    rnd = random.Random(seed)
    tot = bad = lbad = 0
    for _ in range(nw):
        V = rand_word(rnd, 30)
        A = abstract_runs(V)
        ny = sum(1 for c in V if c in 'yY')
        for op in 'LR':
            W = phi_path(V, op)
            pred = len(V) + (ny if op == 'L' else len(V) - ny) - sign_changes(V)
            if len(W) != pred:
                lbad += 1
                print('LENGTH RULE VIOLATION', V, op, W)
            if not two_signed(W):
                continue
            B, P = abstract_runs(W), a_step(A, op, True)
            tot += 1
            if not (len(P) == len(B) and any(P[i:] + P[:i] == B for i in range(len(P)))):
                bad += 1
                print('RULE MISMATCH', V, op, W, P, B)
    print(f"# fsmcheck: {tot} (V, step) pairs: abstract image == abstract runs of the concrete image on {tot - bad}, "
          f"{bad} mismatches; length rule violations {lbad}")


def cmd_control(nw, seed):
    rnd = random.Random(seed)
    tot = agree = small = 0
    for _ in range(nw):
        V = ''
        for _ in range(rnd.randint(1, 3)):
            V += rnd.choice(['x', 'y']) + 'x'
            for j in range(rnd.randint(2, 4)):
                V += 'Yx' * rnd.randint(1, 4) + 'x'
            V += rnd.choice(['xx', 'xy', 'xY', 'yX', 'Xy', 'XY', 'YX', 'xyXYxy'])
        if rnd.random() < 0.5:
            V = winv(V)
        V = cred(V)
        if not two_signed(V) or blocks(V)['degenerate']:
            continue
        tot += 1
        a, b = triple_ks(V), pattern_ks(V)
        if a == b:
            agree += 1
        else:
            print('PATTERN MISMATCH', V, sorted(a), sorted(b))
        small += len(block_seq(V)) <= 2
    print(f"# control (a): {tot} pattern-rich words ({small} with <= 2 blocks): Lemma T run pattern k-set == "
          f"block-sequence alternating-triple k-set on {agree}/{tot}")
    found = tot2 = 0
    for k in (1, 2, 3):
        for qs in ((k, k + 1, k), (k + 1, k, k + 1)):
            core = [('Y', 1)]
            for i, q in enumerate(qs):
                if i:
                    core += [('x', 2), ('Y', 1)]
                core += [('x', 1), ('Y', 1)] * (q - 1)
            for pre in ('', 'L', 'LL', 'LLL', 'R', 'RR', 'LR', 'RL', 'LRL'):
                # pre-image of the pattern under pre = s1 s2 .. (V = s1(s2(..(Vp)))), run by run inside the stretch:
                # L^-1: x^a <- x^(a+1), Y^b <- (Y x)^(b-1) Y;  R^-1: Y^b <- Y^(b+1), x^a <- (x Y)^(a-1) x
                runs_ = list(core)
                for op in pre:
                    nr = []
                    for c, n in runs_:
                        if op == 'L':
                            nr += [('x', n + 1)] if c == 'x' else [('Y', 1), ('x', 1)] * (n - 1) + [('Y', 1)]
                        else:
                            nr += [('Y', n + 1)] if c == 'Y' else [('x', 1), ('Y', 1)] * (n - 1) + [('x', 1)]
                    runs_ = nr
                body = ''.join(c * n for c, n in runs_)
                # bounding runs yx..x / x..xy are mixed with near letter x; they keep these letters under L and R
                Vp = cred('yx' + body + 'xy' + 'XYX')
                img = phi_path(Vp, pre) if pre else Vp
                hit = set()
                for kind, win in windows(Vp):
                    hit |= set(explore(win, kind == 'cyc')[1])
                tot2 += 1
                ok = k in hit and k in triple_ks(img) and k in pattern_ks(img)
                found += ok
                if not ok:
                    print('CONTROL FAILED', qs, pre, Vp, img, sorted(hit), sorted(triple_ks(img)))
    print(f"# control (b): {tot2} positive controls (pattern words hidden behind L^j, R^j): found by explore() and "
          f"confirmed as alternating triples of the concrete image on {found}/{tot2}")


def cmd_tree(tag, depth):
    w = word(tag)
    for e in EPS:
        U = eps_word(w, e)
        nS = nmono = ntrip = 0
        stack = [('', U)]
        while stack:
            S, V = stack.pop()
            nS += 1
            if triple_ks(V) or pattern_ks(V):
                ntrip += 1
                print('ALTERNATING TRIPLE', tag, e, S)
            if len(S) < depth:
                st0 = sorted(len(x[1]) for x in windows(V))
                for c in 'LR':
                    W = cred(subst(V, 'x', 'yx') if c == 'L' else subst(V, 'yx', 'y'))
                    st1 = sorted(len(x[1]) for x in windows(W))
                    if (st1 and st0 and max(st1) > max(st0)):
                        nmono += 1
                        print('STRETCH GROWTH', tag, e, S, c)
                    stack.append((c + S, W))
        print(f"# tree {tag} eps={e}: {nS} words Phi_S'(eps w) with |S'| <= {depth}: alternating triples (any k >= 1) "
              f"{ntrip}; longest-stretch increases {nmono}")


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'stretch':
        cmd_stretch(sys.argv[2])
    elif cmd == 'fsm':
        cmd_fsm(sys.argv[2])
    elif cmd == 'fsmcheck':
        cmd_fsmcheck(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'control':
        cmd_control(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'tree':
        cmd_tree(sys.argv[2], int(sys.argv[3]))
