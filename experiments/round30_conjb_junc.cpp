// round30_conjb_junc.cpp -- Round 30, track conjb.  Copy of experiments/round26_families_junctions.cpp
// (Round 26) with a NON-TORUS CENSUS added; the junction/comparison/hidden-reflection logic is unchanged.
// Additions (printed after the Round 26 output):
//   BYLEN l total nontorus           orbits of canonical length l and those with no torus/primitive relator
//   NTMIN m                          minimal Whitehead length of a relator of a non-torus orbit
//   NTCLASS L form count firstlen    Whitehead class of non-torus relators (L = Whitehead-minimal length,
//                                    form = least cyclic word of the length-preserving Whitehead level set,
//                                    which contains the 8 signed letter permutations), number of non-torus
//                                    orbits containing it, and the least canonical length where it occurs
//   ADJMIN m / ADJCLASS L form count firstlen   the same for the NON-torus partner relators of torus states
//                                    (states with exactly one torus relator): the relators adjacent to torus
//                                    families inside the component (listed for L <= --adjlist, default 13)
// Whitehead minimal length: greedy descent (exact by Whitehead's theorem); class representative: BFS over
// length-preserving Whitehead moves (the same BFS as torus_type, cap 20000 nodes; 'trunc' marks a cap hit).
//
// round26_families_junctions.cpp -- Round 26, track families.  Junction / bridge census of a
// closed Aut-quotient component stored by experiments/round25_c4_orbit.cpp (checkpoint file).
//
// For every stored orbit K_O = (w1, w2) (Aut-canonical pair) of canonical length <= lmax with
// frame G_O (gamma_O(K_O) ~AC U, mu(gamma_O) = G_O), each relator is classified as torus (with
// type T(P,Q) and torus KEY of the partner, Round 25 Prop. 3.1), primitive, or neither.  For a
// torus relator the family frame is Phi = G_O * mu(thinv)^-1 (the frame of the standard state of
// its family).  Equal keys give comparisons h = Phi * Phi_first^-1 in +-S^(U) (Round 25 Prop. 4.2a;
// every such h is a genuine element, whatever choice of thinv was made), and T(2,n) families give
// hidden reflections Phi beta_n Phi^-1 in S^(U) (Prop. 4.2b).  The program reports
//   * orbit counts by (kind of w1, kind of w2): torus/primitive/neither;
//   * every torus family key met, with its number of occurrences, whether it occurs in a given
//     skeleton (FAM lines of round26_families_skeleton output) and whether it is met only in
//     orbits with a non-torus partner (a family reached through a "bridge");
//   * junction orbits (both relators torus) classified by their pair of family keys;
//   * comparisons and hidden reflections outside the reference group (mod +-I).
// Torus recognition and keys: same code as round26_families_skeleton.cpp (copied).
//
// Build: g++ -O2 -march=native -std=c++17 -o r26junc round26_families_junctions.cpp
// Usage: r26junc --ckpt FILE --lmax L [--ref none|d6|"a,b,c,d;..."] [--skel SKELETON.out] [--list N]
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
// Whitehead class of a cyclic word: (minimal length, least word of the length-preserving level set)
static map<W, pair<int, string>> WHC;
static pair<int, string> wh_class(const W& r0) {
  W a = r0; cyc_reduce(a);
  W key = canon_cyc(a);
  auto itc = WHC.find(key); if (itc != WHC.end()) return itc->second;
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    a = wh_image(best, a);
  }
  vector<W> Qv; set<W> seen; Qv.push_back(a); seen.insert(canon_cyc(a));
  bool trunc = false;
  for (size_t qi = 0; qi < Qv.size(); qi++) {
    if (qi >= 20000) { trunc = true; break; }
    W r = Qv[qi]; int n = (int)r.size();
    for (int g = 0; g < 7; g++) {
      if (g < 4) { int d[4]; wh_deltas(r, d); if (d[g] != 0) continue; }
      W o0 = gen_image(g, r);
      if ((int)o0.size() != n) continue;
      W c = canon_cyc(o0);
      if (seen.count(c)) continue;
      seen.insert(c); Qv.push_back(o0);
    }
  }
  string f = w2s(*seen.begin()); if (trunc) f += "(trunc)";
  pair<int, string> res = {(int)a.size(), f};
  if (WHC.size() < 2000000) WHC[key] = res;
  return res;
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


