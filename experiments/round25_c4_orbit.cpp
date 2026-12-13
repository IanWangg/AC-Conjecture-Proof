// round25_c4_orbit.cpp -- Round 25, track c4.  Written from scratch (no code shared with the
// Round 24 engines, which were read but not reused).
//
// FRAMED ORBIT-GRAPH SEARCH FOR THE STABILISER S^(U) = mu{ sigma in Aut(F2) : sigma(U) ~AC U }.
//
// States: unordered pairs of nonempty cyclically reduced words modulo Sigma (rotation and
// inversion of each word, interchange).  Vertices of the search graph: Aut(F2)-orbits of states,
// represented by a canonical key K (Whitehead-minimal pair, minimal Sigma-key over the whole
// Whitehead level set and the 8 signed letter permutations).  Every stored orbit O carries a
// FRAME G_O = mu(gamma_O) with gamma_O(K_O) ~AC U.
//
// Edges: for every level-set representative R = rho(K_O) and every cyclic product
//   (a, b) -> (cyc(rot_i(a) * rot_j(b)^eps), b)        (both choices of the replaced word)
// with total length <= prodcap, the product S' is canonicalised, alpha'(S') =_Sigma K', and the
// candidate frame is G' = G_O * mu(rho)^-1 * mu(alpha')^-1.  If K' is already stored with frame
// G_old then h = G' * G_old^-1 lies in S^(U) (a "coincidence"); every automorphism s with
// s(K') =_Sigma K' gives G' s G'^-1 in S^(U) (a "state stabiliser").  Soundness:
// gamma' = gamma_O rho^-1 alpha'^-1 satisfies gamma'(K') =_Sigma gamma_O rho^-1 (S') ~AC
// gamma_O rho^-1 (R) = gamma_O (K_O) ~AC U, because automorphisms carry AC paths to AC paths.
// Nothing reported depends on the completeness of any enumeration; coincidences can be missed,
// never invented.  Every hit outside the reference group is meant to be turned into an explicit
// certificate by round25_c4_chain2cert.py, which re-derives every step independently.
//
// Exploration order: an orbit is expanded iff its canonical length is <= cap; pending orbits are
// processed by increasing canonical length, and orbits discovered later at a smaller length are
// still expanded (the final stored set is closed: every stored orbit of canonical length <= cap
// has been expanded).  Orbits of canonical length in (cap, store] are stored (for coincidence
// detection) but not expanded.  Checkpointing (--save/--load) allows runs longer than one job.
//
// Memory: per orbit 16 (key) + 16 (frame, int32) + 4 (parent) + 4 (edge) + 1 (len) + 1 (flags)
// bytes, plus a 4-byte open-addressing slot (load <= 0.5).
//
// Build: g++ -O2 -march=native -std=c++17 -o r25orb round25_c4_orbit.cpp
// Usage: r25orb --source w1,w2 --cap L [--store L2] [--prodcap P] [--maxorbits N]
//               [--ref none|d6|"a,b,c,d;..."] [--levelcap K] [--timelimit SEC]
//               [--save FILE] [--load FILE] [--explain N] [--nostatestab] [--selftest]
//               [--report-every SEC] [--hits FILE] [--seeds FILE] [--lookup FILE]
// --seeds FILE: extra roots, one per line "w1,w2[ a,b,c,d]", each asserted to satisfy gamma_S(S) ~AC U with
//   mu(gamma_S) = [[a,b],[c,d]] (default I); used for frozen-family / long-conjugator seeding (Round 25 report 3.4).
//   A seed whose orbit is already stored gives a frame coincidence (hit kind 2).
// --lookup FILE (with --load): print, for each line "w1,w2", whether its orbit is stored, its length and frame.

#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint16_t u16; typedef uint8_t u8;
typedef int64_t i64; typedef int32_t i32;

static const int MAXW = 160;         // scratch word length
static const int KEYMAX = 58;        // max total letters in a 128-bit key
static inline u8 INV(u8 l) { return l ^ 1; }
static const char LC[4] = {'x', 'X', 'y', 'Y'};
static int lnum(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; }
static string W2S(const u8* s, int n) { string r; for (int i = 0; i < n; i++) r += LC[s[i]]; return r; }

