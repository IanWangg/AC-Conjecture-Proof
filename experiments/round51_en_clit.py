#!/usr/bin/env python3
"""Round 51 en §1.5-1.6 (research/round-51-en.md): cyclically literal letters, literal blocks, configurations and the pumping
map of the exact f1 slice S(n).

A letter occurrence of the cyclic word V is called *c-literal* here if, taken in the third of five copies, it is literal (no
syllable of it is ever merged or cancelled) in the left-to-right stack reduction of phi(V^5).  Report §1.5 (Lemma 1.8): for V in
S(n) this is the *forward* tree notion -- the syllables of the occurrence lie on the axis of phi(V) and the boundary edge after
it is never crossed again later in the bi-infinite path -- which is exactly the hypothesis of the pumping lemma (Lemma 1.9).
(It is NOT the two-sided notion "both boundary edges crossed exactly once": round51_en_bidir.py shows the left-to-right and
right-to-left flags differ on 3480 of the 4904 words of S(9), e.g. in x y x the second x is left-to-right literal only.)

For every word V of S(n) it computes the c-literal letters, the c-literal x-blocks and X-blocks (maximal runs of consecutive
c-literal x, resp. X), checks
  E(n): V has a c-literal x and a c-literal X (and one of each whose deletion leaves a cyclically reduced word),
and the *configuration* of V (V with the lengths of the runs that contain c-literal blocks erased; Lemma 1.10: pumping a c-literal
letter keeps the configuration).  Pump(V) = {V with one x-block and one X-block lengthened by one}.  With S(n+1) given it checks
Pump(S(n)) = S(n+1) and the per-configuration profile recursion, and prints the chain decomposition (Theorem 1.12).
usage: round51_en_clit.py n SLICE_n [SLICE_n+1]"""
import sys, time
from collections import Counter, defaultdict

IMGS = {'x': (3, 5, 2, 5, 3, 5), 'X': (5, 2, 5, 3, 5, 2), 'y': (5, 2), 'Y': (3, 5)}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}
LW = {'x': 9, 'X': 9, 'y': 3, 'Y': 3}


def wt(s): return 1 if s == 5 else min(s, 5 - s)


def literal_flags(V):
    """left-to-right stack reduction of phi(V); lit[j] = no syllable of letter j is ever merged or cancelled"""
    st, org = [], []
    nonlit = [False] * len(V)
    for j, c in enumerate(V):
        for s in IMGS[c]:
            if st and ((st[-1] == 5) == (s == 5)):
                nonlit[j] = True
                o = org[-1]
                if o >= 0: nonlit[o] = True
                if s == 5:
                    st.pop(); org.pop()
                else:
                    e = (st[-1] + s) % 5; st.pop(); org.pop()
                    if e: st.append(e); org.append(-1)
            else:
                st.append(s); org.append(j)
    return [not b for b in nonlit], st


def cyc_weight(st):
    """weight of the cyclic reduction of a reduced syllable word"""
    st = list(st)
    while len(st) >= 2 and ((st[0] == 5) == (st[-1] == 5)):
        if st[0] == 5: st = st[1:-1]
        else:
            e = (st[0] + st[-1]) % 5; st = st[1:-1]
            if e: st = [e] + st
    return sum(wt(s) for s in st)


def clit(V):
    m = len(V)
    lit, st = literal_flags(V * 5)
    return [lit[2 * m + j] for j in range(m)]


def runs_of(W):
    m = len(W)
    if len(set(W)) == 1: return [(0, W[0], m)], [0] * m
    k = 0
    while W[k] == W[k - 1]: k += 1
    out = []; rid = [0] * m; i = 0
    while i < m:
        c = W[(k + i) % m]; j = i
        while j < m and W[(k + j) % m] == c: rid[(k + j) % m] = len(out); j += 1
        out.append(((k + i) % m, c, j - i)); i = j
    return out, rid


def canon_pq(w):
    ORD = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}
    pq = sum({'x': 1, 'X': -1}.get(c, 0) for c in w) - sum({'y': 1, 'Y': -1}.get(c, 0) for c in w)
    if pq != -1: w = ''.join(INV[c] for c in reversed(w))
    return min((w[i:] + w[:i] for i in range(len(w))), key=lambda v: [ORD[c] for c in v])


def cycred(w):
    st = []
    for c in w:
        if st and st[-1] == INV[c]: st.pop()
        else: st.append(c)
    i, j = 0, len(st) - 1
    while i < j and st[i] == INV[st[j]]: i += 1; j -= 1
    return ''.join(st[i:j + 1])


