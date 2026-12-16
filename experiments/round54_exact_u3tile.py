#!/usr/bin/env python3
"""Round 54, track exact: T_sigma for U3SITE pairs (research/round-54-exact.md section 4).

On a U3SITE pair u is Dehn-reduced but has a 3-site, so a reduced annular diagram M for (u, v) may contain u-shells (regions with
one run on u and i = 3, kappa = +1).  With tau u-shells the curvature identity of Theorem G (Round 49) reads
    sum of the non-shell defects = sigma + tau,
so every bound of Theorem G holds with the doubled budget 2 sigma + 2 tau, provided the tile list and Lemma NP survive (they do:
the pockets of Lemma NP / NP4 lie on the side away from u (Lemma T, Round 53), so they contain no u-shell; the bead identity
becomes s(B) + tau(B) = 2 + sum of defects and NP4 (ii) needs only s(B) + tau(B) <= 4; a region with two u-runs still cuts off a
disc on the u side with Sum kappa = 2 + k >= 3, which one u-shell cannot pay; see the report).  tau <= 1 on the pairs treated
(Round 52: at most one pairwise disjoint 3-site occurrence in u on 177 of the 178 U3SITE pairs; the pair with two is excluded).

Theorem G also uses "u has no 3-site" at the word level, in three tile conditions: the column condition "S1 t S2 is not a product
of <= 3 pieces" and the corner conditions "t S (DL), S t (DR) not <= 3 pieces" (else the region's u-arc a' would be a 3-site of
u).  On a U3SITE pair such a region exists only if its u-arc a' (a nonempty subword of the relator, determined by the tile and the
split) is a 3-site occurrence of u, in particular a cyclic subword of u or of u^-1.  So the relaxed condition is
    pieces(complement of a') >= 4   OR   a' is a cyclic subword of u or of u^-1        (orientation-permissive)
checked for every split the engine allows (all lengths of S, S1, S2 up to the engine's maximal ones, a superset of the true ones).

This script writes a copy of Round 49's engine (experiments/round49_exact_tile.cpp) with exactly these changes, active only with
the environment variable U3TILE=1 (without it the engine behaves as Round 49's):
  (1) budget = 2 sigma + 2 (tau <= 1);
  (2) the three 3-piece conditions relaxed as above, against the u of the current CERT3 line (test mode only);
  (3) the test-mode Rl cache is keyed by (W, u, |v|) instead of (W, |v|), since the costs now depend on u.
usage: round54_exact_u3tile.py SRC DST
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
a = "enum Typ { S_, B_, C_, P_, DL_, DR_, DLs_, DRs_ };"
b = (a + "\n"
     "// Round 54 U3SITE patch: with U3TILE=1 the 3-site conditions are relaxed at the 3-site occurrences of u, budget + 2\n"
     "static bool U3MODE = false; static set<string> U3SUB;\n"
     "static void u3_set(const string& u) {\n"
     "  U3SUB.clear();\n"
     "  for (const string& w : {u, winv(u)}) { string ww = w + w; int N = w.size();\n"
     "    for (int p = 0; p < N; p++) for (int l = 1; l <= N; l++) U3SUB.insert(ww.substr(p, l)); }\n"
     "}\n"
     "static inline bool u3ok(const string& r, int a, int b) {   // a' = r[a, b) (a taken mod n), nonempty, cyclic subword of u^+-1\n"
     "  if (!U3MODE || b <= a) return false; int n = r.size(); string rr = r + r + r;\n"
     "  int a0 = ((a % n) + n) % n; return U3SUB.count(rr.substr(a0, b - a)) > 0;\n"
     "}\n")
assert s.count(a) == 1
s = s.replace(a, b)
c_dl = "        if (pc(i, 0, l + tot) >= 4) { best = min(best, 2 * (k - 1)); break; }"
c_dl2 = ("        bool ok3 = pc(i, 0, l + tot) >= 4; for (int t2 = a; t2 <= tot && !ok3; t2++) ok3 = u3ok(rot[i], l + t2, n);\n"
         "        if (ok3) { best = min(best, 2 * (k - 1)); break; }")
c_dr = "        if (pc(i, n - tot, n + l) >= 4) { best = min(best, 2 * (k - 1)); break; }"
c_dr2 = ("        bool ok3 = pc(i, n - tot, n + l) >= 4; for (int t2 = b; t2 <= tot && !ok3; t2++) ok3 = u3ok(rot[i], l, n - t2);\n"
         "        if (ok3) { best = min(best, 2 * (k - 1)); break; }")
c_c = "            for (int y = min(Y, room); y >= 0; y--) { int x = min(X, room - y); if (pc(i, n - b - y, n + l + a + x) >= 4) { hit = true; break; } }"
c_c2 = ("            for (int y = min(Y, room); y >= 0; y--) { int x = min(X, room - y); if (pc(i, n - b - y, n + l + a + x) >= 4) { hit = true; break; }\n"
        "              if (U3MODE) for (int xx = 0; xx <= x && !hit; xx++) hit = u3ok(rot[i], l + a + xx, n - b - y);\n"
        "              if (hit) break; }")
for a, b in [(c_dl, c_dl2), (c_dr, c_dr2), (c_c, c_c2)]:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
a = "    budget = 2 * sig; gmax = T.gmax;"
assert s.count(a) == 1
s = s.replace(a, "    budget = 2 * sig + (U3MODE ? 2 : 0); gmax = T.gmax;")
a = "        auto key = make_pair(W, (int)v.size());"
assert s.count(a) == 1
s = s.replace(a, "        auto key = make_pair(U3MODE ? W + \"|\" + u : W, (int)v.size());\n        if (U3MODE) u3_set(u);")
a = "  string mode = argv[1];"
assert s.count(a) == 1
s = s.replace(a, "  string mode = argv[1];\n"
                 "  { const char* e = getenv(\"U3TILE\"); U3MODE = e && string(e) == \"1\";\n"
                 "    if (U3MODE) fprintf(stderr, \"U3TILE: budget 2 sigma + 2, 3-site conditions relaxed at u's 3-site occurrences\\n\"); }")
s = s.replace('#include', '// patched by round54_exact_u3tile.py (U3SITE T_sigma, active with U3TILE=1)\n#include', 1)
open(dst, 'w').write(s)
print('patched', src, '->', dst)
