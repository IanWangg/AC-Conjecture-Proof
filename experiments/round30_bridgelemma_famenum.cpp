// round30_bridgelemma_famenum.cpp -- Round 30, track bridgelemma.  New code; word utilities and the
// torus recognition / torus key follow experiments/round26_families_skeleton.cpp (copied, so that
// keys are computed by literally the same function), the Gbar arithmetic is new.
//
// EXACT ENUMERATION OF THE SHORT STATES OF A TORUS FAMILY ("family teleport").
//
// A torus family V = Fam(x^P y^Q, c0) with frame Phi_V (gamma_V(V) inside the AC class C_U,
// mu(gamma_V) = Phi_V) is given by its standard partner c0.  Its states, up to Aut(F2), are the
// pairs (r, s) with r Aut-equivalent to x^P y^Q and key(r, s) = key(c0), where key is the exact
// conjugacy invariant in G_{P,Q} (necklace in Gbar = Z/P * Z/Q plus chi = Q e_x - P e_y,
// normalised over inversion and iota), see round26_families_skeleton.cpp.
//
// This program lists, for a cap C, EVERY pair (r, s) of cyclic words with |r| + |s| <= C, r of type
// T(Q,P) (one representative per class under the 8 signed letter permutations), s cyclically
// reduced, and key(r, s) = key(c0).  Hence it lists (up to the signed permutations) every state of
// canonical length <= C in the Aut-orbit set of V, whatever the length of the AC paths inside V
// that join them: membership in V is one frozen move with an arbitrary conjugator and an
// arbitrary element of the normal closure (round26 report, Lemma 1.2).
//
// For each such pair it prints the seed line "r,s a,b,c,d" with [[a,b],[c,d]] = Phi_V * mu(phi),
// phi = the normalising automorphism (phi(r) ~ (x^P y^Q)^{+-1}): then gamma_V phi (r,s) lies in
// V up to iota (frame -Phi_V mu(phi), equal modulo +-I), so gamma_V phi (r, s) ~AC U.  These lines
// are valid roots for round25_c4_orbit.cpp --seeds (frames modulo +-I and modulo the family
// stabiliser, which lies in every reference group used).
//
// Method.  phi is found as in torus_type (Whitehead reduction, then BFS on the minimal level set),
// but the generator sequence is recorded and composed on the words x, y (free reduction only), so
// g = pi(phi(x)), h = pi(phi(y)) are exact elements of Gbar and pi(phi(s)) = s(g, h).  The words s
// are generated as necklaces (FKM algorithm, cyclically reduced), with an incremental normal form
// of s(g, h) (stack of syllables with an undo log).  A leaf passes the cheap filters chi(phi(s)) =
// +-1 and ||s(g,h)||_cyc = L0, and then the key of the actual word phi(s) is computed with
// torus_inv and compared with key(c0).  The cheap filters are necessary conditions, so nothing is
// lost: the reported set is exactly the set described above.
//
// Build: g++ -O2 -march=native -std=c++17 -o famenum round30_bridgelemma_famenum.cpp
// Usage: famenum --fam "P,Q,c0,a,b,c,d" --cap C [--rmax N] [--rmin N] [--out FILE] [--selftest]
//        (P > Q: relator x^P y^Q; c0 the standard partner; a,b,c,d the frame Phi_V)
#include <bits/stdc++.h>
using namespace std;
typedef uint8_t u8; typedef int64_t i64; typedef vector<u8> W;

static inline u8 INV(u8 l) { return l ^ 1; }
static const char LC[4] = {'x', 'X', 'y', 'Y'};
static string w2s(const W& w) { string r; for (u8 l : w) r += LC[l]; return r; }
static W s2w(const string& s) { W w; for (char c : s) { int l = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; if (l < 0) { fprintf(stderr, "bad letter\n"); exit(1); } w.push_back((u8)l); } return w; }
static void free_reduce(W& s) { size_t m = 0; for (size_t i = 0; i < s.size(); i++) { if (m > 0 && s[m - 1] == INV(s[i])) m--; else s[m++] = s[i]; } s.resize(m); }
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
static W canon_cyc(const W& s) { W a = rotate_to(s, least_rot(s)); W iv = inverse(s); W b = rotate_to(iv, least_rot(iv)); return a <= b ? a : b; }

struct M2 { i64 a, b, c, d; };
static inline M2 mul(const M2& p, const M2& q) { return {p.a*q.a + p.b*q.c, p.a*q.b + p.b*q.d, p.c*q.a + p.d*q.c, p.c*q.b + p.d*q.d}; }
static const M2 I2 = {1, 0, 0, 1};
static string mstr(const M2& m) { char b[200]; snprintf(b, sizeof b, "[[%lld,%lld],[%lld,%lld]]", (long long)m.a, (long long)m.b, (long long)m.c, (long long)m.d); return b; }

