#!/usr/bin/env python3
"""Round 44 `stable` (research/round-44-stable.md, section 1.2): independent spot check that a dumped band closure is
closed.  For a random sample of classes of the dump, every neighbour under T, N (forward, all slot orderings: Round 32's
`all_forward`) and T^{-1}, N^{-1} (Round 32's pattern-matching `inverse_moves`) with V <= CAP and tw <= TWMAX is put in
Round 32's canonical form and looked up in the dump (band44 dumps the canonical code with the vertex-invariant entries
written as 0, so those entries are masked here).  The C++ engine is not used.  With --twmax one above the band's
bound the check must report missing neighbours (negative control: the band's own frontier).

  python3 -B round44_stable_closurecheck.py DUMP.lt CAP TWMAX [--sample N] [--seed S] [--vmax W]
DUMP.lt: lines "tw V code" (band44 --dump).  --vmax W samples only classes with V <= W (with W < CAP the forward moves
T, N, which add a vertex, are checked as well; for classes with V = CAP only T^{-1}, N^{-1} stay inside the cap).
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round38_stable_freecheck as FC  # noqa: E402
from round32_stable_moves import canon  # noqa: E402
from round32_stable_moves import inverse_moves  # noqa: E402
from round32_stable_pathcheck import all_forward  # noqa: E402


def code_of(P):
    """Round 32's canon() flattened, with the vertex-invariant entries (the tuples) written as 0: the form in which
    band44 dumps codes (its packed store keeps only the gluing part and re-derives the invariants)."""
    out = []
    for x in canon(P):
        out.extend([0] * len(x) if isinstance(x, tuple) else [x])
    return " ".join(str(x) for x in out)


def main():
    fn, cap, twmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    n = int(sys.argv[sys.argv.index("--sample") + 1]) if "--sample" in sys.argv else 50
    seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 44
    vmax = int(sys.argv[sys.argv.index("--vmax") + 1]) if "--vmax" in sys.argv else None
    codes, pool = [], []
    for l in open(fn):
        f = l.split()
        if f:
            if vmax is None or int(f[1]) <= vmax:
                pool.append(len(codes))
            codes.append(" ".join(f[2:]))
    have = set(codes)
    rnd = random.Random(seed)
    sample = [pool[i] for i in rnd.sample(range(len(pool)), min(n, len(pool)))]
    nb_in = nb_missing = nb_out = 0
    for idx in sample:
        P = FC.decode(codes[idx])
        if code_of(P) != codes[idx]:
            print("line %d: Python canonical code differs from the dump" % (idx + 1))
            nb_missing += 1
            continue
        nbrs = []
        for k in ("T", "N"):
            nbrs.extend(all_forward(P, k))
        for k in ("Tinv", "Ninv"):
            nbrs.extend(R for _, R in inverse_moves(P, k))
        for R in nbrs:
            if R.V > cap or sum(R.twisted()) > twmax:
                nb_out += 1
                continue
            if code_of(R) in have:
                nb_in += 1
            else:
                nb_missing += 1
        sys.stdout.flush()
    print("%s: %d sampled classes (of %d%s), neighbours within V <= %d, tw <= %d: %d in the dump, %d MISSING; %d outside"
          % (os.path.basename(fn), len(sample), len(pool), "" if vmax is None else " with V <= %d" % vmax, cap, twmax,
             nb_in, nb_missing, nb_out))


if __name__ == "__main__":
    main()
