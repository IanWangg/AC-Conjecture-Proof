#!/usr/bin/env python3
"""Round 46 twfam: Lemma N (exact affinity of the twist families at the inversion point 5/2).

Setting.  g = a^3 b a^2 b (= rho2(y), slope 5/2, inverted by b), p = a^2 b (= rho2(x)).  For a cyclically reduced
word V over x, X, y, Y put
        W_k(V) = V(g^k p, g^(k+1) p).
For the edge e = top{2,5/2} . R^k . L . S' of the funnel, rho-bar Phi_e eps(w) = W_k(Phi_S'(eps w)), where Phi_S' is the
positive Christoffel automorphism of the path S' (L = (x, yx), R = (yx, y)).  [checked below against a direct
evaluation and against the Round 45 data results/round45_twfam_twist52.txt]

Block structure of W_k(V) (proved in research/round-46-twfam.md, section 4).  A positive letter z gives g^(k+[z=y]) p,
a negative letter gives p^-1 g^-(k+[z=Y]).  The p-letters survive exactly between two letters of the same sign
("separators"), so W_k(V) is cyclically  prod_j  g^(e_j(k)) s_j  with s_j in {p, p^-1}.  A merged block e_j collects
the last letter of a sign-run, the following one-letter runs (a "chain" of c letters) and the first letter of the next
run of length >= 2, or a single interior letter of a run.  It is LONG if it has an odd number of letters
(e_j = sigma_j (k + beta_j), sigma_j = +-1), BOUNDED otherwise (e_j = beta_j constant, beta_j != 0 for reduced V).

Lemma N (proved): for every k >= k1(V) := max(1, max_long (1 - beta_j)),
        ||W_k(V)|| = 4 * sum_long (k + beta_j) + C(V),
so ||W_(k+1)|| - ||W_k|| = 4 N_long(V) >= 0 (N_long = number of long blocks).  This script checks the prediction.

usage:
  python3 round46_twfam_near52.py random NWORDS MAXLEN SEED
  python3 round46_twfam_near52.py funnel TAG DEPTH [KEXTRA]       (TAG in c5, m344, m504; all S' with |S'| <= DEPTH)
  python3 round46_twfam_near52.py r45 [MAXFAM [TAG [STRIDE]]]      (compare with results/round45_twfam_twist52.txt)
  python3 round46_twfam_near52.py ident NCASES                     (W_k(Phi_S'(eps w)) == rho-bar Phi_e eps(w))
  python3 round46_twfam_near52.py geom                             (axis facts of section 4.1, Whitehead length of c5,
                                                                    N_long of the lambda = 0 words of section 4.7)
  python3 round46_twfam_near52.py slices                           (members: conjectured slice bound on Round 45 data)
  python3 round46_twfam_near52.py k1dist TAG DEPTH                 (k1(V) over all S' with |S'| <= DEPTH)
  python3 round46_twfam_near52.py nprime NWORDS SEED               (Lemma N': slices k >= 1 without alternating triples)
"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round46_twfam_gbar import (C5, mul, ginv, gpow, evalw, rho, tlen, conj_eq)
from round36_peak_wh import red, cred, inv

G52 = [3, 0, 2, 0]          # a^3 b a^2 b
P2 = [2, 0]                 # a^2 b
EPS = {'x,y': ('x', 'y'), 'X,y': ('X', 'y'), 'x,Y': ('x', 'Y'), 'X,Y': ('X', 'Y'),
       'y,x': ('y', 'x'), 'Y,x': ('Y', 'x'), 'y,X': ('y', 'X'), 'Y,X': ('Y', 'X')}


def subst(w, ix, iy):
    m = {'x': ix, 'X': inv(ix), 'y': iy, 'Y': inv(iy)}
    return red(''.join(m[c] for c in w))


def phi_path(w, S):
    """Phi_S(w) for a path S over {L, R}; Phi_{S1 S2} = Phi_S1 o Phi_S2"""
    for c in reversed(S):
        w = subst(w, 'x', 'yx') if c == 'L' else subst(w, 'yx', 'y')
    return cred(w)


def eps_word(w, e):
    ix, iy = EPS[e]
    return cred(subst(w, ix, iy))


def Wk(V, k):
    A = mul(gpow(G52, k), P2)
    B = mul(gpow(G52, k + 1), P2)
    return evalw(V, A, B)


def sign_changes(V):
    s = [c.islower() for c in V]
    return sum(1 for i in range(len(V)) if s[i] != s[(i + 1) % len(V)])


def blocks(V):
    """returns dict: nlong, betas (long blocks), bounded (list of beta), k1, runs, maxchain, degenerate flag"""
    n = len(V)
    sg = [1 if c.islower() else -1 for c in V]
    yy = [1 if c in 'yY' else 0 for c in V]
    if all(s == sg[0] for s in sg):
        betas = [yy[i] for i in range(n)]          # sigma e = k + [y]
        return dict(nlong=n, betas=betas, bounded=[], k1=1, runs=1, maxchain=0, degenerate=False)
    # rotate to start at a sign change
    st = next(i for i in range(n) if sg[i] != sg[i - 1])
    sg = sg[st:] + sg[:st]; yy = yy[st:] + yy[:st]
    runs = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and sg[j + 1] == sg[i]:
            j += 1
        runs.append((i, j))
        i = j + 1
    if all(a == b for a, b in runs):
        return dict(nlong=0, betas=[], bounded=[], k1=1, runs=len(runs), maxchain=len(runs), degenerate=True)
    # separators: between consecutive letters inside a run.  merged blocks: letters between consecutive separators.
    seps = [i for (a, b) in runs for i in range(a, b)]      # separator after letter i (i, i+1 same run)
    longs, bnds = [], []
    maxchain = 0
    for t in range(len(seps)):
        a = seps[t] + 1
        b = seps[(t + 1) % len(seps)]                          # block = letters a..b cyclically (inclusive)
        idx = []
        i = a % n
        while True:
            idx.append(i)
            if i == b:
                break
            i = (i + 1) % n
        ssum = sum(sg[i] for i in idx)
        bsum = sum(sg[i] * yy[i] for i in idx)
        maxchain = max(maxchain, len(idx) - 2 if len(idx) >= 2 else 0)
        if ssum == 0:
            bnds.append(bsum)
        else:
            assert abs(ssum) == 1
            longs.append(ssum * bsum)          # sigma e = k + sigma * bsum
    k1 = max([1] + [1 - b for b in longs])
    return dict(nlong=len(longs), betas=longs, bounded=bnds, k1=k1, runs=len(runs), maxchain=maxchain,
                degenerate=False)


def check_V(V, kextra=3, kmax=None):
    """returns (ok, info, lengths)"""
    B = blocks(V)
    if B['degenerate']:
        return True, B, []
    assert all(b != 0 for b in B['bounded']), V
    K = B['k1'] + kextra if kmax is None else kmax
    L = [tlen(Wk(V, k)) for k in range(0, K + 2)]
    ok = True
    for k in range(B['k1'], K + 1):
        if L[k + 1] - L[k] != 4 * B['nlong']:
            ok = False
    # exact formula 4*sum(k+beta)+C : C must be k-independent for k >= k1 (equivalent to the slope test)
    return ok, B, L


def cmd_random(nw, maxlen, seed):
    rnd = random.Random(seed)
    nok = nbad = ndeg = 0
    for _ in range(nw):
        while True:
            L = rnd.randint(2, maxlen)
            w = ''.join(rnd.choice('xXyY') for _ in range(L))
            V = cred(w)
            if len(V) >= 2:
                break
        ok, B, Ls = check_V(V)
        if B['degenerate']:
            ndeg += 1
        elif ok:
            nok += 1
        else:
            nbad += 1
            print('MISMATCH', V, B, Ls)
    print(f'# random: {nok} ok, {nbad} mismatches, {ndeg} degenerate (V = (xY)^m type)')


def member(tag):
    if tag == 'c5':
        return C5
    fn = os.path.join(HERE, '..', 'results', 'round41_twfam_short.txt')
    Lw = {'m344': 344, 'm504': 504}[tag]
    for ln in open(fn):
        ln = ln.strip()
        if ln and not ln.startswith('#') and len(ln.split()[-1]) == Lw:
            return ln.split()[-1]
    raise SystemExit('member not found')


def paths(depth):
    out = ['']
    for d in range(1, depth + 1):
        out += [''.join(t) for t in __import__('itertools').product('LR', repeat=d)]
    return out


def cmd_funnel(tag, depth, kextra):
    w = cred(member(tag))
    tot = bad = 0
    k1max = 0
    worst = None
    for e in EPS:
        ew = eps_word(w, e)
        s0 = sign_changes(ew)
        for S in paths(depth):
            V = phi_path(ew, S)
            ok, B, Ls = check_V(V, kextra)
            tot += 1
            if not ok:
                bad += 1
                print('MISMATCH', e, S, B['k1'], B['nlong'], Ls)
            bound = max(1, 1 + s0 // 2)
            if B['k1'] > bound or sign_changes(V) > s0 or B['nlong'] < len(V) - 2 * sign_changes(V):
                print('BOUND VIOLATION', e, S, B['k1'], bound, sign_changes(V), s0)
                bad += 1
            if B['k1'] > k1max:
                k1max, worst = B['k1'], (e, S, B['runs'], B['maxchain'])
        print(f'# {tag} eps={e} s(eps w)={s0} done')
    print(f'# funnel {tag} depth {depth}: {tot} (eps, S\') pairs, {bad} mismatches/violations; max k1(V) = {k1max} at {worst}')


def cmd_r45(maxfam, only=None, stride=1):
    fn = os.path.join(HERE, '..', 'results', 'round45_twfam_twist52.txt')
    words = {}
    tag = None
    n = bad = seen = 0
    for ln in open(fn):
        if ln.startswith('########'):
            tag = ln.split()[1].split('_')[0]
            continue
        if ln.startswith('#') or 'lengths' not in ln:
            continue
        parts = ln.split()
        S, e = parts[0], parts[1]
        Ls = list(map(int, ln.split('lengths')[1].split()))
        if S == '-' or not S.startswith('L'):
            continue        # spine (S empty) and shifted families (S = R S'') are not of the form W_k(V)
        if only is not None and tag != only:
            continue
        seen += 1
        if (seen - 1) % stride:
            continue
        if n >= maxfam:
            break
        if tag not in words:
            words[tag] = cred(member(tag))
        V = phi_path(eps_word(words[tag], e), S[1:])
        mine = [tlen(Wk(V, k)) for k in range(len(Ls))]
        n += 1
        if mine != Ls:
            bad += 1
            print('R45 MISMATCH', tag, S, e, Ls[:4], mine[:4])
        B = blocks(V)
        if not B['degenerate']:
            for k in range(B['k1'], len(Ls) - 1):
                if Ls[k + 1] - Ls[k] != 4 * B['nlong']:
                    bad += 1
                    print('R45 SLOPE MISMATCH', tag, S, e, B['k1'], B['nlong'], Ls)
                    break
    print(f'# r45: {n} families of the form top.R^k.L.S\' compared with Round 45 data, {bad} mismatches')


def cmd_slices():
    """Members: test the CONJECTURED slice bound ||W_k(V)|| >= 4(|V| - 2 s(V)) for 1 <= k < k1(V) on the Round 45
    lengths (results/round45_twfam_twist52.txt, computed there by independent code; the r45 command re-evaluates a
    sample of them).  Only V = Phi_S'(eps w) is computed here (no group arithmetic).  Also reports slice k = 0."""
    fn = os.path.join(HERE, '..', 'results', 'round45_twfam_twist52.txt')
    words, tag = {}, None
    st = {}
    for ln in open(fn):
        if ln.startswith('########'):
            tag = ln.split()[1].split('_')[0]
            continue
        if ln.startswith('#') or 'lengths' not in ln or tag == 'c5':
            continue
        parts = ln.split()
        S, e = parts[0], parts[1]
        if S == '-' or not S.startswith('L'):
            continue
        Ls = list(map(int, ln.split('lengths')[1].split()))
        if tag not in words:
            words[tag] = cred(member(tag))
        V = phi_path(eps_word(words[tag], e), S[1:])
        B = blocks(V)
        bound = 4 * (len(V) - 2 * sign_changes(V))
        d = st.setdefault(tag, dict(fam=0, pairs=0, viol=0, minlen=10 ** 9, minexcess=10 ** 9, k0min=10 ** 9,
                                    beyond=0, k1min=10 ** 9))
        d['fam'] += 1
        d['k0min'] = min(d['k0min'], Ls[0])
        d['k1min'] = min(d['k1min'], B['k1'])
        for k in range(1, len(Ls)):
            if k >= B['k1']:
                d['beyond'] += 1
                continue
            d['pairs'] += 1
            d['minlen'] = min(d['minlen'], Ls[k])
            d['minexcess'] = min(d['minexcess'], Ls[k] - bound)
            if Ls[k] < bound:
                d['viol'] += 1
                print('SLICE BOUND VIOLATION', tag, S, e, k, Ls[k], bound)
    for tag, d in st.items():
        print(f"# slices {tag}: {d['fam']} families top.R^k.L.S' (Round 45 data); {d['pairs']} pairs (family, k) "
              f"with 1 <= k < k1(V): min length {d['minlen']}, min(length - 4(|V| - 2s(V))) = {d['minexcess']}, "
              f"{d['viol']} violations; {d['beyond']} pairs with k >= k1(V); min k1(V) = {d['k1min']}; "
              f"min length at k = 0: {d['k0min']}")


