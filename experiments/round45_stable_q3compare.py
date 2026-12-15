#!/usr/bin/env python3
"""Round 45 `stable` (research/round-45-stable.md, section 3): exact comparison of the orbifolds O(Q) of B^3's tw = 2
members Q (found by round45_stable_b3walk.py) with the candidates' tw = 2 types (Round 44's type samples).

A coincidence O(Q) = O(P) forces Gamma(Q) = Gamma(P) (Gamma is the orbifold fundamental group) and M~(Q) = M~(P)
(the orientation double cover).  Two exact invariants are compared, in this order:
  1. |Hom(Gamma, A_5)| (round40_stable_a5.cpp --countonly 1 --tietze 1; the a5 output files are read here);
  2. the cover signature of M~: for k = 2..4 the sorted list of H_1 of all connected k-fold covers of M~
     (SnapPy: covers enumerated from the triangulation's fundamental group, homology by Smith normal form; no floats);
     where it agrees with a candidate type of the same A_5 count, also the degree-5 part (KMAX = 5), for both sides.
A difference in either is an exact certificate that O(Q) and O(P) are not homeomorphic.

  PYTHONPATH=PYLIB python3 -B round45_stable_q3compare.py B3WALK B3A5 TYPESDIR TYPESA5 [--kmax 5]
B3WALK: output of round45_stable_b3walk.py (lines with code=...); B3A5: the a5 output for B3WALK's codes, same order;
TYPESDIR: directory with the type samples NAME.lt (b3_*, c4_*, r107_*); TYPESA5: a5 output with '== NAME.lt' headers.
"""
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round45_stable_b3walk as BW  # noqa: E402

CNT = re.compile(r'^\d+ \d+ count=(\d+)')


def a5_counts(fn):
    """list of counts in file order; for files with '== NAME' headers a dict NAME -> list"""
    flat, by, cur = [], {}, None
    for l in open(fn):
        if l.startswith('== '):
            cur = l.split()[1]
            by[cur] = []
            continue
        m = CNT.match(l)
        if m:
            flat.append(int(m.group(1)))
            if cur is not None:
                by[cur].append(int(m.group(1)))
    return flat, by


def cover_part(M, k):
    return tuple(sorted(str(C.homology()).replace(' ', '') for C in M.covers(k)))


def main():
    walkfn, walka5, typedir, typea5 = sys.argv[1:5]
    kmax = int(sys.argv[sys.argv.index('--kmax') + 1]) if '--kmax' in sys.argv else 5
    # candidates' types (and B^3's, for the record): A5 counts and the degree <= 4 signatures of every sampled class
    _, tcounts = a5_counts(typea5)
    types = {}
    for fn in sorted(glob.glob(os.path.join(typedir, '*.lt'))):
        name = os.path.basename(fn)
        rows = [l.split() for l in open(fn) if l.strip()]
        cnts = tcounts.get(name, [])
        assert len(cnts) == len(rows), (name, len(cnts), len(rows))
        cls = []
        for f in rows:
            P = BW.poly_of(' '.join(f[2:]))
            _, vol, M = BW.geometry(P)
            cls.append({'M': M, 'parts': {k: cover_part(M, k) for k in (2, 3, 4)}})
        types[name] = (set(cnts), cls)
        print('# type %s: %d classes, A5 counts %s, %d distinct degree<=4 cover signature(s)'
              % (name, len(rows), sorted(set(cnts)), len({tuple(c['parts'][k] for k in (2, 3, 4)) for c in cls})))
    cand = {n: t for n, t in types.items() if not n.startswith('b3_')}
    cand_counts = set().union(*[c for c, _ in cand.values()])
    print('# candidate type A5 counts: %s' % sorted(cand_counts))
    # B^3 members: lazy comparison, degree by degree (a member's degree-k part is computed only when all lower
    # degrees agree with some candidate class of the same A5 count)
    wl = [l for l in open(walkfn) if 'code=' in l]
    wc, _ = a5_counts(walka5)
    assert len(wc) == len(wl), (len(wc), len(wl))
    tally = collections.Counter()
    how = collections.Counter()
    unresolved = 0
    for l, c in zip(wl, wc):
        V = int(l.split()[0][2:])
        tally[(V, c)] += 1
        if c not in cand_counts:
            how['A5 count'] += 1
            continue
        code = l.split('code=')[1].strip()
        P = BW.poly_of(code)
        _, vol, M = BW.geometry(P)
        mine = {}
        need = 0
        for name, (cs, cls) in cand.items():
            if c not in cs:
                continue
            for cl in cls:
                sep = None
                for k in range(2, kmax + 1):
                    if k not in mine:
                        mine[k] = cover_part(M, k)
                    if k not in cl['parts']:
                        cl['parts'][k] = cover_part(cl['M'], k)
                    if mine[k] != cl['parts'][k]:
                        sep = k
                        break
                if sep is None:
                    unresolved += 1
                    print('NOT SEPARATED (degree <= %d): V=%d count=%d vs %s: %s' % (kmax, V, c, name, code))
                    need = 99
                else:
                    need = max(need, sep)
        how['covers up to degree %s' % (need if need < 99 else 'UNRESOLVED')] += 1
    print('# B^3 members: %d classes; (V, A5 count): %s' % (len(wl), sorted(tally.items())))
    print('# separated from every sampled candidate type by: %s' % sorted(how.items()))
    print('# pairs not separated by A5 count and cover signatures up to degree %d: %d' % (kmax, unresolved))


if __name__ == '__main__':
    main()
