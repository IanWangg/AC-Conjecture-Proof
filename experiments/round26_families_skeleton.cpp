// round26_families_skeleton.cpp -- Round 26, track families.  New code (word utilities follow the
// conventions of experiments/round25_c4_orbit.cpp, re-implemented with dynamic word lengths).
//
// TORUS SKELETON OF AN AC CLASS (frozen families as vertices).
//
// Notation.  F = F(x,y); for a cyclic word r and a conjugacy class c of G_r = F/<<r>> the frozen family
//   Fam(r, c) = { (r', s') : r' conjugate to r^{+-1},  s' maps into c or c^{-1} in G_r }.
// All states of a family are AC-equivalent (research-g Lemma G0, Lean `frozen_partner`), every AC move
// stays inside the family of the relator it does not change, so the AC class of U is the union of
// the families of one connected component of the graph "families -- states" (report, Prop. 1.1).
//
// A TORUS family is Fam(r, c) with r Aut-equivalent to x^P y^Q (P > Q >= 2 coprime).  Up to Aut it
// has the standard form Fam(x^P y^Q, c0) and the KEY (P, Q, invariant of c0 in G_{P,Q} normalised
// over inversion and iota: x->X, y->Y) identifies its Aut-orbit (Round 24/25).  A FRAME of a torus
// family vertex V is a matrix Phi = mu(gamma) with gamma(Fam(x^P y^Q, c0)) inside the AC class of U.
//
// SKELETON EDGES.  For a vertex V = (P, Q, c0) and a torus (or primitive) cyclic word v, the state
// (x^P y^Q, v) lies in V (up to the automorphism iota, which only changes the frame by -I) iff the
// conjugacy invariant of v in G_{P,Q} equals that of c0.  This is ONE frozen move with an unbounded
// conjugator and an arbitrary element of the normal closure.  If v = theta(x^P' y^Q') then
// thinv = theta^-1 maps the state to (thinv(x^P y^Q), x^P' y^Q'), the standard state of the family
// W = Fam(x^P' y^Q', [thinv(x^P y^Q)]), whose frame is Phi_W = Phi_V * mu(thinv)^-1.
//   * W new: new vertex;  * W known with frame Phi_old: h = Phi_W Phi_old^-1 lies in +-S^(U);
//   * T(2,n) vertex: hidden reflection Phi beta_n Phi^-1 lies in S^(U) (beta_n = [[1,-n],[0,-1]]);
//   * v primitive: (x^P y^Q, v) lies in the class, so U is AC-trivial.
// All matrices are compared modulo +-I (-I lies in every reference group used).
//
// The torus words v of every type T(P',Q') (P'+Q' <= Lt) and the primitive words, of cyclic length
// <= Lt, are enumerated exhaustively by breadth-first search in each Aut-orbit restricted to length
// <= Lt (complete by peak reduction: every word of length <= Lt reaches the minimal level set by
// length-non-increasing Whitehead moves, and in rank 2 these act on cyclic words as the four maps
// x->xy^{+-1}, y->yx^{+-1} or a signed permutation).
//
// Build: g++ -O2 -march=native -std=c++17 -o r26skel round26_families_skeleton.cpp
// Usage: r26skel --source w1,w2 --Lt N [--ref none|d6|"a,b,c,d;..."] [--maxfam N] [--maxtype N] [--nocache]
//                [--edges FILE] [--seeds FILE] [--selftest]
#include <bits/stdc++.h>
using namespace std;
typedef uint8_t u8; typedef int64_t i64; typedef vector<u8> W;

static inline u8 INV(u8 l) { return l ^ 1; }
static const char LC[4] = {'x', 'X', 'y', 'Y'};
static string w2s(const W& w) { string r; for (u8 l : w) r += LC[l]; return r; }
static W s2w(const string& s) { W w; for (char c : s) { int l = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; if (l < 0) { fprintf(stderr, "bad letter\n"); exit(1); } w.push_back((u8)l); } return w; }

