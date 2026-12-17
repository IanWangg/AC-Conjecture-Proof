"""Round 57 `stable` (research/round-57-stable.md, section 4): types (A5, PSL(2,7)) of the returns of the
N-excursions from three members each of E562's types I and II (comp57 output e562_I_II_up.ret; the distinct returns
e562x_ret.lt, typed by epi56 in two parts e562x_ret.fp (entries 1-10100) and e562x_rest.fp (10101-)).

  python3 -I -B round57_stable_e562x.py AN_DIR
"""
import collections
import sys

an = sys.argv[1]
L = [l.strip() for l in open(an + '/e562x_ret.lt') if l.strip()]
F = [l.split() for l in open(an + '/e562x_ret.fp') if l.strip()] + \
    [l.split() for l in open(an + '/e562x_rest.fp') if l.strip()]
assert len(L) == len(F), (len(L), len(F))
for i, f in enumerate(F):
    assert int(f[0]) == i + 1, (i, f[:3])
name = {('616', '1', '0'): 'I', ('736', '4', '1'): 'II', ('496', '1', '2'): 'III', ('736', '4', '2'): 'IV',
        ('1216', '7', '2'): 'V', ('496', '2', '4'): 'VI', ('1216', '8', '3'): 'VII', ('376', '1', '3'): 'VIII'}
typ = {}
full = 0
for l, f in zip(L, F):
    i = f.index('A5')
    j = f.index('L27')
    t = (f[i + 1].split('=')[1], f[i + 3].split('=')[1], f[j + 3].split('=')[1])
    typ[l] = name.get(t, 'A5 %s/%s L27 %s' % t)
    full += f[-1] == 'full'
print('typed', len(F), 'complete counts', full)
print('distinct returns by type', dict(collections.Counter(typ.values()).most_common()))
comp = collections.defaultdict(collections.Counter)
sig = {}
kinds = collections.Counter()
low = 0
for l in open(an + '/e562_I_II_up.ret'):
    f = l.split()
    if f[0] == 'R':
        row = int(f[1])
        kinds[(f[3], int(f[4]))] += 1
        if int(f[4]) <= 1:
            low += 1
            continue
        comp[row][typ[' '.join(f[4:])]] += 1
    elif f[0] == 'S':
        sig[int(f[1])] = (f[2], f[3])
print('returns by (kind, tw)', dict(kinds), 'tw<=1', low)
print('components', len(comp), 'types per component', dict(collections.Counter(len(c) for c in comp.values())))
print('component type sets', dict(collections.Counter(tuple(sorted(c)) for c in comp.values())))
side = collections.defaultdict(list)
for r, c in comp.items():
    if len(c) == 1:
        side[list(c)[0]].append(r)
for t, rows in sorted(side.items()):
    comp_rows = [r for r in rows if sig[r][1] == 'complete=1']
    ms = sorted(int(sig[r][0].split('=')[1]) for r in comp_rows)
    print('side', t, 'components', len(rows), 'complete', len(comp_rows), 'members of complete: min', ms[0] if ms else '-',
          'max', ms[-1] if ms else '-',
          'returns (distinct per component)', sum(sum(comp[r].values()) for r in rows))
