#!/usr/bin/env python3
"""Round 49 (track thick): Lemma D test on diagrams (independent Python; written for this round).

Input: the --wavelist output of round48_thick_g3w --wavefree (lines "triple<TAB>witness<TAB>verdict<TAB>dual reading",
the dual reading being the alpha-curves read in the beta-discs).  For every diagram the script builds the beta-side
Whitehead graph G (vertices = the six holes of the beta-cut sphere = letters x X y Y z Z of the dual reading, one edge
per cyclic corner, so deg(a) = number of occurrences of a^{+-1} = |r_a|) and lists the Whitehead automorphisms (A, a)
with cut S = inv(A u {a}) (S contains a^-1, not a) and delta = cut(S) - deg(a) < 0.  Such a cut is a BOND if both S
and its complement induce connected subgraphs; then (planar duality) a simple closed curve in the beta-cut sphere
crosses exactly the cut edges, separates a from a^-1, and Lemma D (research/round-49-thick.md section 3) replaces
beta_a by it: a <= 2-conjugate step lowering the total length by -delta.  Output per diagram: verdict, dual length,
best bond delta (0 if none), best delta overall; and a summary table.
Usage: python3 -I -B round49_thick_dualcheck.py WAVELIST.tsv [CLASSIFY.txt]  (classes printed if given)
       python3 -I -B round49_thick_dualcheck.py --byorbit WAVELIST.tsv WAVEFREE_STDOUT.txt
         groups the --wavelist lines by orbit, using the per-orbit "embeddings N" counts of the --wavefree output
         (same order), and prints per orbit: name, key, embeddings, wave-free diagrams, wave-free diagrams with a
         bond reduction (BOND), without any reduction (DUALMIN), with only non-bond reductions (NONBOND).
       python3 -I -B round49_thick_dualcheck.py --path w1,w2,w3
         greedy dual Whitehead reduction: at each step the length-reducing automorphism (A, a) with the
         largest decrease (ties: smaller A), its delta from the cut formula (asserted equal to the actual
         change), whether its cut is a bond (Lemma D applies) and the cut vertices of the new Whitehead graph.
"""
import sys

INV = {c: c.swapcase() for c in 'xyzXYZ'}
LET = 'xXyYzZ'


def graph(ws):
    E = {}
    deg = {v: 0 for v in LET}
    for w in ws:
        n = len(w)
        for i in range(n):
            a, b = INV[w[i]], w[(i + 1) % n]
            if a == b:
                continue
            e = frozenset((a, b))
            E[e] = E.get(e, 0) + 1
            deg[a] += 1
            deg[b] += 1
    return E, deg


def connected(E, S):
    S = list(S)
    if len(S) <= 1:
        return True
    seen = {S[0]}
    st = [S[0]]
    while st:
        u = st.pop()
        for e, c in E.items():
            if c and u in e and len(e) == 2:
                (v,) = e - {u}
                if v in S and v not in seen:
                    seen.add(v)
                    st.append(v)
    return len(seen) == len(S)


def analyse(ws):
    E, deg = graph(ws)
    best_bond, best_any = 0, 0
    for a in LET:
        others = [l for l in LET if l.lower() != a.lower()]
        for s in range(1, 15):
            A = {others[k] for k in range(4) if s >> k & 1}
            S = {INV[l] for l in A | {a}}
            cut = sum(c for e, c in E.items() if len(e & S) == 1)
            d = cut - deg[a]
            if d < 0:
                best_any = min(best_any, d)
                if connected(E, S) and connected(E, set(LET) - S):
                    best_bond = min(best_bond, d)
    return best_bond, best_any


def free_red(w):
    o = []
    for c in w:
        if o and o[-1] == INV[c]:
            o.pop()
        else:
            o.append(c)
    return ''.join(o)


