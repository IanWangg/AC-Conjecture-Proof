"""Round 27 / cokernel: GAP test of the Delta = 1 coordinates of AK(3) against a tower <x,y | R^m>.

For a census coordinate s (Alexander polynomial 1, so G_s' is perfect) and Q = <x,y | R^m> with
R in F2', the quotient M = Q/<<s>> = <x,y | s, R^m> has M^ab = Z and M' perfect; M is metabelian
iff M is cyclic iff the image of a word p with ev(p) complementary to ev(s) generates M.  A coset
enumeration of <p> that closes with index 1 PROVES M cyclic; then TH05 Theorem 1+ (Lean
pair_metabelian_cokernel), applied to a pair (s, t) ~AC AK(3) from the census path, shows that
<x,y | R^m> does not obstruct AK(3).  A failed enumeration (coset limit) is inconclusive.

Usage:
  python3 -B experiments/round27_cokernel_unit_gap.py UNITLIST R m MAXCOSETS [FIRST LAST] [--frames] > test.g
  gap -q -o 2g test.g < /dev/null
UNITLIST lines: "s p" (from the census; s = relator, p = complementary word); lines starting
with # are ignored.  Lists used in Round 27: results/round27_cokernel_unit_list_c24.txt (all 1,564),
results/round27_cokernel_unit_neither_c24.txt (693 non-ascending), results/round27_cokernel_bglike_list_c24.txt (7).
"""
import sys


def gapword(w):
    if not w:
        return 'One(F)'
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[c] for c in w)


SYMS = [dict(zip('xXyY', im)) for im in
        ('xXyY', 'XxyY', 'xXYy', 'XxYy', 'yYxX', 'YyxX', 'yYXx', 'YyXx')]


def main():
    args = sys.argv[1:]
    frames = '--frames' in args
    if frames:
        args.remove('--frames')
    path, R, m, maxc = args[0], args[1], int(args[2]), int(args[3])
    pairs = [l.split() for l in open(path) if l.strip() and not l.startswith('#')]
    if len(args) > 5:
        pairs = pairs[int(args[4]):int(args[5])]
    # with --frames, every coordinate is tested against the 8 signed-permutation images of R
    Rs = sorted(set(''.join(sg[c] for c in R) for sg in SYMS)) if frames else [R]
    print('F := FreeGroup("x","y");; x := F.1;; y := F.2;;')
    print('L := [')
    print(',\n'.join('[ "%s %s", %s, %s, %s ]' % (s, r, gapword(s), gapword(p), gapword(r))
                     for s, p in pairs for r in Rs))
    print('];;')
    print('hits := 0;; fails := 0;;')
    print('for e in L do')
    print('  ct := CosetTableFromGensAndRels([x,y], [e[2], e[4]^%d], [e[3]] : max := %d, silent := true);' % (m, maxc))
    print('  if ct = fail then fails := fails + 1;')
    print('  else Print(e[1], " index ", Length(ct[1]), "\\n"); if Length(ct[1]) = 1 then hits := hits + 1; fi; fi;')
    print('od;')
    print('Print("R=%s m=%d max=%d tested ", Length(L), " index1 ", hits, " failed ", fails, "\\n");' % (R, m, maxc))
    print('QUIT;')


if __name__ == '__main__':
    main()
