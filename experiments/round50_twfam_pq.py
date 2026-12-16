#!/usr/bin/env python3
"""Round 50 twfam (research/round-50-twfam.md): Proposition PQ (exact length of the inversion funnel), the exhaustive
chain automaton, the type II family of Proposition B' in the frame basis, and the homology types of members.

  python3 round50_twfam_pq.py pq TAG P NCASES SEED     Proposition PQ on random inversion-funnel words: for
        U = iota_top(Phi_S(eps w)) (iota_top: x -> p, y -> q p), p = a^m b, q = a^(m+1) b, P = 2m + 1,
        ||U(p,q)|| = 2(|U| - s(U)) whenever no chain has length = 0 mod P (and < otherwise).
  python3 round50_twfam_pq.py chainfsm TAG             every chain length that occurs in ANY inversion-funnel word
        (all S in {L,R}*, all 8 orderings), via R47's exact abstract stretch dynamics (Lemma P).
  python3 round50_twfam_pq.py chainfsm0 TAG            the same restricted to slice 0 (outermost map L) and slices 1, 2.
  python3 round50_twfam_pq.py slice0zero TAG P          slice 0: every reachable zero chain, its flanks and cascade rule.
  python3 round50_twfam_pq.py slice0words TAG P MAXLEN NRAND SEED [ORDS]   concrete slice-0 words: exact lengths.
  python3 round50_twfam_pq.py chaincheck TAG N SEED    concrete words: every chain length seen is predicted by chainfsm.
  python3 round50_twfam_pq.py typeII TAG P DEPTH       Proposition B''s family: R49's parametrisation == recursion
        V_{fL} = V_f(x, Xy), V_{fR} = V_f(xY, y) from W = beta^-1(w) == positive pair orbit (value multisets per node).
  python3 round50_twfam_pq.py tail TAG P               tail periodicity of the type II family (k = 0 on R-tails,
        k = -e on L-tails: exactly 2-periodic; other k: growing).
  python3 round50_twfam_pq.py homology                 abelianisations of the four sign types of members of W_t.
TAG in m344, m504 (R41's members), w658 (R40's witness)."""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, ab, inv, apply
from round46_twfam_gbar import prim_basis, inverse_aut, christoffel_pair
from round46_twfam_near52 import EPS, eps_word, member, phi_path
from round47_twfam_triple import a_step, windows, winv, runs_of
import round49_twfam_p7theory as T7

SIGN_PRESERVING = ('x,y', 'X,Y', 'y,x', 'Y,X')


def word(tag):
    if tag == 'w658':
        for ln in open(os.path.join(HERE, '..', 'results', 'round40_twcase_witness.txt')):
            if ln.startswith('w = '):
                return cred(ln.split()[2])
    return cred(member(tag))