// Whitehead maps (rank 2): 0: x->xy  1: x->xY  2: y->yx  3: y->yX  (as in round26_families_skeleton.cpp)
static const u8 NONE = 255;
static const u8 WS[4][4][2] = {
  {{0, 2}, {3, 1}, {2, NONE}, {3, NONE}},
  {{0, 3}, {2, 1}, {2, NONE}, {3, NONE}},
  {{0, NONE}, {1, NONE}, {2, 0}, {1, 3}},
  {{0, NONE}, {1, NONE}, {2, 1}, {0, 3}},
};
static const M2 WM[4] = {{1, 0, 1, 1}, {1, 0, -1, 1}, {1, 1, 0, 1}, {1, -1, 0, 1}};
static W wh_subst(int k, const W& s) { W o; o.reserve(2 * s.size()); for (u8 l : s) { o.push_back(WS[k][l][0]); if (WS[k][l][1] != NONE) o.push_back(WS[k][l][1]); } return o; }
static W wh_image(int k, const W& s) { W o = wh_subst(k, s); cyc_reduce(o); return o; }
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
static W gen_image(int g, const W& s) { return g < 4 ? wh_image(g, s) : sp_image(GSP[g - 4], s); }
// generator applied to a word as a homomorphism, free reduction only (g in 0..6, or 100+p for SPS[p])
static W gen_subst(int g, const W& s) { W o = g >= 100 ? sp_image(g - 100, s) : (g < 4 ? wh_subst(g, s) : sp_image(GSP[g - 4], s)); free_reduce(o); return o; }
static M2 gen_mat(int g) { return g >= 100 ? SPS[g - 100].M : gmat(g); }

// torus normaliser with the generator sequence recorded.  Returns ok, P, Q and the sequence seq
// (to be applied in order); phi = seq[last] o ... o seq[0] maps r to a rotation of (x^P y^Q)^{+-1}.
struct Norm { bool ok = false; int P = 0, Q = 0; vector<int> seq; };
static Norm torus_norm(const W& r0) {
  Norm R; W a = r0; cyc_reduce(a);
  vector<int> seq;
  for (;;) {
    int d[4]; wh_deltas(a, d);
    int best = -1, bd = 0; for (int k = 0; k < 4; k++) if (d[k] < bd) { bd = d[k]; best = k; }
    if (best < 0) break;
    W a2 = wh_image(best, a);
    if (a2.size() >= a.size()) { fprintf(stderr, "delta mismatch\n"); exit(3); }
    a.swap(a2); seq.push_back(best);
  }
  struct Node { W r; int par; int g; };
  vector<Node> Qv; set<W> seen;
  Qv.push_back({a, -1, -1}); seen.insert(canon_cyc(a));
  for (size_t qi = 0; qi < Qv.size() && qi < 20000; qi++) {
    W rr = Qv[qi].r;
    int n = (int)rr.size();
    int nsyl = 0; for (int i = 0; i < n; i++) if ((rr[i] >> 1) != (rr[(i + n - 1) % n] >> 1)) nsyl++;
    if (nsyl == 2) {
      int ex = 0, ey = 0; for (u8 l : rr) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; }
      int P = max(abs(ex), abs(ey)), Qq = min(abs(ex), abs(ey));
      if (Qq >= 2 && abs(ex) + abs(ey) == n) {
        W target; for (int i = 0; i < P; i++) target.push_back(0); for (int i = 0; i < Qq; i++) target.push_back(2);
        W ct = canon_cyc(target);
        for (int p = 0; p < 8; p++) {
          W im = sp_image(p, rr);
          if (canon_cyc(im) == ct) {
            vector<int> path; for (int q = (int)qi; Qv[q].par >= 0; q = Qv[q].par) path.push_back(Qv[q].g);
            reverse(path.begin(), path.end());
            for (int g : path) seq.push_back(g);
            seq.push_back(100 + p);
            R.ok = true; R.P = P; R.Q = Qq; R.seq = seq; return R;
          }
        }
      }
    }
    for (int g = 0; g < 7; g++) {
      if (g < 4) { int d[4]; wh_deltas(rr, d); if (d[g] != 0) continue; }
      W o0 = gen_image(g, rr);
      if ((int)o0.size() != n) continue;
      W c = canon_cyc(o0);
      if (seen.count(c)) continue;
      seen.insert(c);
      Qv.push_back({o0, (int)qi, g});
    }
  }
  return R;
}

