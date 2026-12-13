// round33_bridge4_lowindex.cpp -- Round 33, track bridge4.
//
// Transitive permutation representations of the one-relator group G_W = <x, y | W>, one per conjugacy class of
// subgroups of index n, 3 <= n <= NMAX (a C++ replacement for GAP's LowIndexSubgroupsFpGroup as used by
// experiments/round31_bridge2_lis.g; the output has the same format and can be read by the family-length-2
// engines with --lis).
//
// Method (Sims' low-index algorithm).  A coset table on cosets 0..n-1 has entries T[c][g] for g = x, X, y, Y
// (c.g, right cosets), with T[c][g] = d iff T[d][g^-1] = c.  The search fills the first undefined entry in
// row-major order (coset, then letter x, X, y, Y) with an existing coset or with the next new coset; after every
// definition the relator W is scanned from every coset (forward and backward; a complete scan must close, a
// scan with exactly one gap gives a deduction), until nothing changes; a contradiction prunes the branch.
// New cosets appear in row-major order, so every complete table is standardized and every subgroup of index
// <= NMAX is produced exactly once.  A complete table is printed iff it is lexicographically smallest among
// its n re-standardizations (one per base point), i.e. exactly once per conjugacy class of subgroups.
// The scan of W from every coset suffices: a W-cycle with one undefined edge is a path through all its points,
// so its base point (position 0) is a known coset.
//
// Every printed pair (img x, img y) satisfies W(img x, img y) = 1 (checked again before printing) and generates
// a transitive group, so it is a transitive representation of G_W; completeness is reported per class
// (a per-class node budget; "complete" means the whole search tree was explored).
//
// Usage:  lowindex NMAX [BUDGET] < classes.txt > classes.lis
//   input: one class word per line (letters x X y Y); output lines "W n img(x)_0..img(x)_{n-1} img(y)_0..",
//   0-based images i -> i^g (letters applied left to right); summary per class on stderr:
//   "# W counts by index 1..NMAX (subgroup classes) nodes complete|BUDGET".
#include <bits/stdc++.h>
using namespace std;

static int N;                 // maximal index
static int K;                 // relator length
static vector<int> REL;       // letters 0 = x, 1 = X, 2 = y, 3 = Y; inverse of g is g ^ 1
static int T[17][4];
static int NC;                // number of cosets defined
static vector<pair<int, int>> TRAIL;
static long long NODES, BUDGET;
static bool HIT;
static vector<long long> CNT;
static string WSTR;
static vector<string> OUTL;

