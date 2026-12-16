#!/usr/bin/env python3
"""Round 54 `stable` (research/round-54-stable.md, section 4): quotient types of low-tw classes by GAP.

For every class line "tw V code" it builds Gamma(P) and generators of H_Sigma with Round 48's `structure`
(experiments/round48_stable_bdry.py, unchanged), simplifies the presentation (IsomorphismSimplifiedFpGroup, the
H_Sigma generators mapped through the isomorphism), and for each target group G lists all epimorphisms
Gamma ->> G up to automorphisms of G (GQuotients) and the order of rho(H_Sigma) for each.  P is in Q_G iff some
order is < |G| (an epimorphism with proper boundary image: by Round 48's Theorem D a certificate, the action of G
on the cosets of a maximal subgroup containing rho(H_Sigma)).

Groups (GAP constructors, all permutation groups): A5 = AlternatingGroup(5), S5 = SymmetricGroup(5),
PSL(2,7) = PSL(2,7) (order 168, on 8 points), PSL(2,8) = PSL(2,8) (504, on 9 points), PSL(2,11) = PSL(2,11) (660, on
12 points), A6 = AlternatingGroup(6).  These are the simple groups PSL(2,q) themselves (not SL or GL images).

  python3 -B round54_stable_gq.py LT OUT.g [--groups A5,S5,L27,L28,L211,A6] [--start K] ; gap -q -o 2g OUT.g < /dev/null
Output per class: "GQ i [name, |G|, #epis, #proper, [orders]] ..."
Each GQuotients call runs under CALL_WITH_CATCH (with BreakOnError := false).  In GAP 4.12.1 GQuotients can stop
with "no 1st choice method found for ReversedOp" (lib/grpfp.gi, the excluded-orders test before the coset
enumeration); the script then repeats the call on isomorphic presentations obtained by an invertible substitution
of the generators (k = 3: x1 -> y1 y2; k = 1: reversed order; k = 2: all inverted; the H_Sigma words carried along)
and marks the entry name with "*k" (name "!" with -1 entries if all fail).
--start K skips the classes before line K (numbering is kept).
--perclass: OUT.g is a prefix; one file OUT.g_i.g per class (header, the class, QUIT), so that every class can run
in its own GAP process under an external time limit; every group's entry is also printed at once as a line
"GQT i name [...]" (so a time limit keeps the groups finished before it).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round48_stable_bdry import structure  # noqa: E402

GROUPS = {'A5': 'AlternatingGroup(5)', 'S5': 'SymmetricGroup(5)', 'L27': 'PSL(2,7)', 'L28': 'PSL(2,8)',
          'L211': 'PSL(2,11)', 'A6': 'AlternatingGroup(6)'}

lt, outg = sys.argv[1], sys.argv[2]
names = sys.argv[sys.argv.index('--groups') + 1].split(',') if '--groups' in sys.argv else list(GROUPS)
start = int(sys.argv[sys.argv.index('--start') + 1]) if '--start' in sys.argv else 1
perclass = '--perclass' in sys.argv
out = open(outg if not perclass else outg + '_header.g', 'w')
header = []
out.write('SetInfoLevel(InfoWarning, 0);\nBreakOnError := false;;\n')
out.write('T := 0;; epis := 0;; ords := 0;; r := 0;;\nTG := [%s];;\nTN := [%s];;\n' % (', '.join(GROUPS[n] for n in names), ', '.join('"%s"' % n for n in names)))
out.write('RunT := function(S, hsS, T) local epis, ords;\n  epis := GQuotients(S, T);\n'
          '  ords := List(epis, e -> Size(Subgroup(T, List(hsS, x -> Image(e, x)))));\n'
          '  return [Length(epis), Number(ords, o -> o < Size(T)), ords];\nend;;\n')
out.write('Variant := function(S, hsS, k) local fg, n, F2, y, imgs, S2, ys, hs2;\n'
          '  fg := FreeGeneratorsOfFpGroup(S);; n := Length(fg);; F2 := FreeGroup(n);; y := GeneratorsOfGroup(F2);;\n'
          '  if k = 1 then imgs := Reversed(y);\n  elif k = 2 then imgs := List(y, x -> x^-1);\n'
          '  elif n >= 2 then imgs := Concatenation([y[1] * y[2]], y{[2..n]});\n  else imgs := y; fi;\n'
          '  S2 := F2 / List(RelatorsOfFpGroup(S), r -> MappedWord(r, fg, imgs));;\n'
          '  ys := List(imgs, w -> MappedWord(w, y, GeneratorsOfGroup(S2)));;\n'
          '  hs2 := List(hsS, h -> MappedWord(UnderlyingElement(h), fg, ys));;\n  return [S2, hs2];\nend;;\n'
          'vv := 0;; ok := false;;\n')
out.close()
header = open(outg if not perclass else outg + '_header.g').read()
out = open(outg, 'w') if not perclass else None
if not perclass:
    out.write(header)
for i, line in enumerate(open(lt)):
    p = line.split()
    if not p or i + 1 < start:
        continue
    code = []
    for t in p[2:]:
        if not t.lstrip('-').isdigit():
            break
        code.append(t)
    st = structure(' '.join(code))
    if perclass:
        out = open('%s_%d.g' % (outg, i + 1), 'w')
        out.write(header)
    n = st['ngen']
    out.write('F := FreeGroup(%d);; g := GeneratorsOfGroup(F);;\n' % n)
    out.write('w := function(l) return Product(List(l, x -> g[AbsInt(x)]^SignInt(x)), One(F)); end;;\n')
    out.write('G := F / List(%s, w);; hs := List(%s, w);;\n' % (st['rels'], st['hgens']))
    out.write('iso := IsomorphismSimplifiedFpGroup(G);; S := Range(iso);;\n')
    out.write('hsG := List(hs, x -> MappedWord(x, g, GeneratorsOfGroup(G)));;\n')
    out.write('hsS := List(hsG, x -> Image(iso, x));;\n')
    out.write('res := [];;\n')
    out.write('for j in [1..Length(TG)] do\n  T := TG[j];; r := CALL_WITH_CATCH(RunT, [S, hsS, T]);;\n'
              '  if r[1] = true then Add(res, Concatenation([TN[j], Size(T)], r[2]));\n'
              '  else ok := false;;\n    for k in [3, 1, 2] do\n      if not ok then\n'
              '        vv := Variant(S, hsS, k);; r := CALL_WITH_CATCH(RunT, [vv[1], vv[2], T]);;\n'
              '        if r[1] = true then Add(res, Concatenation([Concatenation(TN[j], "*", String(k)), Size(T)], r[2]));; ok := true;; fi;\n'
              '      fi;\n    od;\n'
              '    if not ok then Add(res, [Concatenation(TN[j], "!"), Size(T), -1, -1, []]);; fi;\n  fi;\n'
              '  Print("GQT %d ", res[Length(res)], "\\n");\nod;\n' % (i + 1))
    out.write('Print("GQ %d tw=%s V=%s ngen=", Length(GeneratorsOfGroup(S)), " ", res, "\\n");\n' % (i + 1, p[0], p[1]))
    if perclass:
        out.write('QUIT;\n')
        out.close()
if not perclass:
    out.write('QUIT;\n')
    out.close()
