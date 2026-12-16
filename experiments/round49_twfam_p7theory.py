#!/usr/bin/env python3
"""Round 49 twfam: the parts of the P = 7 coset analysis that are not box runs (research/round-49-twfam.md, section 2).

Gbar_P = <a | a^P> * <b | b^2>, rho(x) = a, rho(y) = b.  Elements: reduced syllable lists, 0 = b, e in 1..P-1 = a^e.
||g|| = translation length on the Bass-Serre tree = number of syllables of the cyclic normal form (0 if elliptic).
Target (P = 7): rho_7(c7), c7 = theta_0(s_0) = round38 c0, ||rho_7 c7|| = 22; an (i)-coset is a coset Sigma psi with
rho_7 psi(w) ~ rho_7(c7)^{+-1}.

Modes (all exact, no randomness except where a SEED is given):
  geom              the axis facts used in Lemmas N, N' for g = a^4 b a^3 b, p = a^3 b (P = 7), next to P = 5
  lemmaN N SEED     Lemma N for P = 7 on N random cyclically reduced words: increments 4 N_long from k1(V) on
  nprime N SEED     Lemma N' for P = 7: ||W_k(V)|| >= sum of bridges when there is no alternating triple (k >= 1)
  ident N SEED      W_k(Phi_S'(eps w)) ~ rho_7 Phi_{top R^k L S'} eps(w) for top = {3, 7/2} (x -> xxxy, y -> xxxxyxxxy)
  theta             theta(rho_7 c7) ~ rho_7(c7)^-1 (iota-pairing) and the necklace of rho_7(c7)
  core WD           the 6 core edges x 8 orderings for both members: lengths and hit test
  spine WD          the 8 spine orbits eps w(g^k p, g), k >= 0, of the {3,7/2}-funnel: Lemma G* certificates
  all WD            everything above with the default sample sizes
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round36_peak_wh import red, cred, inv
from round38_twinf_partners import c0 as C7, c1 as C5

P = 7


def push(st, s):
    if s == 0:
        if st and st[-1] == 0:
            st.pop()
        else:
            st.append(0)
    else:
        if st and st[-1] != 0:
            e = (st[-1] + s) % P
            if e:
                st[-1] = e
            else:
                st.pop()
        else:
            st.append(s)


def mul(*gs):
    st = []
    for g in gs:
        for s in g:
            push(st, s)
    return st


def ginv(g):
    return [0 if s == 0 else P - s for s in reversed(g)]


def gpow(g, n):
    if n < 0:
        g, n = ginv(g), -n
    st = []
    for _ in range(n):
        for s in g:
            push(st, s)
    return st


def rho(w):
    st = []
    for c in w:
        push(st, 1 if c == 'x' else (P - 1 if c == 'X' else 0))
    return st


def evalw(w, A, B):
    m = {'x': A, 'X': ginv(A), 'y': B, 'Y': ginv(B)}
    st = []
    for c in w:
        for s in m[c]:
            push(st, s)
    return st


def cyc(u):
    u = list(u)
    while len(u) >= 2:
        f, l = u[0], u[-1]
        if f == 0 and l == 0:
            u = u[1:-1]
        elif f != 0 and l != 0:
            e = (f + l) % P
            u = ([e] if e else []) + u[1:-1]
        else:
            break
    return u


def tlen(u):
    c = cyc(u)
    return len(c) if len(c) >= 2 else 0


def canon(u):
    c = cyc(u)
    n = len(c)
    return min(tuple(c[i:] + c[:i]) for i in range(n)) if n else ()


TGT = None


def target():
    global TGT
    if TGT is None:
        r = rho(C7) if P == 7 else rho(C5)
        TGT = (canon(r), canon(ginv(r)), tlen(r))
    return TGT


def is_hit(u):
    t = target()
    if tlen(u) != t[2]:
        return 0
    k = canon(u)
    return 1 if k == t[0] else (-1 if k == t[1] else 0)


def G_P():
    e = (P - 1) // 2
    return [P - e, 0, e, 0], [e, 0]          # g = a^{(P+1)/2} b a^{(P-1)/2} b, p = a^{(P-1)/2} b


# ----------------------------------------------------------------------------- words and the funnel
EPS = {'x,y': ('x', 'y'), 'X,y': ('X', 'y'), 'x,Y': ('x', 'Y'), 'X,Y': ('X', 'Y'),
       'y,x': ('y', 'x'), 'Y,x': ('Y', 'x'), 'y,X': ('y', 'X'), 'Y,X': ('Y', 'X')}


def subst(w, ix, iy):
    m = {'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}
    return red(''.join(m[c] for c in w))


def phi_path(w, S):
    for c in reversed(S):
        w = subst(w, 'x', 'yx') if c == 'L' else subst(w, 'yx', 'y')
    return cred(w)


def eps_word(w, e):
    ix, iy = EPS[e]
    return cred(subst(w, ix, iy))


def members(WD):
    out = {}
    for tag in ('m344', 'm504'):
        out[tag] = open(os.path.join(WD, tag + '.txt')).read().strip()
    return out


# ----------------------------------------------------------------------------- Lemma N block structure (P-independent)
def sign_changes(V):
    s = [c.islower() for c in V]
    return sum(1 for i in range(len(V)) if s[i] != s[(i + 1) % len(V)])


def block_seq(V):
    n = len(V)
    sg = [1 if c.islower() else -1 for c in V]
    yy = [1 if c in 'yY' else 0 for c in V]
    if all(s == sg[0] for s in sg):
        return None
    st = next(i for i in range(n) if sg[i] != sg[i - 1])
    sg = sg[st:] + sg[:st]; yy = yy[st:] + yy[:st]
    runs, i = [], 0
    while i < n:
        j = i
        while j + 1 < n and sg[j + 1] == sg[i]:
            j += 1
        runs.append((i, j))
        i = j + 1
    if all(a == b for a, b in runs):
        return 'degenerate'
    seps = [i for (a, b) in runs for i in range(a, b)]
    out = []
    for t in range(len(seps)):
        a = seps[t] + 1
        b = seps[(t + 1) % len(seps)]
        idx, i = [], a % n
        while True:
            idx.append(i)
            if i == b:
                break
            i = (i + 1) % n
        ssum = sum(sg[i] for i in idx)
        bsum = sum(sg[i] * yy[i] for i in idx)
        if ssum == 0:
            out.append(('bnd', bsum))
        else:
            out.append(('long', ssum, ssum * bsum, len(idx) == 1))
    return out


def Wk(V, k):
    g, p = G_P()
    return evalw(V, mul(gpow(g, k), p), mul(gpow(g, k + 1), p))


PAT = []


def cmd_geom():
    out = []
    for PP in (5, 7):
        global P, TGT
        P = PP; TGT = None
        g, p = G_P()
        M = 20
        line = [f'P = {P}: g = {g} p = {p} (0 = b, e = a^e); ||g|| = {tlen(g)}, ||p|| = {tlen(p)}']
        for nm, h in (('p', p), ('p^-1', ginv(p)), ('p^2', mul(p, p))):
            a = [tlen(mul(gpow(g, M), h, gpow(g, s * M), ginv(h))) - 8 * M for s in (1, -1)]
            line.append(f'||g^M {nm} g^(+-M) {nm}^-1|| - 8M = {a}')
        D = []
        for j in range(-3, 4):
            h2 = mul(gpow(g, j), p)
            x = mul(ginv(p), gpow(g, M), p, h2, gpow(g, M), ginv(h2))
            D.append((tlen(x) - 8 * M) // 2)
        line.append(f'dist(p^-1 A, g^j p A), j = -3..3: {D} (formula 2|2j+1|-2: {[2 * abs(2 * j + 1) - 2 for j in range(-3, 4)]})')
        pgp = mul(p, ginv(g), p)
        line.append(f'p g^-1 p = {pgp} (elliptic: {tlen(pgp) == 0}); b g b == g^-1: {mul([0], g, [0]) == ginv(g)}')
        # edge labels at the vertex b<a> (edge h joins h<a> and h<b>; at the vertex c<a>, c ending in b, edge c a^i has label i)
        A = axis_edges(g, 6)
        def labels_at(c, E):
            return sorted({(h[len(c)] if len(h) == len(c) + 1 else 0) for h in E
                           if (h[:len(c)] == c and (len(h) == len(c) or (len(h) == len(c) + 1 and h[-1] != 0)))})
        lines_ = {'A': A, 'pA': [mul(p, h) for h in A], 'p^-1A': [mul(ginv(p), h) for h in A],
                  'pg^-1p A': [mul(pgp, h) for h in A]}
        lab = {nm: labels_at([0], E) for nm, E in lines_.items()}
        line.append(f'labels of the lines at the vertex b<a> (edges b a^i): {lab}')
        c2 = mul([0], [P - (P - 1) // 2], [0])            # the vertex b a^{-e} b <a> (P = 5: b a^3 b <a>)
        lines2 = {'A': A, 'p^-1A': [mul(ginv(p), h) for h in A], 'g^-1pA': [mul(ginv(g), p, h) for h in A],
                  'g^-1p^2A': [mul(ginv(g), p, p, h) for h in A]}
        lab2 = {nm: labels_at(c2, E) for nm, E in lines2.items()}
        line.append(f'labels at the vertex {c2}<a>: {lab2}')
        pat = lambda lab: tuple(len(set(lab[u]) & set(lab[v])) for u in lab for v in lab if u < v)
        line.append(f'incidence pattern (sizes of pairwise label intersections): b<a> {pat(lab)}, second vertex {pat(lab2)}')
        PAT.append((pat(lab), pat(lab2)))
        out += line
    P = 7; TGT = None
    for l in out:
        print('# geom ' + l)
    print(f'# geom: incidence patterns at the two touching vertices identical for P = 5 and P = 7: {PAT[0] == PAT[1]}')


def axis_edges(g, reps):
    """edges of the axis of g (g = a^i b a^j b cyclically reduced): g^t . {1, a^i, a^i b, a^i b a^j}, |t| <= reps"""
    base = [[], g[:1], g[:2], g[:3]]
    E = []
    for t in range(-reps, reps + 1):
        gt = gpow(g, t)
        for h in base:
            E.append(mul(gt, h))
    return E


def rand_word(rnd, maxlen):
    while True:
        L = rnd.randint(2, maxlen)
        V = cred(''.join(rnd.choice('xXyY') for _ in range(L)))
        if len(V) >= 2:
            return V


def cmd_lemmaN(nw, seed):
    rnd = random.Random(seed)
    ok = bad = skip = 0
    for _ in range(nw):
        V = rand_word(rnd, 24)
        bs = block_seq(V)
        if bs is None or bs == 'degenerate':
            skip += 1
            continue
        longs = [b for b in bs if b[0] == 'long']
        k1 = max([1] + [1 - b[2] for b in longs])
        L = [tlen(Wk(V, k)) for k in range(k1, k1 + 4)]
        if all(L[i + 1] - L[i] == 4 * len(longs) for i in range(3)):
            ok += 1
        else:
            bad += 1
            print('LEMMA N MISMATCH', V, L, len(longs))
    print(f'# lemmaN (P = {P}): {ok + bad} words, increments = 4 N_long from k1(V) on in {ok}, mismatches {bad} '
          f'(skipped one-signed / (xY)^m words: {skip})')


def nprime_data(V, k):
    bs = block_seq(V)
    r = len(bs)
    bsum, nint, deg = 0, 0, []
    for blk in bs:
        if blk[0] == 'bnd':
            bsum += 4 * abs(blk[1]) - 2
            deg.append(None)
            continue
        e = k + blk[2]
        if blk[3]:
            nint += 1
        if e >= 1:
            bsum += 4 * e; deg.append(None)
        elif e <= -2:
            bsum += 4 * (-e - 1); deg.append(None)
        else:
            deg.append(e)
    triple = any(deg[i] is not None and deg[(i + 1) % r] is not None and deg[(i + 2) % r] is not None
                 and deg[i] == deg[(i + 2) % r] != deg[(i + 1) % r] for i in range(r)) if r >= 3 else False
    altpair = any(deg[i] is not None and deg[(i + 1) % r] is not None and deg[i] != deg[(i + 1) % r]
                  for i in range(r)) if r >= 2 else False
    return bsum, nint, sum(d is not None for d in deg), triple, altpair


def cmd_nprime(nw, seed):
    rnd = random.Random(seed)
    tot = viol = withdeg = trip = trip_viol = altp = 0
    for _ in range(nw):
        runs = rnd.randint(4, 24)
        runs += runs % 2
        V = ''
        for t in range(runs):
            l = rnd.choices([1, 2, 3, 4], [0.5, 0.3, 0.12, 0.08])[0]
            for _ in range(l):
                if t % 2 == 0:
                    V += 'x' if rnd.random() < 0.75 else 'y'
                else:
                    V += 'Y' if rnd.random() < 0.75 else 'X'
        V = cred(V)
        if len(V) < 2 or len(set(c.islower() for c in V)) < 2:
            continue
        bs = block_seq(V)
        if bs is None or bs == 'degenerate':
            continue
        longs = [b for b in bs if b[0] == 'long']
        k1 = max([1] + [1 - b[2] for b in longs])
        for k in range(1, k1 + 2):
            bsum, nint, ndeg, triple, altpair = nprime_data(V, k)
            L = tlen(Wk(V, k))
            tot += 1
            withdeg += ndeg > 0
            if triple:
                trip += 1
                trip_viol += L < bsum
                continue
            altp += altpair
            if L < bsum or L < 4 * nint or L < 4 * (len(V) - 2 * sign_changes(V)) or (L - bsum) % 2:
                viol += 1
                print('NPRIME VIOLATION', V, k, L, bsum)
    print(f"# nprime (P = {P}): {tot} pairs (V, k >= 1), {withdeg} with degenerate blocks; without alternating triple "
          f"{tot - trip} pairs ({altp} with an alternating adjacent pair), {viol} violations of ||W_k|| >= sum of bridges "
          f">= 4 #interior >= 4(|V| - 2s(V)); with an alternating triple {trip} pairs, {trip_viol} below the bridge sum")


def cmd_ident(ncases, seed, WD):
    rnd = random.Random(seed)
    mem = members(WD)
    bad = 0
    for t in range(ncases):
        w = mem['m344'] if t % 2 == 0 else cred(C5)
        e = rnd.choice(list(EPS))
        S = ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 3)))
        k = rnd.randint(0, 3)
        V = phi_path(eps_word(w, e), S)
        full = phi_path(eps_word(w, e), 'R' * k + 'L' + S)
        direct = rho(subst(full, 'xxxy', 'xxxxyxxxy'))
        if canon(direct) != canon(Wk(V, k)):
            bad += 1
            print('IDENT MISMATCH', e, S, k)
    print(f"# ident (P = {P}): {ncases} random (w, eps, S', k), W_k(Phi_S'(eps w)) ~ rho_7 Phi_(top R^k L S') eps(w): "
          f"{bad} mismatches")


def cmd_theta():
    r = rho(C7)
    th = [0 if s == 0 else P - s for s in r]
    print(f'# theta: |c7| = {len(C7)}, ||rho_7 c7|| = {tlen(r)}, necklace {[s for s in cyc(r) if s]}; '
          f'theta(rho_7 c7) ~ rho_7(c7)^-1: {canon(th) == canon(ginv(r))}; rho_7 c7 ~ its inverse: '
          f'{canon(r) == canon(ginv(r))}')


# ----------------------------------------------------------------------------- core cosets (P = 7)
CORE = {'{oo,0}': ('x', 'y'), '{oo,1}': ('x', 'xy'), '{oo,2}': ('x', 'xxy'), '{oo,3}': ('x', 'xxxy'),
        '{0,1}': ('xy', 'y'), '{3,4}': ('xxxy', 'xxxxy')}


def orderings(c1, c2):
    out = []
    for (u, v) in ((c1, c2), (c2, c1)):
        for su in (1, -1):
            for sv in (1, -1):
                out.append((u if su > 0 else inv(u), v if sv > 0 else inv(v)))
    return out


def cmd_core(WD):
    mem = members(WD)
    for tag, w in mem.items():
        mins, hits, n = [], 0, 0
        for nm, (c1, c2) in CORE.items():
            for (X, Y) in orderings(c1, c2):
                v = evalw(w, rho(X), rho(Y))
                n += 1
                h = is_hit(v)
                hits += h != 0
                mins.append((tlen(v), nm, X, Y))
        mins.sort()
        print(f'# core (P = {P}) {tag}: {n} (core edge, ordering) pairs (6 edges x 8), hits {hits}; smallest lengths '
              f'{[m[0] for m in mins[:6]]} (first at {mins[0][1]} x -> {mins[0][2]}, y -> {mins[0][3]})')
        # the three funnel tops for orientation (covered by the boxes and the spines)
        for nm, (c1, c2) in {'{1,2}': ('xy', 'xxy'), '{2,3}': ('xxy', 'xxxy'), '{3,7/2}': ('xxxy', 'xxxxyxxxy')}.items():
            L = [tlen(evalw(w, rho(X), rho(Y))) for (X, Y) in orderings(c1, c2)]
            print(f'#   funnel top {nm}: lengths over the 8 orderings {L}')


# ----------------------------------------------------------------------------- spines of the {3,7/2}-funnel: Lemma G*
def spine_blocks(V):
    """eps w(g^k p, g) = cyclic prod over the x/X letters; returns blocks [(alpha, delta, sep)] in cyclic order:
    before separator j the g-exponent is alpha_j + k delta_j, separator sep_j in {+1 (p), -1 (p^-1)}"""
    n = len(V)
    xs = [i for i, c in enumerate(V) if c in 'xX']
    assert xs, 'no x-letter'
    blocks = []
    for t, i in enumerate(xs):
        j = xs[t - 1]                                       # previous x/X letter (cyclic)
        a = 0
        q = (j + 1) % n
        while q != i:
            a += 1 if V[q] == 'y' else -1
            q = (q + 1) % n
        d = (1 if V[i] == 'x' else 0) - (1 if V[j] == 'X' else 0)
        blocks.append((a, d, 1 if V[i] == 'x' else -1))
    # W_k = prod_t [ g^{a_t + k d_t} p^{sep_t} ] (for an x-letter: g^k p; for X: p^-1 g^-k; the g^-k of an X-letter is
    # carried into the next block, which is what d_t = [x at t] - [X at t-1] records)
    return blocks


def spine_eval(blocks, k):
    g, p = G_P()
    st = []
    for (a, d, s) in blocks:
        for z in gpow(g, a + k * d):
            push(st, z)
        for z in (p if s > 0 else ginv(p)):
            push(st, z)
    return st


def gstar(blocks, sd=1):
    """Lemma G* (round-47-twfam.md 4.1) for W_k = prod_t g^{a_t + k d_t} c_t, direction sd; blocks with d = 0 are merged
    into the connectors. returns (k0, slope, extra) or None"""
    g, p = G_P()
    ell = tlen(g)
    # merge: twisted blocks T with d != 0; connector after twisted block j = p^{s_j} prod (g^{a} p^{s}) over the
    # following untwisted blocks
    tw = [t for t, b in enumerate(blocks) if b[1] != 0]
    if not tw:
        return None
    nb = len(blocks)
    conns = []
    for j, t in enumerate(tw):
        tn = tw[(j + 1) % len(tw)]
        c = list(p if blocks[t][2] > 0 else ginv(p))
        q = (t + 1) % nb
        while q != tn:
            a, d, s = blocks[q]
            c = mul(c, gpow(g, a), p if s > 0 else ginv(p))
            q = (q + 1) % nb
        conns.append(c)
    r = len(tw)
    sig = [sd * (1 if blocks[t][1] > 0 else -1) for t in tw]
    Mj, Tl = [], []
    for j in range(r):
        sl, sr = sig[j], sig[(j + 1) % r]
        found = None
        for M in range(1, len(conns[j]) // ell + 14):
            T = mul(gpow(g, sl * M), conns[j], gpow(g, sr * M))
            gl, gr = gpow(g, sl), gpow(g, sr)
            if len(T) >= 2 * ell and T[:ell] == gl and T[len(T) - ell:] == gr:
                found = (M, len(T))
                break
        if found is None:
            return None
        Mj.append(found[0]); Tl.append(found[1])
    k0 = 0
    for j in range(r):
        t = tw[j]
        need = Mj[j - 1] + Mj[j] - sig[j] * blocks[t][0]
        dd = abs(blocks[t][1])
        k0 = max(k0, -(-need // dd) if need > 0 else 0)
    extra = sum(Tl[j] - 2 * Mj[j] * ell for j in range(r))
    slope = sum(abs(blocks[t][1]) for t in tw) * ell
    return k0, slope, extra, [(blocks[t][0], blocks[t][1]) for t in tw], ell


def cmd_spine(WD):
    mem = members(WD)
    g, p = G_P()
    for tag, w in mem.items():
        for e in EPS:
            V = eps_word(w, e)
            bl = spine_blocks(V)
            # identity check against the direct evaluation of eps w (g^k p, g)
            for k in (0, 1, 2):
                assert canon(spine_eval(bl, k)) == canon(evalw(V, mul(gpow(g, k), p), g)), (tag, e, k)
            res = gstar(bl, 1)
            if res is None:
                print(f'# spine {tag} {e}: NOCERT')
                continue
            k0, slope, extra, tb, ell = res
            lens = [tlen(spine_eval(bl, k)) for k in range(0, k0 + 2)]
            hits = [k for k in range(0, k0 + 2) if is_hit(spine_eval(bl, k))]
            f = lambda k: sum(abs(a + k * d) for (a, d) in tb) * ell + extra
            okf = all(lens[k] == f(k) for k in range(k0, k0 + 2))
            print(f'# spine (P = {P}) {tag} eps={e}: twisted blocks {len(tb)}, k0 = {k0}, slope {slope}, lengths k=0..{k0 + 1}: '
                  f'min {min(lens)} (k=0: {lens[0]}), formula exact at k0, k0+1: {okf}, formula >= {f(k0)} for k >= k0; hits {hits}')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'geom':
        cmd_geom()
    elif cmd == 'lemmaN':
        cmd_lemmaN(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'nprime':
        cmd_nprime(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'ident':
        cmd_ident(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif cmd == 'theta':
        cmd_theta()
    elif cmd == 'core':
        cmd_core(sys.argv[2])
    elif cmd == 'spine':
        cmd_spine(sys.argv[2])
    elif cmd == 'all':
        WD = sys.argv[2]
        cmd_theta(); cmd_geom(); cmd_lemmaN(400, 1); cmd_nprime(6000, 2); cmd_ident(30, 3, WD); cmd_core(WD); cmd_spine(WD)
