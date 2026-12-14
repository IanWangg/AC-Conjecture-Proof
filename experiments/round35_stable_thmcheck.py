#!/usr/bin/env python3
"""Round 35 `stable`: a falsification test of Theorem 1.3 (cover criterion) on polyhedra that need not be
contractible.

Theorem 1.3 (general form, research/round-35-stable.md §1.3): if tw(P) = k >= 1, pi_1(P~) is free and
H_2(P~) = 0, then O(P) = (k copies of cone(RP^2)) boundary-summed with a handlebody of genus m = 1 - chi(P);
hence P 3-deforms to a wedge of m circles: H_2(P) = 0, H_1(P) = Z^m (no torsion) and pi_1(P) is free.
This script runs over Round 27's test set (Round 25's enumerations, King's small and torsion polyhedra,
lens-space spines, FQW surfaces), converts each polyhedron to the slot encoding
(round33_stable_export.poly_from_faces), and writes, for every polyhedron with tw >= 1 and H_2(P~) = 0, a GAP
record (round35_stable_cover.py format) together with its homology H_*(P).  The GAP script
round35_stable_cover.g then decides FREE / NOTFREE for pi_1(P~); a FREE polyhedron with H_2(P) != 0 or with
torsion in H_1(P) would contradict the theorem (--check).

  python3 -B round35_stable_thmcheck.py OUT.g OUT_META.json [--no-enum]
  python3 -B round35_stable_thmcheck.py --check RES OUT_META.json      (RES = output of round35_stable_cover.g)
  python3 -B round35_stable_thmcheck.py --pi1 RES OUT_PI1.g            (then: gap -q -o 2g OUT_PI1.g)
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from round27_nullsector_core import test_set  # noqa: E402
from round33_stable_export import poly_from_faces  # noqa: E402
from round34_stable_twist import faces, homology  # noqa: E402
from round35_stable_cover import analyse, gapword, spanning_tree, face_words, free_reduce  # noqa: E402


def check(resfile, metafile):
    """Join GAP verdicts with H_*(P); report contradictions with Theorem 1.3 (general form)."""
    import re
    meta = json.load(open(metafile))
    from collections import Counter
    verdicts, free_by_b1, bad = Counter(), Counter(), []
    for line in open(resfile):
        m = re.match(r'\s*\[\s*"(t\d+)",\s*(\d+),\s*"([A-Z]+)', line)
        if not m:
            continue
        key, tw, verdict = m.group(1), int(m.group(2)), m.group(3)
        verdicts[verdict] += 1
        if verdict != "FREE":
            continue
        b0, b1, tors, b2 = meta[key]["H"]
        free_by_b1[(tw, b1)] += 1
        if b2 != 0 or tors:
            bad.append((key, meta[key]))
    print("verdicts:", dict(verdicts))
    print("FREE by (tw, b1(P)):", dict(sorted(free_by_b1.items())))
    print("contradictions (FREE with H_2(P) != 0 or torsion in H_1(P)):", len(bad))
    for b in bad[:20]:
        print("  ", b)


def records(with_enum, stats):
    """Yield (key, name, info, V, pa, pe, fcs, tw, H, r) for the polyhedra with tw >= 1 and H_2(P~) = 0."""
    written = 0
    for nm, d, info in test_set(fqw_max=4, with_enum=with_enum):
        stats["total"] += 1
        try:
            P = poly_from_faces(d)
            V = P.V
            pa = list(P.partner)
            pe = [[P.perm[h].get(s, -1) for s in range(4)] for h in range(4 * V)]
        except Exception:
            stats["failed"] += 1
            continue
        fcs = faces(V, pa, pe)
        tw = sum(t for _, t in fcs)
        if tw == 0:
            stats["tw0"] += 1
            continue
        H = homology(V, pa, pe, fcs)
        r = analyse(V, pa, pe, [])
        if not r.get("cover_connected"):
            continue
        b1c, torsc = r["H1cov"]
        # H_2(P~) = 0 iff b2 = 0: chi(P~) = 2 chi(P) - tw = 1 - b1 + b2 (connected)
        chi = V - 2 * V + len(fcs)
        b2c = (2 * chi - tw) - 1 + b1c
        if b2c != 0:
            stats["coverH2"] += 1
            continue
        key = "t%d" % written
        written += 1
        yield key, nm, info, V, pa, pe, fcs, tw, H, r


def pi1_check(resfile, outfile, with_enum):
    """Second consequence of Theorem 1.3: for every FREE record, pi_1(P) is free of rank b1(P).  Writes a GAP
    script that Tietze-simplifies the presentation of P (all relators unsquared) and prints the outcome."""
    import re
    free = set()
    for line in open(resfile):
        m = re.match(r'\s*\[\s*"(t\d+)",\s*(\d+),\s*"FREE"', line)
        if m:
            free.add(m.group(1))
    stats = {"total": 0, "tw0": 0, "failed": 0, "written": 0, "coverH2": 0}
    f = open(outfile, "w")
    f.write("PI := [];;\n")
    for key, nm, info, V, pa, pe, fcs, tw, H, r in records(with_enum, stats):
        if key not in free:
            continue
        tree, nv = spanning_tree(V, pa)
        g, words = face_words(V, pa, fcs, tree)
        rel = [free_reduce(w) for w in words]
        f.write("Add(PI, [\"%s\", %d, %d, [%s]]);;\n" % (key, H[1], g, ",".join(gapword(w) for w in rel if w)))
        stats["written"] += 1
    f.write('''
cnt := [0, 0];;
for rr in PI do
  F := FreeGroup(rr[3]);; gg := GeneratorsOfGroup(F);;
  rels := List(rr[4], w -> Product(List(w, x -> gg[AbsInt(x)]^SignInt(x))));;
  G := F / rels;;
  S := SimplifiedFpGroup(G);;
  if Length(GeneratorsOfGroup(S)) = rr[2] and Length(RelatorsOfFpGroup(S)) = 0 then
    cnt[1] := cnt[1] + 1;
  else
    cnt[2] := cnt[2] + 1; Print("NOT_SIMPLIFIED ", rr[1], " b1=", rr[2], " ", AbelianInvariants(G), "\\n");
  fi;
od;
Print("PI1_FREE_OF_RANK_b1 ", cnt[1], " not simplified ", cnt[2], "\\n");
QUIT;
''')
    f.close()
    print(stats)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        check(sys.argv[2], sys.argv[3])
        return
    if len(sys.argv) > 1 and sys.argv[1] == "--pi1":
        pi1_check(sys.argv[2], sys.argv[3], "--no-enum" not in sys.argv)
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("meta")
    ap.add_argument("--no-enum", action="store_true")
    a = ap.parse_args()
    f = open(a.out, "w")
    f.write("COV := [];;\n")
    meta = {}
    stats = {"total": 0, "tw0": 0, "failed": 0, "written": 0, "coverH2": 0}
    for key, nm, info, V, pa, pe, fcs, tw, H, r in records(not a.no_enum, stats):
        meta[key] = dict(name=nm, V=V, tw=tw, H=[H[0], H[1], list(H[2]), H[3]], src=info.get("src"))
        f.write("Add(COV, [\"%s\", %d, %d, %d, [%s], %s, %s, %d, [%s]]);;\n" % (
            key, tw, V, r["g"], ",".join(gapword(w) for w in r["orb"] if w), gapword(r["wgen"]),
            gapword(r["twisted"]), r["g2"], ",".join(gapword(w) for w in r["cov"] if w)))
        stats["written"] += 1
    f.close()
    json.dump(meta, open(a.meta, "w"))
    print(stats)


if __name__ == "__main__":
    main()
