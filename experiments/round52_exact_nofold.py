#!/usr/bin/env python3
"""Round 52, track exact: Lemma 1L' and Lemma S0 WITHOUT any fold escape (Lemma NF, research/round-52-exact.md section 1).

Lemma NF (proved in the report): for sigma <= 3 and an explicit choice with r = budget - cost <= 2, no arc of Gamma has a v-tile
below it (no fold), and the sector paths are simple.  So the aligned escape (F1)-(F3) of Round 51 and Round 50's loose escape are
not needed: every explicit choice with r <= 2 must satisfy Lemma 1L' (r = 0) resp. Lemma S0 (r = 2, t = 0) as they stand.

Modes:
  test FILE [sigma]   Round 51's Lemma 1L' / S0 program (round51_exact_onelayer.analyse, unchanged tiling enumeration, tile
                      options, arc lemma, ring lemma I, sector paths, one-layer DP and u-consistency) with the fold escape
                      REMOVED (the aligned matcher returns no match, so check_choice never answers 'fold-escape').  Output
                      lines 'NF-DEAD / NF-OPEN W u v {...}' (same statistics as Round 51).
  controls            the same on Round 46's genuine sigma = 2 partners (results/round46_exact_validate.txt): every applicable
                      control must stay open (a full-budget choice satisfying Lemma 1L' exists in each real diagram).
  pocket MMAX         independent brute-force check of the combinatorial core of Lemma NF (section 1.3 of the report): for every
                      plane tree with all inner vertices of degree 3 and m <= MMAX leaves (generated directly as ordered binary
                      trees, not via triangulations), every choice of the pi-leaf y and both splits (k_X, k_Y) = (1, 2), (2, 1)
                      of a 3-edge pocket boundary, the regions of the pocket have i(region) = (tree path between the two leaves of
                      its gap) + (pocket-boundary edges in the gap); the lemma says some region has i <= 2.  Also k = 2 (empty
                      forest, one region with i = 2).  Prints the number of configurations and of counterexamples (must be 0).
"""
import sys, os, collections, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def load_onelayer():
    import round51_exact_onelayer as OL
    OL.FOLD = 'aligned'
    OL.fold_matches = lambda arc, innerwords, sidepieces, endarc: []      # Lemma NF: no fold at r <= 2
    OL.fold_possible = lambda *a, **k: False
    return OL


# ------------------------------------------------------------------------------------------------ pocket brute force
def binary_trees(nleaves):
    """ordered binary trees with nleaves leaves: 'L' or (left, right)"""
    if nleaves == 1:
        yield 'L'; return
    for a in range(1, nleaves):
        for x in binary_trees(a):
            for y in binary_trees(nleaves - a):
                yield (x, y)


def leaf_depths(t, d, out):
    if t == 'L': out.append(('leaf', d)); return
    out.append(('down', d))
    leaf_depths(t[0], d + 1, out); leaf_depths(t[1], d + 1, out)


def gap_paths(t):
    """plane tree = root leaf r attached by one edge to the root of the ordered binary tree t (all inner vertices degree 3).
    Leaves in cyclic order: r, then the leaves of t from left to right.  Returns the list of tree-path lengths between
    cyclically consecutive leaves, computed independently by a walk around the tree (contour), not by LCA formulas."""
    # build an explicit plane graph with rotation systems, then walk faces
    adj = collections.defaultdict(list)       # vertex -> neighbours in counterclockwise order
    cnt = [0]
    leaves = []

    def new():
        cnt[0] += 1; return cnt[0]

    r = new(); leaves.append(r)

    def build(node, parent):
        v = new()
        if node == 'L':
            adj[v] = [parent]; leaves.append(v); return v
        # rotation at an inner vertex: parent, left child, right child (counterclockwise order = left to right walking down)
        a = build(node[0], v); b = build(node[1], v)
        adj[v] = [parent, b, a]
        return v

    if t == 'L':
        s = new(); adj[r] = [s]; adj[s] = [r]; leaves.append(s)
    else:
        top = build(t, r); adj[r] = [top]
    # face walk: from directed edge (x -> y), next edge is (y -> successor of x in y's rotation)
    paths = []
    order = []
    x, y = leaves[0], adj[leaves[0]][0]
    steps = 0; start = (x, y)
    walk = [x]
    while True:
        walk.append(y)
        rot = adj[y]; i = rot.index(x)
        x, y = y, rot[(i + 1) % len(rot)]
        steps += 1
        if (x, y) == start: break
    # walk visits every edge twice; leaves appear in cyclic order; path between consecutive leaves = steps between them
    pos = [i for i, w in enumerate(walk) if w in set(leaves)]
    seq = [walk[i] for i in pos]
    for i in range(len(pos) - 1):
        paths.append(pos[i + 1] - pos[i])
    return seq[:-1], paths


def pocket(mmax):
    tot = bad = 0
    examples = []
    # k = 2: the forest is empty (c = k - 2 = 0), so m = 1 and the single region has i = k = 2
    for m in range(2, mmax + 1):
        for t in binary_trees(m - 1):
            seq, paths = gap_paths(t)
            L = len(seq)
            assert L == m and sum(paths) == 2 * (2 * m - 3), (m, paths)
            for yi in range(L):                       # leaf yi is the pi-leaf y, the others are the junction spokes j
                for kx in (1, 2):                     # (k_X, k_Y) = (1, 2) or (2, 1)
                    tot += 1
                    i_vals = []
                    for g in range(L):                # gap g between seq[g] and seq[g+1]
                        a, b = g, (g + 1) % L
                        extra = 0
                        if b == yi: extra = 2 if kx == 1 else 1      # gap (j_{m-1}, y): pi-edges q->z->y or q->y
                        if a == yi: extra = 1 if kx == 1 else 2      # gap (y, j_1): pi-edges y->p or y->z->p
                        i_vals.append(paths[g] + extra)
                    if min(i_vals) > 2:
                        bad += 1
                        if len(examples) < 5: examples.append((m, t, yi, kx, i_vals))
    print('# pocket k = 3: plane trivalent trees with m = 2..%d leaves, all pi-leaf positions and splits: %d configurations, '
          '%d with every region i >= 3' % (mmax, tot, bad))
    for e in examples: print('COUNTEREXAMPLE', e)
    print('# pocket k = 2: c = 0, one region with i = 2 (no enumeration needed)')
    return bad


def main():
    mode = sys.argv[1]
    if mode == 'pocket':
        sys.exit(1 if pocket(int(sys.argv[2])) else 0)
    OL = load_onelayer()
    if mode == 'controls':
        tot = collections.Counter()
        fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'round46_exact_validate.txt')
        for ln in open(fn):
            if not ln.startswith('PAIR'): continue
            f = ln.split()
            if '2P2<n' not in f[1]: continue
            W = f[f.index('W') + 1]; u = f[f.index('u') + 1]; v = f[f.index('v') + 1]; R = OL.Rel(W)
            if not (R.c7() and not R.p3()): continue
            st, info = OL.analyse(W, u, v, sigma=2)
            tot[st] += 1
            print('NFCTRL', st, W, u, v, info, flush=True)
        print('# controls (no fold escape)', dict(tot))
    elif mode == 'test':
        fn = sys.argv[2]; sig = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        for ln in open(fn):
            f = ln.split()
            if not f or f[0] not in ('SURV', 'W'): continue
            if f[0] == 'SURV': W, u, v = f[2], f[4], f[6]
            else: W, u, v = f[1], f[3], f[5]
            st, info = OL.analyse(W, u, v, sig)
            print('NF-%s W %s u %s v %s %s' % (st, W, u, v, info), flush=True)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