// ------------------------------------------------------------------------------------------ words
static int cyc_reduce(u8* s, int n) {
  int m = 0;
  for (int i = 0; i < n; i++) { if (m > 0 && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; }
  int lo = 0, hi = m;
  while (hi - lo >= 2 && s[lo] == INV(s[hi - 1])) { lo++; hi--; }
  if (lo > 0) memmove(s, s + lo, hi - lo);
  return hi - lo;
}
// index of the lexicographically least rotation (classical two-pointer algorithm on the doubled word)
static int least_rot(const u8* s, int n) {
  u8 d[2 * MAXW]; memcpy(d, s, n); memcpy(d + n, s, n);
  int i = 0, j = 1, k = 0;
  while (i < n && j < n && k < n) {
    u8 a = d[i + k], b = d[j + k];
    if (a == b) { k++; continue; }
    if (a > b) i = i + k + 1; else j = j + k + 1;
    if (i == j) j++;
    k = 0;
  }
  return i < j ? i : j;
}
// least representative of a cyclic word up to rotation and inversion
static void canon_cyc(const u8* s, int n, u8* out) {
  u8 iv[MAXW];
  for (int i = 0; i < n; i++) iv[i] = INV(s[n - 1 - i]);
  int r1 = least_rot(s, n), r2 = least_rot(iv, n);
  int cmp = 0;
  for (int t = 0, p = r1, q = r2; t < n; t++) {
    u8 a = s[p], b = iv[q];
    if (a != b) { cmp = a < b ? -1 : 1; break; }
    if (++p == n) p = 0;
    if (++q == n) q = 0;
  }
  const u8* src2 = cmp <= 0 ? s : iv; int r = cmp <= 0 ? r1 : r2;
  memcpy(out, src2 + r, n - r); memcpy(out + (n - r), src2, r);
}

// ------------------------------------------------------------------------------------------ keys
struct Key { u64 hi, lo; };
static inline bool operator==(const Key& a, const Key& b) { return a.hi == b.hi && a.lo == b.lo; }
static inline bool operator<(const Key& a, const Key& b) { return a.hi < b.hi || (a.hi == b.hi && a.lo < b.lo); }
// encode two canonical cyclic words (n1 + n2 <= KEYMAX); ordering: shorter first, then lex
static Key pack2(const u8* w1, int n1, const u8* w2, int n2) {
  bool sw = false;
  if (n2 < n1) sw = true;
  else if (n1 == n2) for (int t = 0; t < n1; t++) if (w1[t] != w2[t]) { sw = w2[t] < w1[t]; break; }
  if (sw) { swap(w1, w2); swap(n1, n2); }
  Key k; k.hi = ((u64)n1 << 58) | ((u64)n2 << 52); k.lo = 0;
  for (int i = 0; i < n1 + n2; i++) {
    u64 l = (i < n1) ? w1[i] : w2[i - n1];
    if (i < 26) k.hi |= l << (50 - 2 * i); else k.lo |= l << (62 - 2 * (i - 26));
  }
  return k;
}
static void unpack2(const Key& k, u8* w1, int& n1, u8* w2, int& n2) {
  n1 = (int)(k.hi >> 58); n2 = (int)((k.hi >> 52) & 63);
  for (int i = 0; i < n1 + n2; i++) {
    u8 l = (i < 26) ? (u8)((k.hi >> (50 - 2 * i)) & 3) : (u8)((k.lo >> (62 - 2 * (i - 26))) & 3);
    if (i < n1) w1[i] = l; else w2[i - n1] = l;
  }
}
static Key sigma_key(const u8* a, int na, const u8* b, int nb) {
  u8 ca[MAXW], cb[MAXW];
  canon_cyc(a, na, ca); canon_cyc(b, nb, cb);
  return pack2(ca, na, cb, nb);
}
static inline u64 hmix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static inline u64 khash(const Key& k) { return hmix(k.hi * 0x9e3779b97f4a7c15ULL ^ hmix(k.lo + 0x632be59bd9b4e019ULL)); }

// ------------------------------------------------------------------------------------------ matrices
// columns = exponent vectors of the images of x and y; mu(s o t) = mu(s) mu(t)
struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static inline i64 det(const M2& m) { return m.a * m.d - m.b * m.c; }
static inline M2 minv(const M2& m) { i64 e = det(m); return {e * m.d, -e * m.b, -e * m.c, e * m.a}; }
static inline bool meq(const M2& p, const M2& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static const M2 I2 = {1, 0, 0, 1};
static string mstr(const M2& m) { char b[160]; snprintf(b, sizeof b, "[[%lld,%lld],[%lld,%lld]]", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }
static bool fits32(const M2& m) { const i64 B = 2000000000LL; return llabs(m.a) < B && llabs(m.b) < B && llabs(m.c) < B && llabs(m.d) < B; }

// Whitehead maps (rank 2, up to inner automorphisms): 0: x->xy  1: x->xY  2: y->yx  3: y->yX
static const u8 NONE = 255;
static const u8 WS[4][4][2] = {
  {{0, 2}, {3, 1}, {2, NONE}, {3, NONE}},   // x -> x y,  X -> Y X
  {{0, 3}, {2, 1}, {2, NONE}, {3, NONE}},   // x -> x Y,  X -> y X
  {{0, NONE}, {1, NONE}, {2, 0}, {1, 3}},   // y -> y x,  Y -> X Y
  {{0, NONE}, {1, NONE}, {2, 1}, {0, 3}},   // y -> y X,  Y -> x Y
};
static const M2 WM[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
static int wh_image(int k, const u8* s, int n, u8* out) {
  int m = 0;
  for (int i = 0; i < n; i++) { out[m++] = WS[k][s[i]][0]; if (WS[k][s[i]][1] != NONE) out[m++] = WS[k][s[i]][1]; }
  return cyc_reduce(out, m);
}
// length changes of the 4 maps on a cyclic word, from letter and cyclic-bigram counts
static void wh_deltas(const u8* s, int n, int d[4]) {
  int cnt[4] = {0, 0, 0, 0}; int bg[4][4]; memset(bg, 0, sizeof bg);
  for (int i = 0; i < n; i++) { cnt[s[i]]++; bg[s[i]][s[(i + 1) % n]]++; }
  int nx = cnt[0] + cnt[1], ny = cnt[2] + cnt[3];
  d[0] = nx - 2 * (bg[0][3] + bg[2][1]);
  d[1] = nx - 2 * (bg[0][2] + bg[3][1]);
  d[2] = ny - 2 * (bg[2][1] + bg[0][3]);
  d[3] = ny - 2 * (bg[2][0] + bg[1][3]);
}
// signed letter permutations: index p = sw*4 + ex*2 + ey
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

// ------------------------------------------------------------------------------------------ canonical form
// Generators of the level-set graph: 0..3 Whitehead maps (only length-preserving ones are used at a
// minimal pair), 4 = swap x<->y, 5 = eps_x (x -> X), 6 = eps_y (y -> Y).
static const int GSP[3] = {4, 2, 1};   // SPS indices of swap, eps_x, eps_y
static inline M2 gmat(int g) { return g < 4 ? WM[g] : SPS[GSP[g - 4]].M; }
static int gen_image(int g, const u8* s, int n, u8* out) {
  if (g < 4) return wh_image(g, s, n, out);
  const SP& p = SPS[GSP[g - 4]];
  for (int i = 0; i < n; i++) out[i] = p.L[s[i]];
  return n;
}
struct LMem { u8 w[2][64]; u8 n[2]; M2 P; int par; u8 via; };  // level-set member rho(W0), P = mu(rho)
struct Cyc { int q, g, q2; };  // non-tree edge q --g--> q2 :  rho_q2^-1 g rho_q fixes W0
struct Canon {
  bool ok;            // false: level set overflow
  int minlen;
  Key key;
  M2 A;               // mu(alpha), alpha(S) =_Sigma key
  vector<M2> stab;    // generators: mu(s), s(key) =_Sigma key, s != identity matrix (distinct)
  vector<int> mintrace;  // Whitehead maps applied during minimisation (in order)
  vector<int> lvltrace;  // generators from the minimised pair W0 to the member giving the key
  vector<array<vector<int>, 2>> stabtr;  // for each stab generator: traces of q and q2 (with g appended to q's)
};
static int LEVELCAP = 20000;
static vector<LMem> LV;  // scratch: last level set (LV[0] = W0)
static vector<Cyc> LC2;  // scratch: last non-tree edges
static vector<int> lvl_path(int idx) { vector<int> t; while (LV[idx].par >= 0) { t.push_back(LV[idx].via); idx = LV[idx].par; } reverse(t.begin(), t.end()); return t; }

// minimise only (cheap); returns minimal length
static int minimise(u8* a, int& na, u8* b, int& nb, M2& P, vector<int>* trace) {
  u8 t0[MAXW], t1[MAXW];
  for (;;) {
    int d0[4], d1[4]; wh_deltas(a, na, d0); wh_deltas(b, nb, d1);
    int best = -1, bd = 0;
    for (int k = 0; k < 4; k++) { int d = d0[k] + d1[k]; if (d < bd) { bd = d; best = k; } }
    if (best < 0) break;
    int m0 = wh_image(best, a, na, t0), m1 = wh_image(best, b, nb, t1);
    if (m0 + m1 >= na + nb || m0 == 0 || m1 == 0) { fprintf(stderr, "delta formula mismatch\n"); exit(3); }
    memcpy(a, t0, m0); na = m0; memcpy(b, t1, m1); nb = m1;
    P = mul(WM[best], P);
    if (trace) trace->push_back(best);
  }
  return na + nb;
}
// Canonical form of the state (a, b).  If storecap >= 0 and the minimal length exceeds it, returns
// after minimisation (key undefined).  want_stab: compute the stabiliser generators of the key.
static void canonical(const u8* a0, int na0, const u8* b0, int nb0, int storecap, bool want_trace, Canon& C, bool want_stab = true) {
  u8 a[MAXW], b[MAXW]; int na = na0, nb = nb0;
  memcpy(a, a0, na); memcpy(b, b0, nb);
  M2 P = I2;
  C.ok = true; C.stab.clear(); C.mintrace.clear(); C.lvltrace.clear(); C.stabtr.clear();
  C.minlen = minimise(a, na, b, nb, P, want_trace ? &C.mintrace : nullptr);
  if (storecap >= 0 && C.minlen > storecap) return;
  if (na > 63 || nb > 63 || C.minlen > KEYMAX) { C.ok = false; return; }
  LV.clear(); LC2.clear();
  LMem m0; memcpy(m0.w[0], a, na); memcpy(m0.w[1], b, nb); m0.n[0] = na; m0.n[1] = nb; m0.P = I2; m0.par = -1; m0.via = 0;
  LV.push_back(m0);
  static vector<Key> hs; static vector<int> hv; size_t HS = 64;
  while (HS < 4 * (size_t)LEVELCAP) HS <<= 1;
  if (hs.size() != HS) { hs.assign(HS, Key{0, 0}); hv.assign(HS, -1); }
  vector<size_t> touched;
  // returns member index if present, else inserts idx and returns -1
  auto look = [&](const Key& k, int idx) -> int {
    size_t h = khash(k) & (HS - 1);
    while (hv[h] >= 0) { if (hs[h] == k) return hv[h]; h = (h + 1) & (HS - 1); }
    hv[h] = idx; hs[h] = k; touched.push_back(h); return -1;
  };
  vector<Key> keys; keys.push_back(sigma_key(a, na, b, nb));
  look(keys[0], 0);
  u8 t0[MAXW], t1[MAXW];
  for (size_t q = 0; q < LV.size(); q++) {
    int d0[4], d1[4]; wh_deltas(LV[q].w[0], LV[q].n[0], d0); wh_deltas(LV[q].w[1], LV[q].n[1], d1);
    for (int g = 0; g < 7; g++) {
      if (g < 4 && d0[g] + d1[g] != 0) continue;
      int m0 = gen_image(g, LV[q].w[0], LV[q].n[0], t0), m1 = gen_image(g, LV[q].w[1], LV[q].n[1], t1);
      if (m0 + m1 != C.minlen) { fprintf(stderr, "level delta mismatch\n"); exit(3); }
      Key k = sigma_key(t0, m0, t1, m1);
      int ex = look(k, (int)LV.size());
      if (ex >= 0) { if (want_stab) LC2.push_back({(int)q, g, ex}); continue; }
      if ((int)LV.size() >= LEVELCAP) { C.ok = false; for (size_t h : touched) hv[h] = -1; return; }
      LMem m; memcpy(m.w[0], t0, m0); memcpy(m.w[1], t1, m1); m.n[0] = m0; m.n[1] = m1;
      m.P = mul(gmat(g), LV[q].P); m.par = (int)q; m.via = (u8)g;
      LV.push_back(m); keys.push_back(k);
    }
  }
  for (size_t h : touched) hv[h] = -1;
  int bq = 0;
  for (size_t q = 1; q < LV.size(); q++) if (keys[q] < keys[bq]) bq = (int)q;
  C.key = keys[bq];
  C.A = mul(LV[bq].P, P);
  if (want_trace) C.lvltrace = lvl_path(bq);
  if (want_stab) {
    M2 Rb = LV[bq].P, Rbi = minv(Rb);
    for (auto& cy : LC2) {
      M2 c = mul(minv(LV[cy.q2].P), mul(gmat(cy.g), LV[cy.q].P));   // fixes W0
      if (meq(c, I2)) continue;
      M2 s = mul(mul(Rb, c), Rbi);                                   // fixes the key
      bool dup = false; for (auto& e : C.stab) if (meq(e, s)) { dup = true; break; }
      if (dup) continue;
      C.stab.push_back(s);
      if (want_trace) { array<vector<int>, 2> tr; tr[0] = lvl_path(cy.q); tr[0].push_back(cy.g); tr[1] = lvl_path(cy.q2); C.stabtr.push_back(tr); }
    }
  }
}

// Whitehead-only level set of a minimal pair (expansion representatives; one per signed-permutation
// class suffices because products of pi(R) are pi-images of products of R).  Deterministic order.
static bool level_reps(const u8* a, int na, const u8* b, int nb, vector<LMem>& out) {
  out.clear();
  LMem m0; memcpy(m0.w[0], a, na); memcpy(m0.w[1], b, nb); m0.n[0] = na; m0.n[1] = nb; m0.P = I2; m0.par = -1; m0.via = 0;
  out.push_back(m0);
  set<Key> seen; seen.insert(sigma_key(a, na, b, nb));
  u8 t0[MAXW], t1[MAXW];
  for (size_t q = 0; q < out.size(); q++) {
    int d0[4], d1[4]; wh_deltas(out[q].w[0], out[q].n[0], d0); wh_deltas(out[q].w[1], out[q].n[1], d1);
    for (int g = 0; g < 4; g++) {
      if (d0[g] + d1[g] != 0) continue;
      int m0n = wh_image(g, out[q].w[0], out[q].n[0], t0), m1n = wh_image(g, out[q].w[1], out[q].n[1], t1);
      if (!seen.insert(sigma_key(t0, m0n, t1, m1n)).second) continue;
      if ((int)out.size() >= LEVELCAP) return false;
      LMem m; memcpy(m.w[0], t0, m0n); memcpy(m.w[1], t1, m1n); m.n[0] = m0n; m.n[1] = m1n;
      m.P = mul(WM[g], out[q].P); m.par = (int)q; m.via = (u8)g;
      out.push_back(m);
    }
  }
  return true;
}

// ------------------------------------------------------------------------------------------ torus analysis
// torus_type(r, s): if the cyclic word r is Aut-equivalent to x^P y^Q (P >= Q >= 2) up to conjugacy and
// inversion, find thinv in Aut(F2) with thinv(r) = a rotation of x^P y^Q or of its inverse (Whitehead
// minimisation of r alone, then BFS of its minimal level set with the signed permutations), and return
// P, Q, T = mu(thinv) and the transported partner cyc(thinv(s)).
struct TorusRes { bool ok = false; int P = 0, Q = 0; M2 T = I2; vector<u8> s; };
static void canon_vec(const u8* w, int n, vector<u8>& out) { u8 tmp[MAXW]; canon_cyc(w, n, tmp); out.assign(tmp, tmp + n); }
static TorusRes torus_type(const u8* r0, int nr0, const u8* s0, int ns0) {
  TorusRes R;
  if (nr0 < 4 || nr0 > MAXW / 2 || ns0 > MAXW / 2) return R;
  struct Node { vector<u8> r, s; M2 T; };
  u8 a[MAXW], b[MAXW], t0[MAXW], t1[MAXW]; int na = nr0, nb = ns0;
  memcpy(a, r0, na); memcpy(b, s0, nb); M2 T = I2;
  for (;;) {   // minimise r, carrying s
    int d[4]; wh_deltas(a, na, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    int m0 = wh_image(best, a, na, t0), m1 = wh_image(best, b, nb, t1);
    if (m0 >= na || m0 == 0 || m1 > MAXW / 2) return R;
    memcpy(a, t0, m0); na = m0; memcpy(b, t1, m1); nb = m1; T = mul(WM[best], T);
  }
  // count syllables quickly: a torus word needs exactly two syllables after minimisation somewhere in the level set
  vector<Node> Q; set<vector<u8>> seen;
  Q.push_back({vector<u8>(a, a + na), vector<u8>(b, b + nb), T});
  { vector<u8> c; canon_vec(a, na, c); seen.insert(c); }
  for (size_t qi = 0; qi < Q.size() && qi < 4000; qi++) {
    Node N = Q[qi];
    int n = (int)N.r.size();
    // syllable structure of the cyclic word
    int nsyl = 0; for (int i = 0; i < n; i++) if ((N.r[i] >> 1) != (N.r[(i + n - 1) % n] >> 1)) nsyl++;
    if (nsyl == 2) {
      int ex = 0, ey = 0; for (u8 l : N.r) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
      int P = max(abs(ex), abs(ey)), Qq = min(abs(ex), abs(ey));
      if (Qq >= 2 && abs(ex) + abs(ey) == n) {
        vector<u8> target; for (int i = 0; i < P; i++) target.push_back(0); for (int i = 0; i < Qq; i++) target.push_back(2);
        vector<u8> ct; canon_vec(target.data(), (int)target.size(), ct);
        for (int p = 0; p < 8; p++) {
          vector<u8> im(n); for (int i = 0; i < n; i++) im[i] = SPS[p].L[N.r[i]];
          vector<u8> ci; canon_vec(im.data(), n, ci);
          if (ci == ct) {
            R.ok = true; R.P = P; R.Q = Qq; R.T = mul(SPS[p].M, N.T);
            R.s.resize(N.s.size()); for (size_t i = 0; i < N.s.size(); i++) R.s[i] = SPS[p].L[N.s[i]];
            return R;
          }
        }
      }
    }
    for (int g = 0; g < 7; g++) {
      u8 o0[MAXW], o1[MAXW];
      if (g < 4) { int d[4]; wh_deltas(N.r.data(), n, d); if (d[g] != 0) continue; }
      int m0 = gen_image(g, N.r.data(), n, o0);
      if (m0 != n) continue;
      vector<u8> c; canon_vec(o0, m0, c);
      if (seen.count(c)) continue;
      int m1 = gen_image(g, N.s.data(), (int)N.s.size(), o1);
      if (m1 > MAXW / 2) continue;
      seen.insert(c);
      Q.push_back({vector<u8>(o0, o0 + m0), vector<u8>(o1, o1 + m1), mul(gmat(g), N.T)});
    }
  }
  return R;
}
// exact conjugacy invariant of s in <x,y | x^P y^Q> (P, Q >= 2 coprime): conjugacy class in Z/P * Z/Q
// (cyclic syllable sequence up to rotation) and chi = Q e_x - P e_y; normalised over s^-1 and iota.
static vector<int> torus_inv_one(const vector<u8>& w0, int P, int Q) {
  vector<u8> w = w0; int n = cyc_reduce(w.data(), (int)w.size()); w.resize(n);
  int ex = 0, ey = 0; for (u8 l : w) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
  int chi = Q * ex - P * ey;
  vector<pair<int, int>> syl;
  for (u8 l : w) { int g = l >> 1, e = (l & 1) ? -1 : 1; if (!syl.empty() && syl.back().first == g) syl.back().second += e; else syl.push_back({g, e}); }
  auto md = [&](int g, int e) { int m = g == 0 ? P : Q; return ((e % m) + m) % m; };
  for (auto& x : syl) x.second = md(x.first, x.second);
  bool changed = true;
  while (changed) {
    changed = false;
    vector<pair<int, int>> nx;
    for (auto& x : syl) {
      if (x.second == 0) { changed = true; continue; }
      if (!nx.empty() && nx.back().first == x.first) { nx.back().second = md(x.first, nx.back().second + x.second); changed = true; }
      else nx.push_back(x);
    }
    if (nx.size() >= 2 && nx.front().first == nx.back().first) { nx.front().second = md(nx.front().first, nx.front().second + nx.back().second); nx.pop_back(); changed = true; }
    syl = nx;
  }
  vector<int> out;
  if (syl.empty()) out = {0, chi};
  else if (syl.size() == 1) out = {1, chi, syl[0].first, syl[0].second};
  else {
    if (syl[0].first != 0) rotate(syl.begin(), syl.begin() + 1, syl.end());
    vector<int> seq; for (auto& x : syl) seq.push_back(x.second);
    vector<int> best; int k = (int)seq.size() / 2;
    for (int r = 0; r < k; r++) { vector<int> v(seq.begin() + 2 * r, seq.end()); v.insert(v.end(), seq.begin(), seq.begin() + 2 * r); if (best.empty() || v < best) best = v; }
    out = {2, chi}; out.insert(out.end(), best.begin(), best.end());
  }
  return out;
}
static vector<int> torus_inv(const vector<u8>& s, int P, int Q) {
  vector<u8> v0 = s, v1(s.size()), v2(s.size()), v3(s.size());
  int n = (int)s.size();
  for (int i = 0; i < n; i++) { v1[i] = INV(s[n - 1 - i]); v2[i] = INV(s[i]); v3[i] = s[n - 1 - i]; }   // s^-1, iota(s), iota(s)^-1
  vector<int> best = torus_inv_one(v0, P, Q);
  for (auto* v : {&v1, &v2, &v3}) { auto c = torus_inv_one(*v, P, Q); if (c < best) best = c; }
  vector<int> key = {P, Q}; key.insert(key.end(), best.begin(), best.end());
  return key;
}
static string vstr(const vector<int>& v) { string r; for (size_t i = 0; i < v.size(); i++) { if (i) r += ","; r += to_string(v[i]); } return r; }

// ------------------------------------------------------------------------------------------ reference group
static vector<M2> REF;
static vector<M2> closure(vector<M2> gens, size_t limit) {
  vector<M2> el = {I2};
  for (size_t i = 0; i < el.size(); i++) for (auto& g : gens) {
    M2 p = mul(el[i], g); bool seen = false;
    for (auto& e : el) if (meq(e, p)) { seen = true; break; }
    if (!seen) { el.push_back(p); if (el.size() > limit) return el; }
  }
  return el;
}
static bool in_ref(const M2& m) { for (auto& e : REF) if (meq(e, m)) return true; return false; }

// ------------------------------------------------------------------------------------------ orbit table
struct Table {
  vector<Key> key; vector<array<i32, 4>> fr; vector<u32> par; vector<u32> edge; vector<u8> len; vector<u8> flag;
  vector<u32> slot; u64 mask = 0;
  void init(size_t cap) {
    size_t S = 1024; while (S < 2 * cap) S <<= 1;
    slot.assign(S, 0xFFFFFFFFu); mask = S - 1;
    key.reserve(cap); fr.reserve(cap); par.reserve(cap); edge.reserve(cap); len.reserve(cap); flag.reserve(cap);
  }
  // returns index or 0xFFFFFFFF; *pos receives the slot for insertion
  u32 find(const Key& k, u64* pos) const {
    u64 h = khash(k) & mask;
    while (slot[h] != 0xFFFFFFFFu) { if (key[slot[h]] == k) { *pos = h; return slot[h]; } h = (h + 1) & mask; }
    *pos = h; return 0xFFFFFFFFu;
  }
  u32 add(const Key& k, const M2& G, u32 p, u32 e, int L, u64 pos) {
    u32 id = (u32)key.size();
    key.push_back(k); fr.push_back({(i32)G.a, (i32)G.b, (i32)G.c, (i32)G.d}); par.push_back(p); edge.push_back(e); len.push_back((u8)L); flag.push_back(0);
    slot[pos] = id; return id;
  }
  M2 frame(u32 id) const { return {fr[id][0], fr[id][1], fr[id][2], fr[id][3]}; }
  size_t size() const { return key.size(); }
};
// edge packing: rep index (11 bits) | t (1) | sg (1) | i (6) | j (6)  (+ 7 spare)
static inline u32 pack_edge(int ri, int t, int sg, int i, int j) { return ((u32)ri << 14) | ((u32)t << 13) | ((u32)sg << 12) | ((u32)i << 6) | (u32)j; }
static inline void unpack_edge(u32 e, int& ri, int& t, int& sg, int& i, int& j) { ri = e >> 14; t = (e >> 13) & 1; sg = (e >> 12) & 1; i = (e >> 6) & 63; j = e & 63; }

// ------------------------------------------------------------------------------------------ products
// enumerate the cyclic products of the pair (R0, R1); callback(t, sg, i, j, word, len)
template <class F>
static void products(const u8* R0, int n0, const u8* R1, int n1, int prodcap, F&& cb) {
  const u8* RR[2] = {R0, R1}; int NN[2] = {n0, n1};
  u8 Binv[64];
  u8 out[MAXW];
  for (int t = 0; t < 2; t++) {
    const u8* A = RR[t]; int m = NN[t];
    const u8* B0 = RR[1 - t]; int n = NN[1 - t];
    for (int q = 0; q < n; q++) Binv[q] = INV(B0[n - 1 - q]);
    int need = m + 2 * n - prodcap;  // need 2*(c1+c2) >= need
    for (int sg = 0; sg < 2; sg++) {
      const u8* B = sg ? Binv : B0;
      for (int i = 0; i < m; i++) for (int j = 0; j < n; j++) {
        // c1: cancellation between the end of rot_i(A) and the start of rot_j(B)
        int mn = m < n ? m : n;
        int c1 = 0;
        while (c1 < mn && A[(i - 1 - c1 + 2 * m) % m] == INV(B[(j + c1) % n])) c1++;
        bool degenerate = (c1 >= mn);
        int c2 = 0;
        if (!degenerate) {
          int lim = mn - c1;
          while (c2 < lim && A[(i + c2) % m] == INV(B[(j - 1 - c2 + 2 * n) % n])) c2++;
          if (c2 >= lim) degenerate = true;
        }
        if (!degenerate && 2 * (c1 + c2) < need) continue;
        int L = 0;
        for (int q = 0; q < m; q++) out[L++] = A[(i + q) % m];
        for (int q = 0; q < n; q++) out[L++] = B[(j + q) % n];
        L = cyc_reduce(out, L);
        if (L == 0 || L + n > prodcap) continue;
        if (!degenerate && L != m + n - 2 * (c1 + c2)) { fprintf(stderr, "product length mismatch\n"); exit(3); }
        cb(t, sg, i, j, out, L);
      }
    }
  }
}

// ------------------------------------------------------------------------------------------ main search
struct Hit { M2 h; u32 from; u32 edge; u32 to; int kind; };  // kind 0 coincidence, 1 state stabiliser, 2 seed coincidence (from = seed line)
static vector<string> split(const string& s, char c) { vector<string> r; string cur; for (char ch : s) { if (ch == c) { r.push_back(cur); cur.clear(); } else cur += ch; } r.push_back(cur); return r; }

static void parse_pair(const string& src, vector<u8>& a, vector<u8>& b) {
  auto v = split(src, ',');
  if (v.size() != 2) { fprintf(stderr, "bad pair %s\n", src.c_str()); exit(1); }
  for (char c : v[0]) { int l = lnum(c); if (l < 0) exit(1); a.push_back((u8)l); }
  for (char c : v[1]) { int l = lnum(c); if (l < 0) exit(1); b.push_back((u8)l); }
  a.resize(cyc_reduce(a.data(), (int)a.size())); b.resize(cyc_reduce(b.data(), (int)b.size()));
}

static void selftest() {
  init_sps();
  mt19937_64 rng(12345);
  // delta formula versus explicit images
  for (int it = 0; it < 200000; it++) {
    int n = 1 + rng() % 40; u8 s[MAXW]; int m = 0;
    for (int i = 0; i < n; i++) s[m++] = rng() % 4;
    m = cyc_reduce(s, m); if (m == 0) continue;
    int d[4]; wh_deltas(s, m, d);
    for (int k = 0; k < 4; k++) { u8 o[MAXW]; int L = wh_image(k, s, m, o); if (L - m != d[k]) { printf("delta FAIL %s k=%d %d vs %d\n", W2S(s, m).c_str(), k, L - m, d[k]); exit(1); } }
  }
  // canonical key invariance under random automorphisms, matrix consistency
  auto apply_aut = [&](const vector<int>& seq, u8* a, int& na) {  // seq of Whitehead maps (0..3) and perms (4..11)
    u8 t[MAXW];
    for (int g : seq) {
      if (g < 4) { na = wh_image(g, a, na, t); memcpy(a, t, na); }
      else { for (int i = 0; i < na; i++) a[i] = SPS[g - 4].L[a[i]]; }
    }
  };
  vector<pair<string, string>> pairs = {{"xxxxyXy", "xyyyxYY"}, {"xxxYYYY", "xyxYXY"}, {"xxyXy", "xyyyyyxYY"}, {"xxyXYXy", "xyXyyXYYY"}};
  for (auto& pr : pairs) {
    vector<u8> a, b; parse_pair(pr.first + "," + pr.second, a, b);
    Canon C0; canonical(a.data(), (int)a.size(), b.data(), (int)b.size(), -1, false, C0);
    for (int it = 0; it < 3000; it++) {
      vector<int> seq; int L = 1 + rng() % 6; M2 Ms = I2;
      for (int q = 0; q < L; q++) { int g = rng() % 12; seq.push_back(g); Ms = mul(g < 4 ? WM[g] : SPS[g - 4].M, Ms); }
      u8 a2[MAXW], b2[MAXW]; int na = (int)a.size(), nb = (int)b.size();
      memcpy(a2, a.data(), na); memcpy(b2, b.data(), nb);
      apply_aut(seq, a2, na); apply_aut(seq, b2, nb);
      if (na + nb > 120) continue;
      Canon C1; canonical(a2, na, b2, nb, -1, false, C1);
      if (!(C1.key == C0.key)) { printf("key FAIL\n"); exit(1); }
      // alpha1 sigma = alpha0 s for a stabiliser s:  A1 Ms A0^-1 must be I or in stab
      M2 r = mul(mul(C1.A, Ms), minv(C0.A));
      bool okm = false; for (auto& s : closure(C0.stab, 64)) if (meq(r, s)) okm = true;
      if (!okm) { printf("matrix FAIL %s\n", mstr(r).c_str()); exit(1); }
    }
    printf("selftest pair %s,%s: key ok, |stab group|=%zu, minlen=%d\n", pr.first.c_str(), pr.second.c_str(), closure(C0.stab, 64).size(), C0.minlen);
  }
  printf("selftest OK\n");
}

int main(int argc, char** argv) {
  init_sps();
  string source, refs = "none", save, load, hitsfile, seedsfile, lookupfile;
  int cap = 24, store = -1, prodcap = -1, explain = 0; size_t maxorbits = 4000000; double timelimit = 1e18, repevery = 60;
  bool nostatestab = false, noclosure = false, stopinf = false;
  int lcell = 0, lcmax = -1;   // long-conjugator frozen-move edges: |g| <= lcell, for orbits of canonical length <= lcmax
  bool toruscheck = false;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value for %s\n", a.c_str()); exit(1); } return argv[++i]; };
    if (a == "--source") source = nx();
    else if (a == "--cap") cap = stoi(nx());
    else if (a == "--store") store = stoi(nx());
    else if (a == "--prodcap") prodcap = stoi(nx());
    else if (a == "--maxorbits") maxorbits = stoull(nx());
    else if (a == "--ref") refs = nx();
    else if (a == "--levelcap") LEVELCAP = stoi(nx());
    else if (a == "--timelimit") timelimit = stod(nx());
    else if (a == "--save") save = nx();
    else if (a == "--load") load = nx();
    else if (a == "--explain") explain = stoi(nx());
    else if (a == "--nostatestab") nostatestab = true;
    else if (a == "--noclosure") noclosure = true;   // emulate level-ordered search without re-expansion
    else if (a == "--stop-infinite") stopinf = true;  // stop as soon as ref + recovered matrices generate more than 12 elements
    else if (a == "--lc") lcell = stoi(nx());         // add long-conjugator edges (r, s) -> (r, cyc(s g r^e g^-1)), 1 <= |g| <= lcell
    else if (a == "--lcmax") lcmax = stoi(nx());      // ... from orbits of canonical length <= lcmax
    else if (a == "--torus-check") toruscheck = true; // after the search: torus keys / hidden reflections of all stored orbits vs frames
    else if (a == "--report-every") repevery = stod(nx());
    else if (a == "--hits") hitsfile = nx();
    else if (a == "--seeds") seedsfile = nx();    // extra roots "w1,w2[ a,b,c,d]" with gamma_S(S) ~AC U, mu(gamma_S) = matrix (default I)
    else if (a == "--lookup") lookupfile = nx();  // after --load: report whether the orbits of "w1,w2" lines are stored
    else if (a == "--selftest") { selftest(); return 0; }
    else if (a == "--canon-stdin") {   // batch mode: "w1,w2" per line -> "minlen key1 key2 matrix"
      string line; Canon D;
      while (getline(cin, line)) {
        if (line.empty()) continue;
        vector<u8> pa, pb; parse_pair(line, pa, pb);
        canonical(pa.data(), (int)pa.size(), pb.data(), (int)pb.size(), -1, false, D);
        if (!D.ok) { printf("OVERFLOW %s\n", line.c_str()); continue; }
        u8 c0[64], c1[64]; int n0, n1; unpack2(D.key, c0, n0, c1, n1);
        printf("%d %s %s %s %zu\n", D.minlen, W2S(c0, n0).c_str(), W2S(c1, n1).c_str(), mstr(D.A).c_str(), closure(D.stab, 64).size());
      }
      return 0;
    }
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (store < 0) store = cap + 2;
  if (prodcap < 0) prodcap = store + 10;
  if (prodcap > KEYMAX) prodcap = KEYMAX;
  if (store > KEYMAX) store = KEYMAX;
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else {
    vector<M2> g;
    for (auto& s : split(refs, ';')) { auto v = split(s, ','); if (v.size() != 4) { fprintf(stderr, "bad ref\n"); return 1; } g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); }
    REF = closure(g, 100);
  }
  vector<u8> sa, sb;
  if (!source.empty()) parse_pair(source, sa, sb);
  else if (load.empty()) { fprintf(stderr, "--source required\n"); return 1; }
  printf("# round25_c4_orbit source=%s cap=%d store=%d prodcap=%d ref=%s |ref|=%zu%s levelcap=%d\n", source.c_str(), cap, store, prodcap,
         refs.c_str(), REF.size(), REF.size() > 12 ? " (INFINITE?)" : "", LEVELCAP);
  Table T; T.init(maxorbits + 16);
  // statistics (cumulative across checkpoints)
  struct Stats { u64 edges = 0, prods = 0, beyond = 0, coinc = 0, coinc_out = 0, stab = 0, stab_out = 0, overflow = 0, bigframe = 0, expanded = 0; double secs = 0; } st;
  set<string> foundset; vector<M2> found; vector<Hit> hits;
  Canon C;
  if (!load.empty()) {
    FILE* f = fopen(load.c_str(), "rb"); if (!f) { perror("load"); return 1; }
    u64 n; fread(&n, 8, 1, f); fread(&st, sizeof st, 1, f);
    T.key.resize(n); T.fr.resize(n); T.par.resize(n); T.edge.resize(n); T.len.resize(n); T.flag.resize(n);
    fread(T.key.data(), sizeof(Key), n, f); fread(T.fr.data(), sizeof(array<i32, 4>), n, f); fread(T.par.data(), 4, n, f);
    fread(T.edge.data(), 4, n, f); fread(T.len.data(), 1, n, f); fread(T.flag.data(), 1, n, f);
    u64 nf; fread(&nf, 8, 1, f);
    for (u64 q = 0; q < nf; q++) { M2 m; fread(&m, sizeof m, 1, f); found.push_back(m); foundset.insert(mstr(m)); }
    u64 nh; fread(&nh, 8, 1, f); hits.resize(nh); if (nh) fread(hits.data(), sizeof(Hit), nh, f);
    fclose(f);
    for (u32 id = 0; id < n; id++) { u64 pos; T.find(T.key[id], &pos); T.slot[pos] = id; }
    printf("# loaded %llu orbits from %s\n", (unsigned long long)n, load.c_str());
  } else {
    canonical(sa.data(), (int)sa.size(), sb.data(), (int)sb.size(), -1, false, C);
    if (!C.ok) { fprintf(stderr, "source overflow\n"); return 1; }
    u64 pos; T.find(C.key, &pos);
    T.add(C.key, minv(C.A), 0xFFFFFFFFu, 0, C.minlen, pos);
    for (auto& s : C.stab) {  // source state stabilisers: G s G^-1 with G = A^-1
      M2 G = minv(C.A); M2 h = mul(mul(G, s), minv(G));
      st.stab++;
      if (!in_ref(h)) { st.stab_out++; if (!nostatestab && !foundset.count(mstr(h))) { foundset.insert(mstr(h)); found.push_back(h); hits.push_back({h, 0, 0, 0, 1}); } }
    }
  }
  if (!lookupfile.empty()) {   // membership report (no search)
    ifstream in(lookupfile); string line; Canon D; size_t nl = 0, nf = 0, nexp = 0;
    while (getline(in, line)) {
      if (line.empty()) continue;
      vector<u8> pa, pb; parse_pair(split(line, ' ')[0], pa, pb); nl++;
      canonical(pa.data(), (int)pa.size(), pb.data(), (int)pb.size(), -1, false, D);
      if (!D.ok) { printf("LOOKUP %s OVERFLOW\n", line.c_str()); continue; }
      u64 pos; u32 id = T.find(D.key, &pos);
      if (id == 0xFFFFFFFFu) printf("LOOKUP %s NEW minlen %d\n", line.c_str(), D.minlen);
      else { nf++; if (T.flag[id] & 1) nexp++; printf("LOOKUP %s FOUND id %u len %d expanded %d frame %s\n", line.c_str(), id, (int)T.len[id], (int)(T.flag[id] & 1), mstr(T.frame(id)).c_str()); }
    }
    printf("lookup: %zu lines, %zu stored, %zu of them expanded\n", nl, nf, nexp);
    return 0;
  }
  if (!seedsfile.empty()) {    // extra roots with known frames
    ifstream in(seedsfile); string line; u32 sidx = 0; size_t nnew = 0, nco = 0, nco_out = 0;
    while (getline(in, line)) {
      if (line.empty()) continue;
      auto parts = split(line, ' ');
      vector<u8> pa, pb; parse_pair(parts[0], pa, pb);
      M2 Gam = I2;
      if (parts.size() > 1 && !parts[1].empty()) { auto v = split(parts[1], ','); Gam = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}; }
      canonical(pa.data(), (int)pa.size(), pb.data(), (int)pb.size(), -1, false, C);
      u32 me = sidx++;
      if (!C.ok || C.minlen > store) continue;
      M2 Gp = mul(Gam, minv(C.A));
      if (!fits32(Gp)) { st.bigframe++; continue; }
      u64 pos; u32 id = T.find(C.key, &pos);
      if (id == 0xFFFFFFFFu) {
        if (T.size() >= maxorbits) break;
        id = T.add(C.key, Gp, 0xFFFFFFFFu, me, C.minlen, pos); nnew++;
        for (auto& sm : C.stab) { M2 h = mul(mul(Gp, sm), minv(Gp)); st.stab++; if (!in_ref(h)) { st.stab_out++; if (!nostatestab && !foundset.count(mstr(h))) { foundset.insert(mstr(h)); found.push_back(h); hits.push_back({h, id, 0, id, 1}); } } }
      } else {
        nco++; st.coinc++;
        M2 h = mul(Gp, minv(T.frame(id)));
        if (!in_ref(h)) { nco_out++; st.coinc_out++; if (!foundset.count(mstr(h))) { foundset.insert(mstr(h)); found.push_back(h); hits.push_back({h, me, 0, id, 2}); } }
      }
    }
    printf("# seeds: %u lines, %zu new roots, %zu already stored (frame coincidences %zu, outside ref %zu)\n", sidx, nnew, nco, nco, nco_out);
  }
  // pending queues
  vector<vector<u32>> pend(KEYMAX + 1); vector<size_t> head(KEYMAX + 1, 0);
  for (u32 id = 0; id < T.size(); id++) if (!(T.flag[id] & 1) && T.len[id] <= cap) pend[T.len[id]].push_back(id);
  auto t0 = chrono::steady_clock::now(); double lastrep = 0;
  bool budget = false, timeout = false;
  u8 ka[64], kb[64]; int nka, nkb;
  vector<LMem> reps;
  unordered_set<u64> local; local.reserve(4096);
  int curL = 0; size_t nfound_checked = 0; bool stopped_inf = false;
  vector<vector<u8>> LCW;   // all freely reduced words g with 1 <= |g| <= lcell
  if (lcell > 0) {
    vector<vector<u8>> lev = {{}};
    for (int d = 0; d < lcell; d++) {
      vector<vector<u8>> nx2;
      for (auto& w : lev) for (u8 c = 0; c < 4; c++) { if (!w.empty() && w.back() == INV(c)) continue; auto v = w; v.push_back(c); nx2.push_back(v); }
      for (auto& v : nx2) LCW.push_back(v);
      lev.swap(nx2);
    }
    if (LCW.size() >= (1u << 18)) { fprintf(stderr, "--lc too large\n"); return 1; }
    printf("# long-conjugator edges: %zu conjugators (|g| <= %d) for orbits of canonical length <= %d\n", LCW.size(), lcell, lcmax);
  }
  u64 lcedges = 0, lcnew = 0;
  // one edge: product state (w, other) from orbit oid via Phi = gamma_O rho^-1, edge code e
  auto handle = [&](const u8* w, int Lw, const u8* other, int no, const M2& Phi, u32 oid, u32 e) {
    if (budget) return;
    u64 hk = khash(sigma_key(w, Lw, other, no));
    if (!local.insert(hk).second) return;
    canonical(w, Lw, other, no, store, false, C);
    st.edges++;
    if (C.minlen > store) { st.beyond++; return; }
    if (!C.ok) { st.overflow++; return; }
    M2 Gp = mul(Phi, minv(C.A));
    if (!fits32(Gp)) { st.bigframe++; return; }
    u64 pos; u32 id = T.find(C.key, &pos);
    if (id == 0xFFFFFFFFu) {
      if (T.size() >= maxorbits) { budget = true; return; }
      id = T.add(C.key, Gp, oid, e, C.minlen, pos);
      if (e & 0x80000000u) lcnew++;
      if (C.minlen <= cap) pend[C.minlen].push_back(id);
      for (auto& sm : C.stab) {  // stabiliser of the new canonical key: Gp s Gp^-1
        M2 h = mul(mul(Gp, sm), minv(Gp));
        st.stab++;
        if (!in_ref(h)) {
          st.stab_out++;
          if (!nostatestab && !foundset.count(mstr(h))) { foundset.insert(mstr(h)); found.push_back(h); hits.push_back({h, id, 0, id, 1}); }
        }
      }
    } else {
      st.coinc++;
      M2 h = mul(Gp, minv(T.frame(id)));
      if (!in_ref(h)) {
        st.coinc_out++;
        if (!foundset.count(mstr(h))) { foundset.insert(mstr(h)); found.push_back(h); hits.push_back({h, oid, e, id, 0}); }
      }
    }
  };
  // long-conjugator edges of one orbit (its level representatives); edge code 0x80000000 | ri<<20 | t<<19 | sg<<18 | gidx
  u8 lcbuf[4 * MAXW];
  auto lc_expand = [&](u32 oid) {
    M2 GO = T.frame(oid);
    unpack2(T.key[oid], ka, nka, kb, nkb);
    if (!level_reps(ka, nka, kb, nkb, reps)) { st.overflow++; return; }
    local.clear();
    for (int ri = 0; ri < (int)reps.size() && ri < 2048 && !budget; ri++) {
      const LMem& R = reps[ri];
      M2 Phi = mul(GO, minv(R.P));
      for (int t = 0; t < 2; t++) for (int sg = 0; sg < 2; sg++) for (u32 gi = 0; gi < LCW.size() && !budget; gi++) {
        const vector<u8>& g = LCW[gi];
        int n = 0;
        for (int q = 0; q < R.n[t]; q++) lcbuf[n++] = R.w[t][q];
        for (u8 c : g) lcbuf[n++] = c;
        const u8* d = R.w[1 - t]; int nd = R.n[1 - t];
        if (sg == 0) for (int q = 0; q < nd; q++) lcbuf[n++] = d[q];
        else for (int q = nd - 1; q >= 0; q--) lcbuf[n++] = INV(d[q]);
        for (int q = (int)g.size() - 1; q >= 0; q--) lcbuf[n++] = INV(g[q]);
        int Lw = cyc_reduce(lcbuf, n);
        if (Lw == 0 || Lw > MAXW - 1) continue;
        st.prods++; lcedges++;
        handle(lcbuf, Lw, R.w[1 - t], R.n[1 - t], Phi, oid, 0x80000000u | ((u32)ri << 20) | ((u32)t << 19) | ((u32)sg << 18) | gi);
      }
    }
    if (!budget) T.flag[oid] |= 2;
  };
  if (lcell > 0) {   // initial pass over already expanded orbits (after --load / --seeds)
    for (u32 id = 0; id < T.size() && !budget; id++) if ((T.flag[id] & 1) && !(T.flag[id] & 2) && T.len[id] <= lcmax) lc_expand(id);
    printf("# initial long-conjugator pass: %llu lc products, %llu new orbits\n", (unsigned long long)lcedges, (unsigned long long)lcnew);
  }
  for (;;) {
    int L = -1;
    for (int l = noclosure ? curL : 0; l <= cap; l++) if (head[l] < pend[l].size()) { L = l; break; }
    if (L < 0) break;
    curL = L;
    u32 oid = pend[L][head[L]++];
    if (T.flag[oid] & 1) continue;
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    if (el > timelimit) { timeout = true; head[L]--; break; }
    if (el - lastrep > repevery) {
      lastrep = el;
      size_t pending = 0; for (int l = 0; l <= cap; l++) pending += pend[l].size() - head[l];
      fprintf(stderr, "[%.0fs] L=%d orbits=%zu expanded=%llu pending=%zu edges=%llu coinc=%llu out=%llu stab_out=%llu found=%zu\n",
              el, L, T.size(), (unsigned long long)st.expanded, pending, (unsigned long long)st.edges, (unsigned long long)st.coinc,
              (unsigned long long)st.coinc_out, (unsigned long long)st.stab_out, found.size());
      fflush(stderr);
    }
    T.flag[oid] |= 1; st.expanded++;
    M2 GO = T.frame(oid);
    unpack2(T.key[oid], ka, nka, kb, nkb);
    // level set of the key (representatives)
    if (!level_reps(ka, nka, kb, nkb, reps)) { st.overflow++; continue; }  // reps[0] = the key itself
    local.clear();
    for (int ri = 0; ri < (int)reps.size() && !budget; ri++) {
      const LMem& R = reps[ri];
      M2 Phi = mul(GO, minv(R.P));  // gamma_O rho^-1
      products(R.w[0], R.n[0], R.w[1], R.n[1], prodcap, [&](int t, int sg, int i, int j, const u8* w, int Lw) {
        if (budget) return;
        st.prods++;
        handle(w, Lw, R.w[1 - t], R.n[1 - t], Phi, oid, pack_edge(ri, t, sg, i, j));
      });
    }
    if (budget) { T.flag[oid] &= ~1; st.expanded--; break; }
    if (lcell > 0 && L <= lcmax) { lc_expand(oid); if (budget) break; }
    if (stopinf && found.size() != nfound_checked) {
      nfound_checked = found.size();
      vector<M2> gens = REF; for (auto& m : found) gens.push_back(m);
      if (closure(gens, 13).size() > 12) { stopped_inf = true; break; }
    }
  }
  if (stopped_inf) printf("# stopped: group exceeds 12 elements (INFINITE)\n");
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  st.secs += el;
  size_t pending = 0; for (int l = 0; l <= cap; l++) for (size_t q = head[l]; q < pend[l].size(); q++) if (!(T.flag[pend[l][q]] & 1)) pending++;
  printf("orbits stored: %zu  expanded: %llu  pending(<=cap): %zu  budget_hit=%d timeout=%d\n", T.size(), (unsigned long long)st.expanded, pending, (int)budget, (int)timeout);
  if (lcell > 0) {
    size_t nlc = 0; for (u32 id = 0; id < T.size(); id++) if (T.flag[id] & 2) nlc++;
    printf("long-conjugator: %zu orbits lc-expanded, %llu lc products, %llu orbits first reached by an lc edge\n", nlc, (unsigned long long)lcedges, (unsigned long long)lcnew);
  }
  printf("products: %llu  edges(canonicalised): %llu  beyond store: %llu  coincidences: %llu (outside ref %llu)  stabiliser elements: %llu (outside ref %llu)  level overflow: %llu  frame overflow: %llu  time(cum) %.1fs\n",
         (unsigned long long)st.prods, (unsigned long long)st.edges, (unsigned long long)st.beyond, (unsigned long long)st.coinc, (unsigned long long)st.coinc_out,
         (unsigned long long)st.stab, (unsigned long long)st.stab_out, (unsigned long long)st.overflow, (unsigned long long)st.bigframe, st.secs);
  {
    map<int, size_t> byL, byLexp;
    for (u32 id = 0; id < T.size(); id++) { byL[T.len[id]]++; if (T.flag[id] & 1) byLexp[T.len[id]]++; }
    printf("orbits by canonical length (stored/expanded):");
    for (auto& kv : byL) printf(" %d:%zu/%zu", kv.first, kv.second, byLexp[kv.first]);
    printf("\n");
  }
  {
    vector<M2> gens = REF; for (auto& m : found) gens.push_back(m);
    vector<M2> cl = closure(gens, 48);
    printf("group generated by ref and recovered matrices: %s (closure size %zu%s)\n", cl.size() > 12 ? "INFINITE (exceeds 12)" : "finite", cl.size(), cl.size() > 48 ? "+" : "");
  }
  for (auto& m : found) printf("MAT %s\n", mstr(m).c_str());
  if (toruscheck && !source.empty()) {
    // torus points of the source: keys k_r with their transport matrices (source frame = identity on U itself)
    TorusRes sr[2] = {torus_type(sa.data(), (int)sa.size(), sb.data(), (int)sb.size()), torus_type(sb.data(), (int)sb.size(), sa.data(), (int)sa.size())};
    vector<pair<vector<int>, M2>> skeys;
    for (int t = 0; t < 2; t++) if (sr[t].ok) { skeys.push_back({torus_inv(sr[t].s, sr[t].P, sr[t].Q), sr[t].T}); printf("TORUS source relator %d: T(%d,%d) key %s\n", t, sr[t].Q, sr[t].P, vstr(skeys.back().first).c_str()); }
    // within-family comparisons for every key (not only the source's): the first relator met with key k
    // fixes Fk = T_1 G_1^-1; a later relator with the same key gives h = G T^-1 Fk in S^(U) (up to the
    // central sign -I coming from the iota-normalisation of the key; -I lies in every reference group used)
    map<vector<int>, M2> famref; map<vector<int>, pair<u64, u64>> famstat;   // key -> (members, comparisons outside ref)
    for (auto& sk : skeys) if (!famref.count(sk.first)) famref[sk.first] = sk.second;
    u64 fcomp = 0, fcomp_out = 0;
    u64 nrel = 0, ntor = 0, nt2 = 0, hid_out = 0, tcoinc = 0, tcoinc_out = 0, other = 0;
    map<pair<int, int>, u64> bytype; map<vector<int>, u64> otherkeys; set<string> hidmats; vector<string> viol;
    u8 wa[64], wb[64]; int nwa, nwb;
    // bridge orbits: no relator in one of the source's frozen families (by canonical length; expanded or not)
    map<int, pair<u64, u64>> bridgelen; vector<string> bridgeex; u64 nbridge = 0, nbridge_exp = 0;
    for (u32 id = 0; id < T.size(); id++) {
      unpack2(T.key[id], wa, nwa, wb, nwb);
      M2 G = T.frame(id);
      bool infam = false;
      for (int t = 0; t < 2; t++) {
        nrel++;
        const u8* r = t ? wb : wa; int nr = t ? nwb : nwa; const u8* so = t ? wa : wb; int nso = t ? nwa : nwb;
        TorusRes R = torus_type(r, nr, so, nso);
        if (!R.ok) continue;
        ntor++; bytype[{R.Q, R.P}]++;
        if (R.Q == 2 && (R.P & 1)) {   // T(2,n): hidden reflection rho_r = T^-1 beta_n T, transported by the frame
          nt2++;
          M2 beta = {1, -(i64)R.P, 0, -1};
          M2 rho = mul(mul(minv(R.T), beta), R.T);
          M2 hr = mul(mul(G, rho), minv(G));
          if (!in_ref(hr)) { hid_out++; hidmats.insert(mstr(hr)); if (viol.size() < 20) viol.push_back("HIDDEN-OUT orbit " + to_string(id) + " " + W2S(wa, nwa) + "," + W2S(wb, nwb) + " relator " + to_string(t) + " " + mstr(hr)); }
        }
        vector<int> key = torus_inv(R.s, R.P, R.Q);
        bool matched = false;
        for (auto& sk : skeys) if (sk.first == key) {   // frozen-family coincidence with the source's family
          matched = true; tcoinc++;
          M2 h = mul(mul(G, minv(R.T)), sk.second);
          if (!in_ref(h)) { tcoinc_out++; if (viol.size() < 20) viol.push_back("TORUS-COINC-OUT orbit " + to_string(id) + " " + W2S(wa, nwa) + "," + W2S(wb, nwb) + " relator " + to_string(t) + " h " + mstr(h)); }
        }
        if (!matched) { other++; otherkeys[key]++; } else infam = true;
        auto fr = famref.find(key);
        auto& st = famstat[key]; st.first++;
        if (fr == famref.end()) famref[key] = mul(R.T, minv(G));
        else {
          fcomp++;
          M2 h = mul(mul(G, minv(R.T)), fr->second);
          if (!in_ref(h)) { fcomp_out++; st.second++; if (viol.size() < 20) viol.push_back("FAMILY-COINC-OUT orbit " + to_string(id) + " " + W2S(wa, nwa) + "," + W2S(wb, nwb) + " relator " + to_string(t) + " h " + mstr(h)); }
        }
      }
      if (!infam) {
        nbridge++; bool ex = T.flag[id] & 1; if (ex) nbridge_exp++;
        auto& bl = bridgelen[nwa + nwb]; bl.first++; if (ex) bl.second++;
        if (bridgeex.size() < 12) bridgeex.push_back(to_string(nwa + nwb) + " " + W2S(wa, nwa) + "," + W2S(wb, nwb) + (ex ? " (expanded)" : ""));
      }
    }
    printf("torus check: %llu relators of %zu stored orbits; torus type: %llu; by type:", (unsigned long long)nrel, T.size(), (unsigned long long)ntor);
    for (auto& kv : bytype) printf(" T(%d,%d):%llu", kv.first.first, kv.first.second, (unsigned long long)kv.second);
    printf("\n  T(2,n) relators: %llu, hidden reflection (transported by the frame) outside ref: %llu (%zu distinct)\n", (unsigned long long)nt2, (unsigned long long)hid_out, hidmats.size());
    printf("  torus coincidences with the source's frozen families (equal torus key): %llu, outside ref: %llu\n", (unsigned long long)tcoinc, (unsigned long long)tcoinc_out);
    printf("  torus relators with other keys: %llu (%zu distinct keys)\n", (unsigned long long)other, otherkeys.size());
    vector<pair<u64, vector<int>>> ok2; for (auto& kv : otherkeys) ok2.push_back({kv.second, kv.first});
    sort(ok2.rbegin(), ok2.rend());
    for (size_t q = 0; q < ok2.size() && q < 12; q++) printf("  other key %s : %llu\n", vstr(ok2[q].second).c_str(), (unsigned long long)ok2[q].first);
    printf("  within-family comparisons (all %zu keys, first member as reference): %llu, outside ref: %llu\n", famstat.size(), (unsigned long long)fcomp, (unsigned long long)fcomp_out);
    { vector<pair<u64, vector<int>>> fs; for (auto& kv : famstat) fs.push_back({kv.second.first, kv.first});
      sort(fs.rbegin(), fs.rend());
      for (size_t q = 0; q < fs.size() && q < 12; q++) printf("  family T(%d,%d) key %s : %llu members, %llu comparisons outside ref\n", fs[q].second[1], fs[q].second[0], vstr(fs[q].second).c_str(), (unsigned long long)fs[q].first, (unsigned long long)famstat[fs[q].second].second); }
    printf("  bridge orbits (no relator in a source frozen family): %llu of %zu stored, %llu of them expanded; by canonical length (stored/expanded):", (unsigned long long)nbridge, T.size(), (unsigned long long)nbridge_exp);
    for (auto& kv : bridgelen) printf(" %d:%llu/%llu", kv.first, (unsigned long long)kv.second.first, (unsigned long long)kv.second.second);
    printf("\n");
    for (auto& b : bridgeex) printf("  BRIDGE %s\n", b.c_str());
    for (auto& v : viol) printf("  %s\n", v.c_str());
    for (auto& m : hidmats) printf("  HIDMAT %s\n", m.c_str());
  }
  // explanation chains
  auto print_canon = [&](const char* tag, const u8* a, int na, const u8* b, int nb) {
    Canon D; canonical(a, na, b, nb, -1, true, D);
    printf("%s %s %s | min", tag, W2S(a, na).c_str(), W2S(b, nb).c_str());
    for (int k : D.mintrace) printf(" %d", k);
    printf(" | lvl"); for (int k : D.lvltrace) printf(" %d", k);
    printf(" | key ");
    u8 c0[64], c1[64]; int n0, n1; unpack2(D.key, c0, n0, c1, n1);
    printf("%s %s | A %s\n", W2S(c0, n0).c_str(), W2S(c1, n1).c_str(), mstr(D.A).c_str());
    return D;
  };
  auto print_edge = [&](u32 p, u32 e) {
    if (e & 0x80000000u) {   // long-conjugator edge
      int ri = (e >> 20) & 2047, t = (e >> 19) & 1, sg = (e >> 18) & 1; u32 gi = e & ((1u << 18) - 1);
      u8 a[64], b[64]; int na, nb; unpack2(T.key[p], a, na, b, nb);
      vector<LMem> rr; level_reps(a, na, b, nb, rr);
      if (ri >= (int)rr.size() || gi >= LCW.size()) { printf("EDGEERROR\n"); return; }
      vector<int> tr; { int q = ri; while (rr[q].par >= 0) { tr.push_back(rr[q].via); q = rr[q].par; } reverse(tr.begin(), tr.end()); }
      const LMem& R = rr[ri];
      printf("LCEDGE parent %s %s | rep %s %s | lvl", W2S(a, na).c_str(), W2S(b, nb).c_str(), W2S(R.w[0], R.n[0]).c_str(), W2S(R.w[1], R.n[1]).c_str());
      for (int k : tr) printf(" %d", k);
      printf(" | lc %d %d %s\n", t, sg, W2S(LCW[gi].data(), (int)LCW[gi].size()).c_str());
      u8 buf[4 * MAXW]; int n = 0;
      for (int q = 0; q < R.n[t]; q++) buf[n++] = R.w[t][q];
      for (u8 c : LCW[gi]) buf[n++] = c;
      const u8* d = R.w[1 - t]; int nd = R.n[1 - t];
      if (sg == 0) for (int q = 0; q < nd; q++) buf[n++] = d[q]; else for (int q = nd - 1; q >= 0; q--) buf[n++] = INV(d[q]);
      for (int q = (int)LCW[gi].size() - 1; q >= 0; q--) buf[n++] = INV(LCW[gi][q]);
      int Lw = cyc_reduce(buf, n);
      if (t == 0) print_canon("PROD", buf, Lw, R.w[1], R.n[1]); else print_canon("PROD", R.w[0], R.n[0], buf, Lw);
      return;
    }
    int ri, t, sg, i, j; unpack_edge(e, ri, t, sg, i, j);
    u8 a[64], b[64]; int na, nb; unpack2(T.key[p], a, na, b, nb);
    vector<LMem> rr; level_reps(a, na, b, nb, rr);
    if (ri >= (int)rr.size()) { printf("EDGEERROR\n"); return; }
    vector<int> tr; { int q = ri; while (rr[q].par >= 0) { tr.push_back(rr[q].via); q = rr[q].par; } reverse(tr.begin(), tr.end()); }
    const LMem& R = rr[ri];
    printf("EDGE parent %s %s | rep %s %s | lvl", W2S(a, na).c_str(), W2S(b, nb).c_str(), W2S(R.w[0], R.n[0]).c_str(), W2S(R.w[1], R.n[1]).c_str());
    for (int k : tr) printf(" %d", k);
    printf(" | move %d %d %d %d\n", t, sg, i, j);
    // recompute the product
    bool done = false;
    products(R.w[0], R.n[0], R.w[1], R.n[1], 1000, [&](int t2, int sg2, int i2, int j2, const u8* w, int Lw) {
      if (done || t2 != t || sg2 != sg || i2 != i || j2 != j) return;
      done = true;
      const u8* other = R.w[1 - t]; int no = R.n[1 - t];
      // product state in the order (relator 0, relator 1) of R with relator t replaced
      if (t == 0) print_canon("PROD", w, Lw, other, no); else print_canon("PROD", other, no, w, Lw);
    });
    if (!done) printf("PRODERROR\n");
  };
  auto print_tree = [&](u32 o) {
    vector<u32> ch; u32 c = o; for (; T.par[c] != 0xFFFFFFFFu; c = T.par[c]) ch.push_back(c);
    if (c != 0) printf("ROOT seed %u\n", T.edge[c]);   // id 0 is the source; other roots are seeds (edge field = seed line index)
    reverse(ch.begin(), ch.end());
    for (u32 c : ch) print_edge(T.par[c], T.edge[c]);
  };
  if (explain > 0) {
    printf("SOURCE %s\n", source.c_str());
    print_canon("SRCCANON", sa.data(), (int)sa.size(), sb.data(), (int)sb.size());
  }
  for (int k = 0; k < explain && k < (int)hits.size(); k++) {
    const Hit& H = hits[k];
    printf("CHAINHIT %s kind %d\n", mstr(H.h).c_str(), H.kind);
    if (H.kind == 0) {
      printf("PATH1\n"); print_tree(H.from); print_edge(H.from, H.edge);
      printf("PATH2\n"); print_tree(H.to);
    } else if (H.kind == 2) {
      printf("SEEDHIT seed %u\n", H.from);
      printf("PATH2\n"); print_tree(H.to);
    } else {
      printf("PATH1\n"); print_tree(H.to);
      u8 a[64], b[64]; int na, nb; unpack2(T.key[H.to], a, na, b, nb);
      Canon D = print_canon("STABKEY", a, na, b, nb);
      printf("STABS");
      for (size_t q = 0; q < D.stabtr.size(); q++) {
        printf(" | %s :", mstr(D.stab[q]).c_str()); for (int g : D.stabtr[q][0]) printf(" %d", g);
        printf(" :"); for (int g : D.stabtr[q][1]) printf(" %d", g);
      }
      printf("\n");
    }
    printf("ENDCHAIN\n");
  }
  if (!hitsfile.empty()) {
    FILE* f = fopen(hitsfile.c_str(), "w");
    for (auto& H : hits) fprintf(f, "%s %d %u %u %u\n", mstr(H.h).c_str(), H.kind, H.from, H.edge, H.to);
    fclose(f);
  }
  if (!save.empty()) {
    FILE* f = fopen(save.c_str(), "wb");
    u64 n = T.size(); fwrite(&n, 8, 1, f); fwrite(&st, sizeof st, 1, f);
    fwrite(T.key.data(), sizeof(Key), n, f); fwrite(T.fr.data(), sizeof(array<i32, 4>), n, f); fwrite(T.par.data(), 4, n, f);
    fwrite(T.edge.data(), 4, n, f); fwrite(T.len.data(), 1, n, f); fwrite(T.flag.data(), 1, n, f);
    u64 nf = found.size(); fwrite(&nf, 8, 1, f); for (auto& m : found) fwrite(&m, sizeof m, 1, f);
    u64 nh = hits.size(); fwrite(&nh, 8, 1, f); if (nh) fwrite(hits.data(), sizeof(Hit), nh, f);
    fclose(f);
    printf("# saved %llu orbits to %s\n", (unsigned long long)n, save.c_str());
  }
  return 0;
}