def cmd_k1dist(tag, depth):
    """k1(V) and the longest chain of V = Phi_S'(eps w) for all S' with |S'| <= depth (no group arithmetic)"""
    w = cred(member(tag))
    for e in EPS:
        ew = eps_word(w, e)
        B0 = blocks(ew)
        k1max, arg, hist = 0, None, {}
        ntrip = nsl = 0
        for S in paths(depth):
            V = phi_path(ew, S)
            B = blocks(V)
            hist[B['k1']] = hist.get(B['k1'], 0) + 1
            if B['k1'] > k1max:
                k1max, arg = B['k1'], S
            for k in range(1, B['k1']):
                nsl += 1
                if nprime_data(V, k)[4]:
                    ntrip += 1
                    print('ALTERNATING TRIPLE', tag, e, S, k)
        print(f"# k1dist {tag} eps={e}: s(eps w)={sign_changes(ew)} k1(eps w)={B0['k1']} N_long(eps w)={B0['nlong']} "
              f"max k1 over |S'|<={depth}: {k1max} at S'={arg!r}; histogram {dict(sorted(hist.items()))}; "
              f"slices 1 <= k < k1(V): {nsl}, with an alternating triple: {ntrip}")


def block_seq(V):
    """cyclic sequence of the blocks of W_k(V) (V cyclically reduced, not one-signed, not (xY)^m):
    list of ('long', sigma, beta, interior?) and ('bnd', beta); consecutive entries share a separator"""
    n = len(V)
    sg = [1 if c.islower() else -1 for c in V]
    yy = [1 if c in 'yY' else 0 for c in V]
    st = next(i for i in range(n) if sg[i] != sg[i - 1])
    sg = sg[st:] + sg[:st]; yy = yy[st:] + yy[:st]
    runs, i = [], 0
    while i < n:
        j = i
        while j + 1 < n and sg[j + 1] == sg[i]:
            j += 1
        runs.append((i, j))
        i = j + 1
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


