// round24_chirality_engine.cpp -- Round 24, chirality track.
//
// Written from scratch for Round 24 (no code shared with d_acsearch/m_acsearch).
//
// (A) FORWARD SET.  States are unordered pairs of nonempty cyclically reduced words
//     modulo Sigma (rotation and inversion of each relator, interchange).  A move
//     ("cyclic product") replaces one relator a by cyc( rot_i(a) * rot_j(b)^{+-1} ),
//     b the other relator, for all rotations i, j and both signs.  Every move is a
//     composite of ordinary AC moves.  The search settles states in nondecreasing
//     barrier order (barrier = least possible maximum total length on a path from a
//     source), so the set of settled states with barrier <= c is the forward-reachable
//     set Fwd(source, c) for every c <= cap.  Every state is AC-equivalent to the source.
//
// (B) ORBIT COLLISIONS.  For every state S the Aut(F2)-canonical key K(S) is computed
//     (Whitehead minimisation of the pair of cyclic words with the four rank-2 Whitehead
//     maps x->xy, x->xY, y->yx, y->yX, then the full level set, then the minimum Sigma-key
//     over the level set and the 8 signed letter permutations), together with the matrix
//     M(S) of an automorphism alpha with alpha(S) ==_Sigma K(S).  If K(S) = K(S') then
//     phi = alpha'^{-1} alpha maps S to S' (mod Sigma), hence phi(source) ~AC phi(S) ~AC S'
//     ~AC source and mu(phi) = M(S')^{-1} M(S) lies in the stabiliser S^(source).  Several
//     minimisers of one state give elements of the stabiliser of the state itself.
//     Level sets larger than --levelcap are not completed; such states are excluded from
//     the collision analysis (counted as overflow) -- coincidences can be missed, never
//     invented.  Every coincidence found is re-checked exactly afterwards (Python).
//
// (C) TORUS-FROZEN COLLISIONS (unbounded conjugators).  For every relator r of every state
//     that is Aut-equivalent to a torus word x^P y^Q (P >= Q >= 2), an automorphism theta
//     with theta^{-1}(r) = x^P y^Q (as cyclic words, up to inversion) is computed by
//     Whitehead reduction, and the partner s is transported: s1 = theta^{-1}(s).  The
//     conjugacy class of s1 in G = <x,y | x^P y^Q> is encoded exactly by (cyclic normal form
//     of the image in Z/P * Z/Q, chi(s1) = Q e_x - P e_y) (x^P central, chi(x^P) = PQ != 0),
//     normalised over s1 -> s1^{-1} and the stabiliser element iota (x->X, y->Y).  Two states
//     with the same key give theta' iota^e theta^{-1} in the stabiliser, by one generalized
//     (frozen-relator) move with an arbitrary conjugator (research-g Lemma G0).  For Q = 2 the
//     hidden reflection theta beta theta^{-1} (research-th02 Thm 1) is also recorded.
//     Baumslag-Solitar type relators x^-1 y^m x y^k and primitive relators are flagged.
//
// Output: a text report; candidate coincidences whose matrix is outside the reference
// group (default: N's D6 for C4) are listed with both states for independent re-checking.
//
// Build:  g++ -O2 -std=c++17 -o eng round24_chirality_engine.cpp
// Usage:  eng --source w1,w2 --cap C [--maxstates N] [--orbit] [--torus] [--levelcap K]
//             [--ref d6|none] [--tmp DIR] [--dump FILE] [--report FILE]

#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32; typedef uint16_t u16; typedef uint8_t u8;
typedef int64_t i64;

static inline u8 INV(u8 l) { return l ^ 1; }
static const char LET[4] = {'x', 'X', 'y', 'Y'};
static int letter_of(char c) {
  switch (c) { case 'x': return 0; case 'X': return 1; case 'y': return 2; case 'Y': return 3; }
  return -1;
}
static string wstr(const u8* s, int n) { string r; for (int i = 0; i < n; i++) r += LET[s[i]]; return r; }
static string vstr(const vector<u8>& v) { return wstr(v.data(), (int)v.size()); }