// exact torus key (copied from round26_families_skeleton.cpp)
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
static vector<string> split(const string& s, char c) { vector<string> r; string cur; for (char ch : s) { if (ch == c) { r.push_back(cur); cur.clear(); } else cur += ch; } r.push_back(cur); return r; }

// ------------------------------------------------------------------ Gbar = Z/P * Z/Q, syllable stacks
static int GP, GQ;
struct Syl { u8 f; u8 e; };   // factor 0 (order GP) or 1 (order GQ), exponent 1..ord-1
static inline int ordf(int f) { return f == 0 ? GP : GQ; }
static vector<Syl> gbar_nf(const W& w) {   // linear normal form of the image of the word w (x -> a, y -> b)
  vector<Syl> st;
  for (u8 l : w) {
    int f = l >> 1, e = (l & 1) ? ordf(f) - 1 : 1;
    if (!st.empty() && st.back().f == f) { int ne = (st.back().e + e) % ordf(f); if (ne == 0) st.pop_back(); else st.back().e = (u8)ne; }
    else st.push_back({(u8)f, (u8)e});
  }
  return st;
}
static vector<Syl> gbar_inv(const vector<Syl>& v) { vector<Syl> o; for (int i = (int)v.size() - 1; i >= 0; i--) o.push_back({v[i].f, (u8)(ordf(v[i].f) - v[i].e)}); return o; }

static const int MAXST = 4096;
struct Stack {
  Syl s[MAXST]; int len = 0;
  // push the normal form E; record undo information in (save, nsave, len0)
  inline void push(const Syl* E, int m, Syl* save, int& nsave, int& len0) {
    len0 = len;
    int lo = len - m - 1; if (lo < 0) lo = 0;
    nsave = len - lo; for (int i = 0; i < nsave; i++) save[i] = s[lo + i];
    int i = 0;
    while (i < m && len > 0 && s[len - 1].f == E[i].f) {
      int ne = (s[len - 1].e + E[i].e) % ordf(E[i].f);
      if (ne == 0) { len--; i++; }
      else { s[len - 1].e = (u8)ne; i++; break; }
    }
    for (; i < m; i++) s[len++] = E[i];
    if (len >= MAXST - 64) { fprintf(stderr, "stack overflow\n"); exit(4); }
  }
  inline void undo(const Syl* save, int nsave, int len0) { int lo = len0 - nsave; for (int i = 0; i < nsave; i++) s[lo + i] = save[i]; len = len0; }
  // cyclic syllable length of the stored element
  inline int cyclen() const {
    int lo = 0, hi = len - 1;
    while (hi > lo && s[lo].f == s[hi].f) {
      int ne = (s[lo].e + s[hi].e) % ordf(s[lo].f);
      if (ne == 0) { lo++; hi--; }
      else return hi - lo;   // merged into one syllable
    }
    return hi - lo + 1;
  }
};

// ------------------------------------------------------------------ the enumeration
static int CAP, NMAX;
static Stack ST;
static vector<Syl> IMG[4];     // images of x, X, y, Y in Gbar
static int MAXIMG;
static i64 ALPHA, BETA, AMAX;  // chi(phi(s)) = ALPHA e_x(s) + BETA e_y(s)
static int L0;                 // cyclic length of key(c0)
static vector<int> KEY0;
static vector<int> SEQ;        // phi
static int PP, QQ;
static u8 A[64];
static i64 nodes = 0, leaves = 0, chiok = 0, lenok = 0, sols = 0;
static vector<pair<W, W>> SOLS;
static W CURR;
static Syl SAVE[64][64]; static int NSAVE[64], LEN0[64];
static int EX = 0, EY = 0;
static int NCUR;

static W apply_phi(const W& s) { W o = s; for (int g : SEQ) o = gen_subst(g, o); return o; }

