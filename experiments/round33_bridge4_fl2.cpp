// round33_bridge4_fl2.cpp -- Round 33, track bridge4.  Copy of experiments/round32_bridge3_fl2.cpp with one change:
//  (3) Lemma 1.1 normalisation in the SL(2,p) filter (research/round-32-conj.md): if rho(W) = -I for a class word W,
//      the pair is replaced, for that class, by (eps X, Y) or (X, eps Y) with eps = -1 on a generator of odd exponent
//      sum in W (one exists, ab(W) being primitive), so that rho'(W) = +I and rho' is a homomorphism G_W -> SL(2,p);
//      then the EXACT trace is used (Round 32 used the trace up to sign whenever rho(W) = -I).  This is a necessary
//      condition as well, so nothing is lost; it only removes more candidates.
//  (4) --open Lt: OPEN END, family length 1 (FL1-open).  For every class W_d with seed partners (t1, F1) and every
//      T(2,P) cyclic word t' with |t'| <= Lt (all of them, P odd; enumerated by a length-bounded Whitehead BFS from
//      x^P y^2, which reaches every orbit element of length <= Lt) with det(ab t', ab W_d) = +-1, the necessary
//      condition (C1') "t' ~ t1^{+-1} in G_{W_d}" is tested on the same homomorphisms (S_n, SL(2,p) exact traces).
//      If it passes, the state (t', W_d) would have frame F1 and the hidden reflection of t' in U's frame is
//      R = F1 M(t') F1^-1, M(t') = mu(psi) [[1,-P],[0,-1]] mu(psi)^-1 (psi(x^P y^2) = t'; Round 24 hidden_mem_stab).
//      R outside D: OPEN1 candidate (an escape iff t' ~ t1^{+-1} in G_{W_d}, which is decided afterwards exactly:
//      frozen search with --decide, or separation of the half (W_d, t', t1)).  This covers E72-type imports with
//      frozen runs of any length, at family length 1.
//  (5) --open2 (with --open Lt): OPEN END, family length 2 (FL2-open).  In the join, the end state of the second
//      half may be (W_c, t2) with t2 ANY T(2,P) word of length <= Lt (det +-1 with W_c) instead of a seed partner;
//      the end frame is F1 mu(alpha) and R = F1 mu(alpha) M(t2) (F1 mu(alpha))^-1.  R outside D: OPEN2 candidate,
//      printed as a CAND line with F2 OPEN and h = R (halves as usual).  Classes c need no seed partner here.
// round32_bridge3_fl2.cpp -- Round 32, track bridge3.  Copy of experiments/round31_bridge2_fl2.cpp (Round 31,
// track bridge2) with two changes:
//  (1) SL(2,p) filter with the central sign: if rho(W) = +I (a homomorphism G_W -> SL(2,p)) the exact trace is the
//      class invariant (tr g^-1 = tr g in SL(2)); if rho(W) = -I (PSL(2,p)) the trace up to sign, as before.
//  (2) --fl3 L: family length 3.  For every seed class a and torus partner t of W_a, the frozen family Fam(W_a, [t])
//      is enumerated by breadth-first search (moves s -> cyc(rot(s) rot(W_a^{+-1})), |s| <= L, at most --fl3budget
//      states); every non-torus state B (WL <= --fl3wl) gives the non-torus state (B, W_a), reached from the teleport
//      state (t, W_a) by an explicit frozen path.  Normalised by delta (delta(B) = W_b canonical) it is entered as
//      (delta(W_a), W_b) with frame F mu(delta)^-1 into the list P_b of class b (flag nt).  The family-length-2 test
//      from these states (first frozen relator W_b, second u = alpha(W_c), end state a teleport state of class c)
//      is exactly a family-length-3 chain  (t, W_a) -[W_a]-> (B, W_a) -[B]-> (C, B) -[C]-> (t2', C).
//      Entries with flag nt are used only in the role d (never as end states).
// Original header:
// round31_bridge2_fl2.cpp -- Round 31, track bridge2.  New code; word utilities, Whitehead maps and the
// signed permutations are copied from experiments/round30_bridgelemma_famenum.cpp (same conventions).
//
// FAMILY-LENGTH-2 BRIDGE TEST (design: research/round-30-bridgelemma.md, Section 6.1).
//
// Input: teleport seed files of the torus families of U (lines "r,s a,b,c,d", written by
// round30_bridgelemma_famenum.cpp: (r,s) is a state of the Aut-orbit of a torus family with frame
// F = [[a,b],[c,d]], i.e. gamma(r,s) ~AC U with mu(gamma) = F).
//
// For every seed with a non-torus partner s we normalise s by an automorphism beta to the canonical
// representative W_c of its Aut-class c (Whitehead-minimal, least cyclic word over the minimal level set
// and the signed permutations); the seed becomes (beta(r), W_c) with frame F mu(beta)^-1.  P_c is the
// list of these torus partners of W_c, closed under the stabiliser Stab(W_c) (level-set cycles).
//
// A MIDDLE STATE is M = (u, W_d) with u = alpha(W_c) in the Aut-orbit of a class c and W_d a class
// representative.  A family-length-2 chain through M is
//   (t1, W_d)  --[W_d frozen]-->  M = (u, W_d)  --[u frozen]-->  (u, alpha(t2)) = alpha(t2, W_c)
// with (t1, F1) in P_d and (t2, F2) in P_c.  It exists iff
//   (C1) u ~ t1^{+-1} in G_{W_d} = <x,y | W_d>, and
//   (C2) W_d ~ alpha(t2)^{+-1} in G_u, equivalently alpha^-1(W_d) ~ t2^{+-1} in G_{W_c}
// (Lemma D(a) of Round 30 for each half).  Then M has the two frames F1 and F2 mu(alpha)^-1, so
//   h = F1 mu(alpha) F2^-1  lies in S^(U);  h outside D (order 12) proves S^(U) infinite.
//
// The program enumerates all middle states with W_d of Whitehead length <= --wl and u of length <= --ulen
// (u ranges over the Aut-orbit of every class c with WL(c) <= --wl, by a length-bounded Whitehead BFS,
// which reaches every orbit element of length <= ulen by Whitehead peak reduction), and applies the
// NECESSARY filters
//   (C0) det(ab(u), ab(W_d)) = +-1 (M must present the trivial group),
//   (C1') for every transitive homomorphism rho: F2 -> S_n (n <= --nmax, up to conjugacy) with
//         rho(W_d) = 1, rho(u) and rho(t1) have the same cycle type,
//   (C2') for every transitive rho: F2 -> S_n with rho(W_c) = 1, (rho o alpha^-1)(W_d) and rho(t2) have
//         the same cycle type (rho o alpha^-1 is carried along the BFS),
// and reports every survivor with its h, separately for h in D ("consistent") and h outside D
// ("CANDIDATE").  Candidates are NOT bridges until (C1) and (C2) are decided exactly (explicit frozen
// paths, or a separating quotient / Britton argument); see round31_bridge2_decide.py.
//
// Build: g++ -O2 -march=native -std=c++17 -o fl2 round31_bridge2_fl2.cpp
// Usage: fl2 --ref "a,b,c,d;..." --wl N --ulen N [--nmax 7] [--maxorbit N] [--show N] SEEDFILE...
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