def nprime_data(V, k):
    """for slice k >= 1: (sum of bridges, number of interior blocks, number of degenerate blocks, longest run of
    consecutive degenerate blocks, alternating triple present?)  [Lemma N': no alternating triple => axis]"""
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
            deg.append(e)                                   # degenerate: k + beta in {0, -1}
    ndeg = sum(1 for d in deg if d is not None)
    longest = 0
    if ndeg == r:
        longest = r
    elif ndeg:
        st = next(i for i in range(r) if deg[i] is None)
        cur = 0
        for t in range(1, r + 1):
            if deg[(st + t) % r] is not None:
                cur += 1; longest = max(longest, cur)
            else:
                cur = 0
    triple = any(deg[i] is not None and deg[(i + 1) % r] is not None and deg[(i + 2) % r] is not None
                 and deg[i] == deg[(i + 2) % r] != deg[(i + 1) % r] for i in range(r)) if r >= 3 else False
    nprime_data.altpair = any(deg[i] is not None and deg[(i + 1) % r] is not None and deg[i] != deg[(i + 1) % r]
                              for i in range(r)) if r >= 2 else False      # coinciding touching vertices
    return bsum, nint, ndeg, longest, triple


def cmd_nprime(nw, seed):
    """Lemma N' check: for k >= 1 and no alternating triple of degenerate blocks, ||W_k(V)|| >= sum of bridges
    (>= 4 * #interior >= 4(|V| - 2 s(V))).  Random words with many short runs (biased to x / Y letters, so that the
    chains xYx.., XyX.. occur), all k in [1, k1(V) + 1]."""
    rnd = random.Random(seed)
    tot = viol = with_deg = with_pair = with_long = trip = trip_viol = altp = 0
    for _ in range(nw):
        runs = rnd.randint(4, 24)
        if runs % 2:
            runs += 1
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
        B = blocks(V)
        if B['degenerate']:
            continue
        for k in range(1, B['k1'] + 2):
            bsum, nint, ndeg, longest, triple = nprime_data(V, k)
            L = tlen(Wk(V, k))
            tot += 1
            with_deg += ndeg > 0
            with_pair += longest >= 2
            with_long += longest >= 3
            if triple:
                trip += 1
                trip_viol += L < bsum
                continue
            altp += nprime_data.altpair
            if L < bsum or L < 4 * nint or L < 4 * (len(V) - 2 * sign_changes(V)) or (L - bsum) % 2:
                viol += 1
                print('NPRIME VIOLATION', V, k, L, bsum, nint, ndeg, longest)
    print(f"# nprime: {tot} pairs (V, k >= 1); with degenerate blocks {with_deg}, with >= 2 consecutive {with_pair}, "
          f"with >= 3 consecutive {with_long}; no alternating triple: {tot - trip} pairs (of which {altp} with an "
          f"alternating adjacent pair, i.e. coinciding touching vertices), {viol} violations of "
          f"||W_k|| >= sum of bridges >= 4 #interior >= 4(|V| - 2s(V)); alternating triple: {trip} pairs, "
          f"{trip_viol} of them with ||W_k|| < sum of bridges")