// ------------------------------------------------------------------ words
static int reduce_cyc(u8* s, int n) {  // free + cyclic reduction in place
  int m = 0;
  for (int i = 0; i < n; i++) { if (m && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; }
  int a = 0, b = m;
  while (b - a >= 2 && s[a] == INV(s[b - 1])) { a++; b--; }
  if (a) memmove(s, s + a, b - a);
  return b - a;
}
static void reduce_cyc_v(vector<u8>& v) { int n = reduce_cyc(v.data(), (int)v.size()); v.resize(n); }

static int least_rot(const u8* s, int n) {  // start index of least rotation
  int i = 0, j = 1, k = 0;
  while (i < n && j < n && k < n) {
    u8 a = s[(i + k) % n], b = s[(j + k) % n];
    if (a == b) { k++; continue; }
    if (a > b) i += k + 1; else j += k + 1;
    if (i == j) j++;
    k = 0;
  }
  return min(i, j);
}
// canonical cyclic word up to rotation and inversion
static void canon_word(const u8* s, int n, u8* out) {
  u8 iv[256];
  for (int i = 0; i < n; i++) iv[i] = INV(s[n - 1 - i]);
  int r1 = least_rot(s, n), r2 = least_rot(iv, n);
  int c = 0;
  for (int t = 0; t < n; t++) {
    u8 a = s[(r1 + t) % n], b = iv[(r2 + t) % n];
    if (a != b) { c = (a < b) ? -1 : 1; break; }
  }
  if (c <= 0) for (int t = 0; t < n; t++) out[t] = s[(r1 + t) % n];
  else for (int t = 0; t < n; t++) out[t] = iv[(r2 + t) % n];
}

// ------------------------------------------------------------------ keys
struct Key { u64 a, b; };
static inline bool operator==(const Key& x, const Key& y) { return x.a == y.a && x.b == y.b; }
static inline bool operator<(const Key& x, const Key& y) { return x.a < y.a || (x.a == y.a && x.b < y.b); }
static const int MAXTOT = 58;
static Key encode2(const u8* w1, int n1, const u8* w2, int n2) {  // w1,w2 canonical words
  bool sw = false;
  if (n2 < n1) sw = true;
  else if (n1 == n2) { for (int t = 0; t < n1; t++) if (w1[t] != w2[t]) { sw = (w2[t] < w1[t]); break; } }
  if (sw) { swap(w1, w2); swap(n1, n2); }
  Key k; k.a = ((u64)n1 << 58) | ((u64)n2 << 52); k.b = 0;
  int t = 0;
  for (int i = 0; i < n1 + n2; i++, t++) {
    u8 l = (i < n1) ? w1[i] : w2[i - n1];
    if (t < 26) k.a |= (u64)l << (50 - 2 * t); else k.b |= (u64)l << (62 - 2 * (t - 26));
  }
  return k;
}
static void decode2(const Key& k, u8* w1, int& n1, u8* w2, int& n2) {
  n1 = (int)(k.a >> 58); n2 = (int)((k.a >> 52) & 63);
  for (int i = 0; i < n1 + n2; i++) {
    u8 l = (i < 26) ? (u8)((k.a >> (50 - 2 * i)) & 3) : (u8)((k.b >> (62 - 2 * (i - 26))) & 3);
    if (i < n1) w1[i] = l; else w2[i - n1] = l;
  }
}
static Key pair_key(const u8* u, int nu, const u8* v, int nv) {
  u8 cu[128], cv[128];
  canon_word(u, nu, cu); canon_word(v, nv, cv);
  return encode2(cu, nu, cv, nv);
}
static inline u64 mix64(u64 x) {
  x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x;
}
static inline u64 hkey(const Key& k) { return mix64(k.a ^ mix64(k.b + 0x9e3779b97f4a7c15ULL)); }

// ------------------------------------------------------------------ matrices (columns = images of x, y)
struct Mat { i64 a, b, c, d; };  // [[a,b],[c,d]]
static inline Mat mmul(const Mat& p, const Mat& q) {
  return {p.a * q.a + p.b * q.c, p.a * q.b + p.b * q.d, p.c * q.a + p.d * q.c, p.c * q.b + p.d * q.d};
}
static inline i64 mdet(const Mat& m) { return m.a * m.d - m.b * m.c; }
static inline Mat minv(const Mat& m) { i64 d = mdet(m); return {d * m.d, -d * m.b, -d * m.c, d * m.a}; }
static inline bool meq(const Mat& p, const Mat& q) { return p.a == q.a && p.b == q.b && p.c == q.c && p.d == q.d; }
static const Mat ID = {1, 0, 0, 1};
static string mstr(const Mat& m) {
  char buf[128]; snprintf(buf, sizeof buf, "[[%lld,%lld],[%lld,%lld]]", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d);
  return buf;
}
static const Mat WMAT[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
// Whitehead substitutions: 0: x->xy, 1: x->xY, 2: y->yx, 3: y->yX (and inverse letters accordingly)
static const u8 WSUB[4][4][2] = {
  {{0, 2}, {3, 1}, {2, 255}, {3, 255}},   // x->x y, X->Y X
  {{0, 3}, {2, 1}, {2, 255}, {3, 255}},   // x->x Y, X->y X
  {{0, 255}, {1, 255}, {2, 0}, {1, 3}},   // y->y x, Y->X Y
  {{0, 255}, {1, 255}, {2, 1}, {0, 3}},   // y->y X, Y->x Y
};
static int wh_apply(int w, const u8* s, int n, u8* out) {
  int m = 0;
  for (int i = 0; i < n; i++) { const u8* t = WSUB[w][s[i]]; out[m++] = t[0]; if (t[1] != 255) out[m++] = t[1]; }
  return reduce_cyc(out, m);
}
static void wh_apply_v(int w, const vector<u8>& s, vector<u8>& out) {
  out.resize(2 * s.size() + 2);
  int m = 0;
  for (u8 l : s) { const u8* t = WSUB[w][l]; out[m++] = t[0]; if (t[1] != 255) out[m++] = t[1]; }
  out.resize(reduce_cyc(out.data(), m));
}
// signed permutations: map of letters and matrix
struct Perm { u8 L[4]; Mat M; };
static vector<Perm> PERMS;
static void init_perms() {
  for (int sw = 0; sw < 2; sw++) for (int ex = 0; ex < 2; ex++) for (int ey = 0; ey < 2; ey++) {
    Perm p;
    u8 ix = sw ? 2 : 0, iy = sw ? 0 : 2;  // images of x and y (as positive letters)
    if (ex) ix ^= 1;
    if (ey) iy ^= 1;
    p.L[0] = ix; p.L[1] = ix ^ 1; p.L[2] = iy; p.L[3] = iy ^ 1;
    auto vec = [](u8 l) { int s = (l & 1) ? -1 : 1; return (l >> 1) == 0 ? make_pair(s, 0) : make_pair(0, s); };
    auto vx = vec(ix), vy = vec(iy);
    p.M = {vx.first, vy.first, vx.second, vy.second};
    PERMS.push_back(p);
  }
}

// reference group (D6 of research-n, in C4's frame) and finiteness test
static vector<Mat> closure(const vector<Mat>& gens, size_t limit) {
  vector<Mat> el = {ID};
  for (size_t i = 0; i < el.size(); i++) {
    for (const Mat& g : gens) {
      Mat p = mmul(el[i], g);
      bool seen = false;
      for (const Mat& e : el) if (meq(e, p)) { seen = true; break; }
      if (!seen) { el.push_back(p); if (el.size() > limit) return el; }
    }
  }
  return el;
}
static vector<Mat> REF;
static bool in_ref(const Mat& m) { for (const Mat& e : REF) if (meq(e, m)) return true; return false; }

// ------------------------------------------------------------------ forward search
struct Engine {
  int cap; size_t maxstates;
  vector<Key> keys; vector<u8> bar; vector<u32> parent; vector<u8> done; vector<u8> src;
  vector<Mat> frames; vector<string> srcnames;
  struct XColl { int a, b; u32 id; };
  vector<XColl> xcoll; set<pair<int,int>> xseen;
  vector<u32> table; u64 tmask;
  vector<vector<u32>> buckets;
  bool budget_hit = false;
  u32 find_or_add(const Key& k, bool& isnew) {
    u64 h = hkey(k) & tmask;
    while (true) {
      u32 id = table[h];
      if (id == 0xffffffffu) {
        if (keys.size() >= maxstates) { budget_hit = true; isnew = false; return 0xffffffffu; }
        id = (u32)keys.size(); keys.push_back(k); bar.push_back(255); parent.push_back(0xffffffffu); done.push_back(0); src.push_back(255);
        table[h] = id; isnew = true; return id;
      }
      if (keys[id] == k) { isnew = false; return id; }
      h = (h + 1) & tmask;
    }
  }
  void init(int cap_, size_t maxstates_) {
    cap = cap_; maxstates = maxstates_;
    u64 ts = 1; while (ts < maxstates * 3 / 2 + 16) ts <<= 1;
    table.assign(ts, 0xffffffffu); tmask = ts - 1;
    keys.reserve(maxstates); bar.reserve(maxstates); parent.reserve(maxstates); done.reserve(maxstates); src.reserve(maxstates);
    buckets.assign(cap + 1, {});
  }
  void add_source(const string& w1, const string& w2, const Mat& F) {
    int sid = (int)frames.size(); frames.push_back(F); srcnames.push_back(w1 + "," + w2);
    u8 a[128], b[128]; int na = 0, nb = 0;
    for (char c : w1) a[na++] = (u8)letter_of(c);
    for (char c : w2) b[nb++] = (u8)letter_of(c);
    na = reduce_cyc(a, na); nb = reduce_cyc(b, nb);
    Key k = pair_key(a, na, b, nb);
    bool isnew; u32 id = find_or_add(k, isnew);
    int e = na + nb;
    if (e > cap) { fprintf(stderr, "source exceeds cap\n"); exit(1); }
    if (src[id] != 255 && src[id] != sid) note_x(src[id], sid, id);
    if (bar[id] > e) { bar[id] = (u8)e; src[id] = (u8)sid; buckets[e].push_back(id); }
  }
  void note_x(int a, int b, u32 id) {
    pair<int,int> pr = {min(a, b), max(a, b)};
    if (xseen.count(pr)) return;
    xseen.insert(pr); xcoll.push_back({a, b, id});
  }
  void relax(const Key& k, int nb, u32 from) {
    bool isnew; u32 id = find_or_add(k, isnew);
    if (id == 0xffffffffu) return;
    if (!isnew && src[id] != src[from]) note_x(src[id], src[from], id);
    if (bar[id] > nb) { bar[id] = (u8)nb; parent[id] = from; src[id] = src[from]; buckets[nb].push_back(id); }
  }
  void expand(u32 id, int b) {
    u8 w[2][64]; int n[2];
    decode2(keys[id], w[0], n[0], w[1], n[1]);
    for (int t = 0; t < 2; t++) {
      const u8* a = w[t]; int m = n[t];
      const u8* bb = w[1 - t]; int nn = n[1 - t];
      u8 A2[128], B2[2][128];
      for (int i = 0; i < 2 * m; i++) A2[i] = a[i % m];
      for (int i = 0; i < 2 * nn; i++) { B2[0][i] = bb[i % nn]; B2[1][i] = INV(bb[nn - 1 - (i % nn)]); }
      for (int sg = 0; sg < 2; sg++) for (int i = 0; i < m; i++) for (int j = 0; j < nn; j++) {
        const u8* ai = A2 + i; const u8* bj = B2[sg] + j;
        int k1 = 0; while (k1 < m && k1 < nn && ai[m - 1 - k1] == INV(bj[k1])) k1++;
        u8 out[128]; int L;
        bool special = (k1 == m || k1 == nn);
        int k2 = 0;
        if (!special) {
          while (k2 < m - k1 && k2 < nn - k1 && ai[k2] == INV(bj[nn - 1 - k2])) k2++;
          if (k2 == m - k1 || k2 == nn - k1) special = true;
        }
        if (special) {
          for (int q = 0; q < m; q++) out[q] = ai[q];
          for (int q = 0; q < nn; q++) out[m + q] = bj[q];
          L = reduce_cyc(out, m + nn);
          if (L == 0 || L + nn > cap) continue;
        } else {
          L = m + nn - 2 * (k1 + k2);
          if (L + nn > cap) continue;
          int p = 0;
          for (int q = k2; q < m - k1; q++) out[p++] = ai[q];
          for (int q = k1; q < nn - k2; q++) out[p++] = bj[q];
        }
        u8 co[128]; canon_word(out, L, co);
        Key k = encode2(co, L, bb, nn);  // bb is canonical already
        int e = L + nn;
        relax(k, max(b, e), id);
      }
    }
  }
  void run() {
    for (int b = 0; b <= cap; b++) {
      for (size_t q = 0; q < buckets[b].size(); q++) {
        u32 id = buckets[b][q];
        if (done[id] || bar[id] != b) continue;
        done[id] = 1;
        expand(id, b);
        if (budget_hit) { fprintf(stderr, "budget hit at barrier %d\n", b); return; }
      }
      vector<u32>().swap(buckets[b]);
      size_t cnt = 0; for (size_t i = 0; i < bar.size(); i++) if (bar[i] <= b) cnt++;
      fprintf(stderr, "barrier %d: cumulative states %zu\n", b, cnt);
      fflush(stderr);
    }
  }
};

// ------------------------------------------------------------------ (B) Aut canonical form of a pair
struct LevelElt { u8 w[2][64]; int n[2]; Mat M; };
struct OrbitResult { Key key; Mat M; bool overflow; vector<Mat> stab; int minlen; };

static void aut_canon(const u8* u0, int nu0, const u8* v0, int nv0, int levelcap, OrbitResult& res) {
  u8 u[128], v[128]; int nu = nu0, nv = nv0;
  memcpy(u, u0, nu); memcpy(v, v0, nv);
  Mat M = ID;
  while (true) {
    int best = -1, bestL = nu + nv;
    u8 tu[256], tv[256];
    for (int w = 0; w < 4; w++) {
      int a = wh_apply(w, u, nu, tu);
      if (a >= bestL) continue;
      int c = wh_apply(w, v, nv, tv);
      if (a + c < bestL) { bestL = a + c; best = w; }
    }
    if (best < 0) break;
    u8 tu2[256], tv2[256];
    nu = wh_apply(best, u, nu, tu2); nv = wh_apply(best, v, nv, tv2);
    memcpy(u, tu2, nu); memcpy(v, tv2, nv);
    M = mmul(WMAT[best], M);
  }
  int Lmin = nu + nv;
  res.minlen = Lmin;
  res.overflow = false;
  // level set under the 4 Whitehead maps (closed under signed-perm conjugation mod Inn)
  static vector<LevelElt> lev; lev.clear();
  static vector<Key> seenk; seenk.clear();
  static unordered_set<u64> seenh; seenh.clear();
  auto add = [&](const u8* a, int na, const u8* b, int nb, const Mat& m) -> bool {
    Key k = pair_key(a, na, b, nb);
    u64 h = hkey(k);
    if (seenh.count(h)) return false;  // (a hash coincidence could only drop an element: never invents)
    seenh.insert(h);
    LevelElt e; memcpy(e.w[0], a, na); memcpy(e.w[1], b, nb); e.n[0] = na; e.n[1] = nb; e.M = m;
    lev.push_back(e);
    return true;
  };
  add(u, nu, v, nv, M);
  for (size_t i = 0; i < lev.size(); i++) {
    if ((int)lev.size() > levelcap) { res.overflow = true; return; }
    for (int w = 0; w < 4; w++) {
      u8 ta[256], tb[256];
      int a = wh_apply(w, lev[i].w[0], lev[i].n[0], ta);
      int c = wh_apply(w, lev[i].w[1], lev[i].n[1], tb);
      if (a + c == Lmin) add(ta, a, tb, c, mmul(WMAT[w], lev[i].M));
    }
  }
  // canonical: min over level elements and signed perms
  bool first = true; Key best{}; vector<Mat> mats;
  for (size_t i = 0; i < lev.size(); i++) {
    for (const Perm& p : PERMS) {
      u8 pa[64], pb[64];
      for (int t = 0; t < lev[i].n[0]; t++) pa[t] = p.L[lev[i].w[0][t]];
      for (int t = 0; t < lev[i].n[1]; t++) pb[t] = p.L[lev[i].w[1][t]];
      Key k = pair_key(pa, lev[i].n[0], pb, lev[i].n[1]);
      Mat m = mmul(p.M, lev[i].M);
      if (first || k < best) { first = false; best = k; mats.clear(); mats.push_back(m); }
      else if (k == best) mats.push_back(m);
    }
  }
  res.key = best; res.M = mats[0];
  res.stab.clear();
  Mat inv0 = minv(mats[0]);
  for (size_t i = 1; i < mats.size(); i++) {
    Mat s = mmul(inv0, mats[i]);  // alpha0^{-1} alpha_i : stabiliser of the state
    bool dup = meq(s, ID);
    for (const Mat& e : res.stab) if (meq(e, s)) dup = true;
    if (!dup) res.stab.push_back(s);
  }
}

// ------------------------------------------------------------------ (C) torus / BS analysis of one relator
// Single-word Whitehead minimisation with the partner transported.
struct TorusResult {
  int kind;  // 0 none, 1 torus, 2 BS-type, 3 primitive, 4 partner too long, 5 level overflow
  int P, Q;  // torus exponents
  Mat Mthinv;  // matrix of theta^{-1} (maps r to x^P y^Q)
  vector<int> inv;  // exact invariant of the partner's G-class (normalised)
  u64 h;
  string bsword;
};

static vector<int> torus_invariant_one(const vector<u8>& s, int P, int Q) {
  // image in Z/P * Z/Q: syllables cyclically
  vector<int> res;
  i64 ex = 0, ey = 0;
  for (u8 l : s) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
  i64 chi = (i64)Q * ex - (i64)P * ey;
  // syllable list (type 0 = x, 1 = y; exponent)
  vector<pair<int, i64>> syl;
  for (u8 l : s) {
    int t = l >> 1; int e = (l & 1) ? -1 : 1;
    if (!syl.empty() && syl.back().first == t) syl.back().second += e; else syl.push_back({t, e});
  }
  if (syl.size() >= 2 && syl.front().first == syl.back().first) { syl.front().second += syl.back().second; syl.pop_back(); }
  auto modp = [&](int t, i64 e) { i64 m = t == 0 ? P : Q; e %= m; if (e < 0) e += m; return e; };
  for (auto& x : syl) x.second = modp(x.first, x.second);
  // remove zero syllables and merge cyclically until stable
  bool changed = true;
  while (changed) {
    changed = false;
    vector<pair<int, i64>> nx;
    for (auto& x : syl) {
      if (x.second == 0) { changed = true; continue; }
      if (!nx.empty() && nx.back().first == x.first) { nx.back().second = modp(x.first, nx.back().second + x.second); changed = true; }
      else nx.push_back(x);
    }
    if (nx.size() >= 2 && nx.front().first == nx.back().first) {
      nx.front().second = modp(nx.front().first, nx.front().second + nx.back().second); nx.pop_back(); changed = true;
    }
    syl.swap(nx);
  }
  if (syl.empty()) { res = {0, 0, 0}; }
  else if (syl.size() == 1) { res = {1, syl[0].first, (int)syl[0].second}; }
  else {
    // alternating, even length; rotate to start with an x-syllable, then least rotation by pairs
    if (syl[0].first != 0) rotate(syl.begin(), syl.begin() + 1, syl.end());
    int k = (int)syl.size() / 2;
    vector<int> seq; for (auto& x : syl) seq.push_back((int)x.second);
    vector<int> best = seq;
    for (int r = 1; r < k; r++) {
      vector<int> cand(seq.begin() + 2 * r, seq.end()); cand.insert(cand.end(), seq.begin(), seq.begin() + 2 * r);
      if (cand < best) best = cand;
    }
    res = {2, k}; res.insert(res.end(), best.begin(), best.end());
  }
  res.push_back((int)(chi >> 31)); res.push_back((int)(chi & 0x7fffffff));
  return res;
}
static vector<int> torus_invariant(const vector<u8>& s, int P, int Q) {
  vector<u8> v1 = s, v2(s.rbegin(), s.rend()), v3 = s, v4;
  for (auto& l : v2) l = INV(l);      // s^{-1}
  for (auto& l : v3) l = INV(l);      // iota(s) = letterwise inverse (x->X, y->Y)
  v4 = vector<u8>(s.rbegin(), s.rend());  // iota(s^{-1})
  vector<int> best = torus_invariant_one(v1, P, Q);
  for (auto* v : {&v2, &v3, &v4}) { vector<int> c = torus_invariant_one(*v, P, Q); if (c < best) best = c; }
  return best;
}
static u64 hash_vec(const vector<int>& v, int P, int Q) {
  u64 h = mix64(((u64)P << 32) ^ (u64)Q ^ 0x1234567ULL);
  for (int x : v) h = mix64(h ^ (u64)(u32)x ^ 0x9e3779b97f4a7c15ULL);
  return h;
}
// syllable test: is the cyclic word w (after some signed perm) x^a y^b (2 syllables) or BS form?
static int syllables(const u8* w, int n, vector<pair<int, int>>& syl) {
  syl.clear();
  for (int i = 0; i < n; i++) {
    int t = w[i] >> 1, e = (w[i] & 1) ? -1 : 1;
    if (!syl.empty() && syl.back().first == t && ((syl.back().second > 0) == (e > 0))) syl.back().second += e;
    else syl.push_back({t, e});
  }
  if (syl.size() >= 2 && syl.front().first == syl.back().first && ((syl.front().second > 0) == (syl.back().second > 0))) {
    syl.front().second += syl.back().second; syl.pop_back();
  }
  return (int)syl.size();
}

struct WordLevel { vector<u8> w; Mat M; int par; int mv; };
static void torus_analyze(const u8* r0, int nr, const u8* s0, int ns, int levelcap, size_t partnercap, TorusResult& R) {
  R.kind = 0;
  vector<u8> r(r0, r0 + nr);
  // minimise r alone, recording moves
  vector<int> moves; Mat M = ID;
  while (true) {
    int best = -1, bestL = (int)r.size();
    vector<u8> t;
    for (int w = 0; w < 4; w++) { wh_apply_v(w, r, t); if ((int)t.size() < bestL) { bestL = (int)t.size(); best = w; } }
    if (best < 0) break;
    wh_apply_v(best, r, t); r = t; moves.push_back(best); M = mmul(WMAT[best], M);
  }
  int Lmin = (int)r.size();
  if (Lmin == 1) { R.kind = 3; return; }
  // level set of r alone (cyclic words up to rotation+inversion)
  vector<WordLevel> lev; set<vector<u8>> seen;
  auto canon_v = [](const vector<u8>& w) { vector<u8> c(w.size()); canon_word(w.data(), (int)w.size(), c.data()); return c; };
  lev.push_back({r, M, -1, -1}); seen.insert(canon_v(r));
  int found = -1, fperm = -1; int fa = 0, fb = 0; int bsfound = -1;
  for (size_t i = 0; i < lev.size() && found < 0; i++) {
    if ((int)lev.size() > levelcap) { R.kind = 5; return; }
    // test this element under the 8 perms (syllable structure is perm-invariant up to relabel)
    vector<pair<int, int>> syl;
    int ns2 = syllables(lev[i].w.data(), (int)lev[i].w.size(), syl);
    if (ns2 == 2 && syl[0].first != syl[1].first) {
      int a = syl[0].first == 0 ? syl[0].second : syl[1].second;
      int b = syl[0].first == 0 ? syl[1].second : syl[0].second;
      if (abs(a) >= 2 && abs(b) >= 2) { found = (int)i; fa = a; fb = b; break; }
    }
    if (ns2 == 4 && bsfound < 0) {
      // BS type: generator t occurs exactly as t^{-1} ... t ... (exponents -1 and +1)
      for (int t = 0; t < 2; t++) {
        vector<int> e;
        for (auto& s : syl) if (s.first == t) e.push_back(s.second);
        if (e.size() == 2 && ((e[0] == 1 && e[1] == -1) || (e[0] == -1 && e[1] == 1))) bsfound = (int)i;
      }
    }
    for (int w = 0; w < 4; w++) {
      vector<u8> t; wh_apply_v(w, lev[i].w, t);
      if ((int)t.size() != Lmin) continue;
      vector<u8> c = canon_v(t);
      if (seen.count(c)) continue;
      seen.insert(c);
      lev.push_back({t, mmul(WMAT[w], lev[i].M), (int)i, w});
    }
  }
  if (found < 0) {
    if (bsfound >= 0) { R.kind = 2; R.bsword = vstr(lev[bsfound].w); }
    return;
  }
  // path of moves to the torus element
  vector<int> path;
  for (int i = found; lev[i].par >= 0; i = lev[i].par) path.push_back(lev[i].mv);
  reverse(path.begin(), path.end());
  // normalising perm: make x^P y^Q with P >= Q >= 2 > 0
  int a = fa, b = fb;
  u8 ix = 0, iy = 2;  // images of x, y
  bool sw = abs(a) < abs(b);
  int P = sw ? abs(b) : abs(a), Q = sw ? abs(a) : abs(b);
  // perm sends x -> letter carrying exponent P positive
  // we choose perm p with p(x^a y^b) = x^P y^Q up to rotation
  Perm chosen{}; bool okp = false;
  for (const Perm& p : PERMS) {
    // apply p to the syllables x^a, y^b
    u8 lx = p.L[a > 0 ? 0 : 1]; u8 ly = p.L[b > 0 ? 2 : 3];
    // after perm: letter lx repeated |a| times, ly repeated |b| times
    int ta = lx >> 1, tb = ly >> 1;
    bool posa = !(lx & 1), posb = !(ly & 1);
    if (ta == tb) continue;
    int expx = (ta == 0) ? (posa ? abs(a) : -abs(a)) : (posb ? abs(b) : -abs(b));
    int expy = (ta == 1) ? (posa ? abs(a) : -abs(a)) : (posb ? abs(b) : -abs(b));
    if (expx == P && expy == Q) { chosen = p; okp = true; break; }
  }
  (void)ix; (void)iy;
  if (!okp) { R.kind = 0; return; }
  // transport partner
  vector<u8> s(s0, s0 + ns), t;
  for (int w : moves) { wh_apply_v(w, s, t); s = t; if (s.size() > partnercap) { R.kind = 4; return; } }
  for (int w : path) { wh_apply_v(w, s, t); s = t; if (s.size() > partnercap) { R.kind = 4; return; } }
  for (auto& l : s) l = chosen.L[l];
  R.kind = 1; R.P = P; R.Q = Q;
  R.Mthinv = mmul(chosen.M, lev[found].M);
  R.inv = torus_invariant(s, P, Q);
  R.h = hash_vec(R.inv, P, Q);
}

// ------------------------------------------------------------------ records on disk
#pragma pack(push, 1)
struct ORec { u64 h; u32 id; int16_t m[4]; u8 minlen; };            // orbit record
struct TRec { u64 h; u32 id; u8 rel; u8 P; u8 Q; int16_t m[4]; };  // torus record
#pragma pack(pop)

static bool fits16(const Mat& m) {
  return llabs(m.a) < 32000 && llabs(m.b) < 32000 && llabs(m.c) < 32000 && llabs(m.d) < 32000;
}
static Mat from16(const int16_t* m) { return {m[0], m[1], m[2], m[3]}; }

int main(int argc, char** argv) {
  init_perms();
  string sources; int cap = 20; size_t maxstates = 2000000; bool do_orbit = false, do_torus = false;
  int levelcap = 20000; string ref = "d6"; string tmp = "."; string dump = ""; string report = "";
  size_t partnercap = 20000; int nbuckets = 16; int maxprint = 200; int shortkeys = 0;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nxt = [&]() { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return string(argv[++i]); };
    if (a == "--source") sources = nxt();
    else if (a == "--cap") cap = stoi(nxt());
    else if (a == "--maxstates") maxstates = stoull(nxt());
    else if (a == "--orbit") do_orbit = true;
    else if (a == "--torus") do_torus = true;
    else if (a == "--levelcap") levelcap = stoi(nxt());
    else if (a == "--ref") ref = nxt();
    else if (a == "--tmp") tmp = nxt();
    else if (a == "--dump") dump = nxt();
    else if (a == "--partnercap") partnercap = stoull(nxt());
    else if (a == "--buckets") nbuckets = stoi(nxt());
    else if (a == "--maxprint") maxprint = stoi(nxt());
    else if (a == "--shortkeys") shortkeys = stoi(nxt());
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (cap > MAXTOT) { fprintf(stderr, "cap too large\n"); return 1; }
  if (ref == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else REF = {ID};
  printf("# round24_chirality_engine cap=%d sources=%s ref=%s |ref|=%zu levelcap=%d\n", cap, sources.c_str(), ref.c_str(), REF.size(), levelcap);
  Engine E; E.init(cap, maxstates);
  {
    stringstream ss(sources); string item;
    while (getline(ss, item, ';')) {
      Mat F = ID;
      size_t at = item.find('@');
      if (at != string::npos) {
        long long a, b, c2, d;
        if (sscanf(item.substr(at + 1).c_str(), "%lld,%lld,%lld,%lld", &a, &b, &c2, &d) != 4) { fprintf(stderr, "bad frame\n"); return 1; }
        F = {a, b, c2, d}; item = item.substr(0, at);
      }
      size_t c = item.find(',');
      E.add_source(item.substr(0, c), item.substr(c + 1), F);
    }
  }
  auto t0 = chrono::steady_clock::now();
  E.run();
  double tb = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  size_t N = E.keys.size();
  size_t settled = 0; for (size_t i = 0; i < N; i++) if (E.done[i]) settled++;
  printf("forward set: %zu states settled (%zu discovered), budget_hit=%d, time %.1fs\n", settled, N, (int)E.budget_hit, tb);
  {
    vector<size_t> cnt(cap + 1, 0);
    for (size_t i = 0; i < N; i++) if (E.done[i]) cnt[E.bar[i]]++;
    size_t cum = 0;
    printf("cumulative by barrier:");
    for (int b = 0; b <= cap; b++) { cum += cnt[b]; if (cnt[b]) printf(" %d:%zu", b, cum); }
    printf("\n");
  }
  vector<u32>().swap(E.table);
  for (auto& xc : E.xcoll) {
    Mat R = mmul(minv(E.frames[xc.b]), E.frames[xc.a]);
    u8 a[64], b[64]; int na, nb; decode2(E.keys[xc.id], a, na, b, nb);
    printf("EXACT-CROSS-SOURCE-COLLISION sources %d %d matrix %s in_ref %d state %u %s %s\n", xc.a, xc.b, mstr(R).c_str(), (int)in_ref(R), xc.id, wstr(a, na).c_str(), wstr(b, nb).c_str());
  }
  if (!dump.empty()) {
    FILE* f = fopen(dump.c_str(), "w");
    for (size_t i = 0; i < N; i++) if (E.done[i]) {
      u8 a[64], b[64]; int na, nb; decode2(E.keys[i], a, na, b, nb);
      fprintf(f, "%zu %d %s %s %d\n", i, E.bar[i], wstr(a, na).c_str(), wstr(b, nb).c_str(), (int)(E.parent[i] == 0xffffffffu ? -1 : (int)E.parent[i]));
    }
    fclose(f);
  }
  if (!do_orbit && !do_torus) return 0;

  // ---------------- per-state analysis, records to bucket files
  vector<FILE*> ob(nbuckets), tbf(nbuckets);
  for (int k = 0; k < nbuckets; k++) {
    if (do_orbit) ob[k] = fopen((tmp + "/orb_" + to_string(k) + ".bin").c_str(), "wb");
    if (do_torus) tbf[k] = fopen((tmp + "/tor_" + to_string(k) + ".bin").c_str(), "wb");
  }
  size_t overflow = 0, nstab = 0, bigmat = 0;
  map<string, size_t> tkinds; map<pair<int, int>, size_t> ttypes;
  vector<pair<string, string>> hits;  // description lines
  set<string> hidden_seen; size_t hidden_out = 0;
  size_t prim = 0, bs = 0, plong = 0, tlev = 0;
  set<string> stab_seen;
  OrbitResult orr; TorusResult tr;
  auto t1 = chrono::steady_clock::now();
  size_t processed = 0;
  for (size_t i = 0; i < N; i++) {
    if (!E.done[i]) continue;
    u8 a[64], b[64]; int na, nb; decode2(E.keys[i], a, na, b, nb);
    if (do_orbit) {
      aut_canon(a, na, b, nb, levelcap, orr);
      const Mat& FR = E.frames[E.src[i]];
      Mat FRi = minv(FR);
      orr.M = mmul(orr.M, FR);
      for (Mat& s : orr.stab) s = mmul(mmul(FRi, s), FR);
      if (orr.overflow) overflow++;
      else {
        if (!fits16(orr.M)) bigmat++;
        else {
          ORec rec; rec.h = hkey(orr.key); rec.id = (u32)i;
          rec.m[0] = (int16_t)orr.M.a; rec.m[1] = (int16_t)orr.M.b; rec.m[2] = (int16_t)orr.M.c; rec.m[3] = (int16_t)orr.M.d;
          rec.minlen = (u8)orr.minlen;
          fwrite(&rec, sizeof rec, 1, ob[rec.h >> 60 & (nbuckets - 1)]);
        }
        for (const Mat& s : orr.stab) {
          nstab++;
          string ms = mstr(s);
          if (!in_ref(s) && !stab_seen.count(ms)) {
            stab_seen.insert(ms);
            hits.push_back({"STAB", ms + " state " + to_string(i) + " " + wstr(a, na) + " " + wstr(b, nb)});
          }
        }
      }
    }
    if (do_torus) {
      for (int rel = 0; rel < 2; rel++) {
        const u8* r = rel ? b : a; int nr = rel ? nb : na;
        const u8* s = rel ? a : b; int ns = rel ? na : nb;
        torus_analyze(r, nr, s, ns, 5000, partnercap, tr);
        if (tr.kind == 3) { prim++; hits.push_back({"PRIMITIVE", "state " + to_string(i) + " " + wstr(a, na) + " " + wstr(b, nb)}); }
        else if (tr.kind == 2) { bs++; hits.push_back({"BS-TYPE", tr.bsword + " state " + to_string(i) + " " + wstr(a, na) + " " + wstr(b, nb)}); }
        else if (tr.kind == 4) plong++;
        else if (tr.kind == 5) tlev++;
        else if (tr.kind == 1) {
          ttypes[{tr.P, tr.Q}]++;
          tr.Mthinv = mmul(tr.Mthinv, E.frames[E.src[i]]);
          Mat th = minv(tr.Mthinv);
          if (tr.Q == 2) {
            Mat beta = {1, -(i64)tr.P, 0, -1};  // x->x, y->Y X^P in the normalised frame (u = y, v = x)
            Mat hr = mmul(mmul(th, beta), tr.Mthinv);
            string hs = mstr(hr);
            if (!hidden_seen.count(hs)) {
              hidden_seen.insert(hs);
              if (!in_ref(hr)) { hidden_out++; hits.push_back({"HIDDEN-REFLECTION-OUTSIDE", hs + " T(2," + to_string(tr.P) + ") state " + to_string(i) + " rel " + to_string(rel) + " " + wstr(a, na) + " " + wstr(b, nb)}); }
            }
          }
          if (!fits16(tr.Mthinv)) bigmat++;
          else {
            TRec rec; rec.h = tr.h; rec.id = (u32)i; rec.rel = (u8)rel; rec.P = (u8)tr.P; rec.Q = (u8)tr.Q;
            rec.m[0] = (int16_t)tr.Mthinv.a; rec.m[1] = (int16_t)tr.Mthinv.b; rec.m[2] = (int16_t)tr.Mthinv.c; rec.m[3] = (int16_t)tr.Mthinv.d;
            fwrite(&rec, sizeof rec, 1, tbf[rec.h >> 60 & (nbuckets - 1)]);
          }
        }
      }
    }
    processed++;
    if (processed % 1000000 == 0) {
      double el = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
      fprintf(stderr, "analysed %zu / %zu states, %.1fs\n", processed, settled, el); fflush(stderr);
    }
  }
  for (int k = 0; k < nbuckets; k++) { if (do_orbit) fclose(ob[k]); if (do_torus) fclose(tbf[k]); }
  double ta = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
  printf("analysis time %.1fs; orbit level overflow %zu; state-stabiliser elements %zu; matrices too large %zu\n", ta, overflow, nstab, bigmat);
  if (do_torus) {
    printf("relator analysis: primitive %zu, BS-type %zu, partner too long %zu, level overflow %zu\n", prim, bs, plong, tlev);
    printf("torus types:"); for (auto& kv : ttypes) printf(" T(%d,%d):%zu", kv.first.first, kv.first.second, kv.second); printf("\n");
    printf("distinct hidden reflections: %zu (outside ref: %zu):", hidden_seen.size(), hidden_out);
    for (auto& s : hidden_seen) printf(" %s", s.c_str()); printf("\n");
  }
  // ---------------- collision analysis per bucket
  size_t orbits = 0, multi = 0, coinc = 0, coinc_out = 0;
  map<size_t, size_t> hist;
  set<string> outmats_orbit;
  if (do_orbit) {
    for (int k = 0; k < nbuckets; k++) {
      string fn = tmp + "/orb_" + to_string(k) + ".bin";
      FILE* f = fopen(fn.c_str(), "rb");
      fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
      vector<ORec> v(sz / sizeof(ORec));
      if (!v.empty() && fread(v.data(), sizeof(ORec), v.size(), f) != v.size()) { fprintf(stderr, "read error\n"); return 1; }
      fclose(f); remove(fn.c_str());
      sort(v.begin(), v.end(), [](const ORec& x, const ORec& y) { return x.h < y.h || (x.h == y.h && x.id < y.id); });
      for (size_t s = 0; s < v.size();) {
        size_t e = s; while (e < v.size() && v[e].h == v[s].h) e++;
        orbits++; hist[e - s]++;
        if (v[s].minlen <= shortkeys) {
          u8 a1[64], b1[64]; int n1, m1; decode2(E.keys[v[s].id], a1, n1, b1, m1);
          OrbitResult o2; aut_canon(a1, n1, b1, m1, levelcap, o2);
          u8 k1[64], k2[64]; int q1, q2; decode2(o2.key, k1, q1, k2, q2);
          printf("SHORTKEY %d %s %s frame %s state %u\n", v[s].minlen, wstr(k1, q1).c_str(), wstr(k2, q2).c_str(), mstr(from16(v[s].m)).c_str(), v[s].id);
        }
        if (e - s > 1) multi++;
        Mat M0 = from16(v[s].m);
        for (size_t q = s + 1; q < e; q++) {
          Mat Mq = from16(v[q].m);
          Mat R = mmul(minv(Mq), M0);  // maps state v[s] to state v[q]
          coinc++;
          if (!in_ref(R)) {
            coinc_out++;
            string ms = mstr(R);
            if (outmats_orbit.size() < 100000 && !outmats_orbit.count(ms)) {
              outmats_orbit.insert(ms);
              u8 a1[64], b1[64], a2[64], b2[64]; int n1, m1, n2, m2;
              decode2(E.keys[v[s].id], a1, n1, b1, m1); decode2(E.keys[v[q].id], a2, n2, b2, m2);
              hits.push_back({"ORBIT", ms + " from " + to_string(v[s].id) + " " + wstr(a1, n1) + " " + wstr(b1, m1) + " to " + to_string(v[q].id) + " " + wstr(a2, n2) + " " + wstr(b2, m2)});
            }
          }
        }
        s = e;
      }
    }
    printf("orbit analysis: %zu orbits, %zu with >1 member, %zu coincidences, %zu with matrix outside ref (%zu distinct matrices)\n", orbits, multi, coinc, coinc_out, outmats_orbit.size());
    printf("orbit size histogram:"); for (auto& kv : hist) printf(" %zu:%zu", kv.first, kv.second); printf("\n");
  }
  size_t tgroups = 0, tmulti = 0, tco = 0, tco_out = 0; set<string> outmats_torus;
  if (do_torus) {
    for (int k = 0; k < nbuckets; k++) {
      string fn = tmp + "/tor_" + to_string(k) + ".bin";
      FILE* f = fopen(fn.c_str(), "rb");
      fseek(f, 0, SEEK_END); long sz = ftell(f); fseek(f, 0, SEEK_SET);
      vector<TRec> v(sz / sizeof(TRec));
      if (!v.empty() && fread(v.data(), sizeof(TRec), v.size(), f) != v.size()) { fprintf(stderr, "read error\n"); return 1; }
      fclose(f); remove(fn.c_str());
      sort(v.begin(), v.end(), [](const TRec& x, const TRec& y) { return x.h < y.h || (x.h == y.h && x.id < y.id); });
      for (size_t s = 0; s < v.size();) {
        size_t e = s; while (e < v.size() && v[e].h == v[s].h) e++;
        tgroups++; if (e - s > 1) tmulti++;
        Mat T0 = from16(v[s].m);  // theta0^{-1}
        for (size_t q = s + 1; q < e; q++) {
          if (v[q].P != v[s].P || v[q].Q != v[s].Q) continue;
          Mat Tq = from16(v[q].m);
          Mat R = mmul(minv(Tq), T0);  // theta_q theta_0^{-1} (up to sign)
          tco++;
          if (!in_ref(R)) {
            tco_out++;
            string ms = mstr(R);
            if (!outmats_torus.count(ms)) {
              outmats_torus.insert(ms);
              u8 a1[64], b1[64], a2[64], b2[64]; int n1, m1, n2, m2;
              decode2(E.keys[v[s].id], a1, n1, b1, m1); decode2(E.keys[v[q].id], a2, n2, b2, m2);
              hits.push_back({"TORUS", ms + " T(" + to_string(v[s].P) + "," + to_string(v[s].Q) + ") from " + to_string(v[s].id) + " rel " + to_string(v[s].rel) + " " + wstr(a1, n1) + " " + wstr(b1, m1) + " to " + to_string(v[q].id) + " rel " + to_string(v[q].rel) + " " + wstr(a2, n2) + " " + wstr(b2, m2)});
            }
          }
        }
        s = e;
      }
    }
    printf("torus-frozen analysis: %zu partner classes, %zu with >1 member, %zu coincidences, %zu outside ref (%zu distinct matrices)\n", tgroups, tmulti, tco, tco_out, outmats_torus.size());
  }
  // group generated by everything outside ref together with ref
  {
    vector<Mat> gens = REF;
    auto parse_m = [](const string& s) { long long a, b, c, d; sscanf(s.c_str(), "[[%lld,%lld],[%lld,%lld]]", &a, &b, &c, &d); return Mat{a, b, c, d}; };
    for (auto& s : outmats_orbit) gens.push_back(parse_m(s));
    for (auto& s : outmats_torus) gens.push_back(parse_m(s));
    for (auto& s : stab_seen) gens.push_back(parse_m(s));
    for (auto& s : hidden_seen) gens.push_back(parse_m(s));
    vector<Mat> cl = closure(gens, 24);
    printf("group generated by ref and all recovered matrices: %s (closure size %zu%s)\n", cl.size() > 12 ? "INFINITE (exceeds 12, the maximal order of a finite subgroup of GL2(Z))" : "finite", cl.size(), cl.size() > 24 ? "+" : "");
  }
  int printed = 0;
  for (auto& h : hits) { if (printed++ >= maxprint) break; printf("HIT %s %s\n", h.first.c_str(), h.second.c_str()); }
  printf("total hits %zu\n", hits.size());
  return 0;
}
