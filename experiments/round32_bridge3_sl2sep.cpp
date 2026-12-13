// round32_bridge3_sl2sep.cpp -- Round 32, track bridge3.
//
// Exact separation of conjugacy classes in one-relator groups G_W = <x, y | W> by SL(2, F_p) characters
// (the central sign is kept: Round 31 (hubs) showed that it is invisible to small permutation quotients).
//
// Input lines "W u t" (cyclic words over x X y Y).  Question: is u ~ t^{+-1} in G_W?
// For every prime 3 <= p <= PMAX and every trace triple (a, b, c) in F_p^3 with a^2+b^2+c^2-abc-2 != 2
// (absolutely irreducible characters), a pair X = [[0,1],[-1,a]], Y in SL(2,p) with tr Y = b, tr XY = c is
// constructed.  If W(X,Y) = +I, rho: G_W -> SL(2,p) is a homomorphism; conjugate elements have equal traces and
// tr g^-1 = tr g in SL(2), so tr u(X,Y) != tr t(X,Y) proves u !~ t^{+-1}.  If W(X,Y) = -I, rho is a homomorphism
// to PSL(2,p) and tr^2 is the invariant.
// Output: "SL2SEP W u t p sign X11 X12 X21 X22 Y11 Y12 Y21 Y22 tr_u tr_t" (matrices mod p, words multiplied left
// to right: the image of the word x1 x2 ... is X1 X2 ...), or "NOSL2 W u t PMAX".
// Independent check: experiments/round32_bridge3_sl2check.py.
// Build: g++ -O2 -march=native -std=c++17 -o sl2sep round32_bridge3_sl2sep.cpp
// Usage: sl2sep [--pmax 31] [--pmin 3] INFILE > OUT
#include <bits/stdc++.h>
using namespace std;
struct Mat { int a, b, c, d; };
static inline Mat mm(const Mat& A, const Mat& B, int p) {
  return {(int)((1LL * A.a * B.a + 1LL * A.b * B.c) % p), (int)((1LL * A.a * B.b + 1LL * A.b * B.d) % p),
          (int)((1LL * A.c * B.a + 1LL * A.d * B.c) % p), (int)((1LL * A.c * B.b + 1LL * A.d * B.d) % p)};
}
static inline Mat minv(const Mat& A, int p) { return {A.d, (p - A.b) % p, (p - A.c) % p, A.a}; }
struct Rep { int p, sign; Mat X, Y, Xi, Yi; };
static Mat evalw(const Rep& r, const string& w) {
  Mat R = {1, 0, 0, 1};
  for (char ch : w) R = mm(R, ch == 'x' ? r.X : ch == 'X' ? r.Xi : ch == 'y' ? r.Y : r.Yi, r.p);
  return R;
}
int main(int argc, char** argv) {
  int PMAX = 31, PMIN = 3; string inf;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    if (a == "--pmax") PMAX = atoi(argv[++i]);
    else if (a == "--pmin") PMIN = atoi(argv[++i]);
    else inf = a;
  }
  vector<int> primes;
  for (int q = max(3, PMIN); q <= PMAX; q++) { bool pr = true; for (int d = 2; d * d <= q; d++) if (q % d == 0) pr = false; if (pr) primes.push_back(q); }
  ifstream in(inf); string line;
  vector<string> order; map<string, vector<pair<string, string>>> byW;
  while (getline(in, line)) {
    stringstream ss(line); string W, u, t; if (!(ss >> W >> u >> t)) continue;
    if (!byW.count(W)) order.push_back(W);
    byW[W].push_back({u, t});
  }
  size_t nsep = 0, nno = 0;
  for (auto& W : order) {
    auto& L = byW[W];
    vector<bool> done(L.size(), false); size_t left = L.size();
    for (int p : primes) {
      if (left == 0) break;
      vector<int> sq(p, -1); for (int r = 0; r < p; r++) sq[(1LL * r * r) % p] = r;
      long long inv2 = (p + 1) / 2;
      for (int a = 0; a < p && left; a++) for (int b = 0; b < p && left; b++) for (int c = 0; c < p && left; c++) {
        long long k = ((1LL * a * a + 1LL * b * b + 1LL * c * c - 1LL * a * b % p * c - 2) % p + p) % p;
        if (k == 2 % p) continue;
        bool built = false; Rep r; r.p = p;
        for (int t = 1; t < p && !built; t++) {
          long long B = ((b - 1LL * a * t) % p + p) % p, C = ((1LL * t * t - 1LL * c * t + 1) % p + p) % p;
          long long disc = ((B * B - 4 * C) % p + p) % p;
          int s = sq[disc]; if (s < 0) continue;
          int y22 = (int)(((B + s) % p) * inv2 % p);
          int y12 = (int)(((t + 1LL * a * y22 - c) % p + p) % p);
          int y11 = ((b - y22) % p + p) % p;
          r.X = {0, 1, p - 1, a}; r.Y = {y11, y12, t, y22};
          if (((1LL * y11 * y22 - 1LL * y12 * t) % p + p) % p != 1) continue;
          built = true;
        }
        if (!built) continue;
        r.Xi = minv(r.X, p); r.Yi = minv(r.Y, p);
        Mat R = evalw(r, W);
        if (R.b != 0 || R.c != 0 || R.a != R.d) continue;
        if (R.a == 1) r.sign = 1; else if (R.a == p - 1) r.sign = -1; else continue;
        for (size_t i = 0; i < L.size(); i++) {
          if (done[i]) continue;
          Mat U = evalw(r, L[i].first), T = evalw(r, L[i].second);
          int tu = (U.a + U.d) % p, tt = (T.a + T.d) % p;
          bool sep = r.sign == 1 ? (tu != tt) : ((1LL * tu * tu - 1LL * tt * tt) % p != 0);
          if (!sep) continue;
          done[i] = true; left--; nsep++;
          printf("SL2SEP %s %s %s %d %d %d %d %d %d %d %d %d %d %d %d\n", W.c_str(), L[i].first.c_str(), L[i].second.c_str(), p, r.sign,
                 r.X.a, r.X.b, r.X.c, r.X.d, r.Y.a, r.Y.b, r.Y.c, r.Y.d, tu, tt);
        }
      }
    }
    for (size_t i = 0; i < L.size(); i++) if (!done[i]) { nno++; printf("NOSL2 %s %s %s %d\n", W.c_str(), L[i].first.c_str(), L[i].second.c_str(), PMAX); }
    fflush(stdout);
  }
  fprintf(stderr, "# sl2sep primes %d..%d: %zu separated, %zu not separated\n", max(3, PMIN), PMAX, nsep, nno);
  return 0;
}
