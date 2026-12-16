// Round 48, track exact (research/round-48-exact.md section 1.5): finite-quotient separation of the sigma = 3 candidates.
// Input: CERT3 lines of round48_exact_dr3 certify3 (W, u and the NEW3:v candidates).  For each W the program lists permutation
// representations rho: <x, y | W> -> S_k (k = 3..KMAX; rho(x) runs over one representative of every cycle type, rho(y) over S_k,
// W(rho(x), rho(y)) = id, non-abelian image), and for each candidate v looks for a rho with cycletype(rho(v)) != cycletype(rho(u)).
// Different cycle types => rho(v) is conjugate neither to rho(u) nor to rho(u)^-1 in S_k => v is conjugate to neither u nor u^-1 in
// G_W.  Output: "SEP W u v k X Y" (X, Y = images of x, y as 0-based lists, words act on the right, letter by letter) or "UNSEP W u v".
// Usage: permsep KMAX FILE
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Perm;
static Perm mul(const Perm& a, const Perm& b) { Perm c(a.size()); for (size_t i = 0; i < a.size(); i++) c[i] = b[a[i]]; return c; }   // i -> b(a(i))
static Perm pinv(const Perm& a) { Perm c(a.size()); for (size_t i = 0; i < a.size(); i++) c[a[i]] = i; return c; }
static Perm evalw(const string& w, const Perm& X, const Perm& Y, const Perm& Xi, const Perm& Yi) {
  int k = X.size(); Perm p(k); iota(p.begin(), p.end(), 0);
  for (char c : w) { const Perm& g = c == 'x' ? X : c == 'X' ? Xi : c == 'y' ? Y : Yi; for (int i = 0; i < k; i++) p[i] = g[p[i]]; }
  return p;
}
static vector<int> cyctype(const Perm& p) {
  int k = p.size(); vector<int> seen(k, 0), t;
  for (int i = 0; i < k; i++) if (!seen[i]) { int l = 0, j = i; while (!seen[j]) { seen[j] = 1; j = p[j]; l++; } t.push_back(l); }
  sort(t.begin(), t.end()); return t;
}
static void partitions(int k, int mx, vector<int>& cur, vector<vector<int>>& out) {
  if (k == 0) { out.push_back(cur); return; }
  for (int p = min(k, mx); p >= 1; p--) { cur.push_back(p); partitions(k - p, p, cur, out); cur.pop_back(); }
}
struct Hom { int k; Perm X, Y, Xi, Yi; };
static vector<Hom> homs_for(const string& W, int k) {
  vector<Hom> H; vector<vector<int>> parts; vector<int> cur; partitions(k, k, cur, parts);
  Perm Y(k); 
  for (auto& pt : parts) {
    Perm X(k); int s = 0; for (int l : pt) { for (int j = 0; j < l; j++) X[s + j] = s + (j + 1) % l; s += l; }
    Perm Xi = pinv(X);
    iota(Y.begin(), Y.end(), 0);
    do {
      Perm Yi = pinv(Y);
      Perm p = evalw(W, X, Y, Xi, Yi); bool id = true; for (int i = 0; i < k; i++) if (p[i] != i) { id = false; break; }
      if (!id) continue;
      if (mul(X, Y) == mul(Y, X)) continue;   // abelian image: factors through G^ab = Z, useless here
      H.push_back({k, X, Y, Xi, Yi});
    } while (next_permutation(Y.begin(), Y.end()));
  }
  return H;
}
int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: permsep KMAX FILE\n"); return 1; }
  int KMAX = atoi(argv[1]); ifstream in(argv[2]); string line;
  map<string, long long> tot;
  while (getline(in, line)) {
    if (line.rfind("CERT3 ", 0) != 0) continue;
    istringstream is(line); vector<string> f; string x; while (is >> x) f.push_back(x);
    string W = f[2], u; vector<string> V;
    for (size_t i = 0; i + 1 < f.size(); i++) if (f[i] == "u") { u = f[i + 1]; break; }
    for (auto& t : f) if (t.rfind("NEW3:", 0) == 0) V.push_back(t.substr(5));
    if (V.empty()) continue;
    tot["pairs"]++;
    vector<char> done(V.size(), 0); size_t left = V.size();
    for (int k = 3; k <= KMAX && left; k++) {
      vector<Hom> H = homs_for(W, k);
      tot["homs k=" + to_string(k)] += H.size();
      for (auto& h : H) {
        vector<int> cu = cyctype(evalw(u, h.X, h.Y, h.Xi, h.Yi));
        for (size_t q = 0; q < V.size(); q++) {
          if (done[q]) continue;
          if (cyctype(evalw(V[q], h.X, h.Y, h.Xi, h.Yi)) != cu) {
            done[q] = 1; left--; tot["separated"]++; tot["separated at k=" + to_string(k)]++;
            printf("SEP W %s u %s v %s k %d X", W.c_str(), u.c_str(), V[q].c_str(), k); for (int i : h.X) printf(" %d", i);
            printf(" Y"); for (int i : h.Y) printf(" %d", i); printf("\n");
          }
        }
        if (!left) break;
      }
    }
    for (size_t q = 0; q < V.size(); q++) if (!done[q]) { tot["unseparated"]++; printf("UNSEP W %s u %s v %s\n", W.c_str(), u.c_str(), V[q].c_str()); }
    fflush(stdout);
  }
  printf("# permsep KMAX %d:", KMAX); for (auto& kv : tot) printf(" '%s': %lld,", kv.first.c_str(), kv.second); printf("\n");
  return 0;
}
