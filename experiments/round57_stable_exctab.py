#!/usr/bin/env python3
"""Round 57 `stable` (research/round-57-stable.md, section 3): tables of excursion returns.

  python3 -I -B round57_stable_exctab.py RET RETLT RETTYPES [--src NBR INFO STARTS]

RET       comp57 output ('R row depth kind tw V code' lines and 'S row members=.. complete=.. returns=..' lines);
RETLT     the distinct returned classes ('tw V code' lines, tw <= 2) in the order of RETTYPES;
RETTYPES  epi56 output for RETLT (the type of a class is its A5 field 'homs=' and 'epis/Aut=', and, when present,
          the epis/Aut of a second group);
--src     the one-move file the excursion starts were cut from (nbr56 output 'srcrow kind tw V code'), the type of
          each source row (one line per source row, type in the last field) and the start list of comp57: then the
          returns are tabulated by (type of the source member, tw of the start).
Prints: returns by kind and tw; the number of distinct return types per start (component); and the type table.
"""
import collections
import sys


def typeof(f):
    i = f.index('A5')
    t = f[i + 1].split('=')[1] + '/' + f[i + 3].split('=')[1]
    rest = [x for x in f[i + 4:] if x.startswith('epis/Aut=')]
    if rest:
        t += '|' + rest[0].split('=')[1]
    return t


def main():
    a = sys.argv[1:]
    ret, retlt, rettypes = a[0], a[1], a[2]
    lt = [l.strip() for l in open(retlt) if l.strip()]
    ty_lines = [l.split() for l in open(rettypes) if l.strip()]
    assert len(lt) == len(ty_lines), (len(lt), len(ty_lines))
    ty = {l: typeof(f) for l, f in zip(lt, ty_lines)}
    src = None
    if '--src' in a:
        k = a.index('--src')
        nbr, info, starts = a[k + 1], a[k + 2], a[k + 3]
        rtype = {i + 1: l.split()[-1] for i, l in enumerate(open(info)) if l.strip()}
        src = collections.defaultdict(set)
        for l in open(nbr):
            f = l.split()
            src[' '.join(f[2:])].add(rtype[int(f[0])])
        st = [l.strip() for l in open(starts) if l.strip()]
    kinds = collections.Counter()
    per = collections.defaultdict(collections.Counter)
    table = collections.defaultdict(collections.Counter)
    low = 0
    for l in open(ret):
        if not l.startswith('R'):
            continue
        f = l.split()
        row, kind, tw = int(f[1]), f[3], int(f[4])
        kinds[(kind, tw)] += 1
        if tw <= 1:
            low += 1
            continue
        code = ' '.join(f[4:])
        t = ty[code]
        per[row][t] += 1
        if src is not None:
            s = st[row - 1]
            for stype in src[s]:
                table[(stype, int(s.split()[0]))][t] += 1
    print('returns by (kind, tw):', dict(sorted(kinds.items())))
    print('returns with tw <= 1:', low)
    print('distinct return types per component:', dict(collections.Counter(len(c) for c in per.values())))
    alltypes = collections.Counter()
    for l in lt:
        alltypes[ty[l]] += 1
    print('distinct returned tw-2 classes by type:', dict(alltypes.most_common()))
    if src is not None:
        for (stype, tw), c in sorted(table.items(), key=lambda x: (x[0][0], x[0][1])):
            print('from type %s via tw %d: %s' % (stype, tw, dict(c.most_common())))


if __name__ == '__main__':
    main()
