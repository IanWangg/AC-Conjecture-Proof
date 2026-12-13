// round33_bridge4_open.cpp -- Round 33, track bridge4.  New driver; the word utilities, Whitehead maps, signed
// permutations, the single-word canonical form (wcanon), the torus test and the frozen-family searches are copied
// verbatim from experiments/round32_bridge3_fl2.cpp (Round 32, track bridge3), so conventions are identical.
//
// OPEN-END FROZEN CLOSURE (exact; no quotient filters, no candidates).
//
// Why.  The family-length-2/3 test of round32_bridge3_fl2.cpp only joins two TELEPORT STATES OF THE SEED FAMILIES.
// E72's certified escape (Round 30) is a half-bridge  T(2,3) -> o11 -> o9 -> o14 -> (t19, o14)  whose end state lies
// in a T(2,3) family with a different key from every seed family (Round 32 mech2 Section 1.3), followed by the hidden
// reflection of t19.  Such a chain is invisible to the seed-to-seed test at every cap.  By Round 28 Theorem 1.1, for
// U18a, V20a, V20b, V20c, V22 (and F3) S^(U) is infinite iff some T(2,n) relator t in a state of the class has its
// hidden reflection, in U's frame, outside D.  This program tests exactly that along explicit frozen paths.
//
// Hidden reflection.  If phi(t) ~ (x^P y^2)^{+-1} (P odd) then beta: x -> x, y -> x^-P y^-1 maps x^P y^2 to a
// conjugate of its inverse and induces the identity on <x,y | x^P y^2> (there x^-P = y^2), so for every partner s the
// state (t, s) is AC-equivalent (frozen move, R26 Lemma 1.2) to its image under beta_t = phi^-1 beta phi.  If F is a
// frame of (t, s) (gamma(t, s) ~AC U, mu(gamma) = F), then F mu(beta_t) is another one, hence
//     R_U(t) = F mu(phi)^-1 B0 mu(phi) F^-1  lies in S^(U),   B0 = mu(beta) = [[1,-P],[0,-1]].
// For a teleport seed (frame Phi mu(phi)) this is Phi B0 Phi^-1, the family's own reflection (checked: must lie in D).
//
// Closure.  Nodes are states (W, s) with W the canonical representative of a non-torus Aut-class (frozen) and s a
// cyclic word, with a frame F.  Start: every teleport seed (r, s) with s non-torus of Whitehead length <= --wl,
// normalised to (W_s, beta(r)), frame F mu(beta)^-1.  Processing a node = breadth-first search of the frozen family
// Fam(W, [s]) (moves s -> cyc(rot(s) rot(W^{+-1})), |s'| <= --L, at most --budget states); every state (W, s') found
// has the same frame F (AC moves).  For every s':
//   * s' torus of type T(2,P): R_U(s') is computed; R_U outside D is an ESCAPE (exact, by the explicit chain);
//   * every state is recorded with its D-coset of frames, after canonicalising s' under Stab(W) (frame adjusted);
//     reaching a recorded state with a different D-coset is a FRAME COINCIDENCE, g = F' F^-1 in S^(U) outside D,
//     also an exact escape (this contains every seed-to-seed bridge whose frozen paths stay below --L, since the
//     seed states themselves are recorded first);
//   * s' non-torus with WL(s') <= --bwl and depth < --depth: new node (W_{s'}, delta(W)), frame F mu(delta)^-1,
//     delta(s') = W_{s'} canonical (family length + 1).
// What is exhausted by a run (wl, bwl, L, budget, depth): every chain of at most `depth` frozen non-torus families
// starting at a seed state with first frozen relator of WL <= wl, later frozen relators of WL <= bwl, each frozen run
// staying inside the length-L ball of the BFS (in the frame where its frozen relator is canonical), provided no
// search hit the budget (reported).  Nothing found proves nothing beyond these bounds.
//
// Modes:  open --ref "a,b,c,d;..." --wl N --bwl N --L N --budget N --depth K SEEDFILE...
//         open --pairs  < lines "k r0 r1"   (analysis of certificate states: classes, WL, lengths in the frozen frame)
//
// Build: g++ -O2 -march=native -std=c++17 -o open round33_bridge4_open.cpp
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