def cmd_ident(ncases, seed=7):
    """W_k(Phi_S'(eps w)) == rho-bar(Phi_top R^k L Phi_S' (eps w)) up to conjugacy, top{2,5/2} = (xxy, xxxyxxy)"""
    rnd = random.Random(seed)
    w = cred(C5)
    bad = 0
    for _ in range(ncases):
        e = rnd.choice(list(EPS))
        S = ''.join(rnd.choice('LR') for _ in range(rnd.randint(0, 4)))
        k = rnd.randint(0, 4)
        V = phi_path(eps_word(w, e), S)
        full = phi_path(eps_word(w, e), 'R' * k + 'L' + S)
        direct = rho(subst(full, 'xxy', 'xxxyxxy'))
        if not conj_eq(direct, Wk(V, k)):
            bad += 1
            print('IDENT MISMATCH', e, S, k)
    print(f'# ident: {ncases} random (eps, S\', k), {bad} mismatches')


def cmd_geom():
    from round46_twfam_gbar import ginv as gi
    M = 20
    g, p = G52, P2
    print('# ||g|| =', tlen(g), ' ||p|| =', tlen(p))
    for nm, h in (('p', p), ('p^-1', gi(p)), ('p^2', mul(p, p))):
        a = [tlen(mul(gpow(g, M), h, gpow(g, s * M), gi(h))) - 8 * M for s in (1, -1)]
        print(f'# ||g^M {nm} g^(+-M) {nm}^-1|| - 8M = {a}   (min = -2 * overlap of A and {nm}.A)')
    D = []
    for j in range(-3, 4):
        h2 = mul(gpow(g, j), p)
        x = mul(gi(p), gpow(g, M), p, h2, gpow(g, M), gi(h2))
        D.append((tlen(x) - 8 * M) // 2)
    print('# dist(p^-1 A, g^j p A), j = -3..3:', D, ' formula 2|2j+1|-2:', [2 * abs(2 * j + 1) - 2 for j in range(-3, 4)])
    print('# p g^-1 p =', mul(p, gi(g), p), '(syllables: 0 = b, e = a^e)')
    # Whitehead reduction of c5
    auts = []
    for a in ('y', 'Y'):
        auts += [('x' + a, 'y'), (a + 'x', 'y'), (inv(a) + 'x' + a, 'y')]
    for a in ('x', 'X'):
        auts += [('x', 'y' + a), ('x', a + 'y'), ('x', inv(a) + 'y' + a)]
    w = cred(C5)
    chain = [len(w)]
    while True:
        best = min((cred(subst(w, *f)) for f in auts), key=len)
        if len(best) >= len(w):
            break
        w = best
        chain.append(len(w))
    print('# greedy Whitehead reduction of c5:', chain, 'minimal word', w)
    for e, S in (('X,y', 'L'), ('x,Y', 'L'), ('Y,x', 'R'), ('y,X', 'R')):
        V = phi_path(eps_word(cred(C5), e), S)
        B = blocks(V)
        print(f'# lambda = 0 word: eps={e} S\'={S}: |V|={len(V)} N_long={B["nlong"]} k1={B["k1"]} '
              f'lengths k=0..4: {[tlen(Wk(V, k)) for k in range(5)]}')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'random':
        cmd_random(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == 'funnel':
        cmd_funnel(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 2)
    elif cmd == 'r45':
        cmd_r45(int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9, sys.argv[3] if len(sys.argv) > 3 else None,
                int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    elif cmd == 'ident':
        cmd_ident(int(sys.argv[2]))
    elif cmd == 'geom':
        cmd_geom()
    elif cmd == 'slices':
        cmd_slices()
    elif cmd == 'k1dist':
        cmd_k1dist(sys.argv[2], int(sys.argv[3]))
    elif cmd == 'nprime':
        cmd_nprime(int(sys.argv[2]), int(sys.argv[3]))
