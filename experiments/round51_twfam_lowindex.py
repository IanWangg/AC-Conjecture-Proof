#!/usr/bin/env python3
"""Round 51 twfam: write a GAP script that searches the transitive permutation actions of G_w = <x, y | w> of degree
DMIN..DMAX (LowIndexSubgroupsFpGroup) for one in which t = XYYYXyy and T = xxxxxyy have different cycle types (so t is
conjugate to neither T nor T^-1 in G_w).  Each separating action is printed as a line in the
experiments/round36_coord_sepcheck.py PERM format (0-based images, i -> i^g, words read left to right):
  PERM CLS W XYYYXyy xxxxxyy n ximg yimg
Usage: python3 round51_twfam_lowindex.py WORDFILE CLS DMIN DMAX [FIRSTONLY] > script.g ; gap -q -o 2g script.g < /dev/null
(WORDFILE: the last token of the first non-comment line is the relator.)"""
import sys


def main():
    path, cls, dmin, dmax = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    first = len(sys.argv) > 5 and sys.argv[5] == '1'
    w = None
    for ln in open(path):
        if ln.strip() and not ln.startswith('#'):
            w = ln.split()[-1]
            break
    print('SetPrintFormattingStatus("*stdout*", false);')
    print('F := FreeGroup("a","b");; a := F.1;; b := F.2;;')
    print('wordOf := function(s) local w, c; w := One(F); for c in s do if c = \'x\' then w := w*a; '
          'elif c = \'X\' then w := w*a^-1; elif c = \'y\' then w := w*b; else w := w*b^-1; fi; od; return w; end;;')
    print('Wstr := "%s";;' % w)
    print('G := F / [wordOf(Wstr)];; T := wordOf("xxxxxyy");; t := wordOf("XYYYXyy");; found := false;;')
    print('for d in [%d..%d] do' % (dmin, dmax))
    print('  if %s and found then break; fi;' % ('true' if first else 'false'))
    print('  L := LowIndexSubgroupsFpGroup(G, d);; n := 0;;')
    print('  for H in L do if Index(G, H) = d then')
    print('    hom := FactorCosetAction(G, H);; gx := Image(hom, G.1);; gy := Image(hom, G.2);;')
    print('    pT := MappedWord(T, [a, b], [gx, gy]);; pt := MappedWord(t, [a, b], [gx, gy]);;')
    print('    if SortedList(CycleLengths(pT, [1..d])) <> SortedList(CycleLengths(pt, [1..d])) then')
    print('      found := true;; n := n + 1;;')
    print('      Print("PERM ", "%s", " ", Wstr, " XYYYXyy xxxxxyy ", d, " ", JoinStringsWithSeparator(List(ListPerm(gx, d) - 1, String), ","), '
          '" ", JoinStringsWithSeparator(List(ListPerm(gy, d) - 1, String), ","), "  # |image| = ", Size(Image(hom)), "\\n");' % cls)
    print('    fi;')
    print('  fi; od;')
    print('  Print("# degree ", d, ": ", Length(L), " subgroups of index <= ", d, ", separating actions of degree ", d, ": ", n, "\\n");')
    print('od;')
    print('QUIT;')


if __name__ == '__main__':
    main()
