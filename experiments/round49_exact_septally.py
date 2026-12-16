#!/usr/bin/env python3
"""Round 49, track exact: per-pair effect of the S_k separations (round48_exact_permsep output) on the T_3-tileable candidates.
Usage: round49_exact_septally.py KEPT_CERT3_FILE SEP_FILE
KEPT_CERT3_FILE: CERT3 lines with only the T_3-tileable NEW3 words (the '# kept' part of round49_exact_tally.py output).
SEP_FILE: SEP / UNSEP lines (SEP W u v k X Y; check the SEP lines with round48_exact_sepcheck.py).
A pair is CLEARED when every one of its tileable candidates is separated from u (so none is a partner); otherwise it stays OPEN.
Prints the totals and one line per OPEN pair with its unseparated candidates."""
import sys
sep = {}
for ln in open(sys.argv[2]):
    f = ln.split()
    if f and f[0] in ('SEP', 'UNSEP'): sep[(f[2], f[4], f[6])] = f[0]
pairs = lines = words = cp = cl = cw = 0; out = []
for ln in open(sys.argv[1]):
    if not ln.startswith('CERT3'): continue
    f = ln.split(); W = f[2]; u = f[f.index('u') + 1]; s0 = f[f.index('s') + 1]
    ml = int(f[f.index('lines') + 1]) if 'lines' in f else 1
    vs = [t[5:] for t in f if t.startswith('NEW3:')]
    un = [v for v in vs if sep.get((W, u, v)) != 'SEP']          # a word with no SEP line counts as unseparated
    pairs += 1; lines += ml; words += len(vs)
    if un: out.append('OPEN W %s s %s u %s lines %d unseparated %d %s' % (W, s0, u, ml, len(un), ' '.join(un)))
    else: cp += 1; cl += ml; cw += len(vs)
print('# pairs %d lines %d words %d' % (pairs, lines, words))
print('# cleared (all tileable candidates separated): pairs %d lines %d words %d' % (cp, cl, cw))
print('# open: pairs %d lines %d unseparated words %d' % (pairs - cp, lines - cl, sum(int(x.split()[10]) for x in out)))
for x in out: print(x)
