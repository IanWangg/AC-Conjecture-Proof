#!/usr/bin/env python3
"""Round 25 (towers track): tables of the report from results/round25_towers_tower_raw.txt.

Parses the consolidated raw outputs of round25_towers_fgbfs (PRES / PRESMIN / GROUP / LENHIST lines),
round25_towers_bidir (BIDIR lines) and round25_towers_bidir2 (BIDIR2 lines, TRIPLE headers) and
prints the markdown tables of research/round-25-towers.md:
  growth  : exact d along research-e's 2-group chain P_c^{(2)}, c = 1..6, and P_c^{(3)}, c = 1..4
  lpq     : lower exponent-p central quotients
  psl     : PSL_2(F_17) images of Q_8 and their lifts to PSL_2(Z/289); PSL_2(F_13) images of Q_7
  stats   : rotation/inversion-minimized distances: AK(3) against all unimodular length-13 pairs
            and against the distinct AC-trivial length-13 controls
  checks  : agreement of the independent implementations
  ctower  : congruence towers to level p^4 (elliptic and generic markings) against the free products
            <x,y | x^m, y^k> and F; needs results/round25_towers_congruence.txt as a second file
  ctchecks: agreement checks for ctower
Usage: python3 experiments/round25_towers_tables.py results/round25_towers_tower_raw.txt
                                                     [results/round25_towers_congruence.txt] [table ...]
"""
import sys, collections

NAMED = ['AK3', 'AK2', 'AK1', 'MS3', 'AK4', 'C4', 'C3', 'P1', 'P2', 'K9pm', 'K10bs', 'K12w', 'K12t',
         'K17bs', 'CTRL0', 'CTRL1', 'CTRL2', 'CTRL3', 'CTRL4', 'CTRL5']


def parse(path):
    secs = collections.OrderedDict()
    cur = None
    for line in open(path):
        if line.startswith('### SECTION'):
            cur = line.split()[2]
            secs[cur] = {'d': {}, 'ds': {}, 'dmin': {}, 'dsmin': {}, 'group': None, 'lenhist': None,
                         'triples': collections.OrderedDict(), 'raw': []}
            continue
        if cur is None or line.startswith('###'):
            continue
        s = secs[cur]
        s['raw'].append(line)
        p = line.split()
        if not p:
            continue
        if p[0] == 'GROUP':
            s['group'] = (p[p.index('order') + 1], p[p.index('ecc_d') + 1], p[p.index('ecc_dstar') + 1])
        elif p[0] == 'PRES':
            s['d'][p[1]] = p[5]
            s['ds'][p[1]] = p[7]
        elif p[0] == 'PRESMIN':
            s['dmin'][p[1]] = int(p[3])
            s['dsmin'][p[1]] = int(p[5])
        elif p[0] == 'LENHIST_dmin':
            s['lenhist'] = list(map(int, p[1:]))
        elif p[0] == 'TRIPLE':
            tcur = '%s,%s,%s' % (p[1], p[2], p[3])
            s['triples'][tcur] = {}
            s['_t'] = tcur
        elif p[0] == 'FREEPROD':
            # FREEPROD name d v ... | FREEPROD name d >= v ...
            val = p[3] if p[3] != '>=' else '>=' + p[4]
            if '_t' in s:
                s['triples'][s['_t']].setdefault('_fp', {})[p[1]] = val
            else:
                s['d'][p[1]] = val
        elif p[0] in ('BIDIR', 'BIDIR2'):
            # BIDIR P_c^(2) name d v ... | BIDIR2 name d v ...
            k = 2 if p[0] == 'BIDIR' else 1
            name, val = p[k], p[k + 2]
            if val == '>=':
                val = '>=' + p[k + 3]
            if '_t' in s:
                s['triples'][s['_t']][name] = val
            else:
                s['d'][name] = val
    return secs


def growth(S):
    cols = [('P1_2', 'c=1'), ('P2_2', 'c=2'), ('P3_2', 'c=3'), ('P4_2', 'c=4'), ('P5_2', 'c=5'), ('P6_2', 'c=6')]
    print('Exact d (research-e instructions) along P_c^{(2)} (orders 2^2, 2^5, 2^7, 2^13, 2^19, 2^30):\n')
    print('| pair | ' + ' | '.join(c for _, c in cols) + ' |')
    print('|---|' + '---:|' * len(cols))
    for n in NAMED:
        print('| %s | ' % n + ' | '.join(S[k]['d'].get(n, '—') for k, _ in cols) + ' |')
    cols = [('L3_1', 'c=1'), ('P2_3', 'c=2'), ('P3_3', 'c=3'), ('P4_3', 'c=4')]
    print('\nExact d along P_c^{(3)} (orders 3^2, 3^3, 3^7, 3^10):\n')
    print('| pair | ' + ' | '.join(c for _, c in cols) + ' |')
    print('|---|' + '---:|' * len(cols))
    for n in NAMED:
        print('| %s | ' % n + ' | '.join(S[k]['d'].get(n, '—') for k, _ in cols) + ' |')


