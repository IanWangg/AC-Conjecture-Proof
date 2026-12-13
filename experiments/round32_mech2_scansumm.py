#!/usr/bin/env python3
"""Round 32, track mech2: one-line-per-class summary of round30_conjb_scan.py output (jsonl).
Usage: python3 round32_mech2_scansumm.py SCAN.jsonl [...]  (output as in results/round32_mech2_scan_summary.txt)
"""
import json, sys
from collections import OrderedDict
for fn in sys.argv[1:]:
    rows = OrderedDict()
    for l in open(fn):
        r = json.loads(l)
        rows.setdefault(r['name'], []).append(r)
    for nm, rs in rows.items():
        L = rs[0]['L']; types = rs[0].get('types', '')
        closed = [r['cap'] for r in rs if r['closed'] and not r['escape']]
        esc = [r for r in rs if r['escape']]
        base = min(r['base'] for r in rs)
        last = rs[-1]
        status = ('ESCAPE at cap %d (base %d)' % (esc[0]['cap'], esc[0]['base'])) if esc else ('closed to cap %s' % (max(closed) if closed else '-'))
        if not esc and not last['closed']: status += ', cap %d not closed (budget/time)' % last['cap']
        print('%-6s L %2d base %2d  %-45s %s' % (nm, L, base, types[:45], status))