def cyc_red(w):
    w = free_red(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def wh_apply(a, A, ws):
    """Whitehead automorphism (A u {a}, a): g -> g a if g in A, g -> a^-1 g if g^-1 in A."""
    m = {}
    for g in 'xyz':
        if g == a.lower():
            m[g], m[g.upper()] = g, g.upper()
            continue
        img = (INV[a] if g.upper() in A else '') + g + (a if g in A else '')
        m[g] = img
        m[g.upper()] = ''.join(INV[c] for c in reversed(img))
    return [cyc_red(''.join(m[c] for c in w)) for w in ws], {g: m[g] for g in 'xyz'}


def cut_vertices(ws):
    E, _ = graph(ws)
    out = []
    for v in LET:
        if not connected(E, set(LET) - {v}):
            out.append(v)
    return out


def path(ws):
    step = 0
    print('start', ','.join(ws), sum(map(len, ws)), 'cut vertices', cut_vertices(ws) or 'none', sep='\t')
    while True:
        E, deg = graph(ws)
        cur = sum(map(len, ws))
        best = None
        for a in LET:
            others = [l for l in LET if l.lower() != a.lower()]
            for s in range(1, 15):
                A = {others[k] for k in range(4) if s >> k & 1}
                S = {INV[l] for l in A | {a}}
                d = sum(c for e, c in E.items() if len(e & S) == 1) - deg[a]
                if d >= 0:
                    continue
                new, imgs = wh_apply(a, A, ws)
                if any(not w for w in new):
                    continue
                assert sum(map(len, new)) - cur == d, (a, A, d)
                key = (d, len(A))
                if best is None or key < best[0]:
                    bond = connected(E, S) and connected(E, set(LET) - S)
                    best = (key, a, A, new, imgs, bond, S)
        if best is None:
            break
        (d, _), a, A, new, imgs, bond, S = best
        step += 1
        print('step %d' % step, '(A,a)=({%s},%s)' % (','.join(sorted(A)), a), 'images ' + str(imgs),
              'cut S=' + ''.join(sorted(S)), 'delta %d' % d, 'BOND' if bond else 'NOT_BOND',
              ','.join(new), sum(map(len, new)), 'cut vertices of new: ' + (','.join(cut_vertices(new)) or 'none'),
              sep='\t')
        ws = new
    print('final', ','.join(ws), sum(map(len, ws)), sep='\t')


def byorbit(wavelist, summary):
    import re
    orbs = []
    for line in open(summary):
        m = re.match(r'^(\S+) (\S+) levelset \d+ embeddings (\d+) ', line)
        if m:
            orbs.append((m.group(1), m.group(2), int(m.group(3))))
    lines = [l.rstrip('\n').split('\t') for l in open(wavelist) if l.strip()]
    pos = 0
    tot = {}
    for name, key, n in orbs:
        chunk = lines[pos:pos + n]
        pos += n
        cnt = {'BOND': 0, 'DUALMIN': 0, 'NONBOND': 0}
        nwf = 0
        for f in chunk:
            if len(f) < 4 or f[2] != 'WAVE_FREE':
                continue
            nwf += 1
            bb, ba = analyse([w for w in f[3].split(',') if w])
            cnt['BOND' if bb < 0 else ('NONBOND' if ba < 0 else 'DUALMIN')] += 1
        print(name, key, n, nwf, cnt['BOND'], cnt['DUALMIN'], cnt['NONBOND'], sep='\t')
        k = ('all wave-free diagrams BOND' if nwf and cnt['BOND'] == nwf else
             'some wave-free diagram DUALMIN or NONBOND' if nwf else 'no wave-free diagram')
        tot[k] = tot.get(k, 0) + 1
    print('# lines used', pos, 'of', len(lines))
    for k, v in sorted(tot.items()):
        print('#', k, v)


def main():
    if sys.argv[1] == '--byorbit':
        byorbit(sys.argv[2], sys.argv[3])
        return
    if sys.argv[1] == '--path':
        path([w for w in sys.argv[2].split(',') if w])
        return
    cls = {}
    if len(sys.argv) > 2:
        for line in open(sys.argv[2]):
            f = line.rstrip('\n').split('\t')
            if len(f) >= 3:
                cls[f[0]] = f[2]
    tab = {}
    for line in open(sys.argv[1]):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4:
            continue
        trip, wit, verdict, dual = f[0], f[1], f[2], f[3]
        ws = [w for w in dual.split(',') if w]
        bb, ba = analyse(ws)
        st = 'BOND' if bb < 0 else ('NONBOND' if ba < 0 else 'DUALMIN')
        print(trip, verdict, sum(map(len, ws)), 'best_bond_delta', bb, 'best_delta', ba, st, sep='\t')
        k = (verdict, st)
        tab[k] = tab.get(k, 0) + 1
    for k, v in sorted(tab.items()):
        print('#', k[0], k[1], v)


if __name__ == '__main__':
    main()
