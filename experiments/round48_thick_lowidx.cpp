// round48_thick_lowidx.cpp -- Round 48, track thick.  Written for this round.
//
// NON-TRIVIALITY CERTIFICATES BY SMALL TRANSITIVE PERMUTATION REPRESENTATIONS (a low-index subgroup search, written
// from scratch; no GAP).  For G = <x, y, z[, w] | relators> the program searches for a complete coset table on n points,
// 2 <= n <= NMAX, in which every relator acts trivially: the first undefined entry (coset, letter) is set to an existing
// coset whose inverse entry is free or to a new coset; after every assignment all rotations of all relators are scanned
// from every coset (a scan with exactly one gap is a deduction, a closed scan that does not return is a conflict).  A
// complete table with n >= 2 cosets is a transitive action of G on n points, hence a non-trivial image of G.  The table
// is printed as permutations in cycle notation ("LOWINDEX n IMG P_x ; P_y ; ..."), the format read by
// experiments/round48_thick_permcheck.py, which re-checks every relator on every point.
//
// Usage: lowidx NMAX [NODEBUDGET] < IN.tsv  (column 1 = relators separated by commas, letters x X y Y z Z w W)
//        output: key<TAB>LOWINDEX n IMG ...  |  key<TAB>NONE (no table up to NMAX)  |  key<TAB>BUDGET
// Build: g++ -O2 -std=c++17 -o lowidx round48_thick_lowidx.cpp
#include <bits/stdc++.h>
using namespace std;
static int NMAX = 8, K = 3, NC = 6; static long long BUDGET = 3000000, nodes = 0;
static vector<vector<int>> RELS;   // all rotations of all relators, letters 0..2K-1 (l ^ 1 = inverse)
struct Tab { int cnt; int t[16][8]; };
static bool propagate(Tab& T) {
  for (bool changed = true; changed;) { changed = false;
    for (int c = 0; c < T.cnt; c++) for (auto& r : RELS) { int L = r.size();
      int f = c, i = 0; while (i < L && T.t[f][r[i]] >= 0) { f = T.t[f][r[i]]; i++; }
      if (i == L) { if (f != c) return false; continue; }
      int b = c, j = L - 1; while (j >= i && T.t[b][r[j] ^ 1] >= 0) { b = T.t[b][r[j] ^ 1]; j--; }
      if (j < i) { if (f != b) return false; continue; }
      if (i == j) { int col = r[i]; if (T.t[f][col] >= 0 || T.t[b][col ^ 1] >= 0) return false; T.t[f][col] = b; T.t[b][col ^ 1] = f; changed = true; } } }
  return true;
}
static bool search(Tab& T, Tab& out) {
  if (++nodes > BUDGET) return false;
  int fc = -1, fg = -1;
  for (int c = 0; c < T.cnt && fc < 0; c++) for (int g = 0; g < NC; g++) if (T.t[c][g] < 0) { fc = c; fg = g; break; }
  if (fc < 0) { if (T.cnt >= 2) { out = T; return true; } return false; }
  for (int d = 0; d <= T.cnt && d < NMAX; d++) {
    if (d < T.cnt && T.t[d][fg ^ 1] >= 0) continue;
    Tab U = T; if (d == T.cnt) { U.cnt++; for (int g = 0; g < NC; g++) U.t[d][g] = -1; }
    U.t[fc][fg] = d; U.t[d][fg ^ 1] = fc;
    if (!propagate(U)) continue;
    if (search(U, out)) return true;
    if (nodes > BUDGET) return false;
  }
  return false;
}
static string cycles(const vector<int>& p) {   // p[i] = image of point i (0-based) -> GAP notation, 1-based
  int n = p.size(); vector<char> s(n, 0); string o;
  for (int i = 0; i < n; i++) if (!s[i]) { vector<int> cy; int j = i; while (!s[j]) { s[j] = 1; cy.push_back(j); j = p[j]; }
    if (cy.size() > 1) { o += "("; for (size_t k = 0; k < cy.size(); k++) o += (k ? "," : "") + to_string(cy[k] + 1); o += ")"; } }
  return o.empty() ? "()" : o;
}
int main(int argc, char** argv) {
  if (argc >= 2) NMAX = atoi(argv[1]); if (argc >= 3) BUDGET = atoll(argv[2]);
  if (NMAX > 16) NMAX = 16;
  string line; const string LET = "xXyYzZwW";
  while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
    string key = line.substr(0, line.find('\t'));
    vector<vector<int>> rel; int maxg = 0; { stringstream ss(key); string w; while (getline(ss, w, ',')) { vector<int> r; for (char ch : w) { int l = LET.find(ch); r.push_back(l); maxg = max(maxg, l / 2 + 1); } rel.push_back(r); } }
    K = max(maxg, (int)rel.size()); NC = 2 * K;
    RELS.clear(); for (auto& r : rel) for (size_t s = 0; s < r.size(); s++) { vector<int> q; for (size_t k = 0; k < r.size(); k++) q.push_back(r[(s + k) % r.size()]); RELS.push_back(q); }
    Tab T; T.cnt = 1; for (int g = 0; g < NC; g++) T.t[0][g] = -1; nodes = 0; Tab out;
    bool ok = propagate(T) && search(T, out);
    if (ok) { string img; for (int g = 0; g < K; g++) { vector<int> p(out.cnt); for (int c = 0; c < out.cnt; c++) p[c] = out.t[c][2 * g]; img += (g ? " ; " : "") + cycles(p); }
      printf("%s\tLOWINDEX %d IMG %s\n", key.c_str(), out.cnt, img.c_str()); }
    else printf("%s\t%s\n", key.c_str(), nodes > BUDGET ? "BUDGET" : "NONE");
    fflush(stdout); }
  return 0;
}
