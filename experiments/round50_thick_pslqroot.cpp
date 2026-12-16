// round50_thick_pslqroot.cpp -- Round 50, track thick.  Written for this round.
//
// Non-triviality certificates by homomorphisms onto subgroups of PSL(2,p), p prime, for balanced presentations
// <x,y,z | r1,r2,r3> (letters xXyYzZ, capitals = inverses) in which NO generator occurs exactly once in a relator
// (so round48_thick_pslq.cpp can only use its slow three-generator branch, p <= 13 in practice), but some generator g
// occurs in some relator r_i only inside ONE maximal cyclic block g^k (|k| >= 2).  Heuristic search (it only has to
// FIND certificates; every certificate is re-checked independently by experiments/round48_thick_permcheck.py):
//   * rotate r_i = V g^k with V a word in the two other generators a, b; then g^k = V^{-1} in the group;
//   * a = companion matrix [[0,-1],[1,t]] (t in F_p), b over all of SL(2,p) (or, with --trace, one b per trace triple
//     as in round48_thick_pslq.cpp), roles of a and b swapped as well;
//   * g runs over the k-th roots of +-V(a,b)^{-1} in SL(2,p): by Cayley-Hamilton g^k = U_{k-1}(s) g - U_{k-2}(s) I with
//     s = tr g and Chebyshev U_{-1} = 0, U_0 = 1, U_n = s U_{n-1} - U_{n-2}; so g = (N + U_{k-2}(s) I) / U_{k-1}(s) for each
//     root s of tr N = s U_{k-1}(s) - 2 U_{k-2}(s) with U_{k-1}(s) != 0 (det g = 1 and g^k = N are re-checked);
//   * accepted iff all three relators map to +-I.  The image is non-trivial because a companion matrix is never +-I.
// Output per input row (TSV, key first) exactly as round48_thick_pslq.cpp:
//   "key<TAB>QUOT PSL(2,p) IMG P_x ; P_y ; P_z"  (permutations of P^1(F_p), point i <-> i-1 for i <= p, p+1 <-> oo)
// or "key<TAB>NONE".
// Build: g++ -O2 -std=c++17 -o pslqroot round50_thick_pslqroot.cpp
// Usage: pslqroot PMAX [--pmin P] [--trace] < IN.tsv > OUT.txt
#include <bits/stdc++.h>
using namespace std;
struct M { int a, b, c, d; };
static int P;
static inline M mul(const M& x, const M& y) {
  return {(x.a * y.a + x.b * y.c) % P, (x.a * y.b + x.b * y.d) % P, (x.c * y.a + x.d * y.c) % P, (x.c * y.b + x.d * y.d) % P}; }
static inline M inv(const M& x) { return {x.d, (P - x.b) % P, (P - x.c) % P, x.a}; }  // det 1
static inline bool pmI(const M& x) { return x.b == 0 && x.c == 0 && (x.a == x.d) && (x.a == 1 || x.a == P - 1); }
static inline bool eq(const M& x, const M& y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static int lnum(char c) { const char* s = "xXyYzZ"; const char* p = strchr(s, c); return (p && c) ? int(p - s) : -1; }
typedef vector<int> W;
static W invw(const W& w) { W r(w.rbegin(), w.rend()); for (int& l : r) l ^= 1; return r; }
static M evalw(const W& w, const M* g) { M r = {1, 0, 0, 1}; for (int l : w) r = mul(r, g[l]); return r; }
static int pw(long long b, int e) { long long r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return (int)r; }
static string permstr(const M& m) {
  int n = P + 1; vector<int> img(n + 1);
  for (int i = 1; i <= n; i++) {
    int u, v; if (i <= P) { u = i - 1; v = 1; } else { u = 1; v = 0; }
    int nu = (u * m.a + v * m.c) % P, nv = (u * m.b + v * m.d) % P;
    int j; if (nv != 0) j = (int)((long long)nu * pw(nv, P - 2) % P) + 1; else j = P + 1;
    img[i] = j; }
  string s; vector<bool> seen(n + 1, false);
  for (int i = 1; i <= n; i++) if (!seen[i] && img[i] != i) {
    s += "("; int j = i; bool first = true;
    while (!seen[j]) { seen[j] = true; if (!first) s += ","; s += to_string(j); first = false; j = img[j]; }
    s += ")"; }
  return s.empty() ? "()" : s; }
static vector<int> primes(int pmax) { vector<int> r; for (int p = 5; p <= pmax; p++) { bool ok = true; for (int q = 2; q * q <= p; q++) if (p % q == 0) ok = false; if (ok) r.push_back(p); } return r; }
static void all_sl(vector<M>& out) {
  out.clear();
  for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) for (int c = 0; c < P; c++) {
    if (a != 0) { int d = (int)((long long)(1 + b * c) % P * pw(a, P - 2) % P); out.push_back({a, b, c, d}); }
    else { if ((b * c) % P != P - 1) continue; for (int d = 0; d < P; d++) out.push_back({a, b, c, d}); } } }
// single maximal cyclic block of generator g in w: returns k (signed exponent) and the rotation start after the block
static bool single_block(const W& w, int g, int& k, int& after) {
  int n = w.size(), cnt = 0; for (int l : w) if ((l >> 1) == g) cnt++;
  if (cnt < 2 || cnt == n) return false;
  int sgn = -1; for (int l : w) if ((l >> 1) == g) { int s = l & 1; if (sgn < 0) sgn = s; else if (s != sgn) return false; }
  int start = -1; for (int i = 0; i < n; i++) if ((w[i] >> 1) == g && (w[(i + n - 1) % n] >> 1) != g) { if (start >= 0) return false; start = i; }
  if (start < 0) return false;
  k = sgn ? -cnt : cnt; after = (start + cnt) % n; return true; }
