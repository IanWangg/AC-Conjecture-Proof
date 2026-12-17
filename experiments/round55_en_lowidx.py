#!/usr/bin/env python3
"""Round 55 en (research/round-55-en.md §1): all transitive actions of G_W = <x, y | W> (or of a group with several
relators) of degree <= D (GAP LowIndexSubgroupsFpGroup), with the image group identified, and for every candidate t
whether the action separates t from s^{+-1}:  'C' = cycle types of t and s differ (t not conjugate to s^{+-1} in S_d),
'K' = same cycle type but t is not conjugate to s or s^-1 inside the image group H (GAP IsConjugate), '-' = t is
conjugate to s or s^-1 in H (no separation), 'k' = t maps to the identity but s does not (a quotient killing t).
usage: round55_en_lowidx.py PAIRS D OUT.g [EXTRA_RELATORS]   (PAIRS lines 'W s t1 t2 ...'; EXTRA_RELATORS comma-separated
words added to every presentation, e.g. the nu-image of W for G-bar_W)
then: gap -q -o 4g OUT.g < /dev/null"""
import sys
def gw(w):
    if not w: return 'One(F)'
    return '*'.join({'x': 'F.1', 'X': 'F.1^-1', 'y': 'F.2', 'Y': 'F.2^-1'}[c] for c in w)
pairs = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
D = int(sys.argv[2]); out = open(sys.argv[3], 'w')
extra = sys.argv[4].split(',') if len(sys.argv) > 4 and sys.argv[4] else []
out.write('F := FreeGroup("x", "y");;\n')
out.write('''PrintSep := function(W, s, ts, rels, D)
  local G, L, H, hom, img, a, b, d, sg, line, t, tg, ct, cs, res, nsep, id, name;
  G := F / rels;
  L := LowIndexSubgroupsFpGroup(G, D);
  for H in L do
    d := Index(G, H);
    if d = 1 then continue; fi;
    hom := FactorCosetAction(G, H);
    img := Image(hom);
    a := Image(hom, G.1); b := Image(hom, G.2);
    sg := MappedWord(s, GeneratorsOfGroup(F), [a, b]);
    cs := ShallowCopy(CycleLengths(sg, [1..d])); Sort(cs);
    res := ""; nsep := 0;
    for t in ts do
      tg := MappedWord(t, GeneratorsOfGroup(F), [a, b]);
      ct := ShallowCopy(CycleLengths(tg, [1..d])); Sort(ct);
      if tg = () and sg <> () then Append(res, "k"); nsep := nsep + 1;
      elif ct <> cs then Append(res, "C"); nsep := nsep + 1;
      elif not IsConjugate(img, tg, sg) and not IsConjugate(img, tg, sg^-1) then Append(res, "K"); nsep := nsep + 1;
      else Append(res, "-"); fi;
    od;
    if d <= 30 then id := TransitiveIdentification(img); else id := 0; fi;
    if Size(img) < 10^7 then name := StructureDescription(img); else name := "big"; fi;
    Print("ACT ", W, " deg ", d, " T ", d, "_", id, " order ", Size(img), " ", name, " sep ", nsep, " ", res, " x ", ListPerm(a, d) - 1, " y ", ListPerm(b, d) - 1, "\\n");
  od;
  Print("END ", W, " subgroups ", Length(L), "\\n");
end;;
''')
for f in pairs:
    W, s, ts = f[0], f[1], f[2:]
    rels = [gw(W)] + [gw(e) for e in extra]
    out.write('PrintSep("%s", %s, [%s], [%s], %d);\n' % (W, gw(s), ', '.join(gw(t) for t in ts), ', '.join(rels), D))
out.write('QUIT;\n')
