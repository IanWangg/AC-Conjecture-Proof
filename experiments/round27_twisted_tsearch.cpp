// round27_twisted_tsearch.cpp -- Round 27, track `twisted`.  New code.
//
// LENGTH-BOUNDED, TWISTED-ONLY (T(2,.)-only), STREAMING PARTNER SEARCH.  Uses no theory of the report.
//
// For every odd n >= 3 with n + 2 <= L, all cyclic words of length <= L in the Aut(F2)-orbit of x^n y^2 (the
// T(2,n) words) are enumerated by breadth-first search (four Whitehead maps x->xy^{+-1}, y->yx^{+-1} and the
// signed permutations; complete by peak reduction, as in round26_families_skeleton.cpp).  The orbit of one n is
// processed and freed before the next n (streaming: memory is one orbit, not all types as in the Round 26
// skeleton).  Each word carries mu(phi) for w = phi(x^n y^2) (up to conjugacy and inversion).
//
// For each family V = Fam(x^P y^Q, c) of the input file (same FAMILY format as round27_twisted_slopes.cpp),
// a word w is a partner iff its torus key in G_{P,Q} (Round 26 definition, literal port of torus_inv) equals the
// family key; filters applied first: |chi(w)| = |chi0| (chi = Q e_x - P e_y), then the key.  For every partner
// the hidden reflection of the T(2,n) family through the junction is computed DIRECTLY as
//     R_src = Phi_V mu(phi) beta_n mu(phi)^-1 Phi_V^-1,   beta_n = [[1,-n],[0,-1]]   (mod +-I),
// and compared with the reference group; the twist slope is +-mu(phi)(1,0).
// Output lines (per family, grouped by slope and reflection), in the format of
// experiments/round27_twisted_check.py enum mode, so that its `compare` mode applies:
//   ENUM u=(a,b) Rsrc=[[..]] in-ref|OUTSIDE count=.. minlen=.. n=[..] example=<shortest partner word>
//
// Build: g++ -O2 -march=native -std=c++17 -o r27tsearch experiments/round27_twisted_tsearch.cpp
// Usage: r27tsearch --families FILE --L N [--ref none|d6|"a,b,c,d;..."] [--nmax N] [--selftest]
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef int64_t i64;

struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static inline i64 det(const M2& m) { return m.a * m.d - m.b * m.c; }
static inline M2 minv(const M2& m) { i64 e = det(m); return {e * m.d, -e * m.b, -e * m.c, e * m.a}; }
static inline bool meq(const M2& p, const M2& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static inline M2 neg(const M2& m) { return {-m.a, -m.b, -m.c, -m.d}; }
static const M2 I2 = {1, 0, 0, 1};
static string mstr(const M2& m) { char b[200]; snprintf(b, sizeof b, "[[%lld,%lld],[%lld,%lld]]", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }
static M2 pnorm(const M2& m) { i64 f = m.a != 0 ? m.a : m.b != 0 ? m.b : m.c != 0 ? m.c : m.d; return f < 0 ? neg(m) : m; }
static vector<M2> closure(vector<M2> gens, size_t limit) {
  vector<M2> el = {I2};
  for (size_t i = 0; i < el.size(); i++) for (auto& g : gens) {
    M2 p = mul(el[i], g); bool seen = false;
    for (auto& e : el) if (meq(e, p)) { seen = true; break; }
    if (!seen) { el.push_back(p); if (el.size() > limit) return el; }
  }
  return el;
}
static vector<M2> REF;
static bool in_ref(const M2& m) { for (auto& e : REF) if (meq(e, m) || meq(e, neg(m))) return true; return false; }
static vector<string> split(const string& s, char c) { vector<string> r; string cur; for (char ch : s) { if (ch == c) { r.push_back(cur); cur.clear(); } else cur += ch; } r.push_back(cur); return r; }

// ------------------------------------------------------------------ words
static inline char cinv(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static string winv(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = cinv(c); return r; }
static string cycred(const string& w) {
  string s; s.reserve(w.size());
  for (char c : w) { if (!s.empty() && s.back() == cinv(c)) s.pop_back(); else s.push_back(c); }
  size_t lo = 0, hi = s.size(); while (hi - lo >= 2 && s[lo] == cinv(s[hi - 1])) { lo++; hi--; }
  return s.substr(lo, hi - lo);
}
// Booth: start index of the least rotation
static size_t least_rotation(const string& s) {
  size_t n = s.size(); if (n == 0) return 0;
  string S = s + s; vector<int> f(2 * n, -1); size_t k = 0;
  for (size_t j = 1; j < 2 * n; j++) {
    char sj = S[j]; int i = f[j - k - 1];
    while (i != -1 && sj != S[k + i + 1]) { if (sj < S[k + i + 1]) k = j - i - 1; i = f[i]; }
    if (sj != S[k + i + 1]) { if (sj < S[k]) k = j; f[j - k] = -1; }
    else f[j - k] = i + 1;
  }
  return k;
}
static string canon(const string& s) {
  size_t a = least_rotation(s); string r1 = s.substr(a) + s.substr(0, a);
  string t = winv(s); size_t b = least_rotation(t); string r2 = t.substr(b) + t.substr(0, b);
  return min(r1, r2);
}
// generators: 0 x->xy, 1 x->xY, 2 y->yx, 3 y->yX, 4 swap, 5 eps_x, 6 eps_y
static const M2 GM[7] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}, {0, 1, 1, 0}, {-1, 0, 0, 1}, {1, 0, 0, -1}};
static string gen_image(int k, const string& s) {
  string o; o.reserve(s.size() * 2);
  for (char c : s) {
    switch (k) {
      case 0: if (c == 'x') o += "xy"; else if (c == 'X') o += "YX"; else o += c; break;
      case 1: if (c == 'x') o += "xY"; else if (c == 'X') o += "yX"; else o += c; break;
      case 2: if (c == 'y') o += "yx"; else if (c == 'Y') o += "XY"; else o += c; break;
      case 3: if (c == 'y') o += "yX"; else if (c == 'Y') o += "xY"; else o += c; break;
      case 4: o += (c == 'x' ? 'y' : c == 'X' ? 'Y' : c == 'y' ? 'x' : 'X'); break;
      case 5: o += (c == 'x' ? 'X' : c == 'X' ? 'x' : c); break;
      default: o += (c == 'y' ? 'Y' : c == 'Y' ? 'y' : c); break;
    }
  }
  return k <= 3 ? cycred(o) : o;
}

// ------------------------------------------------------------------ torus key (literal port of Round 26 torus_inv)
static int P, Q;
static vector<int> wkey_one(const string& w0) {
  string w = cycred(w0); ll ex = 0, ey = 0;
  for (char c : w) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
  ll chi = (ll)Q * ex - (ll)P * ey;
  vector<pair<int, ll>> syl;
  for (char c : w) { int g = (c == 'x' || c == 'X') ? 0 : 1, e = (c == 'X' || c == 'Y') ? -1 : 1; if (!syl.empty() && syl.back().first == g) syl.back().second += e; else syl.push_back({g, e}); }
  auto mdl = [&](int g, ll e) { ll m = g == 0 ? P : Q; return ((e % m) + m) % m; };
  for (auto& x : syl) x.second = mdl(x.first, x.second);
  bool changed = true;
  while (changed) {
    changed = false; vector<pair<int, ll>> nx;
    for (auto& x : syl) { if (x.second == 0) { changed = true; continue; } if (!nx.empty() && nx.back().first == x.first) { nx.back().second = mdl(x.first, nx.back().second + x.second); changed = true; } else nx.push_back(x); }
    if (nx.size() >= 2 && nx.front().first == nx.back().first) { nx.front().second = mdl(nx.front().first, nx.front().second + nx.back().second); nx.pop_back(); changed = true; }
    syl = nx;
  }
  if (syl.empty()) return {0, (int)chi};
  if (syl.size() == 1) return {1, (int)chi, syl[0].first, (int)syl[0].second};
  if (syl[0].first != 0) rotate(syl.begin(), syl.begin() + 1, syl.end());
  vector<int> seq; for (auto& x : syl) seq.push_back((int)x.second);
  vector<int> best; int k = (int)seq.size() / 2;
  for (int r = 0; r < k; r++) { vector<int> v(seq.begin() + 2 * r, seq.end()); v.insert(v.end(), seq.begin(), seq.begin() + 2 * r); if (best.empty() || v < best) best = v; }
  vector<int> out = {2, (int)chi}; out.insert(out.end(), best.begin(), best.end()); return out;
}
static vector<int> wkey(const string& s) {
  string v1 = winv(s), v2 = s, v3(s.rbegin(), s.rend());
  for (auto& c : v2) c = (c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y');
  vector<int> best = wkey_one(s);
  for (auto* v : {&v1, &v2, &v3}) { auto c = wkey_one(*v); if (c < best) best = c; }
  vector<int> key = {P, Q}; key.insert(key.end(), best.begin(), best.end()); return key;
}
static string vstr(const vector<int>& v) { string r; for (size_t i = 0; i < v.size(); i++) { if (i) r += ","; r += to_string(v[i]); } return r; }

struct Family { string label; int P, Q; string rep; M2 Phi; vector<int> key; ll chi0; };
struct Agg { ll count = 0; size_t minlen = SIZE_MAX; set<ll> ns; string example; bool inref; };

int main(int argc, char** argv) {
  string famfile, refs = "none"; int L = 30, nmax = INT_MAX; bool selftest = false;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--families") famfile = nx();
    else if (a == "--L") L = stoi(nx());
    else if (a == "--ref") refs = nx();
    else if (a == "--nmax") nmax = stoi(nx());
    else if (a == "--selftest") selftest = true;
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else { vector<M2> g; for (auto& s : split(refs, ';')) { auto v = split(s, ','); g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); } REF = closure(g, 100); }
  vector<Family> fams;
  if (!famfile.empty()) {
    ifstream in(famfile); string line;
    while (getline(in, line)) {
      if (line.rfind("FAMILY ", 0) != 0) continue;
      istringstream is(line.substr(7)); Family F; string fr; is >> F.label >> F.P >> F.Q >> F.rep >> fr;
      auto v = split(fr, ','); F.Phi = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])};
      P = F.P; Q = F.Q; F.key = wkey(F.rep);
      ll ex = 0, ey = 0; for (char c : F.rep) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
      F.chi0 = (ll)F.Q * ex - (ll)F.P * ey;
      fams.push_back(F);
    }
  }
  printf("# round27_twisted_tsearch L=%d ref=%s |ref|=%zu families=%zu\n", L, refs.c_str(), REF.size(), fams.size());
  vector<map<pair<pair<ll, ll>, string>, Agg>> hits(fams.size());
  vector<ll> nhits(fams.size(), 0);
  ll total = 0, t25 = 0; size_t peak = 0;
  auto t0 = chrono::steady_clock::now();
  for (int n = 3; n + 2 <= L && n <= nmax; n += 2) {
    unordered_map<string, M2> seen; vector<const string*> queue;
    string st = canon(string(n, 'x') + "yy");
    auto ins = seen.emplace(st, I2); queue.push_back(&ins.first->first);
    for (size_t i = 0; i < queue.size(); i++) {
      const string cur = *queue[i]; M2 Mc = seen[cur];
      for (int g = 0; g < 7; g++) {
        string o = gen_image(g, cur);
        if (o.empty() || (int)o.size() > L) continue;
        string c = canon(o);
        auto r = seen.emplace(c, mul(GM[g], Mc));
        if (r.second) queue.push_back(&r.first->first);
      }
    }
    total += (ll)queue.size(); peak = max(peak, queue.size());
    for (const string* wp : queue) {
      const string& w = *wp;
      if (n == 5 && w.size() <= 13) t25++;
      ll ex = 0, ey = 0; for (char c : w) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
      for (size_t fi = 0; fi < fams.size(); fi++) {
        const Family& F = fams[fi];
        ll chi = (ll)F.Q * ex - (ll)F.P * ey;
        if (llabs(chi) != llabs(F.chi0)) continue;
        P = F.P; Q = F.Q;
        if (wkey(w) != F.key) continue;
        const M2& M = seen[w];
        M2 rho = mul(mul(M, M2{1, -(i64)n, 0, -1}), minv(M));
        M2 Rs = pnorm(mul(mul(F.Phi, rho), minv(F.Phi)));
        ll u1 = M.a, u2 = M.c; if (u1 < 0 || (u1 == 0 && u2 < 0)) { u1 = -u1; u2 = -u2; }
        Agg& A = hits[fi][{{u1, u2}, mstr(Rs)}];
        A.count++; A.ns.insert(n); A.inref = in_ref(Rs);
        if (w.size() < A.minlen) { A.minlen = w.size(); A.example = w; }
        nhits[fi]++;
      }
    }
    if (n % 20 == 1 || n + 4 > L) { double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); fprintf(stderr, "n=%d words %zu total %lld time %.1fs\n", n, queue.size(), total, el); }
    if (selftest && n >= 5) break;
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("# enumerated T(2,n) cyclic words of length <= %d: %lld  (largest single orbit %zu)  (self-test: T(2,5) words of length <= 13: %lld, Round 25 survey: 58)  time %.1fs\n", L, total, peak, t25, el);
  ll nout = 0;
  for (size_t fi = 0; fi < fams.size(); fi++) {
    const Family& F = fams[fi];
    printf("FAMILY %s T(%d,%d) partners of length <= %d: %lld\n", F.label.c_str(), F.Q, F.P, L, nhits[fi]);
    for (auto& kv : hits[fi]) {
      const Agg& A = kv.second; string ns; int k = 0;
      for (ll x : A.ns) { if (k++) ns += ","; if (k > 12) { ns += "..."; break; } ns += to_string(x); }
      if (!A.inref) nout++;
      printf("  ENUM u=(%lld,%lld) Rsrc=%s %s count=%lld minlen=%zu n=[%s] example=%s\n", kv.first.first.first, kv.first.first.second, kv.first.second.c_str(),
             A.inref ? "in-ref" : "OUTSIDE", A.count, A.minlen, ns.c_str(), A.example.size() <= 300 ? A.example.c_str() : "(long)");
    }
  }
  printf("TOTAL slope-classes outside ref: %lld\n", nout);
  return 0;
}