static inline bool setE(int c, int g, int d) {
  if (T[c][g] >= 0) return T[c][g] == d;
  int gi = g ^ 1;
  if (T[d][gi] >= 0 && T[d][gi] != c) return false;
  T[c][g] = d; TRAIL.push_back({c, g});
  if (T[d][gi] < 0) { T[d][gi] = c; TRAIL.push_back({d, gi}); }
  return true;
}
static inline void undo(size_t mark) {
  while (TRAIL.size() > mark) { auto e = TRAIL.back(); TRAIL.pop_back(); T[e.first][e.second] = -1; }
}
// scan W from every coset until no deduction; false on contradiction
static bool scan_all() {
  bool changed = true;
  while (changed) {
    changed = false;
    for (int c = 0; c < NC; c++) {
      int f = c, i = 0;
      while (i < K && T[f][REL[i]] >= 0) { f = T[f][REL[i]]; i++; }
      if (i == K) { if (f != c) return false; continue; }
      int b = c, j = K - 1;
      while (j >= i && T[b][REL[j] ^ 1] >= 0) { b = T[b][REL[j] ^ 1]; j--; }
      if (j < i) { if (f != b) return false; continue; }   // cannot happen (i < K and the entry at i is undefined)
      if (j == i) { if (!setE(f, REL[i], b)) return false; changed = true; }
    }
  }
  return true;
}
// is the complete table (NC cosets) the lexicographically smallest of its re-standardizations?
static bool is_canonical() {
  int n = NC;
  vector<int> num(n), ord(n);
  for (int b = 1; b < n; b++) {
    fill(num.begin(), num.end(), -1);
    num[b] = 0; ord[0] = b; int cnt = 1;
    int cmp = 0;   // -1: re-standardized table smaller, +1: larger, 0: equal so far
    for (int i = 0; i < n && cmp == 0; i++) {
      int old = ord[i];
      for (int g = 0; g < 4 && cmp == 0; g++) {
        int d = T[old][g];
        if (num[d] < 0) { num[d] = cnt; ord[cnt] = d; cnt++; }
        int v = num[d];
        if (v < T[i][g]) cmp = -1; else if (v > T[i][g]) cmp = 1;
      }
    }
    if (cmp < 0) return false;
  }
  return true;
}
static void emit() {
  int n = NC;
  // re-check: W acts trivially at every coset; transitivity holds by construction (standardized table)
  for (int c = 0; c < n; c++) { int f = c; for (int l : REL) f = T[f][l]; if (f != c) { fprintf(stderr, "relator check failed\n"); exit(3); } }
  CNT[n]++;
  if (n < 3) return;
  string s = WSTR + " " + to_string(n);
  for (int i = 0; i < n; i++) s += " " + to_string(T[i][0]);
  for (int i = 0; i < n; i++) s += " " + to_string(T[i][2]);
  OUTL.push_back(s);
}
static void search() {
  if (HIT) return;
  if (++NODES > BUDGET) { HIT = true; return; }
  int c0 = -1, g0 = -1;
  for (int c = 0; c < NC && c0 < 0; c++) for (int g = 0; g < 4; g++) if (T[c][g] < 0) { c0 = c; g0 = g; break; }
  if (c0 < 0) { if (is_canonical()) emit(); return; }
  int lim = NC < N ? NC + 1 : NC;
  for (int d = 0; d < lim; d++) {
    size_t mark = TRAIL.size(); int nc0 = NC;
    if (d == NC) NC++;
    if (setE(c0, g0, d) && scan_all()) search();
    undo(mark); NC = nc0;
    if (HIT) return;
  }
}

int main(int argc, char** argv) {
  if (argc < 2) { fprintf(stderr, "usage: lowindex NMAX [BUDGET] < classes > out\n"); return 1; }
  N = atoi(argv[1]); BUDGET = argc > 2 ? atoll(argv[2]) : 200000000LL;
  if (N < 1 || N > 16) { fprintf(stderr, "NMAX must be in 1..16\n"); return 1; }
  string line; size_t ncls = 0, nout = 0, nhit = 0;
  while (getline(cin, line)) {
    string w; for (char ch : line) if (ch == 'x' || ch == 'X' || ch == 'y' || ch == 'Y') w += ch; else if (ch == ' ') break;
    if (w.empty()) continue;
    WSTR = w; REL.clear();
    for (char ch : w) REL.push_back(ch == 'x' ? 0 : ch == 'X' ? 1 : ch == 'y' ? 2 : 3);
    K = (int)REL.size();
    for (int c = 0; c < 17; c++) for (int g = 0; g < 4; g++) T[c][g] = -1;
    NC = 1; TRAIL.clear(); NODES = 0; HIT = false; CNT.assign(N + 1, 0); OUTL.clear();
    if (scan_all()) search();
    ncls++; if (HIT) nhit++;
    for (auto& s : OUTL) { puts(s.c_str()); nout++; }
    fprintf(stderr, "# %s counts", w.c_str());
    for (int n = 1; n <= N; n++) fprintf(stderr, " %lld", CNT[n]);
    fprintf(stderr, " nodes %lld %s\n", NODES, HIT ? "BUDGET" : "complete");
  }
  fprintf(stderr, "# classes %zu, representations of degree 3..%d printed %zu, classes with incomplete search (budget) %zu\n", ncls, N, nout, nhit);
  return 0;
}
