#!/usr/bin/env python3
"""Round 51 en §1 (research/round-51-en.md): insertion slots of the exact f1 slice S(n) and the symbolic skeleton ascent.

Independent re-implementation (does not import the Round 49/50 scripts) of the reduction of phi(V) in Q = Z/5 * Z/2 with the
frame x -> a^3 b a^2 b a^3 b, y -> b a^2 (syllables 1..4 = a^1..a^4, 5 = b), of clean rotations (Round 49 Lemma 1.1) and of
uncrossed period boundaries (Round 49 Lemma 2.2, with the conventions of round49_en_f1checks.py ascent / round50_en_insert.py:
interior boundaries 1..m-1 of the clean rotation, stack height 0 < k < |N|, no later letter removes or modifies a stack entry
below k, T-position at a period boundary of the P+ stretch with syllables b | a^3, resp. of the P- stretch with a^2 | b).

For every word W of S(n) (slice-file form: p - q = -1) and EVERY clean rotation W' it records
  * the uncrossed P+ period boundaries and the x-runs of W adjacent to them (the P+ "slots" of W'), likewise P- / X-runs;
  * the literal pattern of every maximal x^{+-1}-run (run-locality, Lemma 1.2 of the report): number of non-literal letters at
    the left end and at the right end of the run, and whether the literal letters form one block.
It checks hypothesis H'(n) of the report (Proposition 1.4):
  (a) every uncrossed P+ (P-) period boundary of every clean rotation is adjacent to an x-run (X-run) of length >= 3;
  (b) all clean rotations of W have the same slot sets, both non-empty;
  (c) the slot sets depend only on the skeleton (rotation class of the run sequence of the oriented word, runs x^{+-1} of
      length >= 3 replaced by their letter).
With a second slice S(n+1) it also checks that the slot insertions of S(n) give exactly S(n+1) and that the profile sets satisfy
P(n+1) = U_{i in I+, j in I-} (P(n) + e_i + e_j); and it prints the chain decomposition used by Theorem 1.11 of the report.
usage: round51_en_slots.py n SLICE_n [SLICE_n+1]"""
import sys, time
from collections import Counter, defaultdict

IMGS = {'x': (3, 5, 2, 5, 3, 5), 'X': (5, 2, 5, 3, 5, 2), 'y': (5, 2), 'Y': (3, 5)}
INV = {'x': 'X', 'X': 'x', 'y': 'Y', 'Y': 'y'}


def key_T(n):
    Pp, Pm = [3, 5, 2, 5, 3, 5], [5, 2, 5, 3, 5, 2]
    J1, J2 = [3, 5, 4, 5, 3, 5, 2], [5, 2, 5, 3, 5, 4, 5, 3, 5]
    return Pp * (n - 2) + J1 + Pm * (n - 3) + J2


def direct_key(n):
    """cyclic normal form of phi(R_n) by direct reduction (checks key_T)"""
    st = []
    for c in 'x' * n + 'y' + 'X' * (n - 1) + 'y':
        for s in IMGS[c]:
            if st and ((st[-1] == 5) == (s == 5)):
                if s == 5: st.pop()
                else:
                    e = (st[-1] + s) % 5; st.pop()
                    if e: st.append(e)
            else: st.append(s)
    while len(st) >= 2 and ((st[0] == 5) == (st[-1] == 5)):
        if st[0] == 5: st = st[1:-1]
        else:
            e = (st[0] + st[-1]) % 5; st = st[1:-1]
            if e: st = [e] + st
    return st


def reduce_track(V):
    """stack reduction of phi(V) letter by letter.  Returns (final stack, heights h[0..m], low[j] = lowest stack index removed
    or modified while letter j is processed, lit[j] = True iff no syllable of letter j is ever merged or cancelled)."""
    st, org = [], []           # value, creating letter (-1 once merged)
    h = [0]; low = []; nonlit = [False] * len(V)
    for j, c in enumerate(V):
        lo = len(st)
        for s in IMGS[c]:
            if st and ((st[-1] == 5) == (s == 5)):
                lo = min(lo, len(st) - 1)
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
        low.append(lo); h.append(len(st))
    return st, h, low, [not b for b in nonlit]


def runs_of(W):
    """maximal runs of the cyclic word W: list of (start, letter, length) and the run index of every position"""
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


def skeleton(W, rs, slots=None):
    """rotation-only skeleton of the oriented word: canonical token tuple and the list of canonical identifications (offsets).
    With slots = None: runs x^{+-1} of length >= 3 become tokens (Round 48's skeleton, threshold 3, without inversion);
    otherwise the runs in `slots` become tokens (the slot skeleton of the report)."""
    toks = [((c, 0) if ((slots is None and c in 'xX' and e >= 3) or (slots is not None and j in slots)) else (c, e))
            for j, (_, c, e) in enumerate(rs)]
    R = len(toks); best = None; offs = []
    for o in range(R):
        t = tuple(toks[o:] + toks[:o])
        if best is None or t < best: best, offs = t, [o]
        elif t == best: offs.append(o)
    return best, offs


