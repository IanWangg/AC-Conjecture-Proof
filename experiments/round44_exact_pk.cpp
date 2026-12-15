// Round 44, track exact: piece data P_1 .. P_7 of cyclic words (one word per line, first field), for the C(k) census of the closures.
// R = the distinct rotations of W and W^-1 (W cyclically reduced); a piece is a common prefix of two distinct elements of R;
// e(r) = the longest piece that is a prefix of r = max(lcp(r, r')) over r' != r in R (in sorted order: the two neighbours);
// the longest piece starting at position i of r is e(rot(r, i)) (a rotation of r is an element of R), and every subword of a piece is a
// piece, so the greedy factorisation (longest piece at each step) reaches furthest; P_k = max over r in R of min(n, greedy reach of k
// pieces from position 0 of r).  C(k) <=> P_{k-1} < n.  pp = W is a proper power.
// Output: "PK W n m P2 P3 P4 P5 P6 P7 pp" (P1 = m).  Build: g++ -O2 -o pk round44_exact_pk.cpp
#include <bits/stdc++.h>
using namespace std;
static string inv(const string& w) { string r(w.rbegin(), w.rend()); for (char& c : r) c = isupper(c) ? tolower(c) : toupper(c); return r; }
static string cred(string w) {
  string s; for (char c : w) { if (!s.empty() && s.back() != c && toupper(s.back()) == toupper(c)) s.pop_back(); else s.push_back(c); }
  size_t i = 0, j = s.size(); while (j - i >= 2 && s[i] != s[j - 1] && toupper(s[i]) == toupper(s[j - 1])) { i++; j--; }
  return s.substr(i, j - i);
}
int main(int argc, char** argv) {
  ios::sync_with_stdio(false);
  string line;
  while (getline(cin, line)) {
    istringstream ls(line); string W0; if (!(ls >> W0) || W0[0] == '#') continue;
    string W = cred(W0); int n = W.size(); if (n == 0) continue;
    set<string> S; string Wi = inv(W);
    for (int i = 0; i < n; i++) { S.insert(W.substr(i) + W.substr(0, i)); S.insert(Wi.substr(i) + Wi.substr(0, i)); }
    vector<string> R(S.begin(), S.end()); int N = R.size();
    map<string, int> e;
    for (int k = 0; k < N; k++) {
      int best = 0;
      for (int d : {-1, 1}) { int j = k + d; if (j < 0 || j >= N) continue; int l = 0; while (l < n && R[k][l] == R[j][l]) l++; best = max(best, l); }
      e[R[k]] = best;
    }
    int P[8] = {0};
    for (int k = 0; k < N; k++) {
      const string& r = R[k]; int pos = 0;
      for (int t = 1; t <= 7; t++) {
        if (pos < n) { string rot = r.substr(pos) + r.substr(0, pos); int l = e[rot]; if (l == 0) { for (int q = t; q <= 7; q++) P[q] = max(P[q], pos); break; } pos += l; }
        P[t] = max(P[t], min(pos, n));
      }
    }
    bool pp = false; for (int d = 1; d < n; d++) if (n % d == 0 && W.substr(d) + W.substr(0, d) == W) { pp = true; break; }
    printf("PK %s n %d m %d P2 %d P3 %d P4 %d P5 %d P6 %d P7 %d pp %d\n", W0.c_str(), n, P[1], P[2], P[3], P[4], P[5], P[6], P[7], (int)pp);
  }
}