static void cyc_reduce(W& s) {
  size_t m = 0;
  for (size_t i = 0; i < s.size(); i++) { if (m > 0 && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; }
  size_t lo = 0, hi = m;
  while (hi - lo >= 2 && s[lo] == INV(s[hi - 1])) { lo++; hi--; }
  W t(s.begin() + lo, s.begin() + hi); s.swap(t);
}
static size_t least_rot(const W& s) {
  size_t n = s.size(), i = 0, j = 1, k = 0;
  if (n <= 1) return 0;
  while (i < n && j < n && k < n) {
    u8 a = s[(i + k) % n], b = s[(j + k) % n];
    if (a == b) { k++; continue; }
    if (a > b) i = i + k + 1; else j = j + k + 1;
    if (i == j) j++;
    k = 0;
  }
  return min(i, j);
}
static W rotate_to(const W& s, size_t r) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = s[(r + i) % s.size()]; return o; }
static W inverse(const W& s) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = INV(s[s.size() - 1 - i]); return o; }
// least representative up to rotation and inversion (s cyclically reduced)
static W canon_cyc(const W& s) { W a = rotate_to(s, least_rot(s)); W iv = inverse(s); W b = rotate_to(iv, least_rot(iv)); return a <= b ? a : b; }

struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static inline i64 det(const M2& m) { return m.a * m.d - m.b * m.c; }
static inline M2 minv(const M2& m) { i64 e = det(m); return {e * m.d, -e * m.b, -e * m.c, e * m.a}; }
static inline bool meq(const M2& p, const M2& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static inline M2 neg(const M2& m) { return {-m.a, -m.b, -m.c, -m.d}; }
static const M2 I2 = {1, 0, 0, 1};
static string mstr(const M2& m) { char b[200]; snprintf(b, sizeof b, "[[%lld,%lld],[%lld,%lld]]", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }
// normalise modulo +-I: first nonzero entry positive
static M2 pnorm(const M2& m) { i64 f = m.a != 0 ? m.a : m.b != 0 ? m.b : m.c != 0 ? m.c : m.d; return f < 0 ? neg(m) : m; }

// Whitehead maps (rank 2, up to inner automorphisms): 0: x->xy  1: x->xY  2: y->yx  3: y->yX
static const u8 NONE = 255;
static const u8 WS[4][4][2] = {
  {{0, 2}, {3, 1}, {2, NONE}, {3, NONE}},
  {{0, 3}, {2, 1}, {2, NONE}, {3, NONE}},
  {{0, NONE}, {1, NONE}, {2, 0}, {1, 3}},
  {{0, NONE}, {1, NONE}, {2, 1}, {0, 3}},
};
static const M2 WM[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
static W wh_image(int k, const W& s) { W o; o.reserve(2 * s.size()); for (u8 l : s) { o.push_back(WS[k][l][0]); if (WS[k][l][1] != NONE) o.push_back(WS[k][l][1]); } cyc_reduce(o); return o; }
struct SP { u8 L[4]; M2 M; };
static SP SPS[8];
static void init_sps() {
  for (int p = 0; p < 8; p++) {
    int sw = p >> 2, ex = (p >> 1) & 1, ey = p & 1;
    u8 ix = sw ? 2 : 0, iy = sw ? 0 : 2;
    if (ex) ix ^= 1;
    if (ey) iy ^= 1;
    SPS[p].L[0] = ix; SPS[p].L[1] = ix ^ 1; SPS[p].L[2] = iy; SPS[p].L[3] = iy ^ 1;
    auto ev = [](u8 l, int& ex_, int& ey_) { int s = (l & 1) ? -1 : 1; if (l >> 1) { ex_ = 0; ey_ = s; } else { ex_ = s; ey_ = 0; } };
    int a, c, b, d; ev(ix, a, c); ev(iy, b, d);
    SPS[p].M = {a, b, c, d};
  }
}
static W sp_image(int p, const W& s) { W o(s.size()); for (size_t i = 0; i < s.size(); i++) o[i] = SPS[p].L[s[i]]; return o; }
static void wh_deltas(const W& s, int d[4]) {
  int n = (int)s.size(); int cnt[4] = {0, 0, 0, 0}; int bg[4][4]; memset(bg, 0, sizeof bg);
  for (int i = 0; i < n; i++) { cnt[s[i]]++; bg[s[i]][s[(i + 1) % n]]++; }
  int nx = cnt[0] + cnt[1], ny = cnt[2] + cnt[3];
  d[0] = nx - 2 * (bg[0][3] + bg[2][1]);
  d[1] = nx - 2 * (bg[0][2] + bg[3][1]);
  d[2] = ny - 2 * (bg[2][1] + bg[0][3]);
  d[3] = ny - 2 * (bg[2][0] + bg[1][3]);
}
static const int GSP[3] = {4, 2, 1};   // swap, eps_x, eps_y
static inline M2 gmat(int g) { return g < 4 ? WM[g] : SPS[GSP[g - 4]].M; }
static W gen_image(int g, const W& s) { return g < 4 ? wh_image(g, s) : sp_image(GSP[g - 4], s); }

// ------------------------------------------------------------------ torus recognition (dynamic)
// If r is Aut-equivalent to x^P y^Q (P > Q >= 2) up to conjugacy and inversion: kind = 2, thinv(r) = a
// rotation of x^P y^Q or of its inverse, T = mu(thinv), s = cyc(thinv(s0)).  If r is primitive: kind = 1.
// Otherwise kind = 0.  maxlen bounds the transported partner (kind = -1 if exceeded).
struct TorusRes { int kind = 0; int P = 0, Q = 0; M2 T = I2; W s; };
static TorusRes torus_type(const W& r0, const W& s0, size_t maxlen = 400000) {
  TorusRes R; W a = r0, b = s0; cyc_reduce(a); cyc_reduce(b); M2 T = I2;
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    W a2 = wh_image(best, a);
    if (a2.size() >= a.size()) { fprintf(stderr, "delta mismatch\n"); exit(3); }
    a.swap(a2); b = wh_image(best, b); T = mul(WM[best], T);
    if (b.size() > maxlen) { R.kind = -1; return R; }
  }
  if (a.size() == 1) { R.kind = 1; R.T = T; R.s = b; return R; }
  struct Node { W r, s; M2 T; };
  vector<Node> Qv; set<W> seen;
  Qv.push_back({a, b, T}); seen.insert(canon_cyc(a));
  for (size_t qi = 0; qi < Qv.size() && qi < 20000; qi++) {
    Node N = Qv[qi];
    int n = (int)N.r.size();
    int nsyl = 0; for (int i = 0; i < n; i++) if ((N.r[i] >> 1) != (N.r[(i + n - 1) % n] >> 1)) nsyl++;
    if (nsyl == 2) {
      int ex = 0, ey = 0; for (u8 l : N.r) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
      int P = max(abs(ex), abs(ey)), Qq = min(abs(ex), abs(ey));
      if (Qq >= 2 && abs(ex) + abs(ey) == n) {
        W target; for (int i = 0; i < P; i++) target.push_back(0); for (int i = 0; i < Qq; i++) target.push_back(2);
        W ct = canon_cyc(target);
        for (int p = 0; p < 8; p++) {
          W im = sp_image(p, N.r);
          if (canon_cyc(im) == ct) { R.kind = 2; R.P = P; R.Q = Qq; R.T = mul(SPS[p].M, N.T); R.s = sp_image(p, N.s); return R; }
        }
      }
    }
    for (int g = 0; g < 7; g++) {
      if (g < 4) { int d[4]; wh_deltas(N.r, d); if (d[g] != 0) continue; }
      W o0 = gen_image(g, N.r);
      if ((int)o0.size() != n) continue;
      W c = canon_cyc(o0);
      if (seen.count(c)) continue;
      seen.insert(c);
      Qv.push_back({o0, gen_image(g, N.s), mul(gmat(g), N.T)});
    }
  }
  return R;
}
// exact conjugacy invariant of s in <x,y | x^P y^Q> (necklace in Z/P*Z/Q, chi = Q e_x - P e_y),
// normalised over s^-1 and iota (as in round25_c4_orbit.cpp)
static vector<int> torus_inv_one(const W& w0, int P, int Q) {
  W w = w0; cyc_reduce(w);
  long long ex = 0, ey = 0; for (u8 l : w) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
  long long chi = (long long)Q * ex - (long long)P * ey;
  vector<pair<int, long long>> syl;
  for (u8 l : w) { int g = l >> 1, e = (l & 1) ? -1 : 1; if (!syl.empty() && syl.back().first == g) syl.back().second += e; else syl.push_back({g, e}); }
  auto md = [&](int g, long long e) { long long m = g == 0 ? P : Q; return ((e % m) + m) % m; };
  for (auto& x : syl) x.second = md(x.first, x.second);
  bool changed = true;
  while (changed) {
    changed = false;
    vector<pair<int, long long>> nx;
    for (auto& x : syl) {
      if (x.second == 0) { changed = true; continue; }
      if (!nx.empty() && nx.back().first == x.first) { nx.back().second = md(x.first, nx.back().second + x.second); changed = true; }
      else nx.push_back(x);
    }
    if (nx.size() >= 2 && nx.front().first == nx.back().first) { nx.front().second = md(nx.front().first, nx.front().second + nx.back().second); nx.pop_back(); changed = true; }
    syl = nx;
  }
  vector<int> out;
  if (chi > INT_MAX || chi < INT_MIN) { fprintf(stderr, "chi overflow\n"); exit(3); }
  if (syl.empty()) out = {0, (int)chi};
  else if (syl.size() == 1) out = {1, (int)chi, syl[0].first, (int)syl[0].second};
  else {
    if (syl[0].first != 0) rotate(syl.begin(), syl.begin() + 1, syl.end());
    vector<int> seq; for (auto& x : syl) seq.push_back((int)x.second);
    vector<int> best; int k = (int)seq.size() / 2;
    for (int r = 0; r < k; r++) { vector<int> v(seq.begin() + 2 * r, seq.end()); v.insert(v.end(), seq.begin(), seq.begin() + 2 * r); if (best.empty() || v < best) best = v; }
    out = {2, (int)chi}; out.insert(out.end(), best.begin(), best.end());
  }
  return out;
}
static vector<int> torus_inv(const W& s, int P, int Q) {
  int n = (int)s.size(); W v1(n), v2(n), v3(n);
  for (int i = 0; i < n; i++) { v1[i] = INV(s[n - 1 - i]); v2[i] = INV(s[i]); v3[i] = s[n - 1 - i]; }
  vector<int> best = torus_inv_one(s, P, Q);
  for (auto* v : {&v1, &v2, &v3}) { auto c = torus_inv_one(*v, P, Q); if (c < best) best = c; }
  vector<int> key = {P, Q}; key.insert(key.end(), best.begin(), best.end());
  return key;
}
static string vstr(const vector<int>& v) { string r; for (size_t i = 0; i < v.size(); i++) { if (i) r += ","; r += to_string(v[i]); } return r; }

// ------------------------------------------------------------------ reference group (mod +-I)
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

// ------------------------------------------------------------------ torus word enumeration
struct TW { W w; int P, Q; };  // canonical cyclic word, type (P,Q) (P=1,Q=0 primitive)
static void enum_orbit(const W& start, int P, int Q, int Lt, vector<TW>& out, size_t& cnt) {
  unordered_set<string> seen; vector<W> q; W c0 = canon_cyc(start);
  seen.insert(string(c0.begin(), c0.end())); q.push_back(c0);
  for (size_t i = 0; i < q.size(); i++) {
    W cur = q[i];
    for (int g = 0; g < 7; g++) {
      W o = gen_image(g, cur);
      if ((int)o.size() > Lt || o.empty()) continue;
      W c = canon_cyc(o); string k(c.begin(), c.end());
      if (seen.insert(k).second) q.push_back(c);
    }
  }
  for (auto& w : q) out.push_back({w, P, Q});
  cnt = q.size();
}

int main(int argc, char** argv) {
  init_sps();
  string source, refs = "none", edgesfile, seedsfile; int Lt = 30; size_t maxfam = 2000; int maxtype = 1000;
  bool selftest = false, nocache = false;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--source") source = nx();
    else if (a == "--Lt") Lt = stoi(nx());
    else if (a == "--ref") refs = nx();
    else if (a == "--maxfam") maxfam = stoull(nx());
    else if (a == "--maxtype") maxtype = stoi(nx());   // only types with P+Q <= maxtype
    else if (a == "--edges") edgesfile = nx();
    else if (a == "--seeds") seedsfile = nx();   // lines "SEEDFAM P Q partner a,b,c,d" (e.g. from round26_families_junctions)
    else if (a == "--selftest") selftest = true;
    else if (a == "--nocache") nocache = true;   // keep only the current per-type invariant index (memory-lean; same results)
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else { vector<M2> g; for (auto& s : split(refs, ';')) { auto v = split(s, ','); g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); } REF = closure(g, 100); }
  if (selftest) {
    // torus recognition and invariants on known words; enumeration count of T(2,5) words <= 13 (58, Round 25 survey)
    vector<TW> tw; size_t c;
    enum_orbit(s2w("xxxxxyy"), 5, 2, 13, tw, c);
    printf("T(2,5) words of length <= 13: %zu (Round 25 survey: 58)\n", c);
    W A = s2w("xxxxyXy"), w = s2w("xyyyxYY");
    TorusRes R = torus_type(A, w); printf("A: kind %d T(%d,%d) T=%s partner %s inv %s\n", R.kind, R.Q, R.P, mstr(R.T).c_str(), w2s(R.s).c_str(), vstr(torus_inv(R.s, R.P, R.Q)).c_str());
    TorusRes R2 = torus_type(w, A); printf("w: kind %d T(%d,%d) T=%s partner %s inv %s\n", R2.kind, R2.Q, R2.P, mstr(R2.T).c_str(), w2s(R2.s).c_str(), vstr(torus_inv(R2.s, R2.P, R2.Q)).c_str());
    return 0;
  }
  auto sv = split(source, ',');
  W r1 = s2w(sv[0]), r2 = s2w(sv[1]); cyc_reduce(r1); cyc_reduce(r2);
  printf("# round26_families_skeleton source=%s Lt=%d ref=%s |ref|=%zu maxtype=%d\n", source.c_str(), Lt, refs.c_str(), REF.size(), maxtype);
  // 1. enumerate torus words of every type with P+Q <= min(Lt, maxtype) and primitive words
  auto t0 = chrono::steady_clock::now();
  vector<TW> words; size_t ntypes = 0;
  { size_t c; enum_orbit(s2w("x"), 1, 0, Lt, words, c); printf("# primitive words of length <= %d: %zu\n", Lt, c); }
  map<pair<int, int>, size_t> typecount;
  for (int S = 5; S <= min(Lt, maxtype); S++) for (int Q = 2; 2 * Q < S; Q++) {
    int P = S - Q; if (__gcd(P, Q) != 1) continue;
    W st; for (int i = 0; i < P; i++) st.push_back(0); for (int i = 0; i < Q; i++) st.push_back(2);
    size_t c; enum_orbit(st, P, Q, Lt, words, c); typecount[{P, Q}] = c; ntypes++;
  }
  double tenum = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("# torus types: %zu, words (incl. primitive): %zu, enumeration %.1fs\n", ntypes, words.size(), tenum);
  { printf("# words per type:"); int k = 0; for (auto& kv : typecount) { if (k++ < 40) printf(" T(%d,%d):%zu", kv.first.second, kv.first.first, kv.second); } printf("%s\n", typecount.size() > 40 ? " ..." : ""); }
  // per-type invariant index (lazy)
  map<pair<int, int>, unordered_map<string, vector<int>>> index;
  auto get_index = [&](int P, int Q) -> unordered_map<string, vector<int>>& {
    auto it = index.find({P, Q});
    if (it != index.end()) return it->second;
    if (nocache) index.clear();
    auto& m = index[{P, Q}];
    for (size_t i = 0; i < words.size(); i++) m[vstr(torus_inv(words[i].w, P, Q))].push_back((int)i);
    return m;
  };
  // 2. family vertices
  struct Fam { int P, Q; vector<int> key; W rep; M2 Phi; int parent; int via; string how; bool own; };
  vector<Fam> fams; map<vector<int>, int> famidx;
  FILE* ef = edgesfile.empty() ? nullptr : fopen(edgesfile.c_str(), "w");
  long long nedges = 0, ncomp = 0, ncomp_out = 0, nhid = 0, nhid_out = 0, nprim = 0, nnontorus = 0, noverflow = 0;
  set<string> outmats, hidout;
  vector<string> notes;
  auto add_family = [&](int P, int Q, const W& rep, const M2& Phi, int parent, int via, const string& how, bool own) -> int {
    vector<int> key = torus_inv(rep, P, Q);
    auto it = famidx.find(key);
    if (it != famidx.end()) {
      ncomp++;
      M2 h = mul(Phi, minv(fams[it->second].Phi));
      if (!in_ref(h)) { ncomp_out++; if (outmats.insert(mstr(pnorm(h))).second && notes.size() < 40) notes.push_back("COMPARISON-OUT fam " + to_string(it->second) + " via " + how + " h=" + mstr(pnorm(h))); }
      return it->second;
    }
    if (fams.size() >= maxfam) return -1;
    int id = (int)fams.size();
    fams.push_back({P, Q, key, rep, Phi, parent, via, how, own}); famidx[key] = id;
    if (Q == 2 && (P & 1)) {
      nhid++;
      M2 beta = {1, -(i64)P, 0, -1};
      M2 hr = mul(mul(Phi, beta), minv(Phi));
      if (!in_ref(hr)) { nhid_out++; if (hidout.insert(mstr(pnorm(hr))).second && notes.size() < 40) notes.push_back("HIDDEN-OUT fam " + to_string(id) + " T(2," + to_string(P) + ") rho=" + mstr(pnorm(hr))); }
    }
    return id;
  };
  // source families
  for (int t = 0; t < 2; t++) {
    const W& r = t ? r2 : r1; const W& s = t ? r1 : r2;
    TorusRes R = torus_type(r, s);
    if (R.kind == 2) { int id = add_family(R.P, R.Q, R.s, minv(R.T), -1, -1, "source relator " + to_string(t), true); printf("SOURCE relator %d: T(%d,%d) family %d key %s frame %s\n", t, R.Q, R.P, id, vstr(fams[id].key).c_str(), mstr(fams[id].Phi).c_str()); }
    else printf("SOURCE relator %d: %s\n", t, R.kind == 1 ? "primitive" : "not of torus type");
  }
  // seed families (frames certified elsewhere, e.g. by a closed orbit table: Phi = G_O mu(thinv)^-1)
  if (!seedsfile.empty()) {
    ifstream in(seedsfile); string line; int ns = 0;
    while (getline(in, line)) {
      if (line.rfind("SEEDFAM ", 0) != 0) continue;
      istringstream is(line.substr(8)); int P, Q; string pw, fr; is >> P >> Q >> pw >> fr;
      auto v = split(fr, ','); M2 Phi = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])};
      int before = (int)fams.size();
      int id = add_family(P, Q, s2w(pw), Phi, -1, -1, "seed " + to_string(ns), false);
      printf("SEED %d: T(%d,%d) -> family %d %s\n", ns++, Q, P, id, (int)fams.size() > before ? "new" : "known");
    }
  }
  // 3. BFS over families
  for (size_t fi = 0; fi < fams.size(); fi++) {
    Fam F = fams[fi];
    auto& idx = get_index(F.P, F.Q);
    auto it = idx.find(vstr(F.key));
    if (it == idx.end()) continue;
    W r; for (int i = 0; i < F.P; i++) r.push_back(0); for (int i = 0; i < F.Q; i++) r.push_back(2);
    for (int wi : it->second) {
      const TW& v = words[wi];
      nedges++;
      TorusRes R = torus_type(v.w, r);
      if (R.kind == -1) { noverflow++; continue; }
      if (R.kind == 1) { nprim++; if (notes.size() < 40) notes.push_back("PRIMITIVE-PARTNER fam " + to_string(fi) + " v=" + w2s(v.w) + "  => U is AC-trivial"); continue; }
      if (R.kind != 2) { nnontorus++; continue; }
      M2 Phi = mul(F.Phi, minv(R.T));
      int before = (int)fams.size();
      int id = add_family(R.P, R.Q, R.s, Phi, (int)fi, wi, "fam " + to_string(fi) + " partner " + w2s(v.w), false);
      if (ef) fprintf(ef, "EDGE fam %zu T(%d,%d) partner %s T(%d,%d) -> fam %d %s |transported %zu letters\n", fi, F.Q, F.P, w2s(v.w).c_str(), R.Q, R.P, id, (int)fams.size() > before ? "NEW" : "old", R.s.size());
    }
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("families: %zu (maxfam %zu)  skeleton edges (torus/primitive partners found): %lld  primitive partners: %lld  overflow: %lld  non-torus(?): %lld\n",
         fams.size(), maxfam, nedges, nprim, noverflow, nnontorus);
  printf("frame comparisons: %lld, outside ref (mod +-I): %lld (%zu distinct)\n", ncomp, ncomp_out, outmats.size());
  printf("hidden reflections of T(2,n) families: %lld, outside ref: %lld (%zu distinct)\n", nhid, nhid_out, hidout.size());
  map<pair<int, int>, int> ftypes; for (auto& f : fams) ftypes[{f.P, f.Q}]++;
  printf("families by type:"); for (auto& kv : ftypes) printf(" T(%d,%d):%d", kv.first.second, kv.first.first, kv.second); printf("\n");
  for (size_t i = 0; i < fams.size() && i < 60; i++) {
    const Fam& f = fams[i];
    // coset representative modulo ref: the family's frame
    printf("FAM %zu T(%d,%d) key %s frame %s %s parent %d via %s  rep %s\n", i, f.Q, f.P, vstr(f.key).c_str(), mstr(f.Phi).c_str(), in_ref(f.Phi) ? "[in ref]" : "[outside ref]", f.parent,
           f.via >= 0 ? w2s(words[f.via].w).c_str() : "-", f.rep.size() <= 60 ? w2s(f.rep).c_str() : (to_string(f.rep.size()) + " letters").c_str());
  }
  for (auto& n : notes) printf("  %s\n", n.c_str());
  if (ef) for (size_t i = 0; i < fams.size(); i++) fprintf(ef, "FAMREP %zu %d %d %s %lld,%lld,%lld,%lld\n", i, fams[i].P, fams[i].Q, w2s(fams[i].rep).c_str(),
                                                          (long long)fams[i].Phi.a, (long long)fams[i].Phi.b, (long long)fams[i].Phi.c, (long long)fams[i].Phi.d);
  printf("time %.1fs\n", el);
  if (ef) fclose(ef);
  return 0;
}
