#!/usr/bin/env python3
"""Round 56 `stable` (research/round-56-stable.md): the orbifold group Gamma(P) of a special polyhedron, its
orientation character, the boundary surface Sigma, and a Tietze simplification that keeps the squared (twisted)
relators intact.

For a class-list line "tw V code" (Round 51's .lt format; the code is Round 34's canonical code, decoded by
round34_stable_twist.decode) this module computes, independently of Round 48's `structure` (whose spanning tree it
reuses only through the same rule: BFS from vertex 0):
  * the cells (Round 34's `faces`, with twistedness) and their boundary words in the non-tree edges;
  * the orientation character w (Round 34 Lemma 1.1: tw(f) = w(boundary f) mod 2; both slot-parity conventions
    are tried and the one that reproduces the twisted set is used, as in round34_stable_twist.analyse);
  * Sigma = dN(P): chi(Sigma) = 4V - 6V + 2 #untwisted + #twisted (the triangle graph of Round 48 with the cell
    copies as faces) and its orientability (Sigma is orientable iff w restricted to the closed walks of the triangle
    graph vanishes; w_1(Sigma) = w_1(N)|Sigma);
  * Gamma = < non-tree edges | untwisted cell words, squared twisted cell words >, simplified by eliminations that
    use ONLY untwisted relators in which the eliminated generator occurs exactly once (so the simplified
    presentation is Tietze-equivalent to Gamma, and the same eliminations applied to pi_1(P) leave the unsquared
    twisted words: the 'squared presentation' of Round 55 section 1.5).

  python3 -I -B round56_stable_gamma.py LT [--out PRES] [--rows a:b] [--mode full|half|both]
(--mode half: one presentation per twisted cell f, of Gamma_{f}(P) = < gens | r_g (g != f), r_f^2 >, the group of P
with only f squared; 'both' writes the full presentation first.)
writes one block per class: 'P idx tw V ngen nrel sigma=or|nonor chi=..' then one line per relator
'T|U len letters...' (T = twisted, written unsquared; U = untwisted), letters signed 1-based generator indices.
"""
import os
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces, edge_even  # noqa: E402


