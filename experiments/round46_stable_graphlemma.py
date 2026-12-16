#!/usr/bin/env python3
"""Round 46 `stable` (research/round-46-stable.md, section 1): computed checks of the Graph Lemma (Lemma 1.4)
and of the exact dimension formula and bipartite inequality of Remark 1.5 (an alternative route to Lemma 1.4).

  python3 -B round46_stable_graphlemma.py zu SKELFILE
      SKELFILE: one connected 4-regular multigraph per line, adjacency rows as digit strings (loops count 2 on the
      diagonal), e.g. census/skel7.txt of round46_stable_census.cpp. For every U subset of the vertices it computes
      dim_F2 Z_U directly (Z_U = cycles z in Z_1(G; F_2) taking one value on the four edge-ends at every vertex of U),
      compares it with the formula |W| + m + kappa - e(U,W)/2 - rank_F2(B) of Remark 1.5 and checks the Graph Lemma
      dim Z_U <= V + 1 - |U|.
  python3 -B round46_stable_graphlemma.py euler SKELFILE
      replays the proof of Lemma 1.4: an Euler circuit of G (Hierholzer) visits every vertex twice; for every U the
      direct dim Z_U must equal 1 + |W| - rank_F2(I[U, W]), I = interlace matrix of the circuit's double occurrence
      word (u, w interlaced iff exactly one visit of w lies between the two visits of u); in particular
      dim Z_U <= 1 + |W| = V + 1 - |U|.
  python3 -B round46_stable_graphlemma.py bip [--trials N] [--seed S]
      Remark 1.5 for bipartite multigraphs H, connected, all degrees even: e(H)/2 + rank_F2(B_H) >= |V(H)| - 1.
      Exhaustive for simple graphs with sides <= 4, then random multigraphs; for each random one the proof is
      replayed: an Euler circuit (Hierholzer) gives pair vectors pi_i whose span contains every column of B and has
      dimension x - 1 (x = size of the side carrying the vectors).
"""
import itertools
import random
import sys


def rank_f2(vecs):
    piv = {}
    r = 0
    for v in vecs:
        x = v
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                r += 1
                break
    return r