def lpq(S):
    cols = [('P1_2', '(2,1)'), ('L2_2', '(2,2)'), ('L2_3', '(2,3)'), ('L3_1', '(3,1)'), ('L3_2', '(3,2)')]
    print('Exact d / d* in the lower exponent-p central quotients F/lambda_{c+1}(F) (p,c):\n')
    print('| pair | ' + ' | '.join('%s, order %s, ecc %s/%s' % (c, S[k]['group'][0], S[k]['group'][1], S[k]['group'][2]) for k, c in cols) + ' |')
    print('|---|' + '---:|' * len(cols))
    for n in NAMED:
        print('| %s | ' % n + ' | '.join('%s/%s' % (S[k]['d'].get(n, '—'), S[k]['ds'].get(n, '—')) for k, _ in cols) + ' |')


def psl(S):
    keys17 = [k for k in S if k.startswith('PSL17_')]
    keys13 = [k for k in S if k.startswith('PSL13_')]
    l2 = S['PSL289']['triples']
    print('PSL_2(F_17) images of Q_8 (level 1, exact d/d* by full BFS) and their lifts to PSL_2(Z/289) (level 2, exact d by bidirectional BFS):\n')
    hdr = []
    for k in keys17:
        t = ','.join(k.split('_')[1:])
        hdr.append((k, t))
    print('| pair | ' + ' | '.join('(%s): 17 / 289' % t for _, t in hdr) + ' |')
    print('|---|' + '---:|' * len(hdr))
    for n in NAMED:
        cells = []
        for k, t in hdr:
            a = '%s/%s' % (S[k]['d'].get(n, '—'), S[k]['ds'].get(n, '—'))
            b = l2.get(t, {}).get(n, '—') if t in l2 else '—'
            cells.append('%s ; %s' % (a, b))
        print('| %s | ' % n + ' | '.join(cells) + ' |')
    print('\nPSL_2(F_13) images of Q_7 (exact d/d*):\n')
    print('| pair | ' + ' | '.join('(%s)' % ','.join(k.split('_')[1:]) for k in keys13) + ' |')
    print('|---|' + '---:|' * len(keys13))
    for n in NAMED:
        print('| %s | ' % n + ' | '.join('%s/%s' % (S[k]['d'].get(n, '—'), S[k]['ds'].get(n, '—')) for k in keys13) + ' |')