static void leaf() {
  leaves++;
  i64 chi = ALPHA * EX + BETA * EY;
  if (chi != 1 && chi != -1) return;
  chiok++;
  if (ST.cyclen() != L0) return;
  lenok++;
  W s(A + 1, A + 1 + NCUR);
  W ps = apply_phi(s); cyc_reduce(ps);
  vector<int> k = torus_inv(ps, PP, QQ);
  if (k == KEY0) { sols++; SOLS.push_back({CURR, s}); }
}
static inline void pushlet(int t, u8 c) {
  ST.push(IMG[c].data(), (int)IMG[c].size(), SAVE[t], NSAVE[t], LEN0[t]);
  if (c == 0) EX++; else if (c == 1) EX--; else if (c == 2) EY++; else EY--;
}
static inline void poplet(int t, u8 c) {
  ST.undo(SAVE[t], NSAVE[t], LEN0[t]);
  if (c == 0) EX--; else if (c == 1) EX++; else if (c == 2) EY--; else EY++;
}
// FKM: a[1..n], t current position, p current period; alphabet 0..3; reduced (no a[t] = INV(a[t-1]))
static void gen(int t, int p) {
  nodes++;
  if (t > NCUR) {
    if (NCUR % p == 0 && A[NCUR] != INV(A[1])) leaf();
    return;
  }
  // chi pruning: remaining letters r = NCUR - t + 1
  i64 chi = ALPHA * EX + BETA * EY; i64 rem = NCUR - t + 1;
  if (llabs(chi) - rem * AMAX > 1) return;
  u8 c = A[t - p];
  if (!(t > 1 && c == INV(A[t - 1]))) { A[t] = c; pushlet(t, c); gen(t + 1, p); poplet(t, c); }
  for (u8 j = c + 1; j < 4; j++) {
    if (t > 1 && j == INV(A[t - 1])) continue;
    A[t] = j; pushlet(t, j); gen(t + 1, t); poplet(t, j);
  }
}

