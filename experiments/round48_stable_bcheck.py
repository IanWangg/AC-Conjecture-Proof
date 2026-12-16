#!/usr/bin/env python3
"""Round 48 `stable`: independent line checker for the boundary-criterion certificates (Theorem D of
research/round-48-stable.md).  It uses neither round48_stable_bdry.py nor GAP.

A certificate line reads
    BCERT kind n=N rho=E_0;E_1;...;E_{2V-1} code=c_0 c_1 ...
where `code` is the canonical code of a special polyhedron P (Round 34 decoder) and E_e, the image of the e-th edge
of the singular graph G (edges ordered by their smaller half-edge h < partner[h]), is a '.'-separated permutation of
{0..N-1} (right action: traversing e from h // 4 to partner[h] // 4 sends d to E_e[d]).

The checker
  1. decodes P and traces its faces with Round 34's `faces` (twistedness included);
  2. checks that rho is a homomorphism Gamma(P) -> S_N: every untwisted face has trivial holonomy and every twisted
     face an involution (Gamma = pi_1 of G with untwisted faces and squared twisted faces attached);
  3. counts the orbits of Gamma on {0..N-1}: the components of the cover graph ((v, d), edges (e, d) from
     (tail e, d) to (head e, E_e[d]));
  4. builds the triangle-adjacency graph of Sigma = dN(P) (triangle (v, i) adjacent to (w, perm_h(i)) across every
     half-edge h = 4v + j with j != i), checks that it is connected, and builds its pullback: nodes (v, i, d),
     edges (v, i, d) -- (w, perm_h(i), E_e^{+-1}[d]);
  5. accepts iff the pullback has more components than Gamma has orbits.
Then pi_1(Sigma) -> Gamma is not onto, and by Theorem D Gamma(P) is not (Z/2)^{*tw}.

  python3 -B round48_stable_bcheck.py CERTFILE [...] [--negctl]
--negctl: replace every rho by a random permutation of the same orbit structure on one edge and require the line
to be rejected or to have the same verdict for a different reason (it reports how many lines it still accepts;
a homomorphism check failure is the expected outcome).
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round34_stable_twist import decode, faces  # noqa: E402


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        p = self.p
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[ra] = rb

    def count(self):
        return len({self.find(x) for x in range(len(self.p))})


def check_line(line, negctl=False, rng=None):
    head, code = line.split(" code=")
    parts = head.split()
    assert parts[0] == "BCERT"
    kv = dict(x.split("=", 1) for x in parts[2:])
    n = int(kv["n"])
    imgs = [[int(t) for t in s.split(".")] for s in kv["rho"].split(";")]
    V, partner, perm = decode(code.strip())
    edges = [h for h in range(4 * V) if h < partner[h]]
    eidx = {h: i for i, h in enumerate(edges)}
    if negctl:
        e = rng.randrange(len(imgs))
        rng.shuffle(imgs[e])
    if len(imgs) != len(edges) or any(sorted(im) != list(range(n)) for im in imgs):
        return False, "bad edge images"
    inv = [[0] * n for _ in imgs]
    for i, im in enumerate(imgs):
        for d in range(n):
            inv[i][im[d]] = d

    def act(h, d):
        """fibre transport along the traversal of half-edge h (leaving h // 4)"""
        h2 = partner[h]
        return imgs[eidx[h]][d] if h < h2 else inv[eidx[h2]][d]
    fcs = faces(V, partner, perm)
    k = 0
    for cyc, tw in fcs:
        hol = []
        for d0 in range(n):
            d = d0
            for (cv, ci, co) in cyc:
                d = act(4 * cv + co, d)
            hol.append(d)
        if tw:
            k += 1
            if any(hol[hol[d]] != d for d in range(n)):
                return False, "twisted holonomy not an involution"
        elif hol != list(range(n)):
            return False, "untwisted holonomy not trivial"
    # orbits of Gamma = components of the cover of G
    cov = DSU(V * n)
    for h in range(4 * V):
        w = partner[h] // 4
        for d in range(n):
            cov.union((h // 4) * n + d, w * n + act(h, d))
    orbits = cov.count()
    # Sigma and its pullback
    sig = DSU(4 * V)
    pull = DSU(4 * V * n)
    for h in range(4 * V):
        v, j = h // 4, h % 4
        w = partner[h] // 4
        for i in range(4):
            if i == j:
                continue
            i2 = perm[h][i]
            sig.union(4 * v + i, 4 * w + i2)
            for d in range(n):
                pull.union((4 * v + i) * n + d, (4 * w + i2) * n + act(h, d))
    if sig.count() != 1:
        return False, "Sigma not connected"
    comps = pull.count()
    if comps <= orbits:
        return False, "pullback has %d components, Gamma has %d orbits: no obstruction" % (comps, orbits)
    return True, "ok: k=%d n=%d orbits=%d Sigma-pullback components=%d" % (k, n, orbits, comps)


def main():
    files = [x for x in sys.argv[1:] if not x.startswith("--")]
    neg = "--negctl" in sys.argv
    rng = random.Random(48)
    tot = ok = 0
    from collections import Counter
    kinds = Counter()
    reasons = Counter()
    for fn in files:
        for line in open(fn):
            if not line.startswith("BCERT"):
                continue
            tot += 1
            good, msg = check_line(line.rstrip("\n"), negctl=neg, rng=rng)
            if good:
                ok += 1
                kinds[line.split()[1]] += 1
            else:
                reasons[msg.split(":")[0]] += 1
                if not neg:
                    print("REJECTED:", msg, "|", line[:120])
    print("%s: %d certificate lines, %d accepted%s; accepted by kind %s; rejections %s"
          % (",".join(os.path.basename(f) for f in files), tot, ok, " (NEGATIVE CONTROL)" if neg else "",
             dict(kinds), dict(reasons)))


if __name__ == "__main__":
    main()
