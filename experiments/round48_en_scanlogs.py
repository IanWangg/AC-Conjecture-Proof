#!/usr/bin/env python3
# Round 48, track en (research/round-48-en.md §1.2). usage: round48_en_scanlogs.py FILELIST [BASEDIR]
# Scan closure logs for exact-torus-family start words and TORUSFAM start words; report lengths > 60.
import sys, re, os, gzip
pat = re.compile(r'# exact torus family (\d+): key ([^,]*,[^,]*), start \(([xyXY]*), ([xyXY]*)\), frame ([^ ]*) .*?depth (\d+), words (\d+)')
pat2 = re.compile(r'TORUSFAM P (\d+) Q (\d+) s ([xyXY]+) L (\d+)')
files = [l.strip() for l in open(sys.argv[1]) if l.strip()]
base = sys.argv[2] if len(sys.argv) > 2 else '.'
tot = 0; longs = 0; maxlen_by_file = {}
for f in files:
    p = os.path.join(base, f)
    try:
        op = gzip.open if p.endswith('.gz') else open
        with op(p, 'rt', errors='replace') as fh:
            nfam = 0; mx = 0; nlong = 0; ex = []
            for line in fh:
                if '# exact torus family' in line:
                    m = pat.search(line)
                    if not m: continue
                    nfam += 1; s = m.group(4); L = len(s); mx = max(mx, L)
                    if L > 60: nlong += 1; ex.append((m.group(1), m.group(3), L, m.group(7)))
                elif 'TORUSFAM P' in line:
                    m = pat2.search(line)
                    if not m: continue
                    nfam += 1; L = len(m.group(3)); mx = max(mx, L)
                    if L > 60: nlong += 1; ex.append(('TORUSFAM', m.group(1), L, m.group(4)))
    except Exception as e:
        print('ERR', f, e); continue
    tot += nfam; longs += nlong
    print(f"{f}\tfamilies {nfam}\tmax start {mx}\tstart>60: {nlong}" + ("" if not ex else "\t" + "; ".join(f"#{a} {b} |s|={c} words {d}" for a,b,c,d in ex[:4])))
print(f"TOTAL families {tot}, start words > 60: {longs}")
