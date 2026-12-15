// Round 44, track en: brute-force frozen balls (independent second check of experiments/round44_en_famsym.py).
// For each input line "W s C" (cyclic words over x, y, X = x^-1, Y = y^-1; C an integer cap) the program computes the connected
// component of s in the graph on cyclic words of length <= C (up to rotation and inversion) whose edges are the forward moves
// z -> cyc(rot_i(z) rot_j(W^{+-1})), every rotation pair enumerated (no run structure, no Lemma A), and prints
//   BALL <size> <minlen> <md5-free order-independent hash> followed by the sorted canonical words on one line (if --words).
// Canonical word = least string (ASCII order X < Y < x < y) among the rotations of w and of w^-1 (as round40_en_bnball.py).
// B-moves (Round 38 Lemma 1) need a word of length <= C - |W|; minlen is printed so that the caller can check min > C - |W|.
// Build: g++ -O2 -std=c++17 -o bball experiments/round44_en_bball.cpp ; usage: ./bball [--words] < lines
#include <bits/stdc++.h>
using namespace std;
static char inv(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static string inverse(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = inv(c); return r; }
static string cycred(const string& w) {
  string st; for (char c : w) { if (!st.empty() && st.back() == inv(c)) st.pop_back(); else st.push_back(c); }
  size_t i = 0, j = st.size(); while (j - i >= 2 && st[i] == inv(st[j - 1])) { i++; j--; }
  return st.substr(i, j - i);
}
static string canon(const string& w) {
  string best; string wi = inverse(w); size_t n = w.size();
  for (int t = 0; t < 2; t++) { const string& u = t ? wi : w; string d = u + u;
    for (size_t i = 0; i < n; i++) { if (best.empty() || d.compare(i, n, best) < 0) best = d.substr(i, n); } }
  return best;
}
int main(int argc, char** argv) {
  bool words = argc > 1 && string(argv[1]) == "--words";
  string W, s; long C;
  while (cin >> W >> s >> C) {
    string s0 = canon(cycred(s)); set<string> seen = {s0}; vector<string> q = {s0};
    string Vs[2] = {W, inverse(W)}; size_t m = W.size();
    for (size_t k = 0; k < q.size(); k++) {
      string u = q[k]; size_t n = u.size();
      for (int e = 0; e < 2; e++) for (size_t j = 0; j < m; j++) {
        string V = Vs[e].substr(j) + Vs[e].substr(0, j);
        for (size_t i = 0; i < n; i++) {
          string z = u.substr(i) + u.substr(0, i);
          string t = cycred(z + V);
          if (t.empty() || (long)t.size() > C) continue;
          string c = canon(t); if (seen.insert(c).second) q.push_back(c);
        }
      }
    }
    size_t mn = SIZE_MAX; unsigned long long h = 0;
    for (auto& w : seen) { mn = min(mn, w.size()); h += std::hash<string>{}(w) * 0x9E3779B97F4A7C15ULL; }
    printf("BALL %zu %zu %llx", seen.size(), mn, h);
    if (words) for (auto& w : seen) printf(" %s", w.c_str());
    printf("\n"); fflush(stdout);
  }
  return 0;
}
