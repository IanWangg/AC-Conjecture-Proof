#!/usr/bin/env python3
"""Round 56 `stable` (research/round-56-stable.md, section 2): compare hom-count fingerprints of Gamma at the two ends
of one-move edges (the check of Theorem 2.1: a twist-preserving L~ preserves Gamma).

  python3 -I -B round56_stable_edgecmp.py SRCFP EDGESRC NBRFP
      SRCFP: output of round56_stable_epi.cpp for the source class list (first field = row of the class);
      EDGESRC: one line 'row KIND' per edge (the source row and the move kind), in the order of NBRFP;
      NBRFP: output of round56_stable_epi.cpp for the edge targets (one line per edge, same order).
      For every edge the counts |Hom(Gamma, G)| ('homs=') of the groups present in both files are compared; prints
      the tally by (kind, equal) and every mismatch.
  python3 -I -B round56_stable_edgecmp.py --sample PRES EDGESRC N SEED OUT     (N random presentation blocks of PRES
      with their EDGESRC lines -> OUT.pres, OUT.src)
  python3 -I -B round56_stable_edgecmp.py --sample-lt LT EDGESRC N SEED OUT   (N random lines of a class list with
      their EDGESRC lines -> OUT.lt, OUT.src)
"""
import random
import sys
from collections import Counter


def fp(line):
    """{group: homs} from one output line of round56_stable_epi.cpp"""
    f = line.split('|')[0].split()
    out = {}
    for i, x in enumerate(f):
        if x.startswith('homs=') and i > 0:
            out[f[i - 1]] = int(x[5:])
    return int(f[0]), out


def main():
    a = sys.argv[1:]
    if a[0] == '--sample':
        pres, src, n, seed, out = a[1], a[2], int(a[3]), int(a[4]), a[5]
        blocks, cur = [], None
        for l in open(pres):
            if l.startswith('P '):
                cur = [l]
                blocks.append(cur)
            else:
                cur.append(l)
        S = [l for l in open(src) if l.strip()]
        assert len(S) == len(blocks)
        random.seed(seed)
        pick = sorted(random.sample(range(len(blocks)), n))
        open(out + '.pres', 'w').writelines(x for j in pick for x in blocks[j])
        open(out + '.src', 'w').writelines(S[j] for j in pick)
        return
    if a[0] == '--sample-lt':
        lt, src, n, seed, out = a[1], a[2], int(a[3]), int(a[4]), a[5]
        L = [l for l in open(lt) if l.strip()]
        S = [l for l in open(src) if l.strip()]
        assert len(S) == len(L)
        random.seed(seed)
        pick = sorted(random.sample(range(len(L)), n))
        open(out + '.lt', 'w').writelines(L[j] for j in pick)
        open(out + '.src', 'w').writelines(S[j] for j in pick)
        return
    srcfp, edges, nbrfp = a[0], a[1], a[2]
    src = dict(fp(l) for l in open(srcfp) if l.strip())
    E = [l.split() for l in open(edges) if l.strip()]
    N = [fp(l)[1] for l in open(nbrfp) if l.strip()]
    assert len(E) == len(N), (len(E), len(N))
    tally = Counter()
    groups = Counter()
    bad = 0
    for (row, kind), nb in zip(E, N):
        s = src[int(row)]
        common = sorted(set(s) & set(nb))
        eq = all(s[g] == nb[g] for g in common)
        tally[(kind, eq)] += 1
        groups[tuple(common)] += 1
        if not eq:
            bad += 1
            if bad <= 20:
                print('MISMATCH row %s %s: %s vs %s' % (row, kind, s, nb))
    print('edges %d, groups compared %s, tally %s, mismatches %d' % (len(E), dict(groups), dict(tally), bad))


if __name__ == '__main__':
    main()