def stats(S):
    print('Rotation/inversion-minimized distance dmin: AK(3) against all classes of unimodular pairs of cyclic words '
          'of total length 13 with both lengths >= 4 ("population") and against the distinct AC-trivial length-13 '
          'controls T13_* (each with a replayed trivialization):\n')
    print('| group | order | population | pop. mean | ctrl mean (n) | AK(3) dmin | pop. >= AK(3) | ctrls >= AK(3) | ctrls > AK(3) | max ctrl |')
    print('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    for k, s in S.items():
        if not s['lenhist'] or 'AK3' not in s['dmin']:
            continue
        pop = s['lenhist']
        tot = sum(pop)
        a = s['dmin']['AK3']
        ctr = [v for n, v in s['dmin'].items() if n.startswith('T13_')]
        ge = sum(pop[a:])
        print('| %s | %s | %d | %.2f | %.2f (%d) | %d | %.1f%% | %d | %d | %d |' % (
            k, s['group'][0], tot, sum(i * c for i, c in enumerate(pop)) / tot, sum(ctr) / len(ctr), len(ctr), a,
            100.0 * ge / tot, sum(1 for v in ctr if v >= a), sum(1 for v in ctr if v > a), max(ctr)))


def checks(S):
    def cmp(a, b, names):
        bad = [n for n in names if a.get(n) != b.get(n)]
        return 'agree on %d pairs' % len(names) if not bad else 'DISAGREE on %s' % bad
    print('- P_4^(2): fgbfs vs bidir2:', cmp(S['P4_2']['d'], S['CHK_P4_2']['d'], NAMED))
    print('- P_3^(3): fgbfs vs bidir2:', cmp(S['P3_3']['d'], S['CHK_P3_3']['d'], NAMED))
    print('- PSL_2(13) (1,1,7): fgbfs vs bidir2:', cmp(S['PSL13_1_1_7']['d'], S['CHK_PSL13']['d'], NAMED))
    six = [n for n in S['P6_2check']['d']]
    print('- P_6^(2): bidir2 vs bidir (128-bit):', cmp(S['P6_2']['d'], S['P6_2check']['d'], six))
    print('- P_5^(2): bidir before/after 128-bit extension:', cmp(S['P5_2']['d'], S['CHK_P5_P4_bidir_v2']['d'], NAMED))
    print('- Python second implementation (fgcheck): ' + ' '.join(l.strip() for l in S['PYCHECK']['raw'] if 'agree' in l))
    for k in S:
        if k.startswith('L1CHK_'):
            t = k[len('L1CHK_'):]
            print('- PSL_2(17) image (%s): fgbfs vs bidir2 on conjugate matrices from round25_towers_lift.py:' % t.replace('_', ','),
                  cmp(S['PSL17_' + t]['d'], S[k]['d'], NAMED))


NAMES14 = ['AK3', 'AK2', 'AK1', 'MS3', 'C4', 'P2', 'K10bs', 'K17bs', 'CTRL0', 'CTRL1', 'CTRL2', 'CTRL3',
           'CTRL4', 'CTRL5']
GEN6 = ['AK3', 'AK2', 'MS3', 'C4', 'CTRL0', 'CTRL2']


def ct_level(S, grp, t, k):
    """distances for marking t = 't1,t2,t3' of the PSL_2 image of Q_7 (grp 'Q7', p = 13) or Q_8 ('Q8', p = 17) at level p^k"""
    u = t.replace(',', '_')
    if k == 1 and ('PSL17_' if grp == 'Q8' else 'PSL13_') + u in S:
        return S[('PSL17_' if grp == 'Q8' else 'PSL13_') + u]['d']
    if grp == 'Q8' and k == 2 and 'PSL289' in S and t in S['PSL289']['triples']:
        return S['PSL289']['triples'][t]
    sec = 'CT_%s_%s_L%d' % (grp, u, k)
    if sec in S and t in S[sec]['triples']:
        return S[sec]['triples'][t]
    return {}


def ct_chain(S, grp, t, name, levels):
    vals = [ct_level(S, grp, t, k).get(name) for k in levels]
    while vals and vals[-1] is None:
        vals.pop()
    return '→'.join(v if v is not None else '·' for v in vals).replace('>=', '≥') or '—'


def ctower(S):
    fp = lambda sec, n: S[sec]['d'].get(n, '—').replace('>=', '≥') if sec in S else '—'
    print('Elliptic markings (x of order 2 or 3 at every level; entries level 1→2→3), against the free products:\n')
    cols = [('Q8', '0,3,7'), ('Q8', '0,4,5'), ('Q7', '0,3,3'), 'FP_2_0', ('Q8', '1,5,11'), ('Q8', '1,6,11'),
            ('Q7', '1,1,7'), ('Q7', '1,6,7'), 'FP_3_0', ('Q8', '1,1,8'), ('Q8', '1,1,10'), 'FP_3_3', 'FP_0_0']
    head = {'FP_2_0': 'Z/2*Z', 'FP_3_0': 'Z/3*Z', 'FP_3_3': 'Z/3*Z/3', 'FP_0_0': 'F'}
    print('| pair | ' + ' | '.join(head[c] if isinstance(c, str) else '%s (%s)' % c for c in cols) + ' |')
    print('|---|' + '---:|' * len(cols))
    for n in NAMES14:
        row = []
        for c in cols:
            row.append(fp(c, n) if isinstance(c, str) else ct_chain(S, c[0], c[1], n, [1, 2, 3]))
        print('| %s | %s |' % (n, ' | '.join(row)))
    print('\nGeneric markings (a, b, ab of order >= 5 at level 1; entries level 1→2→3→4):\n')
    cols = [('Q8', '3,4,5'), ('Q7', '5,5,8'), ('Q7', '3,3,9')]
    print('| pair | ' + ' | '.join('%s (%s)' % c for c in cols) + ' | F |')
    print('|---|' + '---:|' * (len(cols) + 1))
    for n in GEN6:
        print('| %s | %s | %s |' % (n, ' | '.join(ct_chain(S, c[0], c[1], n, [1, 2, 3, 4]) for c in cols), fp('FP_0_0', n)))


def ctchecks(S):
    def same(a, b, names):
        bad = [n for n in names if a.get(n) != b.get(n)]
        return 'all %d agree' % len(names) if not bad else 'DIFFER: ' + ', '.join('%s %s/%s' % (n, a.get(n), b.get(n)) for n in bad)
    for grp, t, k, fpsec in [('Q8', '0,3,7', 3, 'FP_2_0'), ('Q8', '0,4,5', 3, 'FP_2_0'), ('Q7', '0,3,3', 3, 'FP_2_0'),
                             ('Q8', '1,5,11', 3, 'FP_3_0'), ('Q8', '1,6,11', 3, 'FP_3_0'), ('Q7', '1,1,7', 3, 'FP_3_0'),
                             ('Q7', '1,6,7', 3, 'FP_3_0'), ('Q8', '1,1,8', 3, 'FP_3_3'), ('Q8', '1,1,10', 3, 'FP_3_3'),
                             ('Q8', '1,1,10', 2, 'FP_3_3'), ('Q8', '1,1,8', 2, 'FP_3_3'), ('Q8', '1,1,8', 1, 'FP_3_3'),
                             ('Q8', '1,1,10', 1, 'FP_3_3'), ('Q8', '0,4,5', 2, 'FP_2_0'), ('Q8', '0,3,7', 2, 'FP_2_0'),
                             ('Q8', '1,5,11', 2, 'FP_3_0'), ('Q8', '1,6,11', 2, 'FP_3_0'), ('Q7', '1,6,7', 2, 'FP_3_0'),
                             ('Q7', '1,1,7', 2, 'FP_3_0'), ('Q7', '0,3,3', 2, 'FP_2_0')]:
        print('- %s (%s) level %d vs %s: %s' % (grp, t, k, fpsec, same(ct_level(S, grp, t, k), S[fpsec]['d'], NAMES14)))
    # Proposition 3.1: every level of an elliptic tower is a quotient of the free product, so d <= d_free
    viol, cnt = [], 0
    for grp, t, levels, fpsec in [('Q8', '0,3,7', (1, 2, 3), 'FP_2_0'), ('Q8', '0,4,5', (1, 2, 3), 'FP_2_0'),
                                  ('Q7', '0,3,3', (1, 2, 3), 'FP_2_0'), ('Q8', '1,5,11', (1, 2, 3), 'FP_3_0'),
                                  ('Q8', '1,6,11', (1, 2, 3), 'FP_3_0'), ('Q7', '1,1,7', (1, 2, 3), 'FP_3_0'),
                                  ('Q7', '1,1,7', (1,), 'FP_3_3'), ('Q7', '1,6,7', (1, 2, 3), 'FP_3_0'),
                                  ('Q8', '1,1,8', (1, 2, 3), 'FP_3_3'), ('Q8', '1,1,10', (1, 2, 3), 'FP_3_3')]:
        for k in levels:
            d = ct_level(S, grp, t, k)
            for n_ in NAMES14:
                if n_ in d:
                    cnt += 1
                    if int(d[n_]) > int(S[fpsec]['d'][n_]):
                        viol.append('%s(%s) L%d %s' % (grp, t, k, n_))
    print('- Proposition 3.1 bound d(level) <= d(free product): %d values checked, violations: %s' % (cnt, viol or 'none'))
    for t in ['0,3,3', '1,1,7', '1,6,7', '3,3,9']:
        sec = 'CT_Q7_%s_L1' % t.replace(',', '_')
        print('- Q7 (%s) level 13: bidir2 vs fgbfs full BFS: %s' % (t, same(S[sec]['triples'][t], S['PSL13_' + t.replace(',', '_')]['d'], NAMES14)))
    for sec in ['FPCHK_2_3', 'FPCHK_2_0', 'FPCHK_0_0']:
        raw = [l.split() for l in S[sec]['raw'] if l.startswith('FREEPROD') or l.startswith('BIDIR2')]
        a = {l[1]: (l[3], l[-1]) for l in raw if l[0] == 'FREEPROD'}
        b = {l[1]: (l[3], l[-1]) for l in raw if l[0] == 'BIDIR2'}
        print('- %s: freeprod vs bidir2 on the faithful matrix model (d and state counts): %s' % (sec, same(a, b, NAMES14)))


def main():
    files = [a for a in sys.argv[1:] if a.endswith('.txt')]
    S = parse(files[0])
    for f in files[1:]:
        S.update(parse(f))
    which = [a for a in sys.argv[1:] if not a.endswith('.txt')] or ['growth', 'lpq', 'psl', 'stats', 'checks']
    for w in which:
        print('\n#### ' + w + '\n')
        globals()[w](S)


if __name__ == '__main__':
    main()
