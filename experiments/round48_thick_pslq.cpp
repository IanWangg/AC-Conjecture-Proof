// round48_thick_pslq.cpp -- Round 48, track thick.  Written for this round.
//
// Non-triviality certificates by homomorphisms onto subgroups of PSL(2,p), p prime, for balanced presentations
// <x,y,z | r1,r2,r3> (letters xXyYzZ, capitals = inverses).  A heuristic search (it only has to FIND certificates;
// every certificate is re-checked independently by experiments/round48_thick_permcheck.py):
//   * if some relator contains a generator g exactly once, r ~ w g^e (cyclic rotation), then g = w^{-e} in the group;
//     g is eliminated and the two other relators become words in the two remaining generators a, b;
//   * up to conjugation in GL(2,p) (which normalises SL(2,p)) a non-central image of a is the companion matrix
//     [[0,-1],[1,t]] of trace t; b runs over all of SL(2,p); a pair is accepted iff both substituted relators map to
//     +-I (then all three relators map to +-I by construction).  If nothing is found, the roles of a and b are swapped.
//   * without an eliminable generator: x = companion(t), y and z over SL(2,p) (only for p <= PMAX3).
// Output per input row (TSV, key first): "key<TAB>QUOT PSL(2,p) IMG P_x ; P_y ; P_z" where P_g is the permutation of
// the projective line P^1(F_p) induced by the right action [u:v] -> [u:v] M_g on row vectors (point i <-> i-1 in F_p for
// i = 1..p, point p+1 <-> infinity), in GAP cycle notation; or "key<TAB>NONE".
// The image is non-trivial because a companion matrix is never +-I.
// Build: g++ -O2 -std=c++17 -o pslq round48_thick_pslq.cpp
// Usage: pslq PMAX [PMAX3] [--trace] [--pmin P] < IN.tsv > OUT.txt
//   --trace: for eliminable rows, one pair (a, b) per trace triple (tr a, tr b, tr ab) instead of all (t, b) (p^3
//   instead of p^4 pairs; complete for absolutely irreducible images, which every non-trivial image of a perfect
//   group is).
#include <bits/stdc++.h>
using namespace std;
struct M { int a, b, c, d; };
static int P; static bool TRACE = false;
static inline M mul(const M& x, const M& y) {
  return {(x.a * y.a + x.b * y.c) % P, (x.a * y.b + x.b * y.d) % P, (x.c * y.a + x.d * y.c) % P, (x.c * y.b + x.d * y.d) % P}; }
static inline M inv(const M& x) { return {x.d, (P - x.b) % P, (P - x.c) % P, x.a}; }  // det 1
static inline bool pmI(const M& x) { return x.b == 0 && x.c == 0 && (x.a == x.d) && (x.a == 1 || x.a == P - 1); }
static int lnum(char c) { const char* s = "xXyYzZ"; const char* p = strchr(s, c); return (p && c) ? int(p - s) : -1; }
typedef vector<int> W;  // letters 0..5
static W invw(const W& w) { W r(w.rbegin(), w.rend()); for (int& l : r) l ^= 1; return r; }
static M evalw(const W& w, const M* g) {  // g[0..5]: x X y Y z Z
  M r = {1, 0, 0, 1}; for (int l : w) r = mul(r, g[l]); return r; }
static string permstr(const M& m) {
  int n = P + 1; vector<int> img(n + 1);
  for (int i = 1; i <= n; i++) {
    int u, v; if (i <= P) { u = i - 1; v = 1; } else { u = 1; v = 0; }
    int nu = (u * m.a + v * m.c) % P, nv = (u * m.b + v * m.d) % P;
    int j; if (nv != 0) { int iv = 1; for (int e = P - 2, bs = nv; e; e >>= 1, bs = bs * bs % P) if (e & 1) iv = iv * bs % P; j = nu * iv % P + 1; }
    else j = P + 1;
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
    if (a != 0) { int ia = 1; for (int e = P - 2, bs = a; e; e >>= 1, bs = bs * bs % P) if (e & 1) ia = ia * bs % P;
      int d = (1 + b * c) % P * ia % P; out.push_back({a, b, c, d}); }
    else { if ((b * c) % P != P - 1) continue; for (int d = 0; d < P; d++) out.push_back({a, b, c, d}); } } }