def subst(w, ix, iy):
    m = {'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}
    return red(''.join(m[c] for c in w))


def iota_top(V):
    """x -> p, y -> q p, written in the letters x = p, y = q"""
    return cred(subst(V, 'x', 'yx'))


# ---------------------------------------------------------------- chains of a word in p, q
def chains(U):
    """lengths l = c + 2 of the chains of a cyclically reduced word U in p = x, q = y (c >= 1 consecutive one-letter
    sign-runs between two runs of length >= 2); [10**6] if every sign-run has length 1"""
    if len(set(c.islower() for c in U)) < 2:
        return []
    rs = runs_of(U)
    if all(len(r) == 1 for r in rs):
        return [10 ** 6]
    n = len(rs)
    st = next(i for i in range(n) if len(rs[i]) >= 2)
    out, c = [], 0
    for t in range(1, n + 1):
        if len(rs[(st + t) % n]) == 1:
            c += 1
        else:
            if c:
                out.append(c + 2)
            c = 0
    return out


def sgn_changes(U):
    if len(set(c.islower() for c in U)) < 2:
        return 0
    return len(runs_of(U))


def cmd_pq(tag, P, ncases, seed):
    T7.P = P
    T7.TGT = None
    m = (P - 1) // 2
    pa, qa = [m, 0], [m + 1, 0]
    w = word(tag)
    rnd = random.Random(seed)
    ok = bad = coll = 0
    mins, maxch = 10 ** 9, 0
    for it in range(ncases):
        e = rnd.choice(list(EPS))
        kind = rnd.choice(['spine', 'slice0', 'slicek', 'any'])
        if kind == 'spine':
            S = 'R' * rnd.randint(0, 3)
        elif kind == 'slice0':
            S = 'L' + ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 5)))
        elif kind == 'slicek':
            S = 'R' * rnd.randint(1, 3) + 'L' + ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 4)))
        else:
            S = ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 7)))
        V = phi_path(eps_word(w, e), S)
        U = iota_top(V)
        exact = T7.tlen(T7.evalw(V, pa, T7.mul(qa, pa)))
        assert exact == T7.tlen(T7.evalw(U, pa, qa))
        s = sgn_changes(U)
        chs = chains(U)
        maxch = max([maxch] + [c for c in chs if c < 10 ** 6])
        formula = 2 * (len(U) - s)
        if not any(c % P == 0 for c in chs):
            if formula == exact:
                ok += 1
            else:
                bad += 1
                print('MISMATCH', e, S, len(U), s, chs, formula, exact)
        else:
            coll += 1
            assert exact < formula
            print('ZEROCHAIN', e, S, 'chains = 0 mod P:', [c for c in chs if c % P == 0], 'deficit', formula - exact,
                  'exact', exact)
        mins = min(mins, exact)
    print(f'# pq {tag} P={P} seed={seed}: cases {ncases}, no zero chain and formula exact {ok}, mismatches {bad}, '
          f'cases with a zero chain {coll} (all strictly below the formula), max chain {maxch}, min length {mins}')


# ---------------------------------------------------------------- the chain automaton
def marks(runs, cyclic):
    """S: run giving a one-letter run of U (xx, or Y not next to a vanishing x); V: vanishing run (x); L: long run"""
    n = len(runs)

    def isP(r, c, l):
        return r[0] == 'P' and r[1] == c and r[2] == l
    out = []
    for i, r in enumerate(runs):
        if r[0] == 'M':
            out.append('L')
        elif isP(r, 'x', 1):
            out.append('V')
        elif isP(r, 'x', 2):
            out.append('S')
        elif isP(r, 'Y', 1):
            if cyclic:
                nb = [runs[(i - 1) % n], runs[(i + 1) % n]]
            else:
                nb = ([runs[i - 1]] if i > 0 else []) + ([runs[i + 1]] if i < n - 1 else [])
            out.append('L' if any(isP(z, 'x', 1) for z in nb) else 'S')
        else:
            out.append('L')
    return out


def chain_cs(runs, cyclic):
    mk = marks(runs, cyclic)
    if cyclic and all(t == 'S' for t in mk):
        return {10 ** 6}
    seq = mk
    if cyclic:
        st = next(i for i in range(len(mk)) if mk[i] != 'S')
        seq = mk[st + 1:] + mk[:st + 1]
    cs, c = set(), 0
    for t in seq:
        if t == 'S':
            c += 1
        else:
            if c:
                cs.add(c)
            c = 0
    if c:
        cs.add(c)
    return cs


def explore_all(win, cyclic, limit=10 ** 6):
    start = tuple(win)
    seen, todo, cs = {start}, [start], set()
    while todo:
        s = todo.pop()
        cs |= chain_cs(list(s), cyclic)
        for op in 'LR':
            t = tuple(a_step(list(s), op, cyclic))
            if t not in seen:
                seen.add(t)
                todo.append(t)
                if len(seen) > limit:
                    return len(seen), cs, True
    return len(seen), cs, False


def fsm_lengths(w, e):
    U = eps_word(w, e)
    cs, nst, lim = set(), 0, False
    for Wd in (U, winv(U)):
        for kind, win in windows(Wd):
            n_, c_, l_ = explore_all(win, kind == 'cyc')
            nst += n_
            cs |= c_
            lim |= l_
    return {c + 2 for c in cs}, nst, lim