def analyse(V, n):
    m = len(V); cl = clit(V); rs, rid = runs_of(V)
    # c-literal letters must be x or X (their images are stretch periods); y-letters are never c-literal? record
    blocks = defaultdict(list)
    for j in range(m):
        if cl[j]: blocks[rid[j]].append(j)
    xr = sorted(r for r in blocks if rs[r][1] == 'x'); Xr = sorted(r for r in blocks if rs[r][1] == 'X')
    other = sorted(r for r in blocks if rs[r][1] in 'yY')
    # a run with c-literal letters: are they one contiguous block (Lemma 1.2 cyclic form)?
    contiguous = all(len(blocks[r]) == 1 or True for r in blocks)
    # good deletions: delete one c-literal x and one c-literal X; result must be cyclically reduced of length m - 2
    gx = any(len(cycred(V[:j] + V[j + 1:])) == m - 1 for r in xr for j in blocks[r])
    gX = any(len(cycred(V[:j] + V[j + 1:])) == m - 1 for r in Xr for j in blocks[r])
    # configuration: runs containing c-literal letters become tokens
    toks = [((c, 0) if r in blocks and c in 'xX' else (c, e)) for r, (_, c, e) in enumerate(rs)]
    R = len(toks); best = None; offs = []
    for o in range(R):
        t = tuple(toks[o:] + toks[:o])
        if best is None or t < best: best, offs = t, [o]
        elif t == best: offs.append(o)
    reps = []
    for o in offs:
        tokidx = [j for j in range(R) if best[j][1] == 0]
        prof = tuple(rs[(j + o) % R][2] for j in tokidx)
        reps.append(prof)
    nlit = Counter(rs[r][1] for r in blocks for _ in blocks[r])
    return dict(cl=cl, xr=xr, Xr=Xr, other=other, gx=gx, gX=gX, conf=best, profs=reps, nlit=nlit, rs=rs, blocks=blocks)


def build(conf, prof):
    it = iter(prof)
    return ''.join(c * (next(it) if e == 0 else e) for c, e in conf)


def main():
    n = int(sys.argv[1]); A = [l.split()[0] for l in open(sys.argv[2]) if l.strip()]
    t0 = time.time()
    st = Counter(); per = defaultdict(set); confinfo = {}; pump = set(); bad = []
    nblocks = Counter(); sym = 0
    for V in A:
        a = analyse(V, n)
        st['E(n) holds (c-literal x and X with good deletion)'] += bool(a['gx'] and a['gX'])
        if not (a['gx'] and a['gX']): bad.append(V)
        if a['other']: st['words with a c-literal y-letter'] += 1
        nblocks[(len(a['xr']), len(a['Xr']))] += 1
        if len(a['profs']) > 1: sym += 1
        conf = a['conf']
        toks = [j for j in range(len(conf)) if conf[j][1] == 0]
        xi = [i for i, j in enumerate(toks) if conf[j][0] == 'x']; Xi = [i for i, j in enumerate(toks) if conf[j][0] == 'X']
        confinfo[conf] = (tuple(xi), tuple(Xi))
        for p in a['profs']: per[conf].add(p)
        p = a['profs'][0]
        for i in xi:
            for j in Xi:
                q = list(p); q[i] += 1; q[j] += 1
                pump.add(canon_pq(build(conf, q)))
    print(f'n={n}: |S(n)| = {len(A)}; {dict(st)}; words violating E(n): {len(bad)}; words with symmetric configuration: {sym}  [{time.time() - t0:.0f} s]')
    for V in bad[:5]: print('   E(n) fails:', V)
    print('  (number of runs with c-literal x, with c-literal X) per word:', sorted(nblocks.items()))
    kinds = Counter((len(confinfo[c][0]), len(confinfo[c][1])) for c in per)
    print(f'  configurations: {len(per)}; (x-token runs, X-token runs) per configuration: {sorted(kinds.items())}')
    chains = Counter(); growth = 0
    for c, P in per.items():
        xi, Xi = confinfo[c]; nl = len(xi) + len(Xi)
        vecs = [tuple(int(t == i) + int(t == j) for t in range(nl)) for i in xi for j in Xi]
        if len(vecs) == 1: chains['one direction'] += 1; continue
        if len(vecs) != 2: chains[f'{len(vecs)} directions'] += 1; continue
        d = tuple(a - b for a, b in zip(vecs[0], vecs[1]))
        nch = sum(1 for p in P if tuple(a - b for a, b in zip(p, d)) not in P)
        chains[f'two directions, {nch} chain(s)'] += 1; growth += nch
    print(f'  profile sets: {sorted(chains.items())}; growth per unit n predicted by the sumset formula: {growth}')
    if len(sys.argv) > 3:
        B = set(l.split()[0] for l in open(sys.argv[3]) if l.strip())
        print(f'  Pump(S({n})) has {len(pump)} words; S({n + 1}) has {len(B)}; equal: {pump == B}; S(n+1) - Pump: {len(B - pump)}, '
              f'Pump - S(n+1): {len(pump - B)}')
        for w in sorted(B - pump, key=len)[:3]: print('   not a pump:', w)
        # configurations at n+1 equal those at n?
        per2 = set()
        for V in B:
            per2.add(analyse(V, n + 1)['conf'])
        print(f'  configurations at n+1: {len(per2)}; same set as at n: {per2 == set(per)}')
    print(f'  wall {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