def analyse(n, words):
    T = key_T(n); LT = len(T)
    assert any(direct_key(n)[r:] + direct_key(n)[:r] == T for r in range(LT)), 'key mismatch'
    rot, mid = {}, {}
    for p in range(LT):
        R = tuple(T[p:] + T[:p]); rot.setdefault(R, p)
        if R[0] != 5: mid.setdefault(R[1:], p)
    xpos = set(6 * k for k in range(n - 2)) | {6 * (n - 2)}
    base = 6 * (n - 2) + 7
    Xpos = set(base + 6 * k for k in range(n - 3)) | {base + 6 * (n - 3)}
    stats = Counter(); viol = []; info = {}
    reach = Counter(); maxreach = 0; blockfail = 0; longnolit = 0
    for W in words:
        m = len(W); rs, rid = runs_of(W)
        slotsets = set(); nclean = 0; nv0 = len(viol)
        for r in range(m):
            V = W[r:] + W[:r]
            st, h, low, lit = reduce_track(V)
            syl = tuple(st)
            if syl in rot: p = rot[syl]
            elif (len(syl) == LT + 1 and syl[0] != 5 and syl[-1] != 5 and syl[1:-1] in mid
                  and (syl[0] + syl[-1]) % 5 == T[mid[syl[1:-1]]]): p = mid[syl[1:-1]]
            else: continue
            nclean += 1
            suf = [10 ** 9] * (m + 1)
            for j in range(m - 1, -1, -1): suf[j] = min(suf[j + 1], low[j])
            sp, sm = set(), set()
            for i in range(1, m):
                k = h[i]
                if suf[i] < k or k == 0 or k >= len(st): continue
                t = (p + k) % LT
                q = (r + i) % m          # boundary between W[q-1] and W[q] (cyclic)
                for (pos, sylb, sylf, letter, S) in ((xpos, 5, 3, 'x', sp), (Xpos, 2, 5, 'X', sm)):
                    if t in pos and st[k - 1] == sylb and st[k] == sylf:
                        adj = set(rid[a] for a in ((q - 1) % m, q) if W[a] == letter)
                        if not adj: viol.append(('no adjacent run', W, r, i, letter)); continue
                        for a in adj: stats[('slot run length', min(rs[a][2], 3))] += 1
                        # is the boundary adjacent to a literal letter of the stretch type?
                        if not ((V[i - 1] == letter and lit[i - 1]) or (V[i] == letter and lit[i])):
                            stats['uncrossed period boundary not adjacent to a literal stretch letter'] += 1
                        S.update(adj)
            slotsets.add((frozenset(sp), frozenset(sm)))
            # run-locality statistics on this clean rotation: literal pattern of every x^{+-1} run (runs not cut by the rotation)
            for (s0, c, e) in rs:
                if c not in 'xX': continue
                pos = [((s0 + t) - r) % m for t in range(e)]     # positions in V
                if any(pos[t + 1] != pos[t] + 1 for t in range(e - 1)): continue   # run cut by the rotation
                pat = [lit[a] for a in pos]
                if not any(pat):
                    if e >= 15: longnolit += 1
                    continue
                a0 = pat.index(True); a1 = e - 1 - pat[::-1].index(True)
                if not all(pat[a0:a1 + 1]): blockfail += 1
                reach[(a0, e - 1 - a1)] += 1
                maxreach = max(maxreach, a0 + (e - 1 - a1))
        if nclean == 0: viol.append(('no clean rotation', W)); continue
        if len(viol) > nv0: continue
        stats['clean rotations'] += nclean
        if len(slotsets) != 1: viol.append(('slot sets differ between clean rotations', W, len(slotsets))); continue
        sp, sm = next(iter(slotsets))
        if not sp or not sm: viol.append(('empty slot set', W)); continue
        sk, offs = skeleton(W, rs, sp | sm)
        R = len(rs)
        longidx = [j for j in range(R) if sk[j][1] == 0]
        reps = []
        for o in offs:            # canonical index j <-> run (j + o) % R
            prof = tuple(rs[(j + o) % R][2] for j in longidx)
            Ip = tuple(sorted(longidx.index(j) for j in range(R) if (j + o) % R in sp))
            Im = tuple(sorted(longidx.index(j) for j in range(R) if (j + o) % R in sm))
            reps.append((Ip, Im, prof))
        info[W] = (sk, reps)
    return stats, viol, info, reach, maxreach, blockfail, longnolit