def comps(nodes, edges):
    par = {x: x for x in nodes}

    def fd(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for (a, b) in edges:
        ra, rb = fd(a), fd(b)
        if ra != rb:
            par[ra] = rb
    return {x: fd(x) for x in nodes}


def zu_check(rows):
    n = len(rows)
    M = [[int(c) for c in r] for r in rows]
    edges = []
    for i in range(n):
        for _ in range(M[i][i] // 2):
            edges.append((i, i))
        for j in range(i + 1, n):
            for _ in range(M[i][j]):
                edges.append((i, j))
    E = len(edges)
    assert E == 2 * n
    ends = [[] for _ in range(n)]
    for k, (u, w) in enumerate(edges):
        ends[u].append(k)
        ends[w].append(k)
    cyc = [sum(1 << k for k in set(ends[v]) if ends[v].count(k) % 2 == 1) for v in range(n)]
    worst = 0
    for r in range(n + 1):
        for U in itertools.combinations(range(n), r):
            Us = set(U)
            cons = list(cyc)
            for v in U:
                e0 = ends[v][0]
                for e1 in ends[v][1:]:
                    if e1 != e0:
                        cons.append((1 << e0) | (1 << e1))
            direct = E - rank_f2(cons)
            # formula of Remark 1.5
            W = [v for v in range(n) if v not in Us]
            if not U:
                formula = n + 1
            elif not W:
                formula = 1
            else:
                cl = comps(list(U), [(a, b) for (a, b) in edges if a in Us and b in Us])
                wc = comps(W, [(a, b) for (a, b) in edges if a not in Us and b not in Us])
                clusters = sorted(set(cl.values()))
                wcomps = sorted(set(wc.values()))
                eUW = [(a, b) if a in Us else (b, a) for (a, b) in edges if (a in Us) != (b in Us)]
                Bcols = []
                for c in clusters:
                    col = 0
                    for (a, b) in eUW:
                        if cl[a] == c:
                            col ^= 1 << wcomps.index(wc[b])
                    Bcols.append(col)
                formula = len(W) + len(clusters) + len(wcomps) - len(eUW) // 2 - rank_f2(Bcols)
            if formula != direct:
                return 'FORMULA', U, direct, formula
            if direct > n + 1 - len(U):
                return 'VIOLATION', U, direct, formula
            worst = max(worst, direct - (n + 1 - len(U)))
    return None


def zu_direct(n, edges, U):
    ends = [[] for _ in range(n)]
    for k, (u, w) in enumerate(edges):
        ends[u].append(k)
        ends[w].append(k)
    cons = [sum(1 << k for k in set(ends[v]) if ends[v].count(k) % 2 == 1) for v in range(n)]
    for v in U:
        e0 = ends[v][0]
        for e1 in ends[v][1:]:
            if e1 != e0:
                cons.append((1 << e0) | (1 << e1))
    return len(edges) - rank_f2(cons)


def euler_check(rows):
    n = len(rows)
    M = [[int(c) for c in r] for r in rows]
    edges = []
    for i in range(n):
        for _ in range(M[i][i] // 2):
            edges.append((i, i))
        for j in range(i + 1, n):
            for _ in range(M[i][j]):
                edges.append((i, j))
    adj = [[] for _ in range(n)]
    for k, (a, b) in enumerate(edges):
        adj[a].append((k, b))
        if a != b:
            adj[b].append((k, a))
        else:
            adj[a].append((k, a))
    used = [False] * len(edges)
    ptr = [0] * n
    stack, circ = [0], []
    while stack:  # Hierholzer; a loop occurs twice in adj[v] and is used once
        v = stack[-1]
        while ptr[v] < len(adj[v]) and used[adj[v][ptr[v]][0]]:
            ptr[v] += 1
        if ptr[v] == len(adj[v]):
            circ.append(stack.pop())
        else:
            k, w = adj[v][ptr[v]]
            used[k] = True
            stack.append(w)
    assert all(used) and len(circ) == len(edges) + 1 and circ[0] == circ[-1]
    word = circ[1:]  # the transitions: one per visit
    assert all(word.count(v) == 2 for v in range(n))
    pos = {v: [i for i, x in enumerate(word) if x == v] for v in range(n)}

    def interlaced(u, w):
        i, j = pos[u]
        return sum(1 for p in pos[w] if i < p < j) % 2
    for r in range(n + 1):
        for U in itertools.combinations(range(n), r):
            W = [w for w in range(n) if w not in U]
            rows_I = [sum(interlaced(u, w) << k for k, w in enumerate(W)) for u in U]
            if zu_direct(n, edges, U) != 1 + len(W) - rank_f2(rows_I):
                return U
    return None


def euler_replay(xs, ys, medges):
    """medges: list of (x, y) with x in range(xs), y in range(ys), multigraph connected with even degrees.
    Returns (rank B, dim span pi, columns contained, e/2 + rank >= xs + ys - 1)."""
    adj = {('x', i): [] for i in range(xs)}
    adj.update({('y', j): [] for j in range(ys)})
    for k, (i, j) in enumerate(medges):
        adj[('x', i)].append((k, ('y', j)))
        adj[('y', j)].append((k, ('x', i)))
    used = [False] * len(medges)
    ptr = {v: 0 for v in adj}
    stack, circ = [('x', 0)], []
    while stack:  # Hierholzer
        v = stack[-1]
        while ptr[v] < len(adj[v]) and used[adj[v][ptr[v]][0]]:
            ptr[v] += 1
        if ptr[v] == len(adj[v]):
            circ.append(stack.pop())
        else:
            k, w = adj[v][ptr[v]]
            used[k] = True
            stack.append(w)
    assert all(used) and circ[0] == circ[-1] and len(circ) == len(medges) + 1
    xseq = [v[1] for v in circ if v[0] == 'x']  # consecutive x-vertices of the closed walk (first = last)
    pis = [(1 << xseq[i]) ^ (1 << xseq[i + 1]) for i in range(len(xseq) - 1)]
    cols = [0] * ys
    for (i, j) in medges:
        cols[j] ^= 1 << i
    rB = rank_f2(cols)
    rP = rank_f2(pis)
    contained = all(rank_f2(pis + [c]) == rP for c in cols)
    return rB, rP, contained, len(medges) // 2 + rB >= xs + ys - 1


def main():
    mode = sys.argv[1]
    if mode == 'zu':
        bad = tot = 0
        for l in open(sys.argv[2]):
            rows = l.split()
            if not rows:
                continue
            tot += 1
            res = zu_check(rows)
            if res:
                bad += 1
                print(res[0], l.strip(), res[1:])
        print('# %d skeleta, all U: formula of Remark 1.5 = direct dim Z_U and dim Z_U <= V + 1 - |U|; %d failures'
              % (tot, bad))
    elif mode == 'euler':
        bad = tot = 0
        for l in open(sys.argv[2]):
            rows = l.split()
            if not rows:
                continue
            tot += 1
            res = euler_check(rows)
            if res is not None:
                bad += 1
                print('FAIL', l.strip(), res)
        print('# %d skeleta, all U: dim Z_U = 1 + |W| - rank I[U,W] for an Euler circuit (proof of Lemma 1.4); '
              '%d failures' % (tot, bad))
    elif mode == 'bip':
        trials = int(sys.argv[sys.argv.index('--trials') + 1]) if '--trials' in sys.argv else 20000
        seed = int(sys.argv[sys.argv.index('--seed') + 1]) if '--seed' in sys.argv else 46
        random.seed(seed)
        tested = viol = tight = 0
        for p in range(1, 5):
            for q in range(1, 5):
                for bits in range(1 << (p * q)):
                    B = [(bits >> (i * q)) & ((1 << q) - 1) for i in range(p)]
                    if any(bin(B[i]).count('1') % 2 or B[i] == 0 for i in range(p)):
                        continue
                    if any(sum((B[i] >> j) & 1 for i in range(p)) % 2 or
                           all(((B[i] >> j) & 1) == 0 for i in range(p)) for j in range(q)):
                        continue
                    ed = [(i, j) for i in range(p) for j in range(q) if (B[i] >> j) & 1]
                    cc = comps([('x', i) for i in range(p)] + [('y', j) for j in range(q)],
                               [(('x', i), ('y', j)) for (i, j) in ed])
                    if len(set(cc.values())) != 1:
                        continue
                    tested += 1
                    lhs = len(ed) / 2 + rank_f2(B)
                    viol += lhs < p + q - 1
                    tight += lhs == p + q - 1
        print('# simple, sides <= 4, exhaustive: %d graphs, %d violations, %d with equality' % (tested, viol, tight))
        rtested = rviol = 0
        for _ in range(trials):
            xs, ys = random.randint(1, 7), random.randint(1, 7)
            # a connected even multigraph: a closed walk through all vertices, plus random closed walks
            def closed_walk(L):
                xw = [random.randrange(xs) for _ in range(L)]
                yw = [random.randrange(ys) for _ in range(L)]
                ed = []
                for k in range(L):
                    ed.append((xw[k], yw[k]))
                    ed.append((xw[(k + 1) % L], yw[k]))
                return ed
            xw = list(range(xs)) + [random.randrange(xs) for _ in range(max(0, ys - xs))]
            yw = list(range(ys)) + [random.randrange(ys) for _ in range(max(0, xs - ys))]
            random.shuffle(xw)
            random.shuffle(yw)
            L = len(xw)
            medges = []
            for k in range(L):
                medges.append((xw[k], yw[k]))
                medges.append((xw[(k + 1) % L], yw[k]))
            for _ in range(random.randint(0, 3)):
                medges += closed_walk(random.randint(1, 4))
            rB, rP, contained, ok = euler_replay(xs, ys, medges)
            rtested += 1
            if not (ok and contained and rP == xs - 1):
                rviol += 1
                print('FAIL', xs, ys, medges, rB, rP, contained)
        print('# random connected even bipartite multigraphs: %d tested, %d failures (inequality, span of the '
              'Euler pair vectors = x - 1 and contains the columns of B)' % (rtested, rviol))


if __name__ == '__main__':
    main()