int main(int argc, char** argv) {
  int PMAX = argc > 1 ? atoi(argv[1]) : 61, PMIN = 5; bool TRACE = false;
  for (int i = 1; i < argc; i++) { if (string(argv[i]) == "--pmin" && i + 1 < argc) PMIN = atoi(argv[i + 1]); if (string(argv[i]) == "--trace") TRACE = true; }
  vector<int> PR; for (int p : primes(PMAX)) if (p >= PMIN) PR.push_back(p);
  string line;
  while (getline(cin, line)) {
    if (line.empty() || line[0] == '#') continue;
    string key = line.substr(0, line.find('\t'));
    vector<W> R; { string t; stringstream ss(key); while (getline(ss, t, ',')) { W w; for (char c : t) w.push_back(lnum(c)); R.push_back(w); } }
    // choose (relator, generator) with a single block of smallest |k|
    int bi = -1, bg = -1, bk = 0, bafter = 0;
    for (int i = 0; i < 3; i++) for (int g = 0; g < 3; g++) { int k, after; if (single_block(R[i], g, k, after) && (bi < 0 || abs(k) < abs(bk))) { bi = i; bg = g; bk = k; bafter = after; } }
    if (bi < 0) { printf("%s\tNONE\n", key.c_str()); fflush(stdout); continue; }
    // V = the rest of r_bi read from 'after' around to the block start: r ~ V g^k  =>  g^k = V^{-1}
    const W& r = R[bi]; int n = r.size(); W V; for (int j = 0; j < n - abs(bk); j++) V.push_back(r[(bafter + j) % n]);
    int ab[2], q = 0; for (int g = 0; g < 3; g++) if (g != bg) ab[q++] = g;
    int K = abs(bk); bool kneg = bk < 0;  // g^K = (V^{-1})^{sign}: if k < 0 then g^{-K} = V^{-1} i.e. g^K = V
    bool found = false; string out;
    for (int p : PR) {
      P = p; vector<M> SL; if (!TRACE) all_sl(SL);
      // Chebyshev tables
      vector<int> U1(p), U2(p); vector<vector<int>> bucket(p);
      for (int s = 0; s < p; s++) {
        long long um2 = 0, um1 = 1;  // U_{-1}, U_0
        for (int j = 1; j <= K - 1; j++) { long long nx = ((s * um1 - um2) % p + p) % p; um2 = um1; um1 = nx; }
        U1[s] = (int)um1; U2[s] = (int)um2;  // U_{K-1}, U_{K-2}
        int tr = (int)(((s * um1 - 2 * um2) % p + p) % p); bucket[tr].push_back(s); }
      auto tryB = [&](int ca, int fb, const M& A, const M& B) -> bool {
        M g[6]; g[2 * ca] = A; g[2 * ca + 1] = inv(A); g[2 * fb] = B; g[2 * fb + 1] = inv(B);
        M Vm = evalw(V, g); M T = kneg ? Vm : inv(Vm);  // need g^K = T (up to sign)
        for (int sg = 0; sg < 2; sg++) {
          M Nn = sg ? M{(p - T.a) % p, (p - T.b) % p, (p - T.c) % p, (p - T.d) % p} : T;
          int trn = (Nn.a + Nn.d) % p;
          for (int s : bucket[trn]) {
            if (U1[s] == 0) continue;
            int iu = pw(U1[s], p - 2);
            M G = {(int)((long long)(Nn.a + U2[s]) % p * iu % p), (int)((long long)Nn.b * iu % p), (int)((long long)Nn.c * iu % p), (int)((long long)(Nn.d + U2[s]) % p * iu % p)};
            if (((long long)G.a * G.d - (long long)G.b * G.c) % p != 1 % p && (((long long)G.a * G.d - (long long)G.b * G.c) % p + p) % p != 1) continue;
            M Gk = {1, 0, 0, 1}; for (int j = 0; j < K; j++) Gk = mul(Gk, G);
            if (!eq(Gk, Nn)) continue;
            g[2 * bg] = G; g[2 * bg + 1] = inv(G);
            bool all = true; for (const W& w : R) if (!pmI(evalw(w, g))) { all = false; break; }
            if (all) { out = key + "\tQUOT PSL(2," + to_string(p) + ") IMG " + permstr(g[0]) + " ; " + permstr(g[2]) + " ; " + permstr(g[4]); return true; } } }
        return false; };
      for (int sw = 0; sw < 2 && !found; sw++) {
        int ca = ab[sw], fb = ab[1 - sw];
        if (!TRACE) {
          for (int t = 0; t < p && !found; t++) { M A = {0, p - 1, 1, t}; for (const M& B : SL) if (tryB(ca, fb, A, B)) { found = true; break; } }
        } else {
          vector<int> sq(p, -1); for (int rr = 0; rr < p; rr++) sq[rr * rr % p] = rr; int inv2 = (p + 1) / 2;
          for (int x = 0; x < p && !found; x++) for (int y = 0; y < p && !found; y++) for (int z = 0; z < p && !found; z++) {
            for (int u = 0; u < p; u++) {
              int bq = ((z - x * u) % p + p) % p, cq = ((1 - u * ((y - u + p) % p)) % p + p) % p;
              int disc = ((bq * bq - 4 * cq) % p + p) % p; if (sq[disc] < 0) continue;
              int v = ((p - bq + sq[disc]) % p) * inv2 % p; int w = ((z - x * u % p + v) % p + p) % p;
              M A = {x, 1, p - 1, 0}, B = {u, v, w, (y - u + p) % p};
              if (tryB(ca, fb, A, B)) found = true;
              break; } } } }
      if (found) break; }
    if (!found) out = key + "\tNONE";
    printf("%s\n", out.c_str()); fflush(stdout); }
  return 0; }
