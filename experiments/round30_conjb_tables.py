#!/usr/bin/env python3
"""Round 30, track conjb: markdown tables for research/round-30-conjb.md from the scan / census JSONL files.

Usage: python3 round30_conjb_tables.py --scan A.jsonl,B.jsonl,... --census C.jsonl
       python3 round30_conjb_tables.py --scan ... --census C.jsonl --report --survivors results/round29_bridges_order4_list.txt
       (--report prints the two tables of research/round-30-conjb.md §3 and §4 instead)
Prints: (1) per-group scan summary (classes, escapes, K values, max closed cap reached),
        (2) the list of escapes (class, status, types, L, base, escape cap, K),
        (3) the census invariants per class (j0, NTMIN, ADJMIN, non-torus fraction at L+8, families met),
            split into escaping / non-escaping classes.
"""
import argparse
import json
from collections import OrderedDict, defaultdict


def load_scan(files):
    runs = OrderedDict()
    for fn in files:
        try:
            for line in open(fn):
                r = json.loads(line)
                runs.setdefault(r['name'], []).append(r)
        except FileNotFoundError:
            pass
    out = OrderedDict()
    for name, rs in runs.items():
        rs.sort(key=lambda r: r['cap'])
        closed = [r for r in rs if r['closed'] and not r['escape']]
        esc = [r for r in rs if r['escape']]
        last = rs[-1]
        d = {'name': name, 'L': last['L'], 'status': last.get('status', ''), 'types': last.get('types', ''),
             'source': last['source'], 'maxclosed': max((r['cap'] for r in closed), default=None),
             'esc': esc[0]['cap'] if esc else None,
             'base': (esc[0] if esc else (closed[-1] if closed else last)).get('base'),
             'closure': closed[-1].get('closure') if closed else None,
             'stop': 'escape' if esc else ('unclosed' if not last['closed'] else 'hi'),
             'orbits_last_closed': closed[-1].get('stored') if closed else None}
        d['K'] = d['esc'] - d['base'] if d['esc'] is not None and d['base'] is not None else None
        d['Kclosed'] = d['maxclosed'] - d['base'] if d['maxclosed'] is not None and d['base'] is not None else None
        d['trivialized'] = d['base'] is not None and d['base'] <= 3
        out[name] = d
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scan', required=True)
    ap.add_argument('--census', default='')
    ap.add_argument('--report', action='store_true')
    ap.add_argument('--survivors', default='')
    a = ap.parse_args()
    S = load_scan(a.scan.split(','))
    C = {}
    if a.census:
        for line in open(a.census):
            r = json.loads(line)
            C[r['name']] = r
    if a.report:
        report(S, C, a.survivors)
        return
    print('## escapes (first cap with group > 12 elements; base = least canonical length in the component)')
    print('| class | group | types | L | base | escape cap | K | AC-trivial? |')
    print('|---|---|---|---|---|---|---|---|')
    for n, d in S.items():
        if d['esc'] is not None:
            print('| %s | %s | %s | %d | %s | %s | %s | %s |' % (n, d['status'], d['types'], d['L'], d['base'], d['esc'], d['K'],
                                                            'yes (base %s)' % d['base'] if d['trivialized'] else 'no'))
    print()
    print('## no escape: largest closed cap reached (K_closed = cap - base)')
    print('| class | group | types | L | base | max closed cap | K_closed | closure | stop |')
    print('|---|---|---|---|---|---|---|---|---|')
    for n, d in S.items():
        if d['esc'] is None:
            print('| %s | %s | %s | %d | %s | %s | %s | %s | %s |' % (n, d['status'], d['types'], d['L'], d['base'], d['maxclosed'],
                                                                 d['Kclosed'], d['closure'], d['stop']))
    if C:
        print()
        print('## census at cap L+8 (closed component; j0 = first non-torus length - base)')
        print('| class | escape K | j0 | NTMIN | ADJMIN | non-torus fraction | orbits | families met |')
        print('|---|---|---|---|---|---|---|---|')
        for n, c in C.items():
            d = S.get(n, {})
            print('| %s | %s | %s | %s | %s | %.4f | %d | %s |' % (n, d.get('K', '?') if d.get('esc') else '-', c.get('j0'), c.get('ntmin'),
                                                            c.get('adjmin'), c['ntfrac'], sum(c['byLen'].values()),
                                                            ','.join(c['families'][:8])))


def t2only(types):
    import re
    parts = [x for x in re.split(r'[|+]', types) if x]
    return all(x.startswith('T(2,') for x in parts)


# deepest earlier closed searches of the T(2,.)-only order-12 classes (cap, source), from the round reports
EARLIER = {'E35': (33, 'R24 (R107)'), 'E41': (33, 'R24 (R137)'), 'E95': (36, 'R26 (U18a)'), 'E168': (42, 'R30 (V20a, this track)')}
NOTES = {'E35': 'none', 'E41': 'none', 'E95': 'none', 'E168': 'none', 'E67': 'skeleton escape (R27: W3 = U17)',
         'E244': 'skeleton escape (R27: W5 = V21)', 'E405': 'skeleton escape (R27: W6 = V23)',
         'E134': 'skeleton escape (R27: W4, certified family W_m)'}


def report(S, C, survivors):
    surv = set()
    if survivors:
        for line in open(survivors):
            if line.strip():
                surv.add(line.split()[0])
    actriv = {'E23', 'E115', 'E222', 'E228', 'E279'}   # AC-trivial (R27 certificates / base 2 in the census)
    print('| class | types | L | base | max closed cap | K_closed | stop | orbits at last closed cap | escape cap (K) |')
    print('|---|---|---|---|---|---|---|---|---|')
    for n, d in S.items():
        if d['status'] != 'triv' or t2only(d['types']):
            continue
        dag = '\u2020' if d['source'] in surv else ''
        esc = '%s (%s)' % (d['esc'], d['K']) if d['esc'] is not None else '-'
        if n in actriv:
            esc = 'AC-trivial'
        stop = 'escape' if d['esc'] is not None else ('budget' if d['stop'] == 'unclosed' else 'last run closed')
        print('| %s%s | %s | %d | %s | %s | %s | %s | %s | %s |' % (n, dag, d['types'], d['L'], d['base'], d['maxclosed'], d['Kclosed'],
                                                              stop, d['orbits_last_closed'], esc))
    print()
    print('| class | group | types | L | base | R30 scan: max closed cap (K_closed) | deepest earlier closed search (K) | non-torus at L+8 | escapes known |')
    print('|---|---|---|---|---|---|---|---|---|')
    names = [n for n, d in S.items() if t2only(d['types'])]
    names += [n for n in EARLIER if n not in S and n in C]
    for n in names:
        d = S.get(n)
        c = C.get(n, {})
        nt = 'j0 %s, NTMIN %s' % (c.get('j0'), c.get('ntmin')) if c.get('j0') is not None else ('none' if c else '?')
        if d:
            st, ty, L, base = d['status'], d['types'], d['L'], d['base']
            r30 = '%s (%s)' % (d['maxclosed'], d['Kclosed'])
        else:
            st, ty, L, base = c.get('status'), c.get('types'), c.get('L'), c.get('base')
            r30 = '-'
        early = '-'
        if n in EARLIER and base is not None:
            early = 'cap %d, %s (K %d)' % (EARLIER[n][0], EARLIER[n][1], EARLIER[n][0] - base)
        print('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (n, st, ty, L, base, r30, early, nt,
                                                              NOTES.get(n, 'none' if (d is None or d['esc'] is None) else 'ESCAPE cap %s' % d['esc'])))


if __name__ == '__main__':
    main()