// apply a generator sequence with a length cap on the intermediate (freely reduced) words; empty result = too long
static W apply_seq_cap(const vector<int>& seq, const W& s, size_t cap) { W o = s; for (int g : seq) { o = gen_subst(g, o); if (o.size() > cap) return W(); } cyc_reduce(o); return o; }
static int MCAP = 120;   // max length of the image of the old frozen relator in the new frame (states beyond are skipped)
// ------------------------------------------------------------------ reference group, frames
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
static M2 dcoset(const M2& F) { M2 best = pnorm(F); bool first = true;
  for (auto& g : REF) { M2 c = pnorm(mul(g, F)); if (first || make_tuple(c.a, c.b, c.c, c.d) < make_tuple(best.a, best.b, best.c, best.d)) { best = c; first = false; } }
  return best; }

// ------------------------------------------------------------------ classes with stabilisers
struct Cls { W w; int wl; vector<vector<int>> stabs; };
static vector<Cls> CL; static map<W, int> CLID;
static int get_class(const W& cw, int minlen) {
  auto it = CLID.find(cw);
  if (it != CLID.end()) return it->second;
  int id = (int)CL.size(); CLID[cw] = id; Cls K; K.w = cw; K.wl = minlen;
  WCanon C2 = wcanon(cw, true);
  for (auto& sg : C2.stabs) { vector<int> s2 = C2.seq; for (int g : sg) s2.push_back(g); for (int g : seq_inv(C2.seq)) s2.push_back(g);
    W chk = apply_seq(s2, cw); if (canon_cyc(chk) != cw) { fprintf(stderr, "stabiliser check failed\n"); exit(3); } K.stabs.push_back(s2); }
  CL.push_back(K); return id;
}
// canonical form of s under the group generated by Stab(W) (orbit BFS, capped): returns the least cyclic word and
// the matrix mu(tau) of the automorphism tau with tau(s) = that word (so the frame becomes F mu(tau)^-1).
static int STABCAP = 64, STABLEN = 80;
static pair<W, M2> stab_canon(const Cls& K, const W& s) {
  W c0 = canon_cyc(s);
  if (K.stabs.empty()) return {c0, I2};
  vector<pair<W, M2>> orb = {{c0, I2}}; set<W> seen = {c0};
  for (size_t q = 0; q < orb.size() && (int)orb.size() < STABCAP; q++) for (auto& sg : K.stabs) {
    W t = orb[q].first; bool big = false;
    for (int g : sg) { t = gen_subst(g, t); if ((int)t.size() > 4 * STABLEN) { big = true; break; } }
    if (big) continue;
    cyc_reduce(t); t = canon_cyc(t); if ((int)t.size() > STABLEN) continue;
    if (seen.insert(t).second) orb.push_back({t, mul(seq_mat(sg), orb[q].second)});
  }
  size_t b = 0; for (size_t i = 1; i < orb.size(); i++) if (orb[i].first.size() < orb[b].first.size() || (orb[i].first.size() == orb[b].first.size() && orb[i].first < orb[b].first)) b = i;
  return orb[b];
}

// ------------------------------------------------------------------ torus type and hidden reflection
struct TorusInfo { bool torus = false; int P = 0, Q = 0; M2 mu = I2; };
static TorusInfo torus_info(const W& t) {
  TorusInfo R; WCanon C = wcanon(t, false); if (!C.ok) return R;
  const W& w = C.w; int n = (int)w.size();
  int nsyl = 0; for (int i = 0; i < n; i++) if ((w[i] >> 1) != (w[(i + n - 1) % n] >> 1)) nsyl++;
  if (nsyl != 2) return R;
  int ex, ey; abel(w, ex, ey);
  if (!(abs(ex) >= 2 && abs(ey) >= 2 && abs(ex) + abs(ey) == n)) return R;
  // canonical form is x^P y^Q with P >= Q (least cyclic word); check
  W st; for (int i = 0; i < abs(ex); i++) st.push_back(0); for (int i = 0; i < abs(ey); i++) st.push_back(2);
  if (canon_cyc(st) != w || ex < ey) { fprintf(stderr, "torus canonical form unexpected: %s\n", w2s(w).c_str()); exit(3); }
  { W chk = apply_seq(C.seq, t); if (canon_cyc(chk) != w) { fprintf(stderr, "torus normalisation check failed\n"); exit(3); } }
  R.torus = true; R.P = ex; R.Q = ey; R.mu = seq_mat(C.seq); return R;
}
// R_U(t) for a T(2,P) relator t in a state with frame F
static M2 refl_U(const TorusInfo& T, const M2& F) {
  M2 B0 = {1, -T.P, 0, -1};
  M2 loc = mul(mul(minv(T.mu), B0), T.mu);
  return mul(mul(F, loc), minv(F));
}