int main(int argc, char** argv) {
  init_sps();
  string fam, out; int rmax = -1, rmin = 0; bool selftest = false;
  CAP = 20;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--fam") fam = nx();
    else if (a == "--cap") CAP = stoi(nx());
    else if (a == "--rmax") rmax = stoi(nx());
    else if (a == "--rmin") rmin = stoi(nx());
    else if (a == "--out") out = nx();
    else if (a == "--selftest") selftest = true;
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (selftest) {
    // phi of the normaliser must map r to a rotation of (x^P y^Q)^{+-1}; the transported word must
    // have the same key as with the cyclic-word pipeline of round26 (checked on U18a's relators)
    for (string pr : {"xxxyXXy,xyyyyyyxYYY", "xxxxYXXXY,xyyyxYYYYYY", "xxxxyXy,xyyyxYY"}) {
      auto v = split(pr, ','); W r = s2w(v[0]), s = s2w(v[1]);
      for (int t = 0; t < 2; t++) {
        W rr = t ? s : r, ss = t ? r : s;
        Norm N = torus_norm(rr); if (!N.ok) { printf("%s: not torus\n", w2s(rr).c_str()); continue; }
        SEQ = N.seq; W pr2 = apply_phi(rr); cyc_reduce(pr2); W ps = apply_phi(ss); cyc_reduce(ps);
        M2 T = I2; for (int g : SEQ) T = mul(gen_mat(g), T);
        printf("r=%s T(%d,%d) phi(r)=%s key(phi(s))=%s mu(phi)=%s\n", w2s(rr).c_str(), N.Q, N.P, w2s(pr2).c_str(), vstr(torus_inv(ps, N.P, N.Q)).c_str(), mstr(T).c_str());
      }
    }
    return 0;
  }
  auto fv = split(fam, ',');
  if (fv.size() != 7) { fprintf(stderr, "--fam P,Q,c0,a,b,c,d\n"); return 1; }
  PP = stoi(fv[0]); QQ = stoi(fv[1]); W c0 = s2w(fv[2]); cyc_reduce(c0);
  M2 Phi = {stoll(fv[3]), stoll(fv[4]), stoll(fv[5]), stoll(fv[6])};
  GP = PP; GQ = QQ;
  KEY0 = torus_inv(c0, PP, QQ);
  L0 = (KEY0.size() > 4 && KEY0[2] == 2) ? (int)KEY0.size() - 4 : (KEY0[2] == 1 ? 1 : 0);
  printf("# round30_bridgelemma_famenum fam=%s cap=%d key=%s L0=%d\n", fam.c_str(), CAP, vstr(KEY0).c_str(), L0);
  if (rmax < 0) rmax = CAP - 1;
  // 1. torus words of type (P,Q) of length <= rmax, one per signed-permutation class
  vector<W> words;
  {
    W st; for (int i = 0; i < PP; i++) st.push_back(0); for (int i = 0; i < QQ; i++) st.push_back(2);
    unordered_set<string> seen; vector<W> q; W cc = canon_cyc(st);
    seen.insert(string(cc.begin(), cc.end())); q.push_back(cc);
    for (size_t i = 0; i < q.size(); i++) {
      W cur = q[i];
      for (int g = 0; g < 7; g++) {
        W o = gen_image(g, cur);
        if ((int)o.size() > rmax || o.empty()) continue;
        W c = canon_cyc(o); string k(c.begin(), c.end());
        if (seen.insert(k).second) q.push_back(c);
      }
    }
    set<W> reps;
    for (auto& w : q) { W best = w; for (int p = 1; p < 8; p++) { W c = canon_cyc(sp_image(p, w)); if (c < best) best = c; } reps.insert(best); }
    for (auto& w : reps) if ((int)w.size() >= rmin) words.push_back(w);
    sort(words.begin(), words.end(), [](const W& a, const W& b) { return a.size() != b.size() ? a.size() < b.size() : a < b; });
    printf("# T(%d,%d) words of length <= %d: %zu (signed-permutation classes: %zu, used: %zu)\n", QQ, PP, rmax, q.size(), reps.size(), words.size());
  }
  FILE* fo = out.empty() ? stdout : fopen(out.c_str(), "w");
  auto t0 = chrono::steady_clock::now();
  i64 tot = 0;
  map<int, i64> byrlen;
  for (auto& r : words) {
    int nmax = CAP - (int)r.size(); if (nmax < 1) continue;
    Norm N = torus_norm(r);
    if (!N.ok || N.P != PP || N.Q != QQ) { fprintf(stderr, "normaliser failed for %s\n", w2s(r).c_str()); return 3; }
    SEQ = N.seq;
    { W pr = apply_phi(r); cyc_reduce(pr); W st; for (int i = 0; i < PP; i++) st.push_back(0); for (int i = 0; i < QQ; i++) st.push_back(2);
      if (canon_cyc(pr) != canon_cyc(st)) { fprintf(stderr, "phi(r) = %s is not x^P y^Q\n", w2s(pr).c_str()); return 3; } }
    M2 T = I2; for (int g : SEQ) T = mul(gen_mat(g), T);
    // images of x, y
    W px = apply_phi(s2w("x")), py = apply_phi(s2w("y"));
    IMG[0] = gbar_nf(px); IMG[1] = gbar_inv(IMG[0]); IMG[2] = gbar_nf(py); IMG[3] = gbar_inv(IMG[2]);
    // consistency: ab(phi(x)) = column 1 of T etc.
    { int ex = 0, ey = 0; for (u8 l : px) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; } if (ex != T.a || ey != T.c) { fprintf(stderr, "matrix mismatch x\n"); return 3; } }
    { int ex = 0, ey = 0; for (u8 l : py) { if (l == 0) ex++; else if (l == 1) ex--; else if (l == 2) ey++; else ey--; } if (ex != T.b || ey != T.d) { fprintf(stderr, "matrix mismatch y\n"); return 3; } }
    ALPHA = (i64)QQ * T.a - (i64)PP * T.c; BETA = (i64)QQ * T.b - (i64)PP * T.d; AMAX = max(llabs(ALPHA), llabs(BETA));
    MAXIMG = max(IMG[0].size(), IMG[2].size());
    if (MAXIMG > 60) { fprintf(stderr, "image too long for %s\n", w2s(r).c_str()); return 3; }
    CURR = r; SOLS.clear();
    i64 s0 = sols;
    for (NCUR = 1; NCUR <= nmax; NCUR++) { ST.len = 0; EX = EY = 0; A[0] = 0; gen(1, 1); }
    M2 F = mul(Phi, T);
    for (auto& pr : SOLS) fprintf(fo, "%s,%s %lld,%lld,%lld,%lld\n", w2s(pr.first).c_str(), w2s(pr.second).c_str(), (long long)F.a, (long long)F.b, (long long)F.c, (long long)F.d);
    fflush(fo);
    tot += sols - s0; byrlen[(int)r.size()] += sols - s0;
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fprintf(stderr, "r=%s |r|=%zu |g|=%zu |h|=%zu alpha,beta=%lld,%lld sols %lld  (nodes %lld, %.1fs)\n", w2s(r).c_str(), r.size(), IMG[0].size(), IMG[2].size(), (long long)ALPHA, (long long)BETA, (long long)(sols - s0), (long long)nodes, el);
  }
  double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("# nodes %lld leaves %lld chi-ok %lld length-ok %lld solutions %lld time %.1fs\n", (long long)nodes, (long long)leaves, (long long)chiok, (long long)lenok, (long long)sols, el);
  printf("# solutions by |r|:"); for (auto& kv : byrlen) printf(" %d:%lld", kv.first, (long long)kv.second); printf("\n");
  if (fo != stdout) fclose(fo);
  return 0;
}
