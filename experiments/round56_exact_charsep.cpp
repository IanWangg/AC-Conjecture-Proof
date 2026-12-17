// Round 56, track exact (research/round-56-exact.md sections 1, 3): PSL(2, p) separation (Lemma SL) by enumerating the irreducible
// F_p-characters of G_W = <x, y | W> instead of all pairs (A, B).  For each prime 5 <= p <= PMAX and each (a, b, c) in F_p^3 with
// a^2 + b^2 + c^2 - abc - 4 != 0 (tr [A, B] != 2: absolutely irreducible) and a != +-2 (A non-scalar after the choice below is
// automatic: A is a companion matrix), one pair is built: A = [[0, -1], [1, a]], B = [[b - d, c - a d + e], [e, d]] with d, e in
// F_p chosen so that det B = 1 (for an absolutely irreducible character every such pair is conjugate to every other by the
// centralizer of A, so W(A, B) = +-I does not depend on the choice; a pair exists by Lang's theorem since the centralizer is
// connected; the program searches d = 0, 1, ... and e among the roots of e^2 + (c - a d) e - (b - d) d + 1 = 0).  The pair is a
// representation if W(A, B) = +-I.  Reducible representations are skipped: their traces factor through H_1 and never separate.
// (a = +-2 is allowed: A is then a non-scalar parabolic, still a companion matrix.)
// Output per word: the first separating character as an SLSEP line in slsep's format (checked by round55_exact_slcheck.py), or
// SLUNSEP; with -s also a CHARSTAT line: number of irreducible F_p-characters of G_W for p <= PMAX and how many separate u from v.
// usage: charsep [-s] PMAX FILE [PMIN]   (FILE lines: "W u v" or with W/u/v tags, as slsep)
#include <bits/stdc++.h>
using namespace std;
typedef array<long long, 4> M2;
static long long P;
static inline M2 mul(const M2& a, const M2& b) {
  return {(a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P, (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P};
}
static inline M2 inv(const M2& a) { return {a[3], (P - a[1]) % P, (P - a[2]) % P, a[0]}; }
static M2 evalw(const string& w, const M2& A, const M2& B, const M2& Ai, const M2& Bi) {
  M2 r = {1, 0, 0, 1};
  for (char c : w) r = mul(r, c == 'x' ? A : c == 'X' ? Ai : c == 'y' ? B : Bi);
  return r;
}
static long long pw(long long a, long long e) { long long r = 1; a %= P; if (a < 0) a += P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
static long long sqrtmod(long long n) {   // a square root of n mod P (P odd prime) or -1
  n %= P; if (n < 0) n += P; if (n == 0) return 0;
  if (pw(n, (P - 1) / 2) != 1) return -1;
  for (long long r = 1; r < P; r++) if (r * r % P == n) return r;   // P small (<= a few hundred): brute force
  return -1;
}
int main(int argc, char** argv) {
  int ai = 1; bool stats = false; if (argc > 1 && string(argv[1]) == "-s") { stats = true; ai = 2; }
  if (argc < ai + 2) { fprintf(stderr, "usage: charsep [-s] PMAX FILE [PMIN]\n"); return 1; }
  int PMAX = atoi(argv[ai]); ifstream in(argv[ai + 1]); int PMIN = argc > ai + 2 ? atoi(argv[ai + 2]) : 5;
  vector<array<string, 3>> items; string line;
  while (getline(in, line)) {
    istringstream is(line); vector<string> f; string x; while (is >> x) f.push_back(x);
    string W, u, v;
    for (size_t i = 0; i + 1 < f.size(); i++) { if (f[i] == "W" && W.empty()) W = f[i + 1]; else if (f[i] == "u" && u.empty()) u = f[i + 1]; else if (f[i] == "v" && v.empty()) v = f[i + 1]; }
    if (W.empty() && f.size() >= 3 && f[0] != "#") { W = f[0]; u = f[1]; v = f[2]; }
    if (!W.empty() && !u.empty() && !v.empty()) items.push_back({W, u, v});
  }
  map<string, vector<size_t>> byW; for (size_t i = 0; i < items.size(); i++) byW[items[i][0]].push_back(i);
  vector<string> first(items.size()); vector<long long> nsepc(items.size(), 0), nchar(items.size(), 0);
  for (auto& kv : byW) {
    const string& W = kv.first; vector<size_t>& ids = kv.second;
    for (int p = max(5, PMIN); p <= PMAX; p++) {
      bool prime = true; for (int q = 2; q * q <= p; q++) if (p % q == 0) prime = false;
      if (!prime) continue;
      if (!stats) { bool all = true; for (size_t i : ids) if (first[i].empty()) all = false; if (all) break; }
      P = p; long long inv2 = pw(2, P - 2);
      for (long long a = 0; a < P; a++) for (long long b = 0; b < P; b++) for (long long c = 0; c < P; c++) {
        long long k = (a * a + b * b + c * c - a * b % P * c - 4) % P; if (k < 0) k += P;
        if (k == 0) continue;                                  // reducible character
        M2 A = {0, P - 1, 1, a}, B; bool ok = false;
        for (long long d = 0; d < P && !ok; d++) {               // e^2 + (c - a d) e - (b - d) d + 1 = 0
          long long s = ((c - a * d) % P + P) % P, t = ((1 - (b - d) % P * d) % P + P) % P;
          long long disc = ((s * s - 4 * t) % P + P) % P, r = sqrtmod(disc); if (r < 0) continue;
          long long e = ((P - s + r) % P) * inv2 % P;
          B = {((b - d) % P + P) % P, ((c - a * d + e) % P + P) % P, e, d}; ok = true;
        }
        if (!ok) continue;
        M2 Ai = inv(A), Bi = inv(B);
        if ((B[0] * B[3] - B[1] * B[2]) % P != 1 % P && ((B[0] * B[3] - B[1] * B[2]) % P + P) % P != 1) { fprintf(stderr, "det error\n"); return 2; }
        M2 r = evalw(W, A, B, Ai, Bi);
        bool pmI = (r[1] == 0 && r[2] == 0 && ((r[0] == 1 && r[3] == 1) || (r[0] == P - 1 && r[3] == P - 1)));
        if (!pmI) continue;
        for (size_t i : ids) {
          if (!stats && !first[i].empty()) continue;
          nchar[i]++;
          M2 U = evalw(items[i][1], A, B, Ai, Bi), V = evalw(items[i][2], A, B, Ai, Bi);
          long long tu = (U[0] + U[3]) % P, tv = (V[0] + V[3]) % P;
          if (tu != tv && tu != (P - tv) % P) {
            nsepc[i]++;
            if (first[i].empty()) {
              char buf[1024];
              snprintf(buf, sizeof buf, "SLSEP W %s u %s v %s p %lld A %lld,%lld,%lld,%lld B %lld,%lld,%lld,%lld tru %lld trv %lld", W.c_str(), items[i][1].c_str(), items[i][2].c_str(), P, A[0], A[1], A[2], A[3], B[0], B[1], B[2], B[3], tu, tv);
              first[i] = buf; if (!stats) { printf("%s\n", buf); fflush(stdout); }
            }
          }
        }
      }
    }
  }
  for (size_t i = 0; i < items.size(); i++) {
    if (stats && !first[i].empty()) printf("%s\n", first[i].c_str());
    if (first[i].empty()) printf("SLUNSEP W %s u %s v %s pmin %d pmax %d chars %lld\n", items[i][0].c_str(), items[i][1].c_str(), items[i][2].c_str(), max(5, PMIN), PMAX, nchar[i]);
    if (stats) printf("CHARSTAT W %s u %s v %s pmax %d chars %lld sepchars %lld\n", items[i][0].c_str(), items[i][1].c_str(), items[i][2].c_str(), PMAX, nchar[i], nsepc[i]);
  }
  return 0;
}
