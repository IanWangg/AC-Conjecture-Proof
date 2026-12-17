// Round 55 en (research/round-55-en.md §2): which frozen relators W have no absolutely irreducible SL(2, F_p)-pair with
// W(A, B) = +-I?  For every trace triple (a, b, c) in F_p^3 with a^2 + b^2 + c^2 - abc - 4 != 0 (tr[A, B] != 2, i.e. the
// pair is absolutely irreducible) one explicit pair A = [[0, -1], [1, a]], B with tr B = b, det B = 1, tr AB = c is built
// (the construction of round54_en_fpempty.py / round54_en_fpcount.py: lower-left entry cc != 0 the first one with a square
// discriminant), and W(A, B) is evaluated (left-to-right product, x -> A, y -> B, X -> A^-1, Y -> B^-1).
// Every absolutely irreducible character with values in F_p is realised over F_p, so the count of triples is the number of
// irreducible F_p-characters of G_W with W -> +I (resp. -I).
// usage: irrcount MODE p1,p2,... < words      (first field of each line is W; other fields ignored)
//   MODE any : per word, stop at the first irreducible point (over the primes in the given order); print
//              "W NONE" if there is none for any listed prime, else "W p a,b,c sign"
//   MODE all : print "W p:n+/n- ..." with the full counts for every listed prime
// Build: g++ -O2 -std=c++17 -o irrcount experiments/round55_en_irrcount.cpp
#include <bits/stdc++.h>
using namespace std;
struct M { int a, b, c, d; };
static inline M mul(const M& x, const M& y, int p) {
  return { (x.a * y.a + x.b * y.c) % p, (x.a * y.b + x.b * y.d) % p, (x.c * y.a + x.d * y.c) % p, (x.c * y.b + x.d * y.d) % p }; }
static inline M inv(const M& x, int p) { return { x.d, (p - x.b) % p, (p - x.c) % p, x.a }; }
static int pw(long long b, long long e, int p) { long long r = 1; b %= p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return (int)r; }
static bool build(int a, int b, int c, int p, const vector<int>& sq, M& A, M& B) {
  for (int cc = 1; cc < p; cc++) {
    int bb = (b + cc * a) % p; int disc = ((bb * bb - 4 * (1 + cc * cc + cc * c)) % p + 4 * p * p) % p;
    if (sq[disc] < 0) continue;
    int u = (int)((long long)(bb + sq[disc]) * pw(2, p - 2, p) % p); int b11 = ((b - u) % p + p) % p;
    int b12 = (int)((long long)((b11 * u - 1) % p + p) % p * pw(cc, p - 2, p) % p);
    A = { 0, p - 1, 1, a % p }; B = { b11, b12, cc, u }; return true;
  }
  return false;
}
int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: irrcount any|all p1,p2,... < words\n"); return 1; }
  string mode = argv[1]; vector<int> primes; { stringstream ss(argv[2]); string it; while (getline(ss, it, ',')) primes.push_back(stoi(it)); }
  // per prime: the list of realised absolutely irreducible pairs (computed once)
  vector<vector<pair<array<int,3>, pair<M, M>>>> pairs(primes.size());
  for (size_t pi = 0; pi < primes.size(); pi++) { int p = primes[pi]; vector<int> sq(p, -1); for (int r = 0; r < p; r++) if (sq[r * r % p] < 0) sq[r * r % p] = r;
    long unreal = 0;
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) for (int c = 0; c < p; c++) {
      if (((a * a + b * b + c * c - a * b * c - 4) % p + p * p * p) % p == 0) continue;
      M A, B; if (!build(a, b, c, p, sq, A, B)) { unreal++; continue; }
      pairs[pi].push_back({{a, b, c}, {A, B}}); }
    fprintf(stderr, "# p %d: %zu irreducible triples realised, %ld unrealised\n", p, pairs[pi].size(), unreal); }
  string line;
  while (getline(cin, line)) {
    stringstream ls(line); string W; if (!(ls >> W) || W[0] == '#') continue;
    if (mode == "any") {
      bool found = false;
      for (size_t pi = 0; pi < primes.size() && !found; pi++) { int p = primes[pi];
        for (auto& e : pairs[pi]) { const M& A = e.second.first; const M& B = e.second.second; M Ai = inv(A, p), Bi = inv(B, p); M r = {1, 0, 0, 1};
          for (char ch : W) r = mul(r, ch == 'x' ? A : ch == 'X' ? Ai : ch == 'y' ? B : Bi, p);
          if (r.b == 0 && r.c == 0 && r.a == r.d && (r.a == 1 || r.a == p - 1)) { printf("%s %d %d,%d,%d %s\n", W.c_str(), p, e.first[0], e.first[1], e.first[2], r.a == 1 ? "+" : "-"); found = true; break; } } }
      if (!found) printf("%s NONE\n", W.c_str());
    } else {
      printf("%s", W.c_str());
      for (size_t pi = 0; pi < primes.size(); pi++) { int p = primes[pi]; long np = 0, nm = 0;
        for (auto& e : pairs[pi]) { const M& A = e.second.first; const M& B = e.second.second; M Ai = inv(A, p), Bi = inv(B, p); M r = {1, 0, 0, 1};
          for (char ch : W) r = mul(r, ch == 'x' ? A : ch == 'X' ? Ai : ch == 'y' ? B : Bi, p);
          if (r.b == 0 && r.c == 0 && r.a == r.d) { if (r.a == 1) np++; else if (r.a == p - 1) nm++; } }
        printf(" %d:%ld/%ld", p, np, nm); }
      printf("\n");
    }
    fflush(stdout);
  }
  return 0;
}
