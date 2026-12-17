#!/usr/bin/env python3
"""Round 55, track exact (research/round-55-exact.md section 1): patch R49's tiling engine
experiments/round49_exact_tile.cpp so that Theorem G is also applied at equality 2 g_max = n for 1 <= sigma <= 3
(Theorem G=, section 1.2: at 2 g_max = n a one-region bead would force every other bead to carry >= 6 shells).
The patch is active only when the environment variable GEQ=1 is set; without it the patched engine behaves exactly as R49's.
usage: round55_exact_geq.py IN.cpp OUT.cpp
"""
import sys
src = open(sys.argv[1]).read()
old = "  if (2 * T.gmax >= T.n) return false;\n"
new = ("  if (2 * T.gmax > T.n) return false;\n"
       "  if (2 * T.gmax == T.n) { const char* g = getenv(\"GEQ\"); if (!(g && g[0] == '1' && sig >= 1 && sig <= 3)) return false; }\n")
assert src.count(old) == 1, "anchor not found"
src = src.replace(old, new)
open(sys.argv[2], 'w').write(src)
print("patched", sys.argv[2])