def canon_pq(w):
    ORD = {'x': 0, 'X': 1, 'y': 2, 'Y': 3}
    pq = sum({'x': 1, 'X': -1}.get(c, 0) for c in w) - sum({'y': 1, 'Y': -1}.get(c, 0) for c in w)
    if pq != -1: w = ''.join(INV[c] for c in reversed(w))
    return min((w[i:] + w[:i] for i in range(len(w))), key=lambda v: [ORD[c] for c in v])


def build(sk, prof):
    it = iter(prof)
    return ''.join(c * (next(it) if e == 0 else e) for c, e in sk)


def main():
    n = int(sys.argv[1]); A = [l.split()[0] for l in open(sys.argv[2]) if l.strip()]
    t0 = time.time()
    stats, viol, info, reach, maxreach, blockfail, longnolit = analyse(n, A)
    print(f'n={n}: |S(n)| = {len(A)}; clean rotations {stats["clean rotations"]}; violations of H\'(n) (a), (b): {len(viol)}  [{time.time() - t0:.0f} s]')
    print('  stats:', sorted((str(k), v) for k, v in stats.items()))
    for v in viol[:8]: print('  VIOLATION', v)
    print(f'  run-locality: x^(+-1)-runs in clean rotations (not cut by the rotation): {sum(reach.values())}; literal letters '
          f'not one block: {blockfail}; runs of length >= 15 without a literal letter: {longnolit}; max (non-literal at left + '
          f'non-literal at right) over runs with a literal letter: {maxreach}')
    print('  (left, right) non-literal counts:', ' '.join(f'{a}:{b}' for a, b in sorted(reach.items())))
    # (c) slot sets per skeleton
    per = defaultdict(lambda: defaultdict(set)); sym = 0
    for W, (sk, reps) in info.items():
        if len(reps) > 1: sym += 1
        for Ip, Im, prof in reps: per[sk][(Ip, Im)].add(prof)
    multi = [sk for sk in per if len(per[sk]) > 1]
    print(f'  skeletons (rotation only, oriented): {len(per)}; words with a symmetric skeleton: {sym}; skeletons with more than one '
          f'slot-set pair (c fails): {len(multi)}')
    kinds = Counter((len(next(iter(per[sk]))[0]), len(next(iter(per[sk]))[1])) for sk in per if sk not in multi)
    print('  (|I+|, |I-|) per skeleton:', sorted(kinds.items()))
    # chain decomposition along d = e - e' for |I+| |I-| = 2
    chains = Counter(); growth = 0
    for sk in per:
        if sk in multi: continue
        (Ip, Im), P = next(iter(per[sk].items()))
        nl = sum(1 for c, e in sk if e == 0)
        vecs = [tuple(int(t == i) + int(t == j) for t in range(nl)) for i in Ip for j in Im]
        if len(vecs) == 1: chains[('fixed', 1)] += 1; continue
        if len(vecs) > 2: chains[('more than two vectors', len(vecs))] += 1; continue
        d = tuple(a - b for a, b in zip(vecs[0], vecs[1]))
        Ps = set(P); nch = 0
        for p in Ps:
            prev = tuple(a - b for a, b in zip(p, d))
            if prev not in Ps: nch += 1
        chains[('two vectors', nch)] += 1; growth += nch
    print('  chain structure:', sorted(chains.items()), f'; predicted growth per unit n: {growth}')
    if len(sys.argv) > 3:
        B = set(l.split()[0] for l in open(sys.argv[3]) if l.strip())
        out = set(); bad = 0
        for W, (sk, reps) in info.items():
            Ip, Im, prof = reps[0]
            for i in Ip:
                for j in Im:
                    p2 = list(prof); p2[i] += 1; p2[j] += 1
                    out.add(canon_pq(build(sk, p2)))
        print(f'  slot insertion S({n}) -> {len(out)} words; S({n + 1}) has {len(B)}; equal: {out == B}; '
              f'missing {len(B - out)}, extra {len(out - B)}')
        # profile recursion P(n+1) = U (P(n) + e_i + e_j) per skeleton
        Bi = defaultdict(set)
        for w in B:
            rs, _ = runs_of(w); sk, offs = skeleton(w, rs)
            Bi[sk].add(w)
        okc = all(len(Bi[sk]) == len({canon_pq(build(sk, tuple(p[t] + (t == i) + (t == j) for t in range(len(p)))))
                                      for (Ip, Im), P in per[sk].items() for p in P for i in Ip for j in Im}) for sk in per)
        print(f'  per-skeleton counts at n+1 agree with the slot recursion: {okc}; skeletons at n+1: {len(Bi)} (new: {len(set(Bi) - set(per))})')
    print(f'  wall {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
