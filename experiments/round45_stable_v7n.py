#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 2.3): a second V = 7 sample of all-twisted contractible
special polyhedra, made by one N move (Matveev/King's 1 -> 2 vertex move, which creates a twisted bigon) from FQW's
all-twisted contractible V = 6 rows.

An N move is a 3-deformation, so the image is again contractible (simple-homotopy equivalent); the image is kept iff
it has V = 7 and all 8 cells twisted (tw = 8; the move changes tw by an odd amount).  Distinct images up to the
programme's canonical form (round32_stable_moves.canon) are written as LT lines "8 7 N code" for
round45_stable_codeangles.py.  Every image contains the new twisted bigon, so this sample is biased towards short
cells, the hard case of statement (b).

  python3 -B round45_stable_v7n.py V6LT OUT [--limit N]
V6LT: LT lines "tw V [status] code" of all-twisted V = 6 rows (e.g. OUTPREFIX.lt of round45_stable_fqwcontrol.py --tw 7);
any all-twisted source with V = V0 gives images with V0 + 1 vertices and V0 + 2 twisted cells.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round32_stable_moves import canon, unpack, forward_moves  # noqa: E402


def poly_of(code):
    """programme canonical code (c[0] = V, 12 invariants, 5 entries per half-edge) -> validated Poly"""
    c = [int(x) for x in code.split()]
    V = c[0]
    partner, perms = [], []
    for i in range(V):
        for l in range(4):
            b = 13 + (4 * i + l) * 5
            partner.append(4 * c[b] + c[b + 1])
            row = [-1] * 4
            for j, t in enumerate([t for t in range(4) if t != l]):
                row[t] = c[b + 2 + j]
            perms.append(tuple(row))
    P = unpack((V, tuple(partner), tuple(perms)))
    P.validate()
    return P


def key_of(P):
    flat = []
    for x in canon(P):
        flat.extend(x if isinstance(x, tuple) else (x,))
    return ' '.join(map(str, flat))


def main():
    src, outfn = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    seen = set()
    nsrc = nimg = 0
    with open(outfn, 'w') as out:
        for l in open(src):
            f = l.split()
            if not f:
                continue
            if limit is not None and nsrc >= limit:
                break
            P = poly_of(' '.join(f[3:] if not f[2].lstrip('-').isdigit() else f[2:]))   # optional status field
            V0 = P.V
            assert sum(P.twisted()) == V0 + 1, 'source not all-twisted'
            nsrc += 1
            for _, Q in forward_moves(P, 'N'):
                if Q.V != V0 + 1 or sum(Q.twisted()) != V0 + 2:
                    continue
                Q.validate()
                nimg += 1
                k = key_of(Q)
                if k in seen:
                    continue
                seen.add(k)
                out.write('%d %d N %s\n' % (V0 + 2, V0 + 1, k))
    print('# %d all-twisted sources, %d all-twisted N-images, %d distinct classes' % (nsrc, nimg, len(seen)))


if __name__ == '__main__':
    main()