def cmd_chainfsm(tag):
    w = word(tag)
    tot, allc, anylim = 0, {}, False
    for e in EPS:
        ls, nst, lim = fsm_lengths(w, e)
        tot += nst
        anylim |= lim
        allc[e] = ls
        print(f'# chainfsm {tag} eps={e}: {nst} reachable abstract states (both sides); chain lengths l = c + 2 '
              f'(c >= 1): {sorted(ls)}{"  STATE LIMIT" if lim else ""}')
    every = sorted(set().union(*allc.values()))
    sp = sorted(set().union(*(allc[e] for e in SIGN_PRESERVING)))
    mx = sorted(set().union(*(allc[e] for e in EPS if e not in SIGN_PRESERVING)))
    print(f'# chainfsm {tag}: {tot} states in all{" (STATE LIMIT HIT)" if anylim else ""}; chain lengths: '
          f'sign-preserving orderings {sp}, mixed orderings {mx}; zero chains possible: P=5 '
          f'{any(l % 5 == 0 for l in every)}, P=7 {any(l % 7 == 0 for l in every)}')


def cmd_chaincheck(tag, ncases, seed):
    w = word(tag)
    pred = {e: fsm_lengths(w, e)[0] for e in EPS}
    rnd = random.Random(seed)
    bad, seen = 0, set()
    for it in range(ncases):
        e = rnd.choice(list(EPS))
        S = ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 8)))
        U = iota_top(phi_path(eps_word(w, e), S))
        for l in chains(U):
            seen.add(l)
            if l not in pred[e]:
                bad += 1
                print('UNPREDICTED', e, S, l)
    print(f'# chaincheck {tag} seed={seed}: {ncases} random (eps, S), |S| <= 8: chain lengths seen {sorted(seen)}, '
          f'not predicted by the automaton {bad}')


# ---------------------------------------------------------------- the type II family (Proposition B')
def typeII_setup(tag, P):
    T7.P = P
    T7.TGT = None
    A = [1]
    bases = [(e, k, T7.gpow(A, e), T7.mul(T7.gpow(A, k), [0])) for e in (1, -1) for k in range(P)]
    w = word(tag)
    v = ab(w)
    gam, dlt = prim_basis(v)
    d0 = ab(dlt)
    p = christoffel_pair(2, 1)[0]
    q = christoffel_pair(5, 2)[0]
    W = cred(apply(inverse_aut((p, q)), w))
    return w, v, d0, p, q, W, bases


def TL(g, h):
    return (g, T7.mul(g, h))


def TR(g, h):
    return (T7.mul(h, g), h)


def pair_vals(Wp, bases, path):
    out = {}
    for (e, k, g, h) in bases:
        pr = TR(g, h)
        for c in reversed(path):
            pr = TL(*pr) if c == 'L' else TR(*pr)
        out[(e, k)] = T7.tlen(T7.evalw(Wp, pr[0], pr[1]))
    return out