// all cyclic words s (up to rotation and inversion) reachable from a in the frozen family of w by the moves of
// frozen_connect with |s| <= L (at most budget states); each is conjugate to a^{+-1} in G_w.
static vector<W> frozen_family(const W& w, const W& a, int L, size_t budget) {
  W ca = canon_cyc(a); W wi = inverse(w); int nw = (int)w.size();
  unordered_set<string> seen; vector<W> out = {ca}; seen.insert(w2s(ca));
  for (size_t q = 0; q < out.size(); q++) {
    W s = out[q]; int ns = (int)s.size();
    for (int e = 0; e < 2; e++) {
      const W& we = e ? wi : w;
      for (int i = 0; i < ns; i++) for (int j = 0; j < nw; j++) {
        W t; t.reserve(ns + nw);
        for (int k = 0; k < ns; k++) t.push_back(s[(i + k) % ns]);
        for (int k = 0; k < nw; k++) t.push_back(we[(j + k) % nw]);
        cyc_reduce(t);
        if (t.empty() || (int)t.size() > L) continue;
        W ct = canon_cyc(t);
        if (!seen.insert(w2s(ct)).second) continue;
        out.push_back(ct);
        if (out.size() >= budget) return out;
      }
    }
  }
  return out;
}

// ------------------------------------------------------------------ classes
struct TP { W t; M2 F; bool nt = false; int a = -1; W th, B; M2 M = {1, 0, 0, 1}; };   // nt: family-length-3 entry (see header)
struct Cls { W w; int wl; int ex, ey; vector<vector<int>> stabs; vector<TP> P; vector<int> K; vector<int> S; bool fl3only = false; // K: indices into HOMS killing w, S: sign of rho(w) (+-1 for SL(2,p), 0 for S_n)
  unordered_set<u64> pref; unordered_map<u64, vector<int>> full; vector<TP> PO; unordered_map<u64, vector<int>> fullO; unordered_set<u64> prefO2; unordered_map<u64, vector<int>> fullO2; };
static vector<Cls> CL; static map<W, int> CLID;
static vector<M2> REF;
static bool in_ref(const M2& m) { M2 a = pnorm(m); for (auto& e : REF) if (meq(pnorm(e), a)) return true; return false; }
static vector<M2> closure(vector<M2> gens, size_t limit) {
  vector<M2> el = {I2};
  for (size_t i = 0; i < el.size(); i++) for (auto& g : gens) {
    M2 p = mul(el[i], g); bool seen = false;
    for (auto& e : el) if (meq(e, p)) { seen = true; break; }
    if (!seen) { el.push_back(p); if (el.size() > limit) return el; }
  }
  return el;
}
// canonical representative of the coset D F (frames of a state are defined up to left multiplication by S^(U) >= D)
static M2 dcoset(const M2& F) { M2 best = pnorm(F); bool first = true;
  for (auto& g : REF) { M2 c = pnorm(mul(g, F)); if (first || make_tuple(c.a, c.b, c.c, c.d) < make_tuple(best.a, best.b, best.c, best.d)) { best = c; first = false; } }
  return best; }
