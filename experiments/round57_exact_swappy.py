#!/usr/bin/env python3
"""Round 57, track exact (research/round-57-exact.md section 1.5): second implementation of the swapped test.
Writes a copy of Round 49's independent Python filter (experiments/round49_exact_gapfilter.py, written separately from the C++
engine) with the swapped-test changes of round57_exact_swap.py, active with SWAP=1 (SWAPEXTRA = extra doubled budget, default 4):
  (1) budget 2 sigma + SWAPEXTRA;  (2) copy segments of any content;  (3) the 3-piece conditions of DL, DR, C dropped;
  (4) O tiles: after a corner, r[0, n/2) (n even) of the tested word, then a corner;  (5) the applicability test skipped.
The whole-word anchor case is already handled by the Python filter.  No Lemma W (compare with the C++ runs without SWAPW).
usage: round57_exact_swappy.py SRC DST   (then: SWAP=1 SWAPEXTRA=x python3 DST test FILE 1)"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

rep("sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))",
    "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
    "sys.path.insert(0, '/home/user/ac-conjecture-proof/experiments')\n"
    "SWAP = os.environ.get('SWAP') == '1'; SWAPEXTRA = int(os.environ.get('SWAPEXTRA', '4'))")
rep("                    if self.pc(i, 0, l + tot) >= 4: best = min(best, 2 * (k - 1)); break",
    "                    if SWAP or self.pc(i, 0, l + tot) >= 4: best = min(best, 2 * (k - 1)); break")
rep("                    if self.pc(i, n - tot, n + l) >= 4: best = min(best, 2 * (k - 1)); break",
    "                    if SWAP or self.pc(i, n - tot, n + l) >= 4: best = min(best, 2 * (k - 1)); break")
rep("                                if self.pc(i, n - b - y, n + l + a + x) >= 4: hit = True; break",
    "                                if SWAP or self.pc(i, n - b - y, n + l + a + x) >= 4: hit = True; break")
rep("    N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma; gmax = T.gmax",
    "    N = len(v); vv = v * 2; n = T.n; budget = 2 * sigma + (SWAPEXTRA if SWAP else 0); gmax = T.gmax")
rep("                    if vv[j:j + l] in cyc_u: push((o + l, nS, cost, gap + l, ('F',), True, eA), st)",
    "                    if SWAP or vv[j:j + l] in cyc_u: push((o + l, nS, cost, gap + l, ('F',), True, eA), st)")
rep("            if pend[0] == 'K':\n                for l in range(1, rem + 1):",
    "            if SWAP and n % 2 == 0 and n // 2 <= rem:   # O tile (one-region bead) between two corners\n"
    "                for iY in occ[(j, n // 2)]: push((o + n // 2, nS, cost, gap + n // 2, ('K',), True, eA), st)\n"
    "            if pend[0] == 'K':\n                for l in range(1, rem + 1):")
rep("                if not T.applicable(sig):", "                if not SWAP and not T.applicable(sig):")
s = s.replace('#!/usr/bin/env python3\n', '#!/usr/bin/env python3\n# patched by round57_exact_swappy.py (swapped test, active with SWAP=1)\n', 1)
open(dst, 'w').write(s)
print('patched', src, '->', dst)
