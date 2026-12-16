#!/usr/bin/env python3
"""Round 49 `stable`: summarise the dsearch / danneal outputs (walk49) of section 2 as one table row per run:
run, status, classes classified, (V, tw) range, verdict totals (TW0 / THMC / D3 / D5 / D7 / B4 / B5 / B6 / SURV /
SURV_B4LIM), survivors, and the per-tw verdicts.

  python3 -B round49_stable_q1table.py OUT [...]
"""
import re
import sys
from collections import Counter, defaultdict


def parse(fn):
    txt = open(fn).read()
    head = txt.split('\n')[0]
    st = re.search(r'status=(\w+) states=(\d+)', txt)
    an = re.search(r'anneal: steps=(\d+) accepted=(\d+) distinct classes=(\d+) secs=(\d+) Emin=([-\d.]+)', txt)
    cl = re.search(r'classified=(\d+) survivors=(\d+) tw0=(\d+)', txt)
    vt = re.findall(r'\((\d+),(\w+)\):(\d+)', txt.split('(tw,verdict):')[-1]) if '(tw,verdict):' in txt else []
    vtw = re.findall(r'\((\d+),(\d+)\): (\d+)', txt.split('(V,tw)={')[-1].split('}')[0]) if '(V,tw)={' in txt else []
    return head, st, an, cl, vt, vtw


def main():
    for fn in sys.argv[1:]:
        head, st, an, cl, vt, vtw = parse(fn)
        tot = Counter()
        bytw = defaultdict(Counter)
        for tw, v, n in vt:
            tot[v] += int(n)
            bytw[int(tw)][v] += int(n)
        Vs = sorted({int(a) for a, b, c in vtw})
        tws = sorted({int(b) for a, b, c in vtw})
        kind = 'BFS %s, %s states' % (st.group(1), st.group(2)) if st else (
            'anneal %s steps, %s distinct, Emin %s' % (an.group(1), an.group(3), an.group(5)) if an else '?')
        print('%s | %s | V %s | tw %s | classified %s | survivors %s | tw0 %s | %s' % (
            head.split(':')[0], kind, '%d-%d' % (Vs[0], Vs[-1]) if Vs else '-', '%d-%d' % (tws[0], tws[-1]) if tws else '-',
            cl.group(1) if cl else '?', cl.group(2) if cl else '?', cl.group(3) if cl else '?',
            ' '.join('%s %d' % (k, tot[k]) for k in ('TW0', 'THMC', 'D3', 'D5', 'D7', 'B4', 'B5', 'B6', 'SURV', 'SURV_B4LIM') if tot[k])))
        print('      per tw: ' + '; '.join('tw %d: %s' % (t, ' '.join('%s %d' % (k, bytw[t][k]) for k in sorted(bytw[t])))
                                          for t in sorted(bytw)))


if __name__ == '__main__':
    main()
