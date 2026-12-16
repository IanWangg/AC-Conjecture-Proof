#!/usr/bin/env python3
"""Round 46, track en: do the base torus balls at caps C + 2, C + 4 contain words of length <= C outside the cap-C ball (partners
of the torus word joined to the base partner only through longer partners)?  research/round-46-en.md, section 2.4.
usage: python3 -B round46_en_capgrow.py n BBALL"""
import sys, subprocess
from collections import Counter
n = int(sys.argv[1]); C = 2 * n + 22
WE = 'xyXYYYXYYYXyxyyy'; Rn = 'x' * n + 'y' + 'X' * (n - 1) + 'y'
for nm, F, s in [('WE|Rn', WE, Rn), ('Rn|WE', Rn, WE)]:
    res = {}
    for c in (C, C + 2, C + 4):
        out = subprocess.run([sys.argv[2], '--words'], input='%s %s %d\n' % (F, s, c), capture_output=True, text=True).stdout.split()
        res[c] = set(out[4:])
    for c in (C + 2, C + 4):
        low = {w for w in res[c] if len(w) <= C}
        print(nm, 'n=%d: |ball(C)|=%d |ball(%d)|=%d, words of length <= C in ball(%d) not in ball(C): %d %s'
              % (n, len(res[C]), c, len(res[c]), c, len(low - res[C]), sorted(Counter(len(w) for w in low - res[C]).items())), flush=True)