def cmd_typeII(tag, P, depth):
    w, v, d0, p, q, W, bases = typeII_setup(tag, P)
    Wp = cred(apply(('X', 'y'), W))
    print(f'# typeII {tag} P={P}: |w|={len(w)} v={v} d0={d0}; frame basis p={p}, q={q}; W = beta^-1(w): |W|={len(W)}, '
          f'ab(W)={ab(W)}, s(W)={sgn_changes(W)}, s(iota_x W)={sgn_changes(Wp)}')

    def vals_word(V):
        return sorted(T7.tlen(T7.evalw(V, g, h)) for (e, k, g, h) in bases)
    Lv, Rv = d0, (v[0] - d0[0], v[1] - d0[1])
    nodes = {}

    def rec(a, b, d, path):
        if d > depth:
            return
        mm = (a[0] + b[0], a[1] + b[1])
        nodes[path] = mm
        rec(a, mm, d + 1, path + 'L')
        rec(mm, b, d + 1, path + 'R')
    rec(Lv, Rv, 1, '')

    def vals_a(r):                     # R49 (round49_twfam_type2.py): alpha_r = prim_basis(r)
        gr, dr = prim_basis(r)
        Xr, Yr = inverse_aut((gr, dr))
        return vals_word(cred(subst(w, Xr, Yr)))

    def vals_b(path):                  # recursion in the frame basis
        V = W
        for c in path:
            V = cred(subst(V, 'x', 'Xy') if c == 'L' else subst(V, 'xY', 'y'))
        return vals_word(cred(subst(V, 'xY', 'y')))
    bad = 0
    for r_, mine in ((Lv, vals_word(W)), (Rv, vals_word(cred(apply(('y', 'x'), W))))):
        ref = vals_a(r_)
        bad += ref != mine
        print(f'end point {r_}: min {ref[0]}, values {sorted(set(ref))[:6]} {"ok" if ref == mine else "DIFF"}')
    gmin = 10 ** 9
    for path in sorted(nodes, key=lambda s: (len(s), s)):
        a_, b_, c_ = vals_a(nodes[path]), vals_b(path), sorted(pair_vals(Wp, bases, path).values())
        ok = a_ == b_ == c_
        bad += not ok
        gmin = min(gmin, a_[0])
        if len(path) <= 2 or not ok:
            print(f'node {path or "-":6s} r={nodes[path]}: min {a_[0]}, values {sorted(set(a_))[:5]} {"ok" if ok else "DIFF"}')
    print(f'# typeII {tag} P={P} depth {depth}: {len(nodes)} nodes + 2 end points, three parametrisations agree on all '
          f'but {bad}; minimum over internal nodes {gmin}')


def cmd_tail(tag, P):
    w, v, d0, p, q, W, bases = typeII_setup(tag, P)
    Wp = cred(apply(('X', 'y'), W))
    tot = okR = okL = grow = 0
    for f in ('', 'L', 'R', 'LR', 'RL', 'LRL', 'RRL', 'LLR'):
        Rs = [pair_vals(Wp, bases, f + 'R' * j) for j in range(6)]
        Ls = [pair_vals(Wp, bases, f + 'L' * j) for j in range(6)]
        for e in (1, -1):
            sR = [Rs[j][(e, 0)] for j in range(6)]
            sL = [Ls[j][(e, (-e) % P)] for j in range(6)]
            g1 = [Rs[j][(e, 1)] for j in range(6)]
            pR = all(sR[j] == sR[j - 2] for j in range(2, 6))
            pL = all(sL[j] == sL[j - 2] for j in range(2, 6))
            gr = all(g1[j] < g1[j + 1] for j in range(2, 5))
            tot += 1
            okR += pR
            okL += pL
            grow += gr
            print(f'f={f or "-":4s} e={e:2d}: (e,0) on fR^j {sR}; (e,-e) on fL^j {sL}; (e,1) on fR^j {g1}')
    print(f'# tail {tag} P={P}: {tot} (f, e): (e,0) on R-tails 2-periodic {okR}, (e,-e) on L-tails 2-periodic {okL}, '
          f'(e,1) on R-tails strictly increasing from j = 2 {grow}')


def cmd_homology():
    abT, abt = (5, 2), (-2, -1)        # T = x^5 y^2, t = XYYYXyy
    abc, abd = (-2, -1), (-1, 0)        # c = c_5, d = phi^-1(c_5), phi = (x -> yxx, y -> x)
    det = abT[0] * abt[1] - abT[1] * abt[0]
    print(f'# homology: ab T = {abT}, ab t = {abt}, det = {det}; ab c = {abc}, ab d = {abd}')
    for s1 in (1, -1):
        for s2 in (1, -1):
            sols = [(i, j) for i in range(-20, 21) for j in range(-20, 21)
                    if (s1 * abc[0] + i * abT[0], s1 * abc[1] + i * abT[1]) == (s2 * abd[0] + j * abt[0], s2 * abd[1] + j * abt[1])]
            for (i, j) in sols:
                vv = (s1 * abc[0] + i * abT[0], s1 * abc[1] + i * abT[1])
                gam, dlt = prim_basis(vv)
                d0 = ab(dlt)
                print(f'  w = c^{s1:+d} mod N1, d^{s2:+d} mod N2: ab w = {vv} (i = {i}, j = {j}); frame d0 = {d0}, '
                      f'arc B0 = [{d0}, {vv}, {(vv[0] - d0[0], vv[1] - d0[1])}]; type {"A" if s1 == s2 else "B"}')


