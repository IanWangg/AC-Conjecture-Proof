#!/usr/bin/env python3
"""Round 57, track exact (research/round-57-exact.md section 1): the SWAPPED tiling test for the U3SITE pairs.

Proposition G^{U,O} (Round 55 section 5.2, second reading Round 56 section 4.4) tiles the OUTER word v of a reduced annular diagram
M of minimal area for (u, v) with sigma <= 2 v-shells and tau <= 1 u-shells.  Its proof uses the two boundary words symmetrically:
every exclusion is "a disc cut off on one side needs >= 3 positive cells of that side" ((a), (U2), (U3), (U4)), and the cost
bound is "sum of non-shell defects = (shells on the outer word) + (shells on the inner word)" ((U1)).  Exchanging the roles of the
two words (the map z -> 1/z of the annulus keeps the region labels and turns the outer boundary u^-1 ... ) gives, for every pair
(sigma', tau') with sigma' <= 2 and tau' <= 2:

  (SWAP) if M has sigma v-shells and tau u-shells, then u^-1 (or u, if v ~ u^-1) -- now the OUTER word -- has a tiling with
         R49's tiles S, B, C, DL, DR, F and O tiles, with exactly sigma' = tau S tiles (the u-shells), doubled cost
         <= 2 sigma' + 2 tau' = 2 tau + 2 sigma, and with every condition that refers to the inner word (now the unknown v)
         dropped: copy segments F of any content, O tiles with any complement, and the 3-site conditions of C, DL, DR removed.

So if neither u nor u^-1 has such a tiling with one S tile and budget 2 + 2 sigma, NO partner v (of any length) has a diagram with
sigma v-shells and exactly one u-shell.  Budget 6 covers sigma = 0, 1, 2 at once (a tiling of cost <= 2 or <= 4 has cost <= 6).

This script writes a copy of Round 49's engine (experiments/round49_exact_tile.cpp) with exactly these changes, active only with
SWAP=1 (SWAPEXTRA = the extra doubled budget 2 tau', default 4); without SWAP the engine is Round 49's:
  (1) budget = 2 sigma + SWAPEXTRA (run with SIGMA = 1: the u-shell);
  (2) test-mode copy segments of any content (Round 49: cyclic subwords of u^{+-1});
  (3) the three 3-piece conditions of DL, DR and C dropped (Round 49: else a' would be a 3-site of the inner word);
  (4) O tiles in test mode: after a corner, a relator subword r[0, n/2) (n even) of the tested word, then a corner;
  (5) Round 49's applicability test (2 g_max < n) skipped: Proposition G^{U,O} has no length condition;
  (6) test mode prints, for every KEEP, the anchor and the cost (TRACE=1 also prints one witness tiling);
  (7) SWAPW=1: Lemma W (research/round-57-exact.md section 1.2), forced wild inner vertices charged;
  (8) an anchor tile covering the whole tested word (skipped by Round 49) is closed at one vertex, as in round49_exact_gapfilter.py.
usage: round57_exact_swap.py SRC DST
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()


def rep(a, b, count=1):
    global s
    assert s.count(a) == count, (s.count(a), a)
    s = s.replace(a, b)


rep("enum Typ { S_, B_, C_, P_, DL_, DR_, DLs_, DRs_ };",
    "enum Typ { S_, B_, C_, P_, DL_, DR_, DLs_, DRs_ };\n"
    "// Round 57 SWAP patch (round57_exact_swap.py): the swapped U3SITE test, active with SWAP=1\n"
    "static bool SWAP = false; static int SWAPEXTRA = 4; static bool TRACE = false;\n")
# (3) 3-piece conditions dropped
rep("        if (pc(i, 0, l + tot) >= 4) { best = min(best, 2 * (k - 1)); break; }",
    "        if (SWAP || pc(i, 0, l + tot) >= 4) { best = min(best, 2 * (k - 1)); break; }")
rep("        if (pc(i, n - tot, n + l) >= 4) { best = min(best, 2 * (k - 1)); break; }",
    "        if (SWAP || pc(i, n - tot, n + l) >= 4) { best = min(best, 2 * (k - 1)); break; }")
rep("            for (int y = min(Y, room); y >= 0; y--) { int x = min(X, room - y); if (pc(i, n - b - y, n + l + a + x) >= 4) { hit = true; break; } }",
    "            for (int y = min(Y, room); y >= 0; y--) { int x = min(X, room - y); if (SWAP || pc(i, n - b - y, n + l + a + x) >= 4) { hit = true; break; } }")
# (1) budget
rep("    budget = 2 * sig; gmax = T.gmax;", "    budget = 2 * sig + (SWAP ? SWAPEXTRA : 0); gmax = T.gmax;")
# (2) copy segments of any content
rep("          for (int l = 1; o + l <= N; l++) { if (!cyc_u.count(v.substr(o, l))) break; rec(o + l, nS, cost, gap + l, Pend{-2, 0, 0, 0}, true, eA); }",
    "          for (int l = 1; o + l <= N; l++) { if (!SWAP && !cyc_u.count(v.substr(o, l))) break; rec(o + l, nS, cost, gap + l, Pend{-2, 0, 0, 0}, true, eA); }")
# (4) O tiles in test mode, after a corner (or after a copy segment, which ends at a corner)
rep("      if (pd.typ == -1) {   // copy segment after a corner",
    "      if (SWAP && !gen && T.n % 2 == 0 && o < N) {   // O tile (one-region bead) r_i[0, n/2), then a corner\n"
    "        int h = T.n / 2;\n"
    "        for (int i = 0; i < (int)T.rot.size(); i++) if (lcp[o][i] >= h) rec(o + h, nS, cost, gap + h, Pend{-1, 0, 0, 0}, true, eA);\n"
    "      }\n"
    "      if (pd.typ == -1) {   // copy segment after a corner")
# (5) applicability skipped in SWAP mode (test mode)
rep("        if (!applicable(T, sig)) { printf(\"HANG W %s u %s v %s\\n\", W.c_str(), u.c_str(), v.c_str()); kept++; continue; }",
    "        if (!SWAP && !applicable(T, sig)) { printf(\"HANG W %s u %s v %s\\n\", W.c_str(), u.c_str(), v.c_str()); kept++; continue; }")
# env
rep("  string mode = argv[1];",
    "  string mode = argv[1];\n"
    "  { const char* e = getenv(\"SWAP\"); SWAP = e && string(e) == \"1\"; const char* x = getenv(\"SWAPEXTRA\"); if (x) SWAPEXTRA = atoi(x);\n"
    "    if (SWAP) fprintf(stderr, \"SWAP: budget 2 sigma + %d, free copy segments, O tiles, 3-site conditions dropped\\n\", SWAPEXTRA); }")
# (6) report the anchor of the first tiling found
rep("  void accept() {\n    if (!gen) { found = true; return; }",
    "  void accept() {\n    if (!gen) { if (!found && SWAP) fprintf(stderr, \"  witness anchor S r%d[0,%d) offset-rotation, cost <= %d\\n\", i0, l0, budget); found = true; return; }")
# (6b) TRACE=1: the tile sequence (offset, tile type, relator index, length, cost so far) of the first tiling found
rep("  string cur; bool found = false;",
    "  string cur; bool found = false;\n"
    "  vector<array<int,5>> path;   // TRACE: the current branch\n"
    "  struct PG { vector<array<int,5>>& p; PG(vector<array<int,5>>& p_, array<int,5> a) : p(p_) { p.push_back(a); } ~PG() { p.pop_back(); } };")
rep("  void rec(int o, int nS, int cost, int gap, Pend pd, bool cs, int eA) {\n",
    "  void rec(int o, int nS, int cost, int gap, Pend pd, bool cs, int eA) {\n    PG pg(path, {o, pd.typ, pd.i, pd.l, cost});\n")
rep("if (!found && SWAP) fprintf(stderr, \"  witness anchor S r%d[0,%d) offset-rotation, cost <= %d\\n\", i0, l0, budget);",
    "if (!found && SWAP) { fprintf(stderr, \"  witness %s anchor S r%d[0,%d) budget %d:\", v.c_str(), i0, l0, budget);\n"
    "        if (TRACE) for (auto& a : path) { const char* nm[] = {\"S\", \"B\", \"C\", \"P\", \"DL\", \"DR\", \"DL*\", \"DR*\"}; fprintf(stderr, \" [%d %s %s c%d]\", a[0], a[1] >= 0 ? nm[a[1]] : (a[1] == -1 ? \"K\" : \"F\"), a[1] >= 0 ? T.rot[a[2]].substr(0, a[3]).c_str() : \"\", a[4]); }\n"
    "        fprintf(stderr, \"\\n\"); }")
rep("    if (SWAP) fprintf(stderr, \"SWAP: budget 2 sigma + %d, free copy segments, O tiles, 3-site conditions dropped\\n\", SWAPEXTRA); }",
    "    if (SWAP) fprintf(stderr, \"SWAP: budget 2 sigma + %d, free copy segments, O tiles, 3-site conditions dropped\\n\", SWAPEXTRA);\n"
    "    const char* t = getenv(\"TRACE\"); TRACE = t && t[0] == '1'; }")
# (7) SWAPW=1 (with SWAP=1): the forced wild vertex on the inner word (research/round-57-exact.md, Lemma W).  At a degree-3
#     junction q of the outer word between an S or B tile (no inner run) and a tile T in {C, DL, DR} (an inner run), if T's side
#     at q is ONE interior edge e, then e ends at a non-corner vertex w of the inner word with d(w) >= 3 + (number of such edges
#     at w), whose defect no tile charge counts: +4 per such side.  So T's side facing S / B has >= 2 interior edges (cost of
#     the tile with that side constrained, Rl::costw) or pays 4.  Pend carries sb = 1 when the left neighbour across a degree-3
#     junction is S or B; the memo key includes it.
rep("struct Pend { int typ; int i; int l; int lL; };", "struct Pend { int typ; int i; int l; int lL; int sb = 0; };")
rep("static bool SWAP = false; static int SWAPEXTRA = 4; static bool TRACE = false;\n",
    "static bool SWAP = false; static int SWAPEXTRA = 4; static bool TRACE = false; static bool SWAPW = false;\n")
rep("  int cost(int typ, int i, int l, int lL, int lR) {",
    "  // SWAPW: cost of a C / DL / DR tile whose side(s) in mask m (1 = left, 2 = right) have >= 2 interior edges (3-site\n"
    "  // conditions dropped as in SWAP mode; each extra edge is a piece of >= 1 letter, the inner arc a' stays nonempty)\n"
    "  int costw(int typ, int i, int l, int lL, int lR, int m) const {\n"
    "    int c = n - l, best = INF;\n"
    "    if (typ == DL_) { if (lL != CORNER || !(m & 2) || lR == CORNER) return INF;\n"
    "      for (int a : sides(i, l, true, lR)) if (mp[i][(l + a) % n] >= 1 && a + 2 <= c) best = min(best, 2);\n"
    "      return best; }\n"
    "    if (typ == DR_) { if (lR != CORNER || !(m & 1) || lL == CORNER) return INF;\n"
    "      for (int b : sides(i, l, false, lL)) if (b >= 1 && b < n && msuf[i][n - b] >= 1 && b + 2 <= c) best = min(best, 2);\n"
    "      return best; }\n"
    "    if (typ == C_) { if (lL == CORNER || lR == CORNER) return INF;\n"
    "      for (int a : sides(i, l, true, lR)) for (int b : sides(i, l, false, lL)) {\n"
    "        if (a + b > c - 1) continue;\n"
    "        for (int i1 = (m & 1) ? 2 : 1; i1 <= 2; i1++) for (int i2 = (m & 2) ? 2 : 1; i2 <= 2; i2++) {\n"
    "          if (i1 == 2 && !(b >= 1 && b < n && msuf[i][n - b] >= 1)) continue;\n"
    "          if (i2 == 2 && mp[i][(l + a) % n] < 1) continue;\n"
    "          if ((i1 - 1) + (i2 - 1) > c - 1 - a - b) continue;\n"
    "          best = min(best, 2 * (i1 + i2 - 2));\n"
    "        }\n"
    "      }\n"
    "      return best; }\n"
    "    return INF;\n"
    "  }\n"
    "  int cost(int typ, int i, int l, int lL, int lR) {")
rep("  void accept() {\n",
    "  int fcost(const Pend& pd, int lR, bool rSB) {   // cost of the finished tile pd (right side lR); SWAPW: + forced wild vertices\n"
    "    if (pd.lL == NONE) return 0;\n"
    "    int base = T.cost(pd.typ, pd.i, pd.l, pd.lL, lR);\n"
    "    if (!SWAPW) return base;\n"
    "    bool Lc = pd.sb && (pd.typ == C_ || pd.typ == DR_), Rc = rSB && (pd.typ == C_ || pd.typ == DL_);\n"
    "    if (!Lc && !Rc) return base;\n"
    "    int best = INF;\n"
    "    for (int a = 0; a <= (Lc ? 1 : 0); a++) for (int b = 0; b <= (Rc ? 1 : 0); b++) {\n"
    "      int m = (a ? 1 : 0) | (b ? 2 : 0);\n"
    "      int c = m ? T.costw(pd.typ, pd.i, pd.l, pd.lL, lR, m) : base;\n"
    "      if (c >= INF) continue;\n"
    "      c += (Lc && !a ? 4 : 0) + (Rc && !b ? 4 : 0);\n"
    "      best = min(best, c);\n"
    "    }\n"
    "    return best;\n"
    "  }\n"
    "  void accept() {\n")
rep("    if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 4 <= budget) { accept(); return; }",
    "    if (cost + fcost(pd, FREE, false) + T.cost(typ0, i0, l0, FREE, eA) + 4 <= budget) { accept(); return; }")
rep("    for (int e = 1; e <= em; e++) if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, e) + T.cost(typ0, i0, l0, e, eA) <= budget) { accept(); return; }",
    "    for (int e = 1; e <= em; e++) if (cost + fcost(pd, e, typ0 == S_ || typ0 == B_) + T.cost(typ0, i0, l0, e, eA) <= budget) { accept(); return; }")
rep("    if (cs && cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget) accept();",
    "    if (cs && cost + fcost(pd, FREE, false) + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget) accept();")
rep("key = key * 2 + (cs ? 1 : 0); key = key * 64 + (eA + 3);\n      if (!seen.insert(key).second) return;",
    "key = key * 2 + (cs ? 1 : 0); key = key * 64 + (eA + 3); key = key * 2 + (pd.sb ? 1 : 0);\n      if (!seen.insert(key).second) return;")
rep("      int c = pd.typ == DR_ ? T.cost(DR_, pd.i, pd.l, pd.lL, CORNER) : 3;",
    "      int c = pd.typ == DR_ ? fcost(pd, CORNER, false) : 3;")
rep("    int cfree = fin(pd.typ, pd.i, pd.l, pd.lL, FREE);", "    int cfree = fcost(pd, FREE, false);")
rep("        int c = fin(pd.typ, pd.i, pd.l, pd.lL, e); if (cost + c > budget) continue;\n"
    "        int ne = isA ? e : eA;\n"
    "        if (sh) rec(o + l, nS + 1, cost + c, gap, Pend{S_, i, l, e}, cs, ne);\n"
    "        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; rec(o + l, nS, cost + c, gap + l, Pend{ty, i, l, e}, cs, ne); }",
    "        int c = fcost(pd, e, false), cSB = SWAPW ? fcost(pd, e, true) : c; if (cost + min(c, cSB) > budget) continue;\n"
    "        int ne = isA ? e : eA; int sbn = (SWAPW && (pd.typ == S_ || pd.typ == B_)) ? 1 : 0;\n"
    "        if (sh && cost + cSB <= budget) rec(o + l, nS + 1, cost + cSB, gap, Pend{S_, i, l, e, sbn}, cs, ne);\n"
    "        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; int cc = ty == B_ ? cSB : c; if (cost + cc > budget) continue; rec(o + l, nS, cost + cc, gap + l, Pend{ty, i, l, e, sbn}, cs, ne); }")
rep("    const char* t = getenv(\"TRACE\"); TRACE = t && t[0] == '1'; }",
    "    const char* t = getenv(\"TRACE\"); TRACE = t && t[0] == '1';\n"
    "    const char* w = getenv(\"SWAPW\"); SWAPW = SWAP && w && w[0] == '1'; if (SWAPW) fprintf(stderr, \"SWAPW: forced wild inner vertices charged\\n\"); }")
# (8) Round 49's test skips an anchor tile covering the whole word (never needed at sigma >= 2).  At sigma' = 1 a u-shell could
#     carry all of u (u itself a 3-site): then its two ends meet at one vertex, a degree-3 vertex (an edge shared with itself) or a
#     wild vertex (+4), as in round49_exact_gapfilter.py.  Under SWAP this case is now tested (none of the Round 57 inputs has it).
rep("            if (l == N) continue;",
    "            if (l == N) {   // SWAP: one region carries the whole outer word (Round 49 skips this case)\n"
    "              if (SWAP && ty != DL_ && (ty == S_ ? 1 : 0) == sigma) {\n"
    "                bool ok = T.cost(ty, i, l, FREE, FREE) + 4 <= budget;\n"
    "                for (int e = 1; !ok && e <= T.common(i, l, i); e++) ok = T.cost(ty, i, l, e, e) <= budget;\n"
    "                if (ok) { found = true; fprintf(stderr, \"  witness %s whole-word tile r%d[0,%d) budget %d\\n\", v.c_str(), i, l, budget); }\n"
    "              }\n"
    "              continue;\n"
    "            }")
s = s.replace('#include', '// patched by round57_exact_swap.py (swapped U3SITE test, active with SWAP=1)\n#include', 1)
open(dst, 'w').write(s)
print('patched', src, '->', dst)
