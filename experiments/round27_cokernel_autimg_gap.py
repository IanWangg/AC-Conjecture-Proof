"""Round 27 / cokernel: GAP test of the 7 Baumslag-type coordinates against AUTOMORPHIC images of
the open F2'' classes (round27_cokernel_unit_gap.py tests only the 8 signed-permutation frames).

For each representative R and each image alpha(R) (BFS over the Nielsen generators of
round27_cokernel_bg.AUTS, depth D, length <= MAXLEN), and each coordinate (s, p) of
results/round27_cokernel_bglike_list_c24.txt, enumerate cosets of <p> in <x,y | s, alpha(R)^m>.
Index 1 PROVES the quotient cyclic, so TH05 applies to the tower <alpha(R)^m>, hence (Aut-closure)
to <R^m>.  A failed enumeration is inconclusive.

Usage: python3 -B experiments/round27_cokernel_autimg_gap.py D MAXLEN m MAXCOSETS R1 R2 ... > t.g
       nice -n 10 gap -q -o 2g t.g < /dev/null
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('bgmod', os.path.join(HERE, 'round27_cokernel_bg.py'))
BG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BG)


def gapword(w):
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[c] for c in w) if w else 'One(F)'


def images(R, depth, maxlen):
    start = BG.canon(R)
    seen = {start: 'id'}
    frontier = [start]
    for _ in range(depth):
        nf = []
        for w in frontier:
            for name, img in BG.AUTS.items():
                u = BG.canon(BG.apply_aut(img, w))
                if len(u) <= maxlen and u not in seen:
                    seen[u] = seen[w] + '.' + name
                    nf.append(u)
        frontier = nf
    return seen


def main():
    depth, maxlen, m, maxc = map(int, sys.argv[1:5])
    reps = sys.argv[5:]
    coords = [l.split() for l in open(os.path.join(HERE, '..', 'results',
              'round27_cokernel_bglike_list_c24.txt')) if l.strip() and not l.startswith('#')]
    rows = []
    for R in reps:
        for u, path in images(R, depth, maxlen).items():
            for s, p in coords:
                rows.append('[ "%s %s %s %s", %s, %s, %s ]' % (R, s, u, path, gapword(s), gapword(p), gapword(u)))
    print('F := FreeGroup("x","y");; x := F.1;; y := F.2;;')
    print('L := [\n' + ',\n'.join(rows) + '\n];;')
    print('hits := 0;; fails := 0;;')
    print('for e in L do')
    print('  ct := CosetTableFromGensAndRels([x,y], [e[2], e[4]^%d], [e[3]] : max := %d, silent := true);' % (m, maxc))
    print('  if ct = fail then fails := fails + 1;')
    print('  elif Length(ct[1]) = 1 then hits := hits + 1; Print("INDEX1 ", e[1], "\\n"); fi;')
    print('od;')
    print('Print("depth=%d maxlen=%d m=%d max=%d tested ", Length(L), " index1 ", hits, " failed ", fails, "\\n");'
          % (depth, maxlen, m, maxc))
    print('QUIT;')


if __name__ == '__main__':
    main()