def explore_slices(win, cyclic, limit=10 ** 6):
    """chain lengths of L(s) (slice 0: outermost map L) and of R^k L(s), k = 1, 2 (slices 1, 2) over all reachable s"""
    start = tuple(win)
    seen, todo = {start}, [start]
    cs0, cs1, cs2 = set(), set(), set()
    while todo:
        s = todo.pop()
        t0 = a_step(list(s), 'L', cyclic)
        cs0 |= chain_cs(t0, cyclic)
        t1 = a_step(t0, 'R', cyclic)
        cs1 |= chain_cs(t1, cyclic)
        cs2 |= chain_cs(a_step(t1, 'R', cyclic), cyclic)
        for op in 'LR':
            t = tuple(a_step(list(s), op, cyclic))
            if t not in seen:
                seen.add(t)
                todo.append(t)
                if len(seen) > limit:
                    return None
    return cs0, cs1, cs2


def cmd_chainfsm0(tag):
    """slice 0 (Uhat = L(S'(eps w))) and slices 1, 2: which chain lengths occur"""
    w = word(tag)
    tot = [set(), set(), set()]
    for e in EPS:
        U = eps_word(w, e)
        loc = [set(), set(), set()]
        for Wd in (U, winv(U)):
            for kind, win in windows(Wd):
                r = explore_slices(win, kind == 'cyc')
                assert r is not None, 'STATE LIMIT'
                for i in range(3):
                    loc[i] |= {c + 2 for c in r[i]}
        for i in range(3):
            tot[i] |= loc[i]
        print(f'# chainfsm0 {tag} eps={e}: chain lengths (c >= 1) slice 0 {sorted(loc[0])}, slice 1 {sorted(loc[1])}, '
              f'slice 2 {sorted(loc[2])}')
    print(f'# chainfsm0 {tag}: slice 0 chain lengths {sorted(tot[0])} (zero chains: P=5 {any(l % 5 == 0 for l in tot[0])}, '
          f'P=7 {any(l % 7 == 0 for l in tot[0])}); slice 1 {sorted(tot[1])}; slice 2 {sorted(tot[2])}')


def cmd_slice0zero(tag, P):
    """slice 0 (Uhat = L(S'(eps w)), all S'): every reachable zero chain (l = 0 mod P), its two flanking runs and the
    cascade rule: the merged segment after the chain is m (w(a2) + w(b2)); a negative flank gives w = -1 (letter p^-1
    next to the chain), a pure positive flank x^a gives +1, a mixed positive flank is undetermined.  Equal weights:
    the cascade stops after one step (deficit exactly 4)."""
    w = word(tag)
    out, per_ord = [], {}
    for e in EPS:
        U = eps_word(w, e)
        for side, Wd in (('+', U), ('-', winv(U))):
            for wi, (kind, win) in enumerate(windows(Wd)):
                cyclic = kind == 'cyc'
                start = tuple(win)
                seen, todo = {start}, [start]
                while todo:
                    st = todo.pop()
                    t0 = a_step(list(st), 'L', cyclic)
                    mk = marks(t0, cyclic)
                    n, i, nz = len(mk), 0, 0
                    while i < n:
                        if mk[i] != 'S':
                            i += 1
                            continue
                        j = i
                        while j < n and mk[j] == 'S':
                            j += 1
                        if (j - i + 2) % P == 0:
                            nz += 1
                            A = t0[i - 1] if i > 0 else None
                            B = t0[j] if j < n else None

                            def wt(r):
                                if r is None:
                                    return None
                                sg = r[1].islower() if r[0] == 'P' else r[1]
                                if not sg:
                                    return -1
                                return 1 if r[0] == 'P' else None
                            wa, wb = wt(A), wt(B)
                            rule = 'stop (deficit 4)' if (wa is not None and wa == wb) else 'undetermined'
                            out.append((e, side, wi, str(A), str(B), rule))
                        i = j
                    if nz:
                        per_ord[e] = max(per_ord.get(e, 0), nz)
                    for op in 'LR':
                        t = tuple(a_step(list(st), op, cyclic))
                        if t not in seen:
                            seen.add(t)
                            todo.append(t)
    for o in sorted(set(out)):
        print('# zero chain in slice 0:', o)
    wins = {}
    for o in out:
        wins.setdefault(o[0], set()).add((o[1], o[2]))
    und = sum(1 for o in out if o[5] != 'stop (deficit 4)')
    print(f'# slice0zero {tag} P={P}: zero-chain states {len(out)}, undetermined cascades {und}; windows carrying one, per '
          f'ordering: { {k: len(v) for k, v in wins.items()} }; max zero chains in one state: {max(per_ord.values()) if per_ord else 0}')


