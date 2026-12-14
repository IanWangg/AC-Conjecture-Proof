#!/usr/bin/env python3
"""Round 36 `orbifold`: a T-invariant finer than the orbifold, used to separate T-classes (section 3 of
research/round-36-orbifold.md).

King's state sum tv~_{2,1} (Round 25, experiments/round25_kingtv_core.py; calibrated against King's printed normal
forms by round25_kingtv_calibrate.py): colours F = {1, 2} (trivial involution), King's simplifying assumptions
(6j-symbols with an edge-end meeting exactly two wings of colour 1 vanish, |11 11 11| = 1, w(1) = 1), variables
A, B, C, D (6j classes), w2 (weight), t1, t2 (twisted-cell weights).  Only the Biedenharn-Elliott relations are
imposed: if P' = T(P) then Z(P) - Z(P') lies in the ideal I_BE (the T move is local in a ball; the twisted cells
only carry the factors t, which T does not touch), so the normal form NF(Z(P)) modulo a Groebner basis of I_BE is
an invariant of T-equivalence.  No N or L relations are imposed (they would make it a 3-deformation invariant).

Input: a members file "Tclass tw V code" (round36_orbifold_tclass.py --members) or an .lt file "tw V code"
(then every line is its own group).  Output: per group the set of normal forms; a group with two different normal
forms would contradict T-invariance (sanity check); different normal forms in different groups prove that the
groups are different T-classes.

  python3 -B round36_orbifold_tvtclass.py FILE [--members] [--pass PASS_LT] [--out OUT]
"""
import argparse
import os
import subprocess
import sys
import tempfile
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round25_kingtv_core import ColourSet, VarTable, king_ideal, dedupe, state_sum, poly_to_singular, Poly  # noqa
from round34_stable_twist import decode  # noqa: E402

F = ColourSet([1, 2])


def admissible(key):
    c01, c02, c03, c12, c13, c23 = [F.labels[i] for i in key]
    col = {(0, 1): c01, (0, 2): c02, (0, 3): c03, (1, 2): c12, (1, 3): c13, (2, 3): c23}
    for s in range(4):
        if sum(1 for (x, y), c in col.items() if s in (x, y) and c == 1) == 2:
            return False
    return True


ALLC = F.all_classes()
ZERO = frozenset(k for k in ALLC if not admissible(k))
ONE = frozenset([F.king_key(1, 1, 1, 1, 1, 1)])
ORDER = [F.king_key(1, 1, 2, 2, 2, 1), F.king_key(2, 1, 2, 2, 1, 2), F.king_key(2, 1, 2, 2, 2, 2),
         F.king_key(2, 2, 2, 2, 2, 2)]
VT = VarTable(F, Wclasses=ORDER)
NAMES = ['A', 'B', 'C', 'D', 'w1', 'w2', 't1', 't2']
FIXED = {VT.widx[F.worbit(1)]: 1}


def to_poly(code):
    V, partner, perm = decode(code)
    pd = [{t: perm[h][t] for t in range(4) if t != h % 4} for h in range(4 * V)]
    P = Poly(V, partner, pd)
    P.validate()
    return P


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--members", action="store_true")
    ap.add_argument("--pass", dest="passf", default=None, help="lt file of classes to mark (e.g. FREE ones)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    items = []  # (group, tw, code)
    for k, ln in enumerate(open(a.inp)):
        p = ln.split()
        if len(p) < 4:
            continue
        if a.members:
            items.append((p[0], int(p[1]), " ".join(p[3:])))
        else:
            items.append(("line%d" % (k + 1), int(p[0]), " ".join(p[2:])))
    marked = set()
    if a.passf:
        for ln in open(a.passf):
            p = ln.split()
            if len(p) > 3:
                marked.add(" ".join(p[2:]))
    gens = dedupe(king_ideal(VT, zero_classes=ZERO, one_classes=ONE, fixed=FIXED, which=('BE',)))
    gstr = sorted({poly_to_singular(g, NAMES) for _, _, g in gens})
    sums = []
    for grp, tw, code in items:
        P = to_poly(code)
        assert sum(P.twisted()) == tw, (sum(P.twisted()), tw)
        sums.append(poly_to_singular(state_sum(P, VT, zero_classes=ZERO, one_classes=ONE, fixed=FIXED), NAMES))
    script = ["option(redSB); option(redTail);", "ring r = 0, (A,B,C,D,w2,t1,t2), dp;",
              "ideal I = " + ",".join(gstr) + ";", "ideal G = std(I);"]
    for i, sm in enumerate(sums):
        script.append("poly p = %s; print(\"NF %d\"); reduce(p, G); kill p;" % (sm, i))
    script.append("quit;")
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False) as fh:
        fh.write("\n".join(script) + "\n")
        path = fh.name
    out = subprocess.run(["Singular", "-q", path], capture_output=True, text=True, timeout=3000).stdout
    os.unlink(path)
    nf = {}
    cur = None
    for line in out.splitlines():
        if line.startswith("NF "):
            cur = int(line[3:])
            continue
        if cur is not None and line.strip():
            nf[cur] = line.strip()
            cur = None
    assert len(nf) == len(items), (len(nf), len(items))
    groups = defaultdict(set)
    gmarked = defaultdict(int)
    gsize = defaultdict(int)
    for i, (grp, tw, code) in enumerate(items):
        groups[grp].add(nf[i])
        gsize[grp] += 1
        gmarked[grp] += code in marked
    lines = []
    lines.append("%s: %d polyhedra in %d groups; %d BE generators" % (os.path.basename(a.inp), len(items),
                                                                     len(groups), len(gstr)))
    bad = [g for g in groups if len(groups[g]) > 1]
    lines.append("groups with more than one normal form (would contradict T-invariance): %d" % len(bad))
    by_nf = defaultdict(list)
    for g in groups:
        if len(groups[g]) == 1:
            by_nf[next(iter(groups[g]))].append(g)
    lines.append("distinct normal forms among the groups: %d" % len(by_nf))
    for k, (f, gs) in enumerate(sorted(by_nf.items(), key=lambda x: -sum(gsize[g] for g in x[1]))):
        lines.append("  NF #%d: groups %s (members %d, marked %d)" % (
            k, ",".join(sorted(gs, key=lambda s: (len(s), s))), sum(gsize[g] for g in gs),
            sum(gmarked[g] for g in gs)))
        lines.append("      %s" % f)
    txt = "\n".join(lines)
    print(txt)
    if a.out:
        open(a.out, "w").write(txt + "\n")


if __name__ == "__main__":
    main()