// ------------------------------------------------------------------ main
struct Node { int cls; W s; M2 F; int parent; int depth; W via; };   // via: the word of the parent's family that became W
int main(int argc, char** argv) {
  init_sps();
  string refs; int WLMAX = 16, BWL = -1, L = 24, DEPTH = 3; size_t BUDGET = 5000, MAXNODES = 200000; bool pairs = false; int SHOW = 50;
  int DUMPN = 0, DUMPK = 1; size_t ndumpseen = 0, ndump = 0;
  vector<string> files;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--ref") refs = nx();
    else if (a == "--wl") WLMAX = stoi(nx());
    else if (a == "--bwl") BWL = stoi(nx());
    else if (a == "--L") L = stoi(nx());
    else if (a == "--budget") BUDGET = stoull(nx());
    else if (a == "--depth") DEPTH = stoi(nx());
    else if (a == "--maxnodes") MAXNODES = stoull(nx());
    else if (a == "--show") SHOW = stoi(nx());
    else if (a == "--dumpends") DUMPN = stoi(nx());      // print every DUMPK-th T(2,P) end state with R in D (independent re-check)
    else if (a == "--dumpevery") DUMPK = stoi(nx());
    else if (a == "--pairs") pairs = true;
    else if (a == "--mcap") MCAP = stoi(nx());
    else files.push_back(a);
  }
  if (BWL < 0) BWL = WLMAX;
  if (pairs) {
    string line;
    while (getline(cin, line)) {
      stringstream ls(line); string k, a, b; ls >> k >> a >> b; if (b.empty()) continue;
      W r[2] = {s2w(a), s2w(b)};
      printf("%s", k.c_str());
      for (int i = 0; i < 2; i++) {
        TorusInfo T = torus_info(r[i]);
        if (T.torus) { printf(" | r%d T(%d,%d) len %zu", i, T.Q, T.P, r[i].size()); continue; }
        WCanon C = wcanon(r[i], false);
        W o = apply_seq(C.seq, r[1 - i]);
        TorusInfo To = torus_info(r[1 - i]);
        printf(" | r%d WL %d %s other-in-frame len %zu%s", i, C.minlen, w2s(C.w).c_str(), o.size(), To.torus ? (" (T(" + to_string(To.Q) + "," + to_string(To.P) + "))").c_str() : "");
      }
      printf("\n");
    }
    return 0;
  }
  {
    vector<M2> g; stringstream ss(refs); string item;
    while (getline(ss, item, ';')) { int v[4]; if (sscanf(item.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]) != 4) { fprintf(stderr, "bad ref\n"); return 1; } g.push_back({v[0], v[1], v[2], v[3]}); }
    g.push_back({-1, 0, 0, -1});
    REF = closure(g, 100);
    if (REF.size() > 24) { fprintf(stderr, "reference group not finite\n"); return 1; }
  }
  printf("# round33_bridge4_open wl<=%d bwl<=%d L=%d budget=%zu depth=%d |ref|=%zu files:", WLMAX, BWL, L, BUDGET, DEPTH, REF.size());
  for (auto& f : files) printf(" %s", f.c_str()); printf("\n");
  // visited states: key "cls|word" -> D-coset string of the frame, plus the node that recorded it (-1 = seed)
  unordered_map<string, pair<string, int>> VIS; unordered_map<string, M2> VISF;   // VISF: the recorded frame itself
  vector<Node> NODES;
  set<string> nodekeys;
  size_t nseed = 0, nseedT = 0, nseedbig = 0, nseedrefl = 0, nseedreflbad = 0, nseedcoinc = 0;
  auto keyof = [&](int cls, const W& w) { return to_string(cls) + "|" + w2s(w); };
  for (auto& fn : files) {
    ifstream in(fn); string line;
    while (getline(in, line)) {
      if (line.empty() || line[0] == '#') continue;
      stringstream ls(line); string pr, fr; ls >> pr >> fr;
      size_t cm = pr.find(','); W r = s2w(pr.substr(0, cm)), s = s2w(pr.substr(cm + 1));
      int v[4]; sscanf(fr.c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]);
      M2 F = {v[0], v[1], v[2], v[3]}; nseed++;
      cyc_reduce(r); cyc_reduce(s);
      // convention check: the reflection of the seed's own torus relator must lie in D (if T(2,P))
      { TorusInfo T = torus_info(r); if (T.torus && T.Q == 2) { nseedrefl++; if (!in_ref(refl_U(T, F))) { nseedreflbad++; if (nseedreflbad <= 5) printf("# WARNING seed reflection outside D: %s,%s %s -> %s\n", w2s(r).c_str(), w2s(s).c_str(), mstr(F).c_str(), mstr(pnorm(refl_U(T, F))).c_str()); } } }
      if (is_torus(s)) { nseedT++; continue; }
      WCanon C = wcanon(s, false); if (!C.ok) continue;
      if (C.minlen > WLMAX) { nseedbig++; continue; }
      { W chk = apply_seq(C.seq, s); if (canon_cyc(chk) != C.w) { fprintf(stderr, "normalisation check failed\n"); return 3; } }
      int id = get_class(C.w, C.minlen);
      W t = apply_seq_cap(C.seq, r, 100000); if (t.empty()) { fprintf(stderr, "seed image too long\n"); return 3; }
      M2 Fh = mul(F, minv(seq_mat(C.seq)));
      auto sc = stab_canon(CL[id], t); W tc = sc.first; M2 Fc = pnorm(mul(Fh, minv(sc.second)));
      string k = keyof(id, tc), dc = mstr(dcoset(Fc));
      auto it = VIS.find(k);
      if (it != VIS.end()) { if (it->second.first != dc) { nseedcoinc++; printf("SEEDCOINC %s %s %s vs %s\n", w2s(C.w).c_str(), w2s(tc).c_str(), dc.c_str(), it->second.first.c_str()); } continue; }
      VIS[k] = {dc, -1}; VISF[k] = Fc;
      string nk = k + "#" + dc;
      if (nodekeys.insert(nk).second) NODES.push_back({id, tc, Fc, -1, 1, W()});
    }
  }
  printf("# seeds %zu: torus partners skipped %zu, partner WL > %d skipped %zu; seed T(2,P) reflections checked %zu (outside D: %zu); seed frame coincidences outside D %zu; start nodes %zu (classes %zu)\n",
         nseed, nseedT, WLMAX, nseedbig, nseedrefl, nseedreflbad, nseedcoinc, NODES.size(), CL.size());
  fflush(stdout);
  // closure
  size_t nskipm = 0, nbfs = 0, nfull = 0, nst = 0, nTend[2] = {0, 0}, nTm = 0, ncoinc = 0, nesc = 0, nshow = 0;
  map<int, size_t> nodesbydepth; map<string, size_t> torusTypes; map<string, size_t> escByH; map<string, size_t> coincByG; vector<M2> GENS_FOUND;
  auto note_g = [&](const M2& g) { string k = mstr(pnorm(g)); if (coincByG[k]++ == 0 && GENS_FOUND.size() < 64) GENS_FOUND.push_back(g); };
  auto t0 = chrono::steady_clock::now();
  auto chain_str = [&](int n) { string out; vector<int> ch; for (int q = n; q >= 0; q = NODES[q].parent) ch.push_back(q); reverse(ch.begin(), ch.end());
    for (int q : ch) out += " [W " + w2s(CL[NODES[q].cls].w) + " s " + w2s(NODES[q].s) + " F " + mstr(NODES[q].F) + "]"; return out; };
  for (size_t ni = 0; ni < NODES.size(); ni++) {
    Node nd = NODES[ni]; nodesbydepth[nd.depth]++;
    const Cls K = CL[nd.cls];   // copy: get_class() below may reallocate CL
    vector<W> fam = frozen_family(K.w, nd.s, L, BUDGET); nbfs++; nst += fam.size(); if (fam.size() >= BUDGET) nfull++;
    for (size_t q = 0; q < fam.size(); q++) {
      const W& s1 = fam[q];
      TorusInfo T = torus_info(s1);
      if (T.torus) {
        string ty = "T(" + to_string(T.Q) + "," + to_string(T.P) + ")";
        if (T.Q == 2) {
          M2 R = refl_U(T, nd.F);
          bool ok = in_ref(R); nTend[ok ? 0 : 1]++;
          if (ok && (int)ndump < DUMPN && (ndumpseen++ % (size_t)DUMPK) == 0) { ndump++; printf("END %s %s %s %s\n", w2s(K.w).c_str(), w2s(s1).c_str(), mstr(nd.F).c_str(), mstr(R).c_str()); }
          if (!ok) {
            nesc++; vector<M2> gg = REF; gg.push_back(R); size_t csz = closure(gg, 200).size();
            if (escByH[mstr(pnorm(R))]++ == 0 && GENS_FOUND.size() < 64) GENS_FOUND.push_back(R);
            if ((int)nshow < SHOW) { nshow++; printf("ESCAPE reflection %s of %s (%s) in family of W %s, depth %d, group <D,R> size %s; chain%s END %s\n", mstr(pnorm(R)).c_str(), w2s(s1).c_str(), ty.c_str(), w2s(K.w).c_str(), nd.depth,
                   csz > 200 ? "infinite(>200)" : to_string(csz).c_str(), chain_str((int)ni).c_str(), w2s(s1).c_str()); }
          }
        } else nTm++;
        torusTypes[ty]++;
      }
      // record the state (canonical under Stab(W))
      auto sc = stab_canon(K, s1); M2 F1 = pnorm(mul(nd.F, minv(sc.second)));
      string k = keyof(nd.cls, sc.first), dc = mstr(dcoset(F1));
      auto it = VIS.find(k);
      if (it != VIS.end()) {
        if (it->second.first != dc) {
          ncoinc++; note_g(mul(F1, minv(VISF[k])));
          if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(K.w).c_str(), w2s(sc.first).c_str(), dc.c_str(), it->second.first.c_str(), it->second.second, nd.depth, chain_str((int)ni).c_str()); }
        }
        continue;
      }
      VIS[k] = {dc, (int)ni}; VISF[k] = F1;
      if (T.torus || nd.depth >= DEPTH || NODES.size() >= MAXNODES) continue;
      WCanon C = wcanon(s1, false); if (!C.ok || C.minlen > BWL) continue;
      { W chk = apply_seq(C.seq, s1); if (canon_cyc(chk) != C.w) { fprintf(stderr, "normalisation check failed (closure)\n"); return 3; } }
      int id = get_class(C.w, C.minlen);
      W m = apply_seq_cap(C.seq, K.w, 4 * MCAP); if (m.empty() || (int)m.size() > MCAP) { nskipm++; continue; }
      M2 Fn = mul(nd.F, minv(seq_mat(C.seq)));
      auto sc2 = stab_canon(CL[id], m); W mc = sc2.first; M2 Fc = pnorm(mul(Fn, minv(sc2.second)));
      string k2 = keyof(id, mc), dc2 = mstr(dcoset(Fc));
      auto it2 = VIS.find(k2);
      if (it2 != VIS.end()) {
        if (it2->second.first != dc2) { ncoinc++; note_g(mul(Fc, minv(VISF[k2]))); if ((int)nshow < SHOW) { nshow++; printf("COINCIDENCE state (%s, %s) frames %s vs %s (recorded by node %d), depth %d; chain%s\n", w2s(CL[id].w).c_str(), w2s(mc).c_str(), dc2.c_str(), it2->second.first.c_str(), it2->second.second, nd.depth + 1, chain_str((int)ni).c_str()); } }
        continue;
      }
      string nk = k2 + "#" + dc2;
      if (nodekeys.insert(nk).second) NODES.push_back({id, mc, Fc, (int)ni, nd.depth + 1, s1});
    }
    if (ni % 500 == 499) { double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); fprintf(stderr, "# node %zu / %zu, %.0fs\n", ni + 1, NODES.size(), el); }
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("# nodes %zu (by depth:", NODES.size()); for (auto& kv : nodesbydepth) printf(" %d:%zu", kv.first, kv.second); printf("), classes %zu, frozen-family searches %zu (hit budget: %zu), states %zu, recorded states %zu\n", CL.size(), nbfs, nfull, nst, VIS.size());
  printf("# torus states met:"); for (auto& kv : torusTypes) printf(" %s:%zu", kv.first.c_str(), kv.second); printf("\n");
  printf("# T(2,P) end states: reflection in D %zu, OUTSIDE D %zu; T(m,n) (m,n>=3) end states %zu; frame coincidences outside D %zu; new frozen states skipped (old relator longer than %d in the new frame) %zu; time %.1fs\n", nTend[0], nTend[1], nTm, ncoinc, MCAP, nskipm, el);
  for (auto& kv : escByH) printf("# escapes with reflection %s : %zu\n", kv.first.c_str(), kv.second);
  { vector<pair<size_t, string>> v; for (auto& kv : coincByG) v.push_back({kv.second, kv.first}); sort(v.rbegin(), v.rend());
    printf("# distinct coincidence elements g = F' F^-1: %zu; most frequent:", v.size()); for (size_t i = 0; i < v.size() && i < 8; i++) printf(" [%s]x%zu", v[i].second.c_str(), v[i].first); printf("\n");
    if (!GENS_FOUND.empty()) { vector<M2> gg = REF; for (auto& g : GENS_FOUND) gg.push_back(g); size_t csz = closure(gg, 500).size();
      printf("# group generated by D and the first %zu elements found (escape reflections, coincidence elements): %s\n", GENS_FOUND.size(), csz > 500 ? "INFINITE (closure > 500)" : ("finite, order " + to_string(csz)).c_str()); } }
  return 0;
}
