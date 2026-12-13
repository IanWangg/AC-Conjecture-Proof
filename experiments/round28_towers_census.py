"""Round 28 (towers).  Usage: python3 -B experiments/round28_towers_census.py QUEUE_FILE CAP   (QUEUE_FILE = DIR/queue.bin of a free round26_qn_bfs.cpp run)
Census with Magnus-Moldavanskii classification: BS-type (two syllables), Delta=1 non-ascending."""
import os, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round27_cokernel_coord_census import read_queue, canon, alexander, ev
from round27_cokernel_sigma import sides
from round28_towers_mm import mm, fmt

def main():
    path, cap = sys.argv[1], int(sys.argv[2])
    rel = set()
    for A, B in read_queue(path, cap):
        rel.add(canon(A)); rel.add(canon(B))
    print('distinct relators %d' % len(rel))
    bs = []; unit_ne = []; unit_asc = 0
    for s in sorted(rel, key=lambda w: (len(w), w)):
        syl = mm(s)[0]
        if len(syl) == 2:
            bs.append((s, syl))
        D = alexander(s)
        if len(D) == 1:
            a, b = sides(s)
            if a or b: unit_asc += 1
            else: unit_ne.append((s, syl))
    print('BS-type (two MM syllables): %d' % len(bs))
    tally = Counter()
    for s, syl in bs:
        p, q = sorted([abs(syl[0][1]), abs(syl[1][1])])
        tally[(p, q, syl[0][1] * syl[1][1] > 0)] += 1
    for k, v in sorted(tally.items()):
        print('   BS(%d,%s%d): %d' % (k[0], '-' if k[2] else '', k[1], v))
    for s, syl in bs[:40]:
        print('   %-30s len %2d  %s' % (s, len(s), fmt(syl)))
    print('Delta=1: ascending %d, non-ascending %d' % (unit_asc, len(unit_ne)))
    for s, syl in unit_ne[:80]:
        print('   %-30s len %2d  %s' % (s, len(s), fmt(syl)))

main()
