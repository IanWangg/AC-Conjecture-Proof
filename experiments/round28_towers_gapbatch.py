"""Round 28 (towers).  Usage: python3 -B experiments/round28_towers_gapbatch.py COORDS.txt DEPTH MAXLEN M MAXCOSETS R1 [R2 ...] > batch.g
then: nice -n 10 bash -c "ulimit -v 3000000; gap -q -o 2g batch.g".
GAP batch: coordinates (s, p) from a list file against automorphic images of R (depth D), m given.
Index 1 of <p> in <x,y | s, alpha(R)^m> proves the quotient cyclic (TH05 then closes <alpha(R)^m>)."""
import importlib.util, sys
spec = importlib.util.spec_from_file_location('bg', __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'round27_cokernel_bg.py'))
BG = importlib.util.module_from_spec(spec); spec.loader.exec_module(BG)
def gapword(w):
    m = {'x': 'x', 'X': 'x^-1', 'y': 'y', 'Y': 'y^-1'}
    return '*'.join(m[c] for c in w) if w else 'One(F)'
def images(R, depth, maxlen):
    start = BG.canon(R); seen = {start: 'id'}; fr = [start]
    for _ in range(depth):
        nf = []
        for w in fr:
            for name, img in BG.AUTS.items():
                u = BG.canon(BG.apply_aut(img, w))
                if len(u) <= maxlen and u not in seen:
                    seen[u] = seen[w] + '.' + name; nf.append(u)
        fr = nf
    return seen
listfile = sys.argv[1]; depth, maxlen, m, maxc = map(int, sys.argv[2:6]); reps = sys.argv[6:]
coords = [l.split() for l in open(listfile) if l.strip() and not l.startswith('#')]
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
print('  elif Length(ct[1]) = 1 then hits := hits + 1; Print("INDEX1 ", e[1], "\\n"); else Print("INDEX ", Length(ct[1]), " ", e[1], "\\n"); fi;')
print('od;')
print('Print("depth=%d maxlen=%d m=%d max=%d tested ", Length(L), " index1 ", hits, " failed ", fails, "\\n");' % (depth, maxlen, m, maxc))
print('QUIT;')