static int get_class(const W& cw, int minlen, bool& created) {
  auto it = CLID.find(cw); created = false;
  if (it != CLID.end()) return it->second;
  int id = (int)CL.size(); CLID[cw] = id; Cls K; K.w = cw; K.wl = minlen; abel(cw, K.ex, K.ey);
  WCanon C2 = wcanon(cw, true);
  vector<vector<int>> st;
  for (auto& sg : C2.stabs) { vector<int> s2 = C2.seq; for (int g : sg) s2.push_back(g); for (int g : seq_inv(C2.seq)) s2.push_back(g);
    W chk = apply_seq(s2, cw); if (canon_cyc(chk) != cw) { fprintf(stderr, "stabiliser check failed\n"); exit(3); } st.push_back(s2); }
  K.stabs = st; CL.push_back(K); created = true; return id;
}
static inline u64 hstep(u64 h, uint32_t c) { h ^= c + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); h *= 0xff51afd7ed558ccdULL; return h ^ (h >> 29); }

int main(int argc, char** argv) {
  init_sps();
  int OPENL = 0; bool OPENONLY = false, OPEN2 = false;
  string refs, DUMPF, LISF; int FL3L = 0, FL3WL = -1; size_t FL3B = 2000; int WLMAX = 20, ULEN = 22, SHOW = 40, DECL = 0; size_t MAXORB = 2000000, DECB = 200000; vector<string> files;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--ref") refs = nx();
    else if (a == "--wl") WLMAX = stoi(nx());
    else if (a == "--ulen") ULEN = stoi(nx());
    else if (a == "--nmax") NMAXP = stoi(nx());
    else if (a == "--primes") { PRIMES.clear(); stringstream ps(nx()); string it; while (getline(ps, it, ',')) PRIMES.push_back(stoi(it)); }
    else if (a == "--maxorbit") MAXORB = stoull(nx());
    else if (a == "--show") SHOW = stoi(nx());
    else if (a == "--dumpclasses") DUMPF = nx();     // write the class words (input of round31_bridge2_lis.g)
    else if (a == "--lis") LISF = nx();              // per-class transitive permutation representations (output of round31_bridge2_lis.g)
    else if (a == "--decide") DECL = stoi(nx());      // exact positive decision: frozen search with |s| <= DECL
    else if (a == "--budget") DECB = stoull(nx());
    else if (a == "--fl3") FL3L = stoi(nx());            // family length 3: frozen-family BFS length bound (0 = off)
    else if (a == "--fl3wl") FL3WL = stoi(nx());         // max Whitehead length of the middle relator B
    else if (a == "--fl3budget") FL3B = stoull(nx());    // max states per frozen-family BFS
    else if (a == "--open") OPENL = stoi(nx());          // FL1-open: T(2,P) words up to this length (0 = off)
    else if (a == "--openonly") OPENONLY = true;          // stop after the FL1-open test
    else if (a == "--open2") OPEN2 = true;                // FL2-open in the join
    else files.push_back(a);
  }
  {
    vector<M2> g; string cur; stringstream ss(refs); string item;
    while (getline(ss, item, ';')) { int v[4]; if (sscanf(item.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]) != 4) { fprintf(stderr, "bad ref\n"); return 1; } g.push_back({v[0], v[1], v[2], v[3]}); }
    g.push_back({-1, 0, 0, -1});
    REF = closure(g, 100);
    if (REF.size() > 24) { fprintf(stderr, "reference group not finite\n"); return 1; }
  }
  printf("# round31_bridge2_fl2 wl<=%d ulen<=%d nmax=%d |ref|=%zu files:", WLMAX, ULEN, NMAXP, REF.size());
  for (auto& f : files) printf(" %s", f.c_str()); printf("\n");
  // 1. seeds -> classes
  size_t nseed = 0, ntorusp = 0, nbig = 0;
  for (auto& fn : files) {
    ifstream in(fn); string line;
    while (getline(in, line)) {
      if (line.empty() || line[0] == '#') continue;
      stringstream ls(line); string pr, fr; ls >> pr >> fr;
      size_t cm = pr.find(','); W r = s2w(pr.substr(0, cm)), s = s2w(pr.substr(cm + 1));
      int v[4]; sscanf(fr.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]);
      M2 F = {v[0], v[1], v[2], v[3]};
      nseed++;
      cyc_reduce(s); cyc_reduce(r);
      if (is_torus(s)) { ntorusp++; continue; }
      WCanon C = wcanon(s, false);
      if (!C.ok) continue;
      if (C.minlen > WLMAX) { nbig++; continue; }
      W that = apply_seq(C.seq, r);
      M2 Fh = mul(F, minv(seq_mat(C.seq)));
      // check: C.seq maps s to (a rotation / inverse of) C.w
      { W chk = apply_seq(C.seq, s); if (canon_cyc(chk) != C.w) { fprintf(stderr, "normalisation check failed\n"); return 3; } }
      auto it = CLID.find(C.w);
      int id;
      if (it == CLID.end()) {
        id = (int)CL.size(); CLID[C.w] = id; Cls K; K.w = C.w; K.wl = C.minlen; abel(C.w, K.ex, K.ey);
        WCanon C2 = wcanon(C.w, true); K.stabs = C2.stabs;
        // stabiliser elements are given relative to C2's own normalisation of C.w; C.w is canonical, so
        // C2.seq maps C.w to a rotation/inverse of itself; conjugate: sigma' = seq^-1 o sigma o seq
        vector<vector<int>> st;
        for (auto& sg : K.stabs) { vector<int> s2 = C2.seq; for (int g : sg) s2.push_back(g); for (int g : seq_inv(C2.seq)) s2.push_back(g);
          W chk = apply_seq(s2, C.w); if (canon_cyc(chk) != C.w) { fprintf(stderr, "stabiliser check failed\n"); return 3; } st.push_back(s2); }
        K.stabs = st;
        CL.push_back(K);
      } else id = it->second;
      CL[id].P.push_back({canon_cyc(that), pnorm(Fh)});
    }
  }
  // close P_c under Stab(W_c); dedupe
  size_t totP = 0, nstabcls = 0;
  for (auto& K : CL) {
    set<pair<W, string>> seen; vector<TP> P;
    for (auto& tp : K.P) if (seen.insert({tp.t, mstr(dcoset(tp.F))}).second) P.push_back(tp);
    if (!K.stabs.empty()) nstabcls++;
    for (size_t q = 0; q < P.size() && P.size() < 4096; q++) for (auto& sg : K.stabs) {
      W t2 = canon_cyc(apply_seq(sg, P[q].t)); if (t2.size() > 400) continue;
      M2 F2 = pnorm(mul(P[q].F, minv(seq_mat(sg))));
      if (seen.insert({t2, mstr(dcoset(F2))}).second) P.push_back({t2, F2});
    }
    K.P = P; totP += P.size();
  }
  size_t nseedcls = CL.size();
  if (FL3L > 0) {
    if (FL3WL < 0) FL3WL = WLMAX;
    size_t nst = 0, nB = 0, nnew = 0, nbfs = 0, nfull = 0;
    for (size_t a = 0; a < nseedcls; a++) {
      vector<TP> Pa = CL[a].P; W Wa = CL[a].w;
      set<W> done;
      for (auto& tp : Pa) {
        if (tp.nt || !done.insert(tp.t).second) continue;
        vector<W> fam = frozen_family(Wa, tp.t, FL3L, FL3B); nbfs++; nst += fam.size(); if (fam.size() >= FL3B) nfull++;
        for (size_t q = 1; q < fam.size(); q++) {
          const W& B = fam[q];
          if (is_torus(B)) continue;
          WCanon C = wcanon(B, false); if (!C.ok || C.minlen > FL3WL) continue;
          { W chk = apply_seq(C.seq, B); if (canon_cyc(chk) != C.w) { fprintf(stderr, "fl3 normalisation check failed\n"); return 3; } }
          bool created; int id = get_class(C.w, C.minlen, created);
          if (created) { CL[id].fl3only = true; nnew++; }
          TP e; e.t = canon_cyc(apply_seq(C.seq, Wa)); e.F = pnorm(mul(tp.F, minv(seq_mat(C.seq)))); e.nt = true; e.a = (int)a; e.th = tp.t; e.B = B;
          CL[id].P.push_back(e); nB++;
        }
      }
    }
    size_t nP3 = 0;
    for (auto& K : CL) {
      vector<TP> P0, P1; for (auto& tp : K.P) (tp.nt ? P1 : P0).push_back(tp);
      if (P1.empty()) continue;
      set<pair<W, string>> seen; vector<TP> P;
      for (auto& tp : P1) if (seen.insert({tp.t, mstr(dcoset(tp.F))}).second) P.push_back(tp);
      for (size_t q = 0; q < P.size() && P.size() < 4096; q++) for (auto& sg : K.stabs) {
        W t2 = canon_cyc(apply_seq(sg, P[q].t)); if (t2.size() > 400) continue;
        M2 F2 = pnorm(mul(P[q].F, minv(seq_mat(sg))));
        if (seen.insert({t2, mstr(dcoset(F2))}).second) { TP e = P[q]; e.t = t2; e.F = F2; P.push_back(e); }
      }
      nP3 += P.size();
      P0.insert(P0.end(), P.begin(), P.end()); K.P = P0;
    }
    printf("# FL3: %zu frozen-family searches (|s| <= %d, budget %zu; %zu hit the budget), %zu states, %zu non-torus middle relators B with WL <= %d; "
           "%zu new classes (total %zu); %zu FL3 entries after dedupe/stabiliser closure\n", nbfs, FL3L, FL3B, nfull, nst, nB, FL3WL, nnew, CL.size(), nP3);
    { map<int, int> bywl; for (auto& K : CL) if (K.fl3only) bywl[K.wl]++; printf("# FL3-only classes by WL:"); for (auto& kv : bywl) printf(" %d:%d", kv.first, kv.second); printf("\n"); }
  }
  printf("# seeds %zu, torus partners (junctions) skipped %zu, partners with WL > %d skipped %zu; classes %zu (with nontrivial stabiliser %zu), torus partners (closed) %zu\n",
         nseed, ntorusp, WLMAX, nbig, CL.size(), nstabcls, totP);
  { map<int, int> bywl; for (auto& K : CL) bywl[K.wl]++; printf("# classes by WL:"); for (auto& kv : bywl) printf(" %d:%d", kv.first, kv.second); printf("\n"); }
  if (!DUMPF.empty()) { FILE* f = fopen(DUMPF.c_str(), "w"); for (auto& K : CL) fprintf(f, "%s\n", w2s(K.w).c_str()); fclose(f); printf("# wrote %zu class words to %s\n", CL.size(), DUMPF.c_str()); return 0; }
  // 2. homomorphisms
  gen_homs();
  map<string, vector<int>> LISK;   // class word -> indices into HOMS of its low-index representations
  if (!LISF.empty()) {
    ifstream in(LISF); string line; size_t nl = 0;
    while (getline(in, line)) {
      if (line.empty() || line[0] == '#') continue;
      stringstream ls(line); string wd; int n; ls >> wd >> n;
      if (n < 3 || n > 16) continue;
      Hom h; h.kind = 0; h.n = n;
      for (int i = 0; i < n; i++) { int v; ls >> v; h.X.p[i] = (u8)v; }
      for (int i = 0; i < n; i++) { int v; ls >> v; h.Y.p[i] = (u8)v; }
      bool comm = true; for (int i = 0; i < n && comm; i++) if (h.X.p[h.Y.p[i]] != h.Y.p[h.X.p[i]]) comm = false;
      if (comm) continue;
      perm_inv(h.X, h.Xi, n); perm_inv(h.Y, h.Yi, n);
      Elt o; evalw(h, s2w(wd), o); if (!is_triv_elt(h, o)) { fprintf(stderr, "LIS representation does not kill %s\n", wd.c_str()); return 3; }
      LISK[wd].push_back((int)HOMS.size()); HOMS.push_back(h); nl++;
    }
    printf("# read %zu non-abelian low-index representations for %zu classes from %s\n", nl, LISK.size(), LISF.c_str());
  }
  printf("# non-abelian homomorphism classes: S_n transitive (n = 3..%d) and irreducible SL(2,p) (p in {", NMAXP); for (int q : PRIMES) printf(" %d", q); printf(" }): %zu\n", HOMS.size());
  // FL1-open: all T(2,P) cyclic words of length <= OPENL with their local hidden reflections
  struct TWd { W w; M2 M; int P; };
  vector<TWd> TW;
  if (OPENL > 0) {
    size_t nchk = 0, nbad = 0;
    for (int P = 3; P + 2 <= OPENL; P += 2) {
      W st; for (int i = 0; i < P; i++) st.push_back(0); st.push_back(2); st.push_back(2);
      M2 B0 = {1, -P, 0, -1};
      vector<W> q = {st}; vector<M2> qm = {I2}; unordered_set<string> seen = {w2s(canon_cyc(st))};
      for (size_t i = 0; i < q.size(); i++) for (int g = 0; g < 7; g++) {
        W o = gen_cyc(g, q[i]); if ((int)o.size() > OPENL || o.empty()) continue;
        if (!seen.insert(w2s(canon_cyc(o))).second) continue;
        q.push_back(o); qm.push_back(mul(gmat(g), qm[i]));
      }
      for (size_t i = 0; i < q.size(); i++) {
        M2 M = mul(mul(qm[i], B0), minv(qm[i]));
        if (nchk < 400) {   // cross-check with the Whitehead normaliser: mu(phi)^-1 B0 mu(phi), phi(t) ~ x^P y^2
          nchk++; WCanon C = wcanon(q[i], false); M2 T = seq_mat(C.seq); M2 M2c = mul(mul(minv(T), B0), T);
          if (!meq(pnorm(M2c), pnorm(M))) { nbad++; if (nbad <= 3) fprintf(stderr, "reflection cross-check mismatch for %s\n", w2s(q[i]).c_str()); }
        }
        TW.push_back({canon_cyc(q[i]), M, P});
      }
    }
    printf("# FL1-open: %zu T(2,P) cyclic words of length <= %d; reflection cross-check on %zu words: %zu mismatches\n", TW.size(), OPENL, nchk, nbad);
    if (nbad) return 3;
    for (auto& K : CL) for (auto& tw : TW) { int ex, ey; abel(tw.w, ex, ey); long long dt = (long long)ex * K.ey - (long long)ey * K.ex;
      if (dt == 1 || dt == -1) { TP e; e.t = tw.w; e.M = tw.M; K.PO.push_back(e); } }
  }
  size_t totK = 0, nflip = 0; const int NH0 = (int)HOMS.size();
  for (auto& K : CL) {
    for (int j = 0; j < NH0; j++) { if (HOMS[j].kind == 0 && HOMS[j].n > NMAXP) continue; Elt o; evalw(HOMS[j], K.w, o);
      if (!is_triv_elt(HOMS[j], o)) continue;
      if (HOMS[j].kind == 0 || o.M.a == 1) { K.K.push_back(j); K.S.push_back(HOMS[j].kind == 0 ? 0 : 1); continue; }
      // rho(W) = -I: Lemma 1.1 normalisation (flip the sign of a generator with odd exponent sum in W)
      int p = HOMS[j].n; Hom h = HOMS[j];
      auto neg = [&](Mat& A) { A.a = (p - A.a) % p; A.b = (p - A.b) % p; A.c = (p - A.c) % p; A.d = (p - A.d) % p; };
      if ((K.ex % 2 + 2) % 2 == 1) neg(h.MX); else if ((K.ey % 2 + 2) % 2 == 1) neg(h.MY); else { K.K.push_back(j); K.S.push_back(-1); continue; }
      h.MXi = minvp(h.MX, p); h.MYi = minvp(h.MY, p);
      Elt o2; evalw(h, K.w, o2);
      if (!(is_triv_elt(h, o2) && o2.M.a == 1)) { fprintf(stderr, "Lemma 1.1 flip failed\n"); return 3; }
      K.K.push_back((int)HOMS.size()); K.S.push_back(1); HOMS.push_back(h); nflip++;
    }
    { auto it = LISK.find(w2s(K.w)); if (it != LISK.end()) for (int j : it->second) { K.K.push_back(j); K.S.push_back(0); } }
    totK += K.K.size();
    for (int i = 0; i < (int)K.P.size(); i++) {
      u64 h = 1469598103934665603ULL;
      for (size_t jx = 0; jx < K.K.size(); jx++) { int j = K.K[jx]; Elt o; evalw(HOMS[j], K.P[i].t, o); h = hstep(h, cls(HOMS[j], o, K.S[jx])); K.pref.insert(h); }
      K.full[h].push_back(i);
    }
    for (int i = 0; i < (int)K.PO.size(); i++) {
      u64 h = 1469598103934665603ULL; bool ok = true;
      for (size_t jx = 0; jx < K.K.size(); jx++) { int j = K.K[jx]; Elt o; evalw(HOMS[j], K.PO[i].t, o); h = hstep(h, cls(HOMS[j], o, K.S[jx])); if (!K.pref.count(h)) { ok = false; break; } }
      if (ok) K.fullO[h].push_back(i);
      if (OPEN2) { u64 g = 1469598103934665603ULL;
        for (size_t jx = 0; jx < K.K.size(); jx++) { int j = K.K[jx]; Elt o; evalw(HOMS[j], K.PO[i].t, o); g = hstep(g, cls(HOMS[j], o, K.S[jx])); K.prefO2.insert(g); }
        K.fullO2[g].push_back(i); }
    }
  }
  printf("# homomorphisms killing the class representative: total %zu (average %.1f per class); SL(2,p) pairs with rho(W) = -I normalised to +I (Lemma 1.1): %zu\n", totK, CL.empty() ? 0.0 : (double)totK / CL.size(), nflip);
  { map<int, int> byk; for (auto& K : CL) byk[min((int)K.K.size(), 50)]++; printf("# classes by number of non-abelian homomorphisms killing W (50 = 50 or more):"); for (auto& kv : byk) printf(" %d:%d", kv.first, kv.second); printf("\n"); }
  if (OPENL > 0) {
    size_t npo = 0, npass = 0, nin = 0, nout = 0, nver1 = 0, nund1 = 0; map<string, size_t> byR; set<string> halves;
    for (int d = 0; d < (int)CL.size(); d++) {
      Cls& K = CL[d]; npo += K.PO.size();
      for (auto& kv : K.fullO) {
        auto f = K.full.find(kv.first); if (f == K.full.end()) continue;
        for (int io : kv.second) for (int ia : f->second) {
          const TP& A = K.P[ia]; const TP& O = K.PO[io]; npass++;
          M2 R = pnorm(mul(mul(A.F, O.M), minv(A.F)));
          if (in_ref(R)) { nin++; continue; }
          nout++; byR[mstr(R)]++;
          string res = "";
          if (DECL > 0) { int r1 = frozen_connect(K.w, A.t, O.t, DECL, DECB, nullptr);
            if (r1 >= 0) { nver1++; vector<W> p1; frozen_connect(K.w, A.t, O.t, DECL, DECB, &p1); res = " VERIFIED moves " + to_string(r1) + " PATH"; for (auto& x : p1) res += " " + w2s(x); }
            else { nund1++; res = " undecided"; } }
          halves.insert(w2s(K.w) + " " + w2s(O.t) + " " + w2s(canon_cyc(A.t)));
          printf("OPEN1 d %d Wd %s t1 %s F1 %s tp %s R %s%s%s\n", d, w2s(K.w).c_str(), w2s(A.t).c_str(), mstr(A.F).c_str(), w2s(O.t).c_str(), mstr(R).c_str(), A.nt ? " (FL3 entry)" : "", res.c_str());
        }
      }
    }
    printf("# FL1-open: (class, T(2,P) word) pairs with det +-1: %zu; (seed, word) pairs passing C1': %zu; R in D: %zu; R OUTSIDE D (OPEN1 candidates): %zu, distinct halves %zu", npo, npass, nin, nout, halves.size());
    if (DECL > 0) printf("; frozen search |s| <= %d: VERIFIED %zu, undecided %zu", DECL, nver1, nund1);
    printf("\n");
    for (auto& kv : byR) printf("# OPEN1 candidates with R = %s : %zu\n", kv.first.c_str(), kv.second);
    for (auto& hl : halves) printf("OPEN1HALF %s\n", hl.c_str());
    fflush(stdout);
    if (OPENONLY) return 0;
  }
  // abelianisation index of the classes
  map<pair<int, int>, vector<int>> byab; for (int d = 0; d < (int)CL.size(); d++) byab[{CL[d].ex, CL[d].ey}].push_back(d);
  // 3. orbits and the join
  u64 norb = 0, nuni = 0, nc1 = 0, nc2 = 0, ncons = 0, ncand = 0, nshow = 0; size_t trunc = 0;
  u64 nver = 0, nh1 = 0, nh2 = 0, nund = 0, nop2 = 0, nop2in = 0, nop2out = 0, nshow2 = 0; map<string, u64> op2byR;
  map<string, u64> candbyh, verbyh;
  set<string> conspairs;
  map<string, int> cache1, cache2;   // frozen-search results (moves, or -1)
  auto t0 = chrono::steady_clock::now();
  W GI[7][2]; for (int g = 0; g < 7; g++) { GI[g][0] = gen_subst(ginv(g), s2w("x")); GI[g][1] = gen_subst(ginv(g), s2w("y")); }
  for (int c = 0; c < (int)CL.size(); c++) {
    Cls& Kc = CL[c];
    { bool hasT = false; for (auto& tp : Kc.P) if (!tp.nt) { hasT = true; break; } if (!hasT && !(OPEN2 && !Kc.PO.empty())) continue; }
    int nk = (int)Kc.K.size();
    vector<W> QU; vector<M2> QA; vector<int> QP, QG; vector<Hom> QH;   // node data; QH has nk entries per node
    unordered_set<string> seen;
    QU.push_back(Kc.w); QA.push_back(I2); QP.push_back(-1); QG.push_back(-1);
    for (int j : Kc.K) QH.push_back(HOMS[j]);
    seen.insert(w2s(canon_cyc(Kc.w)));
    for (size_t q = 0; q < QU.size(); q++) {
      if (QU.size() >= MAXORB) { trunc++; break; }
      for (int g = 0; g < 7; g++) {
        W u2 = gen_cyc(g, QU[q]);
        if ((int)u2.size() > ULEN) continue;
        string k = w2s(canon_cyc(u2));
        if (!seen.insert(k).second) continue;
        QU.push_back(u2); QA.push_back(mul(gmat(g), QA[q])); QP.push_back((int)q); QG.push_back(g);
        for (int jj = 0; jj < nk; jj++) {
          QH.push_back(transport_w(QH[q * nk + jj], GI[g][0], GI[g][1]));
        }
      }
    }
    norb += QU.size();
    for (size_t qi = 0; qi < QU.size(); qi++) {
      const W& u = QU[qi];
      int ux, uy; abel(u, ux, uy);
      vector<Hom> H; bool Hdone = false;
      for (auto& kv : byab) {
        long long dt = (long long)ux * kv.first.second - (long long)uy * kv.first.first;
        if (dt != 1 && dt != -1) continue;
        for (int d : kv.second) {
          Cls& Kd = CL[d];
          nuni++;
          // (C1') u vs t1 on homs killing W_d
          u64 h = 1469598103934665603ULL; bool ok = true;
          for (size_t jx = 0; jx < Kd.K.size(); jx++) { int j = Kd.K[jx]; Elt pm; evalw(HOMS[j], u, pm); h = hstep(h, cls(HOMS[j], pm, Kd.S[jx])); if (!Kd.pref.count(h)) { ok = false; break; } }
          if (!ok) continue;
          auto f1 = Kd.full.find(h); if (f1 == Kd.full.end()) continue;
          nc1++;
          // (C2') (rho o alpha^-1)(W_d) vs rho(t2) on homs killing W_c
          if (!Hdone) { for (int jj = 0; jj < nk; jj++) H.push_back(QH[qi * nk + jj]); Hdone = true; }
          u64 h2 = 1469598103934665603ULL; bool ok2 = true, okO = OPEN2;
          for (int jj = 0; jj < nk; jj++) { Elt pm; evalw(H[jj], Kd.w, pm); h2 = hstep(h2, cls(H[jj], pm, Kc.S[jj]));
            if (ok2 && !Kc.pref.count(h2)) ok2 = false; if (okO && !Kc.prefO2.count(h2)) okO = false; if (!ok2 && !okO) break; }
          if (okO) {
            auto fo = Kc.fullO2.find(h2);
            if (fo != Kc.fullO2.end()) {
              vector<int> seqo; for (int q = (int)qi; QP[q] >= 0; q = QP[q]) seqo.push_back(QG[q]);
              reverse(seqo.begin(), seqo.end());
              for (int i1 : f1->second) for (int io : fo->second) {
                const TP& A = Kd.P[i1]; const TP& O = Kc.PO[io]; nop2++;
                M2 Fm = mul(A.F, QA[qi]); M2 R = pnorm(mul(mul(Fm, O.M), minv(Fm)));
                if (in_ref(R)) { nop2in++; continue; }
                nop2out++; op2byR[mstr(R)]++;
                if ((int)nshow2 < SHOW) { nshow2++;
                  printf("CAND c %d d %d Kc %zu Kd %zu Wd %s u %s t1 %s F1 %s Wc %s t2 %s F2 OPEN muA %s h %s alpha", c, d, Kc.K.size(), Kd.K.size(), w2s(Kd.w).c_str(), w2s(u).c_str(), w2s(A.t).c_str(), mstr(A.F).c_str(),
                         w2s(Kc.w).c_str(), w2s(O.t).c_str(), mstr(QA[qi]).c_str(), mstr(R).c_str());
                  for (int g : seqo) printf(" %d", g);
                  if (A.nt) printf(" FL3 Wa %s th %s B %s", w2s(CL[A.a].w).c_str(), w2s(A.th).c_str(), w2s(A.B).c_str());
                  printf(" OPEN2\n"); }
              }
            }
          }
          if (!ok2) continue;
          auto f2 = Kc.full.find(h2); if (f2 == Kc.full.end()) continue;
          nc2++;
          vector<int> seq; for (int q = (int)qi; QP[q] >= 0; q = QP[q]) seq.push_back(QG[q]);
          reverse(seq.begin(), seq.end());
          for (int i1 : f1->second) for (int i2 : f2->second) {
            const TP& A = Kd.P[i1]; const TP& B = Kc.P[i2];
            if (B.nt) continue;
            M2 hm = pnorm(mul(mul(A.F, QA[qi]), minv(B.F)));
            if (in_ref(hm)) { ncons++; conspairs.insert(to_string(c) + "/" + to_string(d)); continue; }
            ncand++; candbyh[mstr(hm) + (A.nt ? " (FL3)" : "")]++;
            string res = "";
            if (DECL > 0) {
              // half 1: W_d frozen, t1 <-> u ; half 2: u frozen, W_d <-> alpha(t2)
              string k1 = w2s(Kd.w) + "|" + w2s(canon_cyc(A.t)) + "|" + w2s(canon_cyc(u));
              auto it1 = cache1.find(k1); int r1;
              if (it1 == cache1.end()) { r1 = frozen_connect(Kd.w, A.t, u, DECL, DECB, nullptr); cache1[k1] = r1; } else r1 = it1->second;
              W at2 = apply_seq(seq, B.t);
              string k2 = w2s(canon_cyc(u)) + "|" + w2s(Kd.w) + "|" + w2s(canon_cyc(at2));
              auto it2 = cache2.find(k2); int r2;
              if (it2 == cache2.end()) { r2 = frozen_connect(u, Kd.w, at2, DECL, DECB, nullptr); cache2[k2] = r2; } else r2 = it2->second;
              if (r1 >= 0) nh1++;
              if (r2 >= 0) nh2++;
              if (r1 >= 0 && r2 >= 0) {
                nver++; verbyh[mstr(hm)]++; res = " VERIFIED moves " + to_string(r1) + "+" + to_string(r2);
                vector<W> p1, p2; frozen_connect(Kd.w, A.t, u, DECL, DECB, &p1); frozen_connect(u, Kd.w, at2, DECL, DECB, &p2);
                res += " PATH1"; for (auto& x : p1) res += " " + w2s(x);
                res += " PATH2"; for (auto& x : p2) res += " " + w2s(x);
                res += " AT2 " + w2s(at2);
                if (A.nt) { vector<W> p0; int r0 = frozen_connect(CL[A.a].w, A.th, A.B, max(DECL, FL3L), max(DECB, FL3B * 4), &p0);
                  res += " PATH0"; if (r0 < 0) res += " NOTFOUND"; for (auto& x : p0) res += " " + w2s(x); }
              }
              else { nund++; res = " undecided half1 " + to_string(r1) + " half2 " + to_string(r2); }
            }
            if ((int)nshow < SHOW || res.rfind(" VERIFIED", 0) == 0) {
              nshow++;
              printf("CAND c %d d %d Kc %zu Kd %zu Wd %s u %s t1 %s F1 %s Wc %s t2 %s F2 %s muA %s h %s alpha", c, d, Kc.K.size(), Kd.K.size(), w2s(Kd.w).c_str(), w2s(u).c_str(), w2s(A.t).c_str(), mstr(A.F).c_str(),
                     w2s(Kc.w).c_str(), w2s(B.t).c_str(), mstr(B.F).c_str(), mstr(QA[qi]).c_str(), mstr(hm).c_str());
              for (int g : seq) printf(" %d", g);
              if (A.nt) printf(" FL3 Wa %s th %s B %s", w2s(CL[A.a].w).c_str(), w2s(A.th).c_str(), w2s(A.B).c_str());
              printf("%s\n", res.c_str());
            }
          }
        }
      }
    }
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("# orbit elements %llu (classes truncated at --maxorbit: %zu); unimodular (u, W_d) pairs %llu; pass C1' %llu; pass C1'+C2' %llu; chains with h in D %llu (class pairs %zu); CANDIDATES (h outside D) %llu; time %.1fs\n",
         (unsigned long long)norb, trunc, (unsigned long long)nuni, (unsigned long long)nc1, (unsigned long long)nc2, (unsigned long long)ncons, conspairs.size(), (unsigned long long)ncand, el);
  for (auto& kv : candbyh) printf("# candidates with h = %s : %llu\n", kv.first.c_str(), (unsigned long long)kv.second);
  if (OPEN2) { printf("# FL2-open: chains passing C1' and C2' with an open end (T(2,P) word, |t2| <= %d): %llu; R in D: %llu; R OUTSIDE D (OPEN2 candidates): %llu (printed: %llu)\n", OPENL, (unsigned long long)nop2, (unsigned long long)nop2in, (unsigned long long)nop2out, (unsigned long long)nshow2);
    size_t k = 0; for (auto& kv : op2byR) { if (k++ < 40) printf("# OPEN2 candidates with R = %s : %llu\n", kv.first.c_str(), (unsigned long long)kv.second); } }
  if (DECL > 0) {
    printf("# decision (frozen search, |s| <= %d, budget %zu per side): half1 connected %llu, half2 connected %llu, VERIFIED chains %llu, undecided %llu\n",
           DECL, DECB, (unsigned long long)nh1, (unsigned long long)nh2, (unsigned long long)nver, (unsigned long long)nund);
    for (auto& kv : verbyh) printf("# VERIFIED chains with h = %s : %llu\n", kv.first.c_str(), (unsigned long long)kv.second);
  }
  return 0;
}
