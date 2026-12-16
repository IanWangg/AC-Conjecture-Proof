#!/usr/bin/env python3
"""Round 52, track exact: the rigorous T_4 (research/round-52-exact.md section 3).

Lemma NP_4 (proved in the report, section 3.1): at sigma = 4 (indeed sigma <= 4) no region has two v-edges, no bead region holds
both corners and no disc hangs off v.  So Theorem G's tile list for sigma <= 3 (S, B, C, DL, DR, F, degree-3 / wild junctions,
bead / wild corners) is complete at sigma = 4 as well, with budget 2 sigma = 8; the pocket tiles P, DL*, DR* of Round 49's
heuristic T_4 and its hanging-disc condition n - 2m > g_max are not needed.  Theorem G's remaining hypothesis is 2 g_max < n
(one-region beads).

This script writes a copy of Round 49's engine (experiments/round49_exact_tile.cpp) with exactly two changes:
  pockets()   returns false for every sigma (no P / DL* / DR* tiles),
  applicable  drops the hanging-disc condition (keeps 2 g_max < n).
usage: round52_exact_t4patch.py SRC DST [--list]
  --list  (for the cross-check only) the cand mode also prints, after each CAND line, a line 'DROPPED W <W> u <u> <words>' with the
          weak C_sigma candidates that T_sigma rejects, so that both verdicts can be re-checked by round52_exact_t4py.py
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = "  bool pockets() const { return sigma >= 4; }   // Lemma NP"
b = "  bool pockets() const { return false; }   // Lemma NP (sigma <= 3, Round 49) and Lemma NP_4 (sigma = 4, Round 52)"
c = "  if (sig >= 4 && T.n - (sig - 2) * T.m <= T.gmax) return false;\n"
assert s.count(a) == 1 and s.count(c) == 1
s = s.replace(a, b).replace(c, "  // Round 52: no hanging-disc condition (Lemma NP_4 (iii))\n")
if len(sys.argv) > 3 and sys.argv[3] == '--list':
    d1 = "      vector<string> kept; long long hang = 0, lim = 0, cands = 0;"
    d2 = "        if (S.found) kept.push_back(v);"
    d3 = "      for (auto& w : kept) printf(\" %s\", w.c_str());\n      printf(\"\\n\"); fflush(stdout);"
    assert s.count(d1) == 1 and s.count(d2) == 1 and s.count(d3) == 1
    s = s.replace(d1, d1 + " vector<string> dropped;")
    s = s.replace(d2, "        if (S.found) kept.push_back(v); else dropped.push_back(v);")
    s = s.replace(d3, d3 + "\n      printf(\"DROPPED W %s u %s\", W.c_str(), u.c_str()); for (auto& w : dropped) printf(\" %s\", w.c_str()); printf(\"\\n\"); fflush(stdout);")
s = s.replace('#include', '// patched by round52_exact_t4patch.py (rigorous T_4)\n#include', 1)
open(dst, 'w').write(s)
print('patched', src, '->', dst)