def freered(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def cycred(w):
    w = freered(w)
    while len(w) >= 2 and w[0] == -w[-1]:
        w = w[1:-1]
    return w


def inv(w):
    return [-x for x in reversed(w)]


def build(code):
    V, partner, perm = decode(code)
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}

    def step(h):
        h2 = partner[h]
        return (eidx[h], 1) if h < h2 else (eidx[h2], -1)
    seen = {0}
    tree = set()
    q = deque([0])
    while q:
        v = q.popleft()
        for s in range(4):
            h = 4 * v + s
            u = partner[h] // 4
            if u not in seen:
                seen.add(u)
                tree.add(step(h)[0])
                q.append(u)
    assert len(seen) == V
    gens = [e for e in range(len(edges)) if e not in tree]
    gidx = {e: i + 1 for i, e in enumerate(gens)}
    fcs = faces(V, partner, perm)
    we = edge_even(V, partner, perm)
    ok_even = all((sum(we[4 * cv + co] for (cv, ci, co) in cyc) % 2) == int(t) for cyc, t in fcs)
    ok_odd = all((sum(1 - we[4 * cv + co] for (cv, ci, co) in cyc) % 2) == int(t) for cyc, t in fcs)
    assert ok_even or ok_odd
    wh = we if ok_even else [1 - x for x in we]   # orientation character on half-edges (traversal of h)
    assert all(wh[h] == wh[partner[h]] for h in range(4 * V))
    # gauge: potential c on vertices along the BFS tree, so that w' = w + dc vanishes on tree edges
    c = [-1] * V
    c[0] = 0
    q = deque([0])
    while q:
        v = q.popleft()
        for s in range(4):
            h = 4 * v + s
            u = partner[h] // 4
            if step(h)[0] in tree and c[u] < 0:
                c[u] = c[v] ^ wh[h]
                q.append(u)
    assert min(c) >= 0
    wg = [wh[h] ^ c[h // 4] ^ c[partner[h] // 4] for h in range(4 * V)]
    assert all(wg[edges[e]] == 0 for e in tree)
    cells = []
    for cyc, t in fcs:
        wd = []
        for (cv, ci, co) in cyc:
            e, s = step(4 * cv + co)
            if e in gidx:
                wd.append(s * gidx[e])
        cells.append((cycred(wd), bool(t)))
    # orientation character on generators: w(e) for the traversal h < partner[h]
    wgen = [wg[edges[e]] for e in gens]
    # consistency: w(cell word) = tw(cell)
    for wd, t in cells:
        assert sum(wgen[abs(x) - 1] for x in wd) % 2 == int(t)
    # Sigma: triangle graph, 2-colouring by w
    col = [-1] * (4 * V)
    orientable = True
    col[0] = 0
    q = deque([0])
    while q:
        n = q.popleft()
        v, i = n // 4, n % 4
        for j in range(4):
            if j == i:
                continue
            h = 4 * v + j
            u = partner[h] // 4
            i2 = perm[h][i]
            m = 4 * u + i2
            c = col[n] ^ wh[h]
            if col[m] < 0:
                col[m] = c
                q.append(m)
            elif col[m] != c:
                orientable = False
    assert min(col) >= 0   # Sigma connected
    ntw = sum(1 for _, t in cells if t)
    chi = 4 * V - 6 * V + 2 * (len(cells) - ntw) + ntw
    return dict(V=V, ngen=len(gens), cells=cells, wgen=wgen, orientable=orientable, chi=chi, tw=ntw)


def simplify(ngen, cells, maxlen=400):
    """Eliminate generators with untwisted relators in which they occur once.  cells: list of (word, twisted).
    Returns (ngen', cells') with generators renumbered 1..ngen'."""
    rels = [(cycred(w), t) for w, t in cells]
    alive = set(range(1, ngen + 1))
    while True:
        best = None
        for k, (w, t) in enumerate(rels):
            if t or not w:
                continue
            cnt = {}
            for x in w:
                cnt[abs(x)] = cnt.get(abs(x), 0) + 1
            for g, c in cnt.items():
                if c != 1:
                    continue
                # cost: total length after substitution
                L = len(w) - 1
                occ = sum(sum(1 for x in w2 if abs(x) == g) * (2 if t2 else 1) for j, (w2, t2) in enumerate(rels) if j != k)
                cost = (occ * (L - 1), L)
                if best is None or cost < best[0]:
                    best = (cost, k, g)
        if best is None:
            break
        _, k, g = best
        w, _ = rels[k]
        p = next(i for i, x in enumerate(w) if abs(x) == g)
        rot = w[p:] + w[:p]          # rot = g^e u
        e = 1 if rot[0] > 0 else -1
        u = rot[1:]
        # g^e u = 1  =>  g^e = u^-1  =>  g = u^-1 (e = 1) or g = u (e = -1)
        sub = inv(u) if e == 1 else list(u)
        subinv = inv(sub)
        new = []
        for j, (w2, t2) in enumerate(rels):
            if j == k:
                continue
            out = []
            for x in w2:
                if x == g:
                    out.extend(sub)
                elif x == -g:
                    out.extend(subinv)
                else:
                    out.append(x)
            out = cycred(out)
            if len(out) > maxlen:
                out = out  # keep anyway
            new.append((out, t2))
        rels = new
        alive.discard(g)
    # drop empty untwisted relators; renumber
    ren = {g: i + 1 for i, g in enumerate(sorted(alive))}
    out = []
    for w, t in rels:
        if not w and not t:
            continue
        out.append(([ren[abs(x)] * (1 if x > 0 else -1) for x in w], t))
    return len(ren), out


def main():
    args = sys.argv[1:]
    lt = args[0]
    outp = None
    r0, r1 = 1, 10 ** 9
    if '--out' in args:
        outp = args[args.index('--out') + 1]
    mode = 'full'
    if '--mode' in args:
        mode = args[args.index('--mode') + 1]
    if '--rows' in args:
        a, b = args[args.index('--rows') + 1].split(':')
        r0, r1 = int(a), int(b)
    fo = open(outp, 'w') if outp else sys.stdout
    idx = 0
    for line in open(lt):
        f = line.split()
        if not f:
            continue
        idx += 1
        if idx < r0 or idx > r1:
            continue
        tw, V = int(f[0]), int(f[1])
        B = build(' '.join(f[2:]))
        assert B['tw'] == tw and B['V'] == V
        variants = []
        if mode in ('full', 'both'):
            variants.append(('full', B['cells']))
        if mode in ('half', 'both'):
            # one variant per twisted cell f: only f stays squared (Gamma_{f}(P) = Gamma / << other twisted words >>)
            tk = [k for k, (w, t) in enumerate(B['cells']) if t]
            for j, k in enumerate(tk):
                cells = [(w, kk == k) for kk, (w, t) in enumerate(B['cells'])]
                variants.append(('half%d:len%d' % (j + 1, len(B['cells'][k][0])), cells))
        for tag, cells in variants:
            n, rels = simplify(B['ngen'], cells)
            fo.write('P %d %d %d %d %d sigma=%s chi=%d %s\n' % (idx, tw, V, n, len(rels),
                                                                 'or' if B['orientable'] else 'nonor', B['chi'], tag))
            for w, t in rels:
                fo.write('%s %d %s\n' % ('T' if t else 'U', len(w), ' '.join(map(str, w))))
    if outp:
        fo.close()


if __name__ == '__main__':
    main()
