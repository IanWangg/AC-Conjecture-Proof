// Round 55, track exact (research/round-55-exact.md section 3): finite-quotient separation of single candidates through
// homomorphisms G_W = <x, y | W> -> PSL(2, p).  For each prime p in the list, rho(x) = A runs over the companion matrices
// [[0, -1], [1, t]] (t in F_p; every non-scalar element of SL(2, p) is GL(2, p)-conjugate to one of them, and conjugating a
// representation by GL(2, p) changes no trace), rho(y) = B over all of SL(2, p), with W(A, B) = +-I and AB != BA.
// If tr u(A, B) != +- tr v(A, B) (mod p), then u(A, B) and v(A, B) are not conjugate in PSL(2, p), and since the trace is
// inverse-invariant in SL(2), v is conjugate neither to u nor to u^-1 in G_W.  Output: "SLSEP W u v p A B tru trv" (A, B as
// a,b,c,d row-major) or "SLUNSEP W u v pmax homs".  Usage: slsep PMAX FILE  (FILE lines contain "W <W> u <u> v <v>", or the
// fields W u v as the first three tokens).  Optional third argument PMIN: start at the first prime >= PMIN (for words already
// tested with the smaller primes).
#include <bits/stdc++.h>
using namespace std;
typedef array<long long, 4> M2;
static long long P;
static inline M2 mul(const M2& a, const M2& b) {
  return {(a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P, (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P};
}
static inline M2 inv(const M2& a) { return {a[3], (P - a[1]) % P, (P - a[2]) % P, a[0]}; }   // det 1
static M2 evalw(const string& w, const M2& A, const M2& B, const M2& Ai, const M2& Bi) {
  M2 r = {1, 0, 0, 1};
  for (char c : w) r = mul(r, c == 'x' ? A : c == 'X' ? Ai : c == 'y' ? B : Bi);
  return r;
}
static long long pw(long long a, long long e) { long long r = 1; a %= P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: slsep PMAX FILE\n"); return 1; }
  int PMAX = atoi(argv[1]); ifstream in(argv[2]); string line; int PMIN = argc > 3 ? atoi(argv[3]) : 5;
  vector<array<string, 3>> items;
  while (getline(in, line)) {
    istringstream is(line); vector<string> f; string x; while (is >> x) f.push_back(x);
    string W, u, v;
    for (size_t i = 0; i + 1 < f.size(); i++) { if (f[i] == "W" && W.empty()) W = f[i + 1]; else if (f[i] == "u" && u.empty()) u = f[i + 1]; else if (f[i] == "v" && v.empty()) v = f[i + 1]; }
    if (W.empty() && f.size() >= 3) { W = f[0]; u = f[1]; v = f[2]; }
    if (!W.empty() && !u.empty() && !v.empty()) items.push_back({W, u, v});
  }
  vector<char> done(items.size(), 0); vector<long long> nh(items.size(), 0);
  for (int p = max(5, PMIN); p <= PMAX; p++) {
    bool prime = true; for (int q = 2; q * q <= p; q++) if (p % q == 0) prime = false;
    if (!prime) continue;
    P = p;
    map<string, vector<size_t>> byW; for (size_t i = 0; i < items.size(); i++) if (!done[i]) byW[items[i][0]].push_back(i);
    if (byW.empty()) break;
    for (auto& kv : byW) {
      const string& W = kv.first;
      for (long long t = 0; t < P; t++) {
        M2 A = {0, P - 1, 1, t}; M2 Ai = inv(A);
        for (long long a = 0; a < P; a++) for (long long b = 0; b < P; b++) for (long long c = 0; c < P; c++) {
          long long d;
          if (a) d = (1 + b * c) % P * pw(a, P - 2) % P;
          else { if ((b * c) % P != P - 1) continue; d = -1; }
          for (long long dd = (a ? d : 0); dd < (a ? d + 1 : P); dd++) {
            M2 B = {a, b, c, dd}; M2 Bi = inv(B);
            M2 r = evalw(W, A, B, Ai, Bi);
            bool pmI = (r[1] == 0 && r[2] == 0 && ((r[0] == 1 && r[3] == 1) || (r[0] == P - 1 && r[3] == P - 1)));
            if (!pmI) continue;
            if (mul(A, B) == mul(B, A)) continue;
            for (size_t i : kv.second) {
              if (done[i]) continue;
              nh[i]++;
              M2 U = evalw(items[i][1], A, B, Ai, Bi), V = evalw(items[i][2], A, B, Ai, Bi);
              long long tu = (U[0] + U[3]) % P, tv = (V[0] + V[3]) % P;
              if (tu != tv && tu != (P - tv) % P) {
                done[i] = 1;
                printf("SLSEP W %s u %s v %s p %lld A %lld,%lld,%lld,%lld B %lld,%lld,%lld,%lld tru %lld trv %lld\n", W.c_str(), items[i][1].c_str(), items[i][2].c_str(), P, A[0], A[1], A[2], A[3], B[0], B[1], B[2], B[3], tu, tv);
                fflush(stdout);
              }
            }
          }
        }
      }
    }
  }
  for (size_t i = 0; i < items.size(); i++) if (!done[i]) printf("SLUNSEP W %s u %s v %s pmin %d pmax %d homs %lld\n", items[i][0].c_str(), items[i][1].c_str(), items[i][2].c_str(), max(5, PMIN), PMAX, nh[i]);
  return 0;
}