def cmd_slice0words(tag, P, maxlen, nrand, seed, ords):
    """concrete slice-0 words U = iota_top(L(S'(eps w))): all S' with |S'| <= MAXLEN and NRAND random longer ones
    (|S'| in 8..12), for the orderings ORDS (separated by ';', or 'all'): chain lengths, zero chains, exact deficits"""
    import itertools
    from collections import Counter
    T7.P = P
    T7.TGT = None
    m = (P - 1) // 2
    pa, qa = [m, 0], [m + 1, 0]
    w = word(tag)
    rnd = random.Random(seed)
    ords = list(EPS) if ords == 'all' else ords.split(';')
    n = ok = bad = 0
    seen, defs, where = set(), Counter(), Counter()
    mn = 10 ** 9
    for e in ords:
        Ss = [''.join(t) for L_ in range(maxlen + 1) for t in itertools.product('LR', repeat=L_)]
        Ss += [''.join(rnd.choice('LR') for _ in range(rnd.randint(8, 12))) for _ in range(nrand)]
        for Sp in Ss:
            V = phi_path(eps_word(w, e), 'L' + Sp)
            U = iota_top(V)
            chs = chains(U)
            seen |= set(chs)
            ex = T7.tlen(T7.evalw(V, pa, T7.mul(qa, pa)))
            mn = min(mn, ex)
            f = 2 * (len(U) - sgn_changes(U))
            n += 1
            z = [c for c in chs if c % P == 0]
            if z:
                defs[(len(z), f - ex)] += 1
                where[(e, 'L' + Sp)] += 1
            elif f == ex:
                ok += 1
            else:
                bad += 1
                print('MISMATCH', e, 'L' + Sp, f, ex)
    print(f'# slice0words {tag} P={P} orderings {";".join(ords)}: {n} slice-0 words (all |S\'| <= {maxlen}, {nrand} longer '
          f'per ordering): chain lengths {sorted(seen)}; without zero chain: formula exact {ok}, mismatches {bad}; '
          f'(number of zero chains, deficit): {dict(defs)} at {sorted(where)[:6]}; min length {mn}')


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'pq':
        cmd_pq(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif c == 'chainfsm':
        cmd_chainfsm(sys.argv[2])
    elif c == 'chainfsm0':
        cmd_chainfsm0(sys.argv[2])
    elif c == 'slice0zero':
        cmd_slice0zero(sys.argv[2], int(sys.argv[3]))
    elif c == 'slice0words':
        cmd_slice0words(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]),
                        sys.argv[7] if len(sys.argv) > 7 else 'all')
    elif c == 'chaincheck':
        cmd_chaincheck(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif c == 'typeII':
        cmd_typeII(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif c == 'tail':
        cmd_tail(sys.argv[2], int(sys.argv[3]))
    elif c == 'homology':
        cmd_homology()
    else:
        print(__doc__)
