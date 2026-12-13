#!/usr/bin/env python3
"""Round 30, track conjb: summarise round30_conjb_scan.py output (JSONL, one line per engine run).

Per class: L, base (minimum canonical length met in the closed component at the last closed cap, or at the
escape run), the largest closed cap without escape, the escape cap (first cap with "group exceeds 12"),
K = escape cap - base, closure size of the group recovered at the last closed cap (gain of symmetry if it
exceeds the reference order), and the reason the scan stopped (escape / unclosed (budget or time) / hi reached).

Usage: python3 round30_conjb_summarize.py SCAN.jsonl [SCAN2.jsonl ...]
"""
import json
import sys
from collections import OrderedDict


def main():
    runs = OrderedDict()
    for fn in sys.argv[1:]:
        for line in open(fn):
            r = json.loads(line)
            runs.setdefault(r['name'], []).append(r)
    print('%-6s %-26s %-9s %3s %4s %6s %6s %3s %7s %-9s %s' % ('class', 'source', 'status', 'L', 'base', 'closed', 'escape', 'K',
                                                         'closure', 'stop', 'types'))
    for name, rs in runs.items():
        rs.sort(key=lambda r: r['cap'])
        closed = [r for r in rs if r['closed'] and not r['escape']]
        esc = [r for r in rs if r['escape']]
        last = rs[-1]
        maxc = max((r['cap'] for r in closed), default=None)
        ec = esc[0]['cap'] if esc else None
        base_src = esc[0] if esc else (closed[-1] if closed else last)
        base = base_src.get('base')
        K = (ec - base) if (ec is not None and base is not None) else None
        clo = closed[-1].get('closure') if closed else None
        stop = 'escape' if esc else ('unclosed' if not last['closed'] else 'hi')
        print('%-6s %-26s %-9s %3d %4s %6s %6s %3s %7s %-9s %s' % (
            name, last['source'][:26], last.get('status', '')[:9], last['L'], base, maxc, ec if ec else '-', K if K is not None else '-',
            clo, stop, last.get('types', '')))


if __name__ == '__main__':
    main()