int main(int argc, char** argv) {
  int PMAX = argc > 1 ? atoi(argv[1]) : 31, PMAX3 = argc > 2 ? atoi(argv[2]) : 11;
  int PMIN = 5; for (int i = 1; i < argc; i++) { if (string(argv[i]) == "--trace") TRACE = true; if (string(argv[i]) == "--pmin" && i + 1 < argc) PMIN = atoi(argv[i + 1]); }
  vector<int> PR; for (int p : primes(PMAX)) if (p >= PMIN) PR.push_back(p);
  string line;
  while (getline(cin, line)) {
    if (line.empty() || line[0] == '#') continue;
    string key = line.substr(0, line.find('\t'));
    vector<W> R; { string t; stringstream ss(key); while (getline(ss, t, ',')) { W w; for (char c : t) w.push_back(lnum(c)); R.push_back(w); } }
    // elimination
    int ei = -1, eg = -1, epos = -1;
    for (int i = 0; i < (int)R.size() && ei < 0; i++) for (int g = 0; g < 3 && ei < 0; g++) {
      int cnt = 0, pos = -1; for (int k = 0; k < (int)R[i].size(); k++) if ((R[i][k] >> 1) == g) { cnt++; pos = k; }
      if (cnt == 1) { ei = i; eg = g; epos = pos; } }
    bool found = false; string out;
    for (int p : PR) {
      P = p; vector<M> SL; all_sl(SL);
      if (ei >= 0) {
        // r_i rotated: v u g^e with r_i = u g^e v
        const W& r = R[ei]; int e = (r[epos] & 1) ? -1 : 1;
        W vu; for (int k = epos + 1; k < (int)r.size(); k++) vu.push_back(r[k]); for (int k = 0; k < epos; k++) vu.push_back(r[k]);
        W gexpr = (e == 1) ? invw(vu) : vu;  // g = (vu)^{-e}
        int ab[2], q = 0; for (int g = 0; g < 3; g++) if (g != eg) ab[q++] = g;
        // substituted relators (as words in letters of a, b only)
        vector<W> S; for (int i = 0; i < (int)R.size(); i++) if (i != ei) {
          W s; for (int l : R[i]) { if ((l >> 1) == eg) { W ins = (l & 1) ? invw(gexpr) : gexpr; s.insert(s.end(), ins.begin(), ins.end()); } else s.push_back(l); }
          S.push_back(s); }
        if (TRACE) {
          // trace mode: one pair per trace triple (tr a, tr b, tr ab) = (x, y, z): a = [[x,1],[-1,0]], b = [[u,v],[w,y-u]]
          // with w = z - x u + v and v a root of v^2 + (z - x u) v - u (y - u) + 1 = 0 (first u with a square
          // discriminant).  A non-trivial PSL(2,p) image of a perfect group is absolutely irreducible, hence determined
          // up to conjugacy by its trace triple (Fricke, Macbeath), so this is a complete search over F_p-rational traces.
          vector<int> sq(p, -1); for (int r = 0; r < p; r++) sq[r * r % p] = r;
          int inv2 = (p + 1) / 2; int ca = ab[0], fb = ab[1];
          for (int x = 0; x < p && !found; x++) for (int y = 0; y < p && !found; y++) for (int z = 0; z < p && !found; z++) {
            for (int u = 0; u < p; u++) {
              int bq = ((z - x * u) % p + p) % p, cq = ((1 - u * ((y - u + p) % p)) % p + p) % p;
              int disc = ((bq * bq - 4 * cq) % p + p) % p; if (sq[disc] < 0) continue;
              int v = ((p - bq + sq[disc]) % p) * inv2 % p; int w = ((z - x * u % p + v) % p + p) % p;
              M A = {x, 1, p - 1, 0}, B = {u, v, w, (y - u + p) % p};
              M g[6]; g[2 * ca] = A; g[2 * ca + 1] = inv(A); g[2 * fb] = B; g[2 * fb + 1] = inv(B);
              bool ok = true; for (const W& s : S) { if (!pmI(evalw(s, g))) { ok = false; break; } }
              if (ok && !(pmI(A) && pmI(B))) {
                M Gm = evalw(gexpr, g); g[2 * eg] = Gm; g[2 * eg + 1] = inv(Gm);
                bool all = true; for (const W& w2 : R) if (!pmI(evalw(w2, g))) all = false;
                if (all) { out = key + "\tQUOT PSL(2," + to_string(p) + ") IMG " + permstr(g[0]) + " ; " + permstr(g[2]) + " ; " + permstr(g[4]); found = true; } }
              break; } }
        }
        for (int sw = 0; sw < 2 && !found && !TRACE; sw++) {
          int ca = ab[sw], fb = ab[1 - sw];
          for (int t = 0; t < p && !found; t++) {
            M A = {0, p - 1, 1, t};
            for (const M& B : SL) {
              M g[6]; g[2 * ca] = A; g[2 * ca + 1] = inv(A); g[2 * fb] = B; g[2 * fb + 1] = inv(B);
              bool ok = true; for (const W& s : S) { if (!pmI(evalw(s, g))) { ok = false; break; } }
              if (!ok) continue;
              M Gm = evalw(gexpr, g); g[2 * eg] = Gm; g[2 * eg + 1] = inv(Gm);
              bool all = true; for (const W& w : R) if (!pmI(evalw(w, g))) all = false;
              if (!all) { fprintf(stderr, "internal: substitution check failed %s p=%d\n", key.c_str(), p); continue; }
              out = key + "\tQUOT PSL(2," + to_string(p) + ") IMG " + permstr(g[0]) + " ; " + permstr(g[2]) + " ; " + permstr(g[4]);
              found = true; break; } } }
      } else if (p <= PMAX3) {
        for (int t = 0; t < p && !found; t++) {
          M A = {0, p - 1, 1, t};
          for (const M& B : SL) { if (found) break; for (const M& C : SL) {
            M g[6] = {A, inv(A), B, inv(B), C, inv(C)};
            bool ok = true; for (const W& w : R) if (!pmI(evalw(w, g))) { ok = false; break; }
            if (!ok) continue;
            out = key + "\tQUOT PSL(2," + to_string(p) + ") IMG " + permstr(g[0]) + " ; " + permstr(g[2]) + " ; " + permstr(g[4]);
            found = true; break; } } } }
      if (found) break; }
    if (!found) out = key + "\tNONE";
    printf("%s\n", out.c_str()); fflush(stdout); }
  return 0; }