// ------------------------------------------------------------------ checkpoint reader
typedef uint64_t u64;
struct Key { u64 hi, lo; };
static void unpack2(const Key& k, W& w1, W& w2) {
  int n1 = (int)(k.hi >> 58), n2 = (int)((k.hi >> 52) & 63);
  w1.clear(); w2.clear();
  for (int i = 0; i < n1 + n2; i++) {
    u8 l = (i < 26) ? (u8)((k.hi >> (50 - 2 * i)) & 3) : (u8)((k.lo >> (62 - 2 * (i - 26))) & 3);
    if (i < n1) w1.push_back(l); else w2.push_back(l);
  }
}
struct FamInfo { M2 first; u64 count = 0, with_torus_partner = 0, with_other_partner = 0; string example, partner; bool in_skel = false; int P = 0, Q = 0; };

int main(int argc, char** argv) {
  init_sps();
  string ckpt, refs = "none", skel; int lmax = 1000; int listn = 40; int adjlist = 13;
  for (int i = 1; i < argc; i++) {
    string a = argv[i]; auto nx = [&]() { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return string(argv[++i]); };
    if (a == "--ckpt") ckpt = nx(); else if (a == "--lmax") lmax = stoi(nx()); else if (a == "--ref") refs = nx();
    else if (a == "--skel") skel = nx(); else if (a == "--list") listn = stoi(nx()); else if (a == "--adjlist") adjlist = stoi(nx());
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  vector<M2> gens;
  if (refs == "d6") gens = {{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}};
  else if (refs != "none") for (auto& q : split(refs, ';')) { auto v = split(q, ','); gens.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); }
  REF = closure(gens, 1000);
  set<string> skelkeys;
  if (!skel.empty()) {
    ifstream in(skel); string line;
    while (getline(in, line)) {
      if (line.rfind("FAM ", 0) != 0) continue;
      size_t p = line.find(" key "); if (p == string::npos) continue;
      size_t q = line.find(' ', p + 5); skelkeys.insert(line.substr(p + 5, q - p - 5));
    }
  }
  FILE* f = fopen(ckpt.c_str(), "rb"); if (!f) { perror("ckpt"); return 1; }
  u64 n; if (fread(&n, 8, 1, f) != 1) return 1;
  const long HDR = 8 + 88;
  // len array
  vector<u8> len(n);
  fseek(f, HDR + (long)(16 + 16 + 4 + 4) * (long)n, SEEK_SET);
  if (fread(len.data(), 1, n, f) != n) { fprintf(stderr, "short read len\n"); return 1; }
  printf("# round26_families_junctions ckpt=%s orbits=%llu lmax=%d ref=%s |ref|=%zu skeleton keys=%zu\n", ckpt.c_str(), (unsigned long long)n, lmax, refs.c_str(), REF.size(), skelkeys.size());
  const size_t CH = 1 << 20;
  vector<Key> keys; vector<array<int32_t, 4>> frs;
  map<string, FamInfo> fam; map<pair<string, string>, u64> junction_pairs; map<pair<string, string>, string> junction_ex;
  u64 kindcnt[3][3] = {{0}}; u64 processed = 0, comp = 0, comp_out = 0, hid = 0, hid_out = 0;
  map<string, M2> outs;
  vector<u64> bl_tot(256, 0), bl_nt(256, 0); map<pair<int, string>, pair<u64, int>> ntc, adjc; int ntmin = 1 << 30, adjmin = 1 << 30;
  for (u64 base = 0; base < n; base += CH) {
    u64 m = min<u64>(CH, n - base);
    keys.resize(m); frs.resize(m);
    fseek(f, HDR + 16L * (long)base, SEEK_SET); if (fread(keys.data(), 16, m, f) != m) return 1;
    fseek(f, HDR + 16L * (long)n + 16L * (long)base, SEEK_SET); if (fread(frs.data(), 16, m, f) != m) return 1;
    for (u64 t = 0; t < m; t++) {
      if (len[base + t] > lmax) continue;
      processed++;
      W w[2]; unpack2(keys[t], w[0], w[1]);
      M2 G = {frs[t][0], frs[t][1], frs[t][2], frs[t][3]};
      TorusRes tr[2]; int kd[2]; string ks[2];
      for (int s = 0; s < 2; s++) {
        tr[s] = torus_type(w[s], w[1 - s]);
        kd[s] = tr[s].kind == 2 ? 2 : tr[s].kind == 1 ? 1 : 0;
        if (kd[s] == 2) ks[s] = vstr(torus_inv(tr[s].s, tr[s].P, tr[s].Q));
      }
      kindcnt[kd[0]][kd[1]]++;
      { int L0 = len[base + t]; bl_tot[L0]++;
        if (kd[0] == 0 && kd[1] == 0) { bl_nt[L0]++;
          for (int s = 0; s < 2; s++) { auto c = wh_class(w[s]); ntmin = min(ntmin, c.first); auto& e = ntc[c]; if (e.first == 0 || L0 < e.second) e.second = L0; e.first++; } }
        else if ((kd[0] == 2) != (kd[1] == 2) && kd[0] != 1 && kd[1] != 1) { int s = kd[0] == 2 ? 1 : 0; auto c = wh_class(w[s]); adjmin = min(adjmin, c.first);
          if (c.first <= adjlist) { auto& e = adjc[c]; if (e.first == 0 || L0 < e.second) e.second = L0; e.first++; } } }
      if (kd[0] == 1 || kd[1] == 1) printf("PRIMITIVE relator in orbit %s,%s\n", w2s(w[0]).c_str(), w2s(w[1]).c_str());
      if (kd[0] == 2 && kd[1] == 2) { auto pr = ks[0] < ks[1] ? make_pair(ks[0], ks[1]) : make_pair(ks[1], ks[0]); junction_pairs[pr]++; if (!junction_ex.count(pr)) { char fb[160]; snprintf(fb, sizeof fb, " len %d frame [[%d,%d],[%d,%d]] types T(%d,%d)/T(%d,%d)", (int)len[base + t], frs[t][0], frs[t][1], frs[t][2], frs[t][3], tr[0].Q, tr[0].P, tr[1].Q, tr[1].P); junction_ex[pr] = w2s(w[0]) + "," + w2s(w[1]) + fb; } }
      for (int s = 0; s < 2; s++) {
        if (kd[s] != 2) continue;
        M2 Phi = mul(G, minv(tr[s].T));
        auto it = fam.find(ks[s]);
        if (it == fam.end()) {
          FamInfo fi; fi.first = Phi; fi.P = tr[s].P; fi.Q = tr[s].Q; fi.example = w2s(w[0]) + "," + w2s(w[1]); fi.partner = w2s(tr[s].s); fi.in_skel = skelkeys.count(ks[s]) > 0;
          it = fam.emplace(ks[s], fi).first;
        } else {
          M2 h = mul(Phi, minv(it->second.first)); comp++;
          if (!in_ref(h)) { comp_out++; string hs = mstr(pnorm(h)); if (!outs.count(hs)) { outs[hs] = h; printf("COMPARISON-OUT key %s h=%s orbit %s,%s\n", ks[s].c_str(), hs.c_str(), w2s(w[0]).c_str(), w2s(w[1]).c_str()); } }
        }
        it->second.count++;
        if (kd[1 - s] == 2) it->second.with_torus_partner++; else it->second.with_other_partner++;
        if (tr[s].Q == 2) {
          M2 beta = {1, -(i64)tr[s].P, 0, -1}; M2 rho = mul(mul(Phi, beta), minv(Phi)); hid++;
          if (!in_ref(rho)) { hid_out++; string hs = mstr(pnorm(rho)); if (!outs.count("H" + hs)) { outs["H" + hs] = rho; printf("HIDDEN-OUT key %s rho=%s orbit %s,%s\n", ks[s].c_str(), hs.c_str(), w2s(w[0]).c_str(), w2s(w[1]).c_str()); } }
        }
      }
    }
  }
  fclose(f);
  const char* KN[3] = {"other", "primitive", "torus"};
  printf("orbits processed (canonical length <= %d): %llu\n", lmax, (unsigned long long)processed);
  for (int a = 0; a < 3; a++) for (int b = a; b < 3; b++) { u64 c = kindcnt[a][b] + (a != b ? kindcnt[b][a] : 0); if (c) printf("  relator kinds (%s, %s): %llu\n", KN[a], KN[b], (unsigned long long)c); }
  printf("torus families met: %zu; comparisons %llu (outside ref %llu); hidden reflections %llu (outside ref %llu)\n", fam.size(), (unsigned long long)comp, (unsigned long long)comp_out, (unsigned long long)hid, (unsigned long long)hid_out);
  vector<pair<u64, string>> order; for (auto& kv : fam) order.push_back({kv.second.count, kv.first});
  sort(order.rbegin(), order.rend());
  int shown = 0; u64 notskel = 0, bridge_only = 0;
  for (auto& o : order) {
    auto& fi = fam[o.second];
    if (!fi.in_skel) notskel++;
    if (fi.with_torus_partner == 0) bridge_only++;
    if (shown++ < listn) printf("FAMILY T(%d,%d) occurrences %llu (torus partner %llu, other partner %llu) %s frame %s key %s example %s\n", fi.Q, fi.P, (unsigned long long)fi.count, (unsigned long long)fi.with_torus_partner, (unsigned long long)fi.with_other_partner, fi.in_skel ? "in-skeleton" : "NOT-in-skeleton", mstr(fi.first).c_str(), o.second.c_str(), fi.example.c_str());
  }
  for (auto& kv : fam) if (!kv.second.in_skel) printf("SEEDFAM %d %d %s %lld,%lld,%lld,%lld\n", kv.second.P, kv.second.Q, kv.second.partner.c_str(), (long long)kv.second.first.a, (long long)kv.second.first.b, (long long)kv.second.first.c, (long long)kv.second.first.d);
  printf("families not in the skeleton: %llu; families met only with non-torus partners: %llu\n", (unsigned long long)notskel, (unsigned long long)bridge_only);
  printf("junction orbits (both relators torus) by family-key pair: %zu pairs\n", junction_pairs.size());
  int js = 0; for (auto& kv : junction_pairs) { if (js++ >= listn) break; printf("JUNCTION %llu x [%s] -- [%s] example %s\n", (unsigned long long)kv.second, kv.first.first.c_str(), kv.first.second.c_str(), junction_ex[kv.first].c_str()); }
  for (int l = 0; l < 256; l++) if (bl_tot[l]) printf("BYLEN %d %llu %llu\n", l, (unsigned long long)bl_tot[l], (unsigned long long)bl_nt[l]);
  printf("NTMIN %d\n", ntmin == (1 << 30) ? -1 : ntmin);
  for (auto& kv : ntc) printf("NTCLASS %d %s %llu %d\n", kv.first.first, kv.first.second.c_str(), (unsigned long long)kv.second.first, kv.second.second);
  printf("ADJMIN %d\n", adjmin == (1 << 30) ? -1 : adjmin);
  for (auto& kv : adjc) printf("ADJCLASS %d %s %llu %d\n", kv.first.first, kv.first.second.c_str(), (unsigned long long)kv.second.first, kv.second.second);
  return 0;
}
