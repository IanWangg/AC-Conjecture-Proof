#!/usr/bin/env python3
"""Round 29 `fourlabel`: B-constancy from the T-move (Biedenharn-Elliott) relations alone.

Writes a Singular file with ONLY King's BE generators (2-3 move; no N, no L~, no t) for a colour set,
weights free, and the test polynomials W_K*(B(tau_i) - B(tau_j)) of round29_fourlabel_bconst.py;
the Singular script computes a GB of the BE ideal over the given characteristic and reduces them.
Lemma 4.2 of the report predicts that every test polynomial lies in the BE ideal.

  python3 -B round29_fourlabel_beonly.py <colourset> <char> <out.sing>
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import VarTable, king_ideal, dedupe, poly_to_singular  # noqa: E402
from round25_kingtv_pipeline import colourset  # noqa: E402
from round27_nullsector_core import canon, node_triads  # noqa: E402


def main():
    cs, ch, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    F = colourset(cs)
    VT = VarTable(F)
    names = VT.names()
    gens = dedupe(king_ideal(VT, which=('BE',)))
    gstr = sorted({poly_to_singular(g, names) for _, _, g in gens} - {"0"})
    # class key (round25 canonical key = PAIRS colouring) -> variable name
    cls = {k: "W%d" % i for i, k in enumerate(VT.Wclasses)}
    m = len(F.labels)

    def W(col):
        return cls[F.canon({(x, y): col[i] for i, (x, y) in enumerate(((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))}
                           | {(y, x): col[i] for i, (x, y) in enumerate(((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))})]

    def B(t):
        a, b, c = t
        terms = []
        for x, y, z in itertools.product(range(m), repeat=3):
            terms.append("w%d*w%d*w%d*%s^2" % (x, y, z, W((a, b, c, x, y, z))))
        return "+".join(terms)
    tests = []
    for k in VT.Wclasses:
        col = tuple(F.labels[i] for i in k)
        nt = sorted(set(node_triads(col)))
        for t1, t2 in itertools.combinations(nt, 2):
            tests.append("%s*((%s)-(%s))" % (cls[k], B(t1), B(t2)))
    vars_ = [n for n in names if not n.startswith("t")]
    L = ["ring r = %d, (%s), dp;" % (ch, ",".join(vars_)), "option(redSB);",
         "ideal I = " + ",\n".join(gstr) + ";", "int t0 = rtimer;", "ideal G = slimgb(I);",
         'print("@@GB " + string(size(G)) + " " + string(dim(G)) + " " + string(rtimer - t0));', "int nz = 0;"]
    for s in tests:
        L.append("if (reduce(%s, G) != 0) { nz++; }" % s)
    L += ['print("@@BEONLY tests %d nonzero " + string(nz));' % len(tests), "quit;"]
    open(out, "w").write("\n".join(L) + "\n")
    print("wrote %s: %d BE generators, %d tests" % (out, len(gstr), len(tests)))


if __name__ == "__main__":
    main()
