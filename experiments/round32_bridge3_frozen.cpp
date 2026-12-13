// round32_bridge3_frozen.cpp -- Round 32, track bridge3.  Exact positive decision of frozen halves:
// bidirectional breadth-first search in the frozen family of W (moves s -> cyc(rot(s) rot(W^{+-1})), |s| <= L),
// the function frozen_connect of experiments/round31_bridge2_fl2.cpp (copied with the word utilities).
// A path from a to b proves a ~ b^{+-1} in G_W = <x,y | W> (Lemma D(a)); not finding one proves nothing.
// Input lines "W a b"; output "FOUND W a b moves PATH s0 s1 ..." or "NOTFOUND W a b L budget".
// Build: g++ -O2 -march=native -std=c++17 -o frozen round32_bridge3_frozen.cpp
// Usage: frozen L BUDGET < lines
#include <bits/stdc++.h>
using namespace std;
typedef uint8_t u8; typedef int64_t i64; typedef uint64_t u64; typedef vector<u8> W;

static inline u8 INV(u8 l) { return l ^ 1; }
static const char LC[4] = {'x', 'X', 'y', 'Y'};
static string w2s(const W& w) { string r; for (u8 l : w) r += LC[l]; return r; }
static W s2w(const string& s) { W w; for (char c : s) { int l = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; if (l < 0) { fprintf(stderr, "bad letter in %s\n", s.c_str()); exit(1); } w.push_back((u8)l); } return w; }
static void free_reduce(W& s) { size_t m = 0; for (size_t i = 0; i < s.size(); i++) { if (m > 0 && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; } s.resize(m); }
static void cyc_reduce(W& s) {
  free_reduce(s);
  size_t lo = 0, hi = s.size();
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
static W canon_cyc(const W& s) { W a = rotate_to(s, least_rot(s)); W iv = inverse(s); W b = rotate_to(iv, least_rot(iv)); return a <= b ? a : b; }

struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static inline i64 det(const M2& m) { return m.a * m.d - m.b * m.c; }
static inline M2 minv(const M2& m) { i64 e = det(m); return {e * m.d, -e * m.b, -e * m.c, e * m.a}; }
static inline bool meq(const M2& p, const M2& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static const M2 I2 = {1, 0, 0, 1};
static M2 pnorm(const M2& m) { i64 f = m.a != 0 ? m.a : m.b != 0 ? m.b : m.c != 0 ? m.c : m.d; return f > 0 ? m : M2{-m.a, -m.b, -m.c, -m.d}; }
static string mstr(const M2& m) { char b[200]; snprintf(b, sizeof b, "%lld,%lld,%lld,%lld", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }

// Whitehead maps (rank 2): 0: x->xy  1: x->xY  2: y->yx  3: y->yX ; 4: swap x<->y, 5: x->X, 6: y->Y
static const u8 NONE = 255;
static const u8 WS[4][4][2] = {
  {{0, 2}, {3, 1}, {2, NONE}, {3, NONE}},
  {{0, 3}, {2, 1}, {2, NONE}, {3, NONE}},
  {{0, NONE}, {1, NONE}, {2, 0}, {1, 3}},
  {{0, NONE}, {1, NONE}, {2, 1}, {0, 3}},
};
static const M2 WM[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
static W wh_subst(int k, const W& s) { W o; o.reserve(2 * s.size()); for (u8 l : s) { o.push_back(WS[k][l][0]); if (WS[k][l][1] != NONE) o.push_back(WS[k][l][1]); } return o; }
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
static const int GSP[3] = {4, 2, 1};
static inline M2 gmat(int g) { return g < 4 ? WM[g] : SPS[GSP[g - 4]].M; }
static inline int ginv(int g) { return g < 4 ? (g ^ 1) : g; }
// generator as a homomorphism on (linear) words, free reduction only
static W gen_subst(int g, const W& s) { W o = g < 4 ? wh_subst(g, s) : sp_image(GSP[g - 4], s); free_reduce(o); return o; }
static W gen_cyc(int g, const W& s) { W o = g < 4 ? wh_subst(g, s) : sp_image(GSP[g - 4], s); cyc_reduce(o); return o; }
static W apply_seq(const vector<int>& seq, const W& s) { W o = s; for (int g : seq) o = gen_subst(g, o); cyc_reduce(o); return o; }
static M2 seq_mat(const vector<int>& seq) { M2 T = I2; for (int g : seq) T = mul(gmat(g), T); return T; }
static vector<int> seq_inv(const vector<int>& seq) { vector<int> r; for (int i = (int)seq.size() - 1; i >= 0; i--) r.push_back(ginv(seq[i])); return r; }
static void abel(const W& w, int& ex, int& ey) { ex = ey = 0; for (u8 l : w) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; } }

// ------------------------------------------------------------------ single-word canonical form
struct WCanon { W w; vector<int> seq; vector<vector<int>> stabs; int minlen = 0; bool ok = true; };
static WCanon wcanon(const W& s0, bool want_stab) {
  WCanon R; W a = s0; cyc_reduce(a);
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    W a2 = gen_cyc(best, a);
    if (a2.size() >= a.size()) { fprintf(stderr, "delta mismatch\n"); exit(3); }
    a.swap(a2); R.seq.push_back(best);
  }
  R.minlen = (int)a.size();
  struct Node { W w; int par; int g; };
  vector<Node> V; map<W, int> seen;
  V.push_back({a, -1, -1}); seen[canon_cyc(a)] = 0;
  vector<array<int, 3>> cyc;
  for (size_t q = 0; q < V.size(); q++) {
    if (V.size() > 200000) { R.ok = false; return R; }
    int d[4]; wh_deltas(V[q].w, d);
    for (int g = 0; g < 7; g++) {
      if (g < 4 && d[g] != 0) continue;
      W o = gen_cyc(g, V[q].w);
      if ((int)o.size() != R.minlen) continue;
      W c = canon_cyc(o);
      auto it = seen.find(c);
      if (it != seen.end()) { if (want_stab) cyc.push_back({(int)q, g, it->second}); continue; }
      seen[c] = (int)V.size(); V.push_back({o, (int)q, g});
    }
  }
  auto path = [&](int q) { vector<int> p; while (V[q].par >= 0) { p.push_back(V[q].g); q = V[q].par; } reverse(p.begin(), p.end()); return p; };
  int bq = 0; W bw = canon_cyc(V[0].w);
  for (size_t q = 1; q < V.size(); q++) { W c = canon_cyc(V[q].w); if (c < bw) { bw = c; bq = (int)q; } }
  vector<int> pb = path(bq);
  for (int g : pb) R.seq.push_back(g);
  R.w = bw;
  if (want_stab) {
    vector<int> pbi = seq_inv(pb);
    set<string> seenm;
    for (auto& e : cyc) {
      // sigma = pb o (p_q2^-1 o g o p_q) o pb^-1 maps V[bq].w to itself (cyclic words up to inversion)
      vector<int> s = pbi; for (int g : path(e[0])) s.push_back(g); s.push_back(e[1]);
      for (int g : seq_inv(path(e[2]))) s.push_back(g);
      for (int g : pb) s.push_back(g);
      M2 m = seq_mat(s);
      if (meq(m, I2)) continue;
      if (!seenm.insert(mstr(m)).second) continue;
      R.stabs.push_back(s);
    }
  }
  return R;
}

// torus test (Whitehead minimal form is x^P y^Q up to signed permutations, P, Q >= 2)
static bool is_torus(const W& w0) {
  WCanon C = wcanon(w0, false);
  const W& w = C.w; int n = (int)w.size();
  int nsyl = 0; for (int i = 0; i < n; i++) if ((w[i] >> 1) != (w[(i + n - 1) % n] >> 1)) nsyl++;
  if (nsyl != 2) return false;
  int ex, ey; abel(w, ex, ey);
  return abs(ex) >= 2 && abs(ey) >= 2 && abs(ex) + abs(ey) == n;
}

// ------------------------------------------------------------------ permutation representations
static int NMAXP = 7;
static vector<int> PRIMES;   // SL(2,p) representations (projective: rho(w) = +-I)
struct Perm { u8 p[16]; };
struct Mat { int a, b, c, d; };
// kind 0: transitive pair of permutations of n points; kind 1: pair of SL(2,p) matrices (n = p)
struct Hom { int kind; int n; Perm X, Y, Xi, Yi; Mat MX, MY, MXi, MYi; };
static inline void perm_inv(const Perm& a, Perm& b, int n) { for (int i = 0; i < n; i++) b.p[a.p[i]] = (u8)i; }
static inline Mat mmulp(const Mat& A, const Mat& B, int p) { return {(int)((1LL * A.a * B.a + 1LL * A.b * B.c) % p), (int)((1LL * A.a * B.b + 1LL * A.b * B.d) % p), (int)((1LL * A.c * B.a + 1LL * A.d * B.c) % p), (int)((1LL * A.c * B.b + 1LL * A.d * B.d) % p)}; }
static inline Mat minvp(const Mat& A, int p) { return {A.d, (p - A.b) % p, (p - A.c) % p, A.a}; }   // det 1
static vector<Hom> HOMS;
struct Elt { Perm P; Mat M; };
// evaluate a word: permutations letters applied left to right to points ("p then q", a homomorphism to S_n^op,
// which has the same cycle types as S_n); matrices multiplied left to right (a homomorphism to SL(2,p)).
static inline void evalw(const Hom& h, const W& w, Elt& out) {
  if (h.kind == 0) {
    int n = h.n;
    for (int i = 0; i < n; i++) {
      int x = i;
      for (u8 l : w) { const Perm& P = l == 0 ? h.X : l == 1 ? h.Xi : l == 2 ? h.Y : h.Yi; x = P.p[x]; }
      out.P.p[i] = (u8)x;
    }
  } else {
    Mat R = {1, 0, 0, 1};
    for (u8 l : w) R = mmulp(R, l == 0 ? h.MX : l == 1 ? h.MXi : l == 2 ? h.MY : h.MYi, h.n);
    out.M = R;
  }
}
static inline bool is_triv_elt(const Hom& h, const Elt& e) {
  if (h.kind == 0) { for (int i = 0; i < h.n; i++) if (e.P.p[i] != i) return false; return true; }
  int p = h.n; return e.M.b == 0 && e.M.c == 0 && e.M.a == e.M.d && (e.M.a == 1 || e.M.a == p - 1);
}
// conjugacy invariant: cycle type (S_n) or +-trace (PSL(2,p)); for +-trace 2 also distinguish +-I from unipotents
static inline uint32_t cls(const Hom& h, const Elt& e, int sg = 0) {
  if (h.kind == 0) {
    int len[17] = {0}; bool vis[16] = {false}; int n = h.n;
    for (int i = 0; i < n; i++) if (!vis[i]) { int c = 0, x = i; while (!vis[x]) { vis[x] = true; x = e.P.p[x]; c++; } len[c]++; }
    u64 code = 0; for (int c = 1; c <= 16; c++) code = code * 17 + len[c];
    return (uint32_t)(code ^ (code >> 32)) * 2654435761u + (uint32_t)n;
  }
  int p = h.n; int t = (e.M.a + e.M.d) % p;
  if (sg == 1) {   // rho(W) = +I: exact trace (and scalar flag for +-I)
    uint32_t code = 2 * t + (1u << 20);
    if (is_triv_elt(h, e)) code += 1;
    return code;
  }
  int tt = min(t, p - t);
  uint32_t code = 2 * tt;
  if (tt == 2 && is_triv_elt(h, e)) code += 1;
  return code;
}
static void gen_homs() {
  for (int n = 3; n <= NMAXP; n++) {
    vector<Perm> all; Perm p; for (int i = 0; i < n; i++) p.p[i] = (u8)i;
    vector<int> v(n); iota(v.begin(), v.end(), 0);
    do { for (int i = 0; i < n; i++) p.p[i] = (u8)v[i]; all.push_back(p); } while (next_permutation(v.begin(), v.end()));
    auto rank = [&](const Perm& a) { int r = 0; vector<int> used(n, 0); int f = 1; for (int i = 1; i < n; i++) f *= i;
      for (int i = 0; i < n; i++) { int c = 0; for (int j = 0; j < a.p[i]; j++) if (!used[j]) c++; r += c * f; used[a.p[i]] = 1; if (n - 1 - i > 0) f /= (n - 1 - i); } return r; };
    map<uint32_t, int> reps;
    for (int i = 0; i < (int)all.size(); i++) { Hom tmp; tmp.kind = 0; tmp.n = n; Elt e; e.P = all[i]; uint32_t c = cls(tmp, e); if (!reps.count(c)) reps[c] = i; }
    size_t cnt = 0;
    for (auto& kv : reps) {
      const Perm& X = all[kv.second];
      vector<Perm> cent;
      for (auto& g : all) { Perm gi; perm_inv(g, gi, n); bool ok = true; for (int i = 0; i < n && ok; i++) if (g.p[X.p[gi.p[i]]] != X.p[i]) ok = false; if (ok) cent.push_back(g); }
      for (auto& Y : all) {
        bool comm = true; for (int i = 0; i < n && comm; i++) if (X.p[Y.p[i]] != Y.p[X.p[i]]) comm = false;
        if (comm) continue;   // abelian image: uninformative (both t and u map to a generator of G^ab = Z)
        int ry = rank(Y); bool least = true;
        for (auto& g : cent) { Perm gi; perm_inv(g, gi, n); Perm c; for (int i = 0; i < n; i++) c.p[i] = g.p[Y.p[gi.p[i]]]; if (rank(c) < ry) { least = false; break; } }
        if (!least) continue;
        vector<int> comp(n); iota(comp.begin(), comp.end(), 0);
        function<int(int)> fd = [&](int a) { return comp[a] == a ? a : comp[a] = fd(comp[a]); };
        for (int i = 0; i < n; i++) { comp[fd(i)] = fd(X.p[i]); comp[fd(i)] = fd(Y.p[i]); }
        bool tr = true; for (int i = 0; i < n; i++) if (fd(i) != fd(0)) tr = false;
        if (!tr) continue;
        Hom h; h.kind = 0; h.n = n; h.X = X; h.Y = Y; perm_inv(X, h.Xi, n); perm_inv(Y, h.Yi, n);
        HOMS.push_back(h); cnt++;
      }
    }
    fprintf(stderr, "# S_%d: %zu non-abelian transitive pair classes\n", n, cnt);
  }
  for (int p : PRIMES) {
    // one irreducible pair (X, Y) in SL(2,p) for each trace triple (a, b, c) = (tr X, tr Y, tr XY) with
    // tr[X,Y] = a^2 + b^2 + c^2 - abc - 2 != 2 (absolutely irreducible; determined up to conjugacy by the triple)
    size_t cnt = 0;
    auto sq = [&](int v) -> int { for (int r = 0; r < p; r++) if ((1LL * r * r) % p == v) return r; return -1; };
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) for (int c = 0; c < p; c++) {
      long long k = ((1LL * a * a + 1LL * b * b + 1LL * c * c - 1LL * a * b % p * c - 2) % p + p) % p;
      if (k == 2 % p) continue;
      // X = [[0,1],[-1,a]], Y = [[b - y22, y12],[t, y22]] with y22^2 - (b - a t) y22 + (t^2 - c t + 1) = 0, y12 = t + a y22 - c
      bool done = false;
      for (int t = 1; t < p && !done; t++) {
        long long B = ((b - 1LL * a * t) % p + p) % p, C = ((1LL * t * t - 1LL * c * t + 1) % p + p) % p;
        long long disc = ((B * B - 4 * C) % p + p) % p;
        int r = sq((int)disc); if (r < 0) continue;
        long long inv2 = (p + 1) / 2;
        int y22 = (int)(((B + r) % p) * inv2 % p);
        int y12 = (int)(((t + 1LL * a * y22 - c) % p + p) % p);
        int y11 = ((b - y22) % p + p) % p;
        Hom h; h.kind = 1; h.n = p; h.MX = {0, 1, p - 1, a}; h.MY = {y11, y12, t, y22};
        // checks: det Y = 1, tr XY = c
        if ((1LL * y11 * y22 - 1LL * y12 * t) % p != 1 % p && ((1LL * y11 * y22 - 1LL * y12 * t) % p + p) % p != 1) continue;
        Mat XY = mmulp(h.MX, h.MY, p); if ((XY.a + XY.d) % p != c) { fprintf(stderr, "trace construction failed\n"); exit(3); }
        h.MXi = minvp(h.MX, p); h.MYi = minvp(h.MY, p);
        HOMS.push_back(h); cnt++; done = true;
      }
    }
    fprintf(stderr, "# SL(2,%d): %zu irreducible trace triples\n", p, cnt);
  }
}
// rho o g^-1 for a hom given by images (X, Y): new images of x, y are rho(g^-1(x)), rho(g^-1(y))
static Hom transport_w(const Hom& h, const W& ix, const W& iy) {
  Hom r = h; Elt ex, ey; evalw(h, ix, ex); evalw(h, iy, ey);
  if (h.kind == 0) { r.X = ex.P; r.Y = ey.P; perm_inv(r.X, r.Xi, h.n); perm_inv(r.Y, r.Yi, h.n); }
  else { r.MX = ex.M; r.MY = ey.M; r.MXi = minvp(r.MX, h.n); r.MYi = minvp(r.MY, h.n); }
  return r;
}

// ------------------------------------------------------------------ exact positive decision: frozen-family search
// Bidirectional breadth-first search in the frozen family of w: states are cyclic words s (up to rotation and
// inversion), moves s -> cyc(rot_i(s) rot_j(w^e)) (the elementary AC moves that keep w), |s| <= L.  A path from
// a to b proves a ~ b^{+-1} in G_w (Lemma D(a)); not finding one proves nothing.
static int frozen_connect(const W& w, const W& a, const W& b, int L, size_t budget, vector<W>* path) {
  W ca = canon_cyc(a), cb = canon_cyc(b);
  if (ca == cb) { if (path) *path = {ca}; return 0; }
  W wi = inverse(w); int nw = (int)w.size();
  unordered_map<string, string> par[2]; vector<W> fr[2];
  par[0][w2s(ca)] = ""; par[1][w2s(cb)] = ""; fr[0] = {ca}; fr[1] = {cb};
  int depth[2] = {0, 0};
  while (!fr[0].empty() && !fr[1].empty()) {
    int sd = fr[0].size() <= fr[1].size() ? 0 : 1;
    vector<W> nx;
    for (auto& s : fr[sd]) {
      int ns = (int)s.size(); string ks = w2s(s);
      for (int e = 0; e < 2; e++) {
        const W& we = e ? wi : w;
        for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
          W t; t.reserve(ns + nw);
          for (int q = 0; q < ns; q++) t.push_back(s[(i + q) % ns]);
          for (int q = 0; q < nw; q++) t.push_back(we[(j + q) % nw]);
          cyc_reduce(t);
          if (t.empty() || (int)t.size() > L) continue;
          W ct = canon_cyc(t); string k = w2s(ct);
          if (par[sd].count(k)) continue;
          par[sd][k] = ks;
          auto it = par[1 - sd].find(k);
          if (it != par[1 - sd].end()) {
            if (path) {
              vector<W> p0, p1; string cur = k;
              while (!cur.empty()) { p0.push_back(s2w(cur)); cur = par[sd][cur]; }
              cur = par[1 - sd][k];
              while (!cur.empty()) { p1.push_back(s2w(cur)); cur = par[1 - sd][cur]; }
              reverse(p0.begin(), p0.end()); for (auto& x : p1) p0.push_back(x);
              if (sd == 1) reverse(p0.begin(), p0.end());
              *path = p0;
            }
            return depth[0] + depth[1] + 1;
          }
          nx.push_back(ct);
          if (par[sd].size() > budget) return -1;
        }
      }
    }
    fr[sd].swap(nx); depth[sd]++;
  }
  return -1;
}


int main(int argc, char** argv) {
  init_sps();
  int L = atoi(argv[1]); size_t B = strtoull(argv[2], 0, 10);
  string line;
  while (getline(cin, line)) {
    stringstream ss(line); string w, a, b; if (!(ss >> w >> a >> b)) continue;
    vector<W> path; int r = frozen_connect(s2w(w), s2w(a), s2w(b), L, B, &path);
    if (r >= 0) { printf("FOUND %s %s %s %d PATH", w.c_str(), a.c_str(), b.c_str(), r); for (auto& x : path) printf(" %s", w2s(x).c_str()); printf("\n"); }
    else printf("NOTFOUND %s %s %s %d %zu\n", w.c_str(), a.c_str(), b.c_str(), L, B);
    fflush(stdout);
  }
  return 0;
}
