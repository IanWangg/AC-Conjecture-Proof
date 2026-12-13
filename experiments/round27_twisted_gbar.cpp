// round27_twisted_gbar.cpp -- Round 27, track `twisted`.  New code (copy-modify of round27_twisted_slopes.cpp).
//
// Gbar-ONLY SCAN AND CHI-LIFTS (report §4, problem (F1)).
//
// For a torus family V (type (P,Q), Gbar = Z/P * Z/Q, family Gbar-necklace of cbar, chi0 = chi(c_V) = +-1) and
// every twist slope u of height <= H (p = c(u) Christoffel word, q = left Farey parent; fourth quadrant via y->Y),
// find ALL (A,B) in Z^2 such that the cyclic word
//      W(A,B) = gam^A eta gam^B eta        (pbar = kap gam kap^-1, gam cyclically reduced, eta = kap^-1 qbar kap)
// has the family's Gbar-necklace (torus key with chi ignored), with n = A - B odd and |n| >= 3.  These are the
// T(2,|n|) words w = p^A q p^B q whose image in Gbar is conjugate to cbar^{+-1} up to iota/reversal:
// the "Gbar-solutions".  chi(w) = (A+B) chi(u) + 2 chi(q) = eps chi0 + m P Q; m = chi-defect; m = 0 <=> partner.
//
// Exactness (hyperbolic gam, L = |gam| >= 2).  Per-block locality (report Thm 3.2, steps 1-4, for ONE block):
// if block 0 (A != 0) keeps >= L+2 untouched syllables, W(A + sgn A, B) reduces to the same word with one
// period inserted in block 0 (length + L, block 2 unchanged), and the hypothesis persists; same for block 2.
//  (i) find K with: at the four corners (+-K, +-K) both blocks keep >= L+2 untouched syllables and the cyclic
//      length exceeds 2 ell = |cbar|; by induction the region {|A| >= K, |B| >= K} has length > |cbar|.
// (ii) for each |B| <= K scan A exactly (up from 0, down from -1, stop when block 0 keeps >= L+2 untouched
//      syllables and the length exceeds |cbar|); for each |A| <= K scan B likewise.  (i)+(ii) cover Z^2.
// Elliptic gam (one syllable of order m): A, B matter mod m only.
//
// Gamma-orbits.  sigma in Stab(pibar) (sigma = id on Gbar) maps Gbar-solutions to Gbar-solutions (slope
// mu(sigma) u, same Gbar image, chi changed by PQ delta; report Thm 4.1).  Gamma0' = <A=[[1,P],[0,1]],
// B=[[1,0],[Q,1]]> (+ S = diag(1,-1) if Q = 2) lies in Gamma = mu(Stab pibar) (explicit automorphisms
// y->y x^P, x->x y^Q, y->Y).  Each slope is reduced to a canonical representative modulo Gamma0' by ping-pong
// (fundamental domain 2/Q <= |u1/u2| <= P/2, boundary points identified, |.| if Q = 2; cusps (1,0), (0,1)).
//
// Exact chi-lifts (--exactlift; report Theorem 4.6): reduce v = ab(w) into F by G; then sigma(w) (sigma in Stab0)
// can be a partner only if mu(sigma) = s^-1 N0^-1 G, N0 in {I} (Q >= 3) or {I, S, S B^-1, B^-1} (Q = 2), s in
// Stab(+-rho0) = {I} (Q >= 3) or {I, betabar_P} (Q = 2); every candidate is tested.
//
// Chi-lifts (--lift N).  For every Gbar-solution w (slope u, v = ab w) and every M in Gamma0' with ||M|| <= N:
// sigma(w) is a T(2,.) word with the same Gbar image and chi = chi(Mv); it is a PARTNER iff the full key
// matches, i.e. chi(Mv) = e chi0 with key(c, e chi0) = family key.  Its slope is Mu and its reflection
// M rho_w M^-1 (report Thm 4.1(b)).  Every such lift is a genuine partner (Gamma0' is proved to lie in Gamma).
//
// Build: g++ -O2 -march=native -std=c++17 -o r27gbar experiments/round27_twisted_gbar.cpp
// Usage: r27gbar --families FILE --H N [--ref none|d6|"a,b,c,d;..."] [--exactlift] [--lift NORM] [--maxK K]
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef int64_t i64;

// ------------------------------------------------------------------ 2x2 integer matrices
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

// ------------------------------------------------------------------ normal forms in Z/P * Z/Q
static int P, Q;
struct Syl { int g, e; };            // g = 0 (x) or 1 (y), e in [1, m_g - 1]
typedef vector<Syl> NF;
static inline int modg(int g) { return g == 0 ? P : Q; }
static inline int md(int g, ll e) { ll m = modg(g); return (int)(((e % m) + m) % m); }
static inline void app(NF& a, Syl s) {
  if (s.e == 0) return;
  if (!a.empty() && a.back().g == s.g) { int e = md(s.g, (ll)a.back().e + s.e); if (e == 0) a.pop_back(); else a.back().e = e; }
  else a.push_back(s);
}
static NF nfmul(const NF& a, const NF& b) { NF r = a; r.reserve(a.size() + b.size()); for (auto& s : b) app(r, s); return r; }
static NF nfinv(const NF& a) { NF r; r.reserve(a.size()); for (size_t i = a.size(); i-- > 0;) r.push_back({a[i].g, md(a[i].g, -(ll)a[i].e)}); return r; }
static NF nfeps_y(const NF& a) { NF r = a; for (auto& s : r) if (s.g == 1) s.e = md(1, -(ll)s.e); return r; }   // image of y -> Y
static NF nfpow(const NF& a, ll k) { NF r; if (k == 0) return r; NF b = k > 0 ? a : nfinv(a); ll n = k > 0 ? k : -k; for (ll i = 0; i < n; i++) for (auto& s : b) app(r, s); return r; }
static NF nf_of_word(const string& w) { NF r; for (char c : w) { if (c == 'x') app(r, {0, md(0, 1)}); else if (c == 'X') app(r, {0, md(0, -1)}); else if (c == 'y') app(r, {1, md(1, 1)}); else app(r, {1, md(1, -1)}); } return r; }
// w = k * gam * k^-1 with gam cyclically reduced
static void cyc_conj(const NF& w, NF& k, NF& gam) {
  k.clear(); size_t lo = 0, hi = w.size();
  while (hi - lo >= 2 && w[lo].g == w[hi - 1].g) {
    int e = md(w[lo].g, (ll)w[lo].e + w[hi - 1].e);
    if (e == 0) { k.push_back(w[lo]); lo++; hi--; }
    else {   // w = s1 w' s2 ; gam = w' (s2 s1), k += s1
      k.push_back(w[lo]);
      gam.assign(w.begin() + lo + 1, w.begin() + hi - 1); gam.push_back({w[lo].g, e});
      return;
    }
  }
  gam.assign(w.begin() + lo, w.begin() + hi);
}
// key of a cyclically reduced syllable list with given chi (mirror of torus_inv / torus_inv_one)
static vector<int> inv_one(const NF& syl, ll chi) {
  if (chi > INT_MAX || chi < INT_MIN) { fprintf(stderr, "chi overflow\n"); exit(3); }
  if (syl.empty()) return {0, (int)chi};
  if (syl.size() == 1) return {1, (int)chi, syl[0].g, syl[0].e};
  NF s = syl; if (s[0].g != 0) rotate(s.begin(), s.begin() + 1, s.end());
  vector<int> seq; for (auto& x : s) seq.push_back(x.e);
  vector<int> best; size_t k = seq.size() / 2;
  for (size_t r = 0; r < k; r++) { vector<int> v(seq.begin() + 2 * r, seq.end()); v.insert(v.end(), seq.begin(), seq.begin() + 2 * r); if (best.empty() || v < best) best = v; }
  vector<int> out = {2, (int)chi}; out.insert(out.end(), best.begin(), best.end()); return out;
}
static vector<int> key_cyc(const NF& syl, ll chi) {
  NF rv(syl.rbegin(), syl.rend()), ng = syl, inv = rv;
  for (auto& s : ng) s.e = md(s.g, -(ll)s.e);
  for (auto& s : inv) s.e = md(s.g, -(ll)s.e);
  vector<int> best = inv_one(syl, chi);
  auto c1 = inv_one(inv, -chi); if (c1 < best) best = c1;   // inverse
  auto c2 = inv_one(ng, -chi); if (c2 < best) best = c2;    // iota
  auto c3 = inv_one(rv, chi); if (c3 < best) best = c3;     // reverse
  vector<int> key = {P, Q}; key.insert(key.end(), best.begin(), best.end()); return key;
}
static string vstr(const vector<int>& v) { string r; for (size_t i = 0; i < v.size(); i++) { if (i) r += ","; r += to_string(v[i]); } return r; }

// ------------------------------------------------------------------ free-group words (independent re-check)
static string winv(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = (c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'); return r; }
static string fred(const string& w) { string s; for (char c : w) { if (!s.empty() && s.back() != c && toupper(s.back()) == toupper(c)) s.pop_back(); else s.push_back(c); } return s; }
static string cycred(const string& w) { string s = fred(w); size_t lo = 0, hi = s.size(); while (hi - lo >= 2 && s[lo] != s[hi - 1] && toupper(s[lo]) == toupper(s[hi - 1])) { lo++; hi--; } return s.substr(lo, hi - lo); }
static string wpow(const string& w, ll k) { string b = k >= 0 ? w : winv(w); string r; for (ll i = 0; i < (k >= 0 ? k : -k); i++) r += b; return fred(r); }
// word-based key, literal port of round26_families_skeleton.cpp torus_inv_one / torus_inv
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
// torus type by Whitehead reduction (cyclic words): returns (P',Q') with P'>Q'>=2 if w ~ Aut-image of x^P' y^Q',
// (1,0) if primitive, (0,0) otherwise.  Rank-2 Whitehead maps up to inner automorphisms + signed permutations.
static string wh_apply(int k, const string& s) {
  // 0: x->xy 1: x->xY 2: y->yx 3: y->yX
  string o;
  for (char c : s) {
    if (k == 0) { if (c == 'x') o += "xy"; else if (c == 'X') o += "YX"; else o += c; }
    else if (k == 1) { if (c == 'x') o += "xY"; else if (c == 'X') o += "yX"; else o += c; }
    else if (k == 2) { if (c == 'y') o += "yx"; else if (c == 'Y') o += "XY"; else o += c; }
    else { if (c == 'y') o += "yX"; else if (c == 'Y') o += "xY"; else o += c; }
  }
  return cycred(o);
}
static string canon_cyc_s(const string& s) {
  string best; auto consider = [&](const string& t) { for (size_t i = 0; i < t.size(); i++) { string r = t.substr(i) + t.substr(0, i); if (best.empty() || r < best) best = r; } };
  consider(s); consider(winv(s)); return best;
}
static pair<int, int> torus_type_word(const string& w0) {
  string a = cycred(w0);
  for (;;) { bool imp = false; for (int k = 0; k < 4; k++) { string b = wh_apply(k, a); if (b.size() < a.size()) { a = b; imp = true; break; } } if (!imp) break; }
  if (a.size() == 1) return {1, 0};
  // explore the minimal level set under length-preserving Whitehead maps and signed permutations
  set<string> seen; vector<string> qv; qv.push_back(a); seen.insert(canon_cyc_s(a));
  for (size_t i = 0; i < qv.size() && i < 20000; i++) {
    const string cur = qv[i];
    int nsyl = 0; int n = (int)cur.size();
    for (int j = 0; j < n; j++) if (toupper(cur[j]) != toupper(cur[(j + n - 1) % n])) nsyl++;
    if (nsyl == 2) {
      ll ex = 0, ey = 0; for (char c : cur) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
      ll A = max(llabs(ex), llabs(ey)), B = min(llabs(ex), llabs(ey));
      if (B >= 2 && llabs(ex) + llabs(ey) == n) return {(int)A, (int)B};
    }
    vector<string> nb;
    for (int k = 0; k < 4; k++) { string b = wh_apply(k, cur); if (b.size() == cur.size()) nb.push_back(b); }
    string sw = cur; for (auto& c : sw) c = (c == 'x' ? 'y' : c == 'X' ? 'Y' : c == 'y' ? 'x' : 'X'); nb.push_back(sw);
    string ex = cur; for (auto& c : ex) c = (c == 'x' ? 'X' : c == 'X' ? 'x' : c); nb.push_back(ex);
    for (auto& b : nb) { string cb = canon_cyc_s(b); if (seen.insert(cb).second) qv.push_back(b); }
  }
  return {0, 0};
}

// ------------------------------------------------------------------ Christoffel words (positive quadrant)
// c(1,0) = x, c(0,1) = y, c(u'+u'') = c(u') c(u'') for Farey neighbours u' (lower slope) and u''.
static string christoffel(ll a, ll b) {    // a x's, b y's, gcd = 1, a,b >= 0
  if (a == 1 && b == 0) return "x";
  if (a == 0 && b == 1) return "y";
  // walk the Stern-Brocot tree
  ll la = 1, lb = 0, ra = 0, rb = 1; string L = "x", R = "y";
  for (;;) {
    ll ma = la + ra, mb = lb + rb; string M = L + R;
    if (ma == a && mb == b) return M;
    // compare slope b/a with mb/ma: if b*ma < mb*a, target is on the left (lower slope)
    if ((__int128)b * ma < (__int128)mb * a) { ra = ma; rb = mb; R = M; } else { la = ma; lb = mb; L = M; }
  }
}


// ------------------------------------------------------------------ family data
struct Family { string label; int P, Q; string rep; M2 Phi; vector<int> key, keyG; ll chi0; NF cbar; size_t ell2; };
struct GSol { ll u1, u2, q1, q2, A, B; ll chi; int nok; int eps[2]; ll m[2]; size_t clen; };

static int MAXK = 3000;
static long long g_undecided = 0, g_maxK = 0;

// cyclic reduction of a concatenation of blocks, with origin tracking (as in round27_twisted_slopes.cpp)
struct TS { int g, e; int blk; bool mod; };
static void reduce_blocks(const vector<const NF*>& blocks, NF& out, int& keep0, int& keep2) {
  static vector<TS> st; st.clear();
  for (int bi = 0; bi < (int)blocks.size(); bi++) for (auto& s : *blocks[bi]) {
    if (!st.empty() && st.back().g == s.g) {
      int e = md(s.g, (ll)st.back().e + s.e);
      if (e == 0) st.pop_back(); else { st.back().e = e; st.back().mod = true; }
    } else st.push_back({s.g, s.e, bi, false});
  }
  size_t lo = 0, hi = st.size();
  while (hi - lo >= 2 && st[lo].g == st[hi - 1].g) {
    int e = md(st[lo].g, (ll)st[lo].e + st[hi - 1].e);
    if (e == 0) { lo++; hi--; } else { st[lo].e = e; st[lo].mod = true; hi--; break; }
  }
  out.clear(); keep0 = keep2 = 0;
  for (size_t i = lo; i < hi; i++) { out.push_back({st[i].g, st[i].e}); if (!st[i].mod) { if (st[i].blk == 0) keep0++; else if (st[i].blk == 2) keep2++; } }
}

// test one (A,B); returns true if Gbar-solution (any n); fills c
static bool test_pair(const Family& F, const NF& gam, const NF& eta, ll A, ll B, NF& c, int& k0, int& k2) {
  NF b0 = nfpow(gam, A), b2 = nfpow(gam, B);
  reduce_blocks({&b0, &eta, &b2, &eta}, c, k0, k2);
  if (c.size() != F.cbar.size()) return false;
  return key_cyc(c, 0) == F.keyG;
}

static void record(const Family& F, ll u1, ll u2, ll q1, ll q2, ll A, ll B, const NF& c, vector<GSol>& out) {
  ll n = A - B; if (llabs(n) < 3 || (n % 2 == 0)) return;
  ll chiu = (ll)Q * u1 - (ll)P * u2, chiq = (ll)Q * q1 - (ll)P * q2;
  ll chi = (A + B) * chiu + 2 * chiq;
  GSol g{u1, u2, q1, q2, A, B, chi, 0, {0, 0}, {0, 0}, c.size()};
  for (int e = 1; e >= -1; e -= 2) {
    if (key_cyc(c, e * F.chi0) != F.key) continue;
    ll d = chi - e * F.chi0; if (d % ((ll)P * Q) != 0) continue;
    g.eps[g.nok] = e; g.m[g.nok] = d / ((ll)P * Q); g.nok++;
  }
  out.push_back(g);
}

static void scan_slope(const Family& F, ll u1, ll u2, const NF& gbar, const NF& hbar, ll q1, ll q2, vector<GSol>& out) {
  NF kap, gam; cyc_conj(gbar, kap, gam);
  NF eta = nfmul(nfmul(nfinv(kap), hbar), kap);
  NF c; int k0, k2;
  set<pair<ll, ll>> found;
  auto consider = [&](ll A, ll B) -> pair<int,int> {
    bool ok = test_pair(F, gam, eta, A, B, c, k0, k2);
    if (ok && found.insert({A, B}).second) record(F, u1, u2, q1, q2, A, B, c, out);
    return {k0, k2};
  };
  if (gam.size() <= 1) {
    ll m = 1; if (gam.size() == 1) { ll mg = modg(gam[0].g); m = mg / __gcd((ll)gam[0].e, mg); }
    // A, B mod m; record representatives with the smallest |n| >= 3 odd in each class pair
    ll chiu = (ll)Q * u1 - (ll)P * u2, chiq = (ll)Q * q1 - (ll)P * q2;
    for (ll A = 0; A < m; A++) for (ll B = 0; B < m; B++) {
      if (!test_pair(F, gam, eta, A, B, c, k0, k2)) continue;
      // first: representatives A + i m, B + j m with chi-defect 0 (genuine partners), if any:
      // (A + B + s m) chi(u) + 2 chi(q) = e chi0 with s = i + j; then n = A - B + s m - 2 j m
      bool got = false;
      for (int e = 1; e >= -1; e -= 2) {
        if (chiu == 0 || key_cyc(c, e * F.chi0) != F.key) continue;
        ll num = e * F.chi0 - 2 * chiq - (A + B) * chiu, den = m * chiu;
        if (num % den != 0) continue;
        ll sft = num / den, n0 = A - B + sft * m;
        if (((n0 % 2) + 2) % 2 == 0) continue;
        ll bestn = LLONG_MAX, bj = 0;
        for (ll j = -(llabs(n0) / (2 * m)) - 3; j <= (llabs(n0) / (2 * m)) + 3; j++) { ll n = n0 - 2 * j * m; if (llabs(n) >= 3 && llabs(n) < bestn) { bestn = llabs(n); bj = j; } }
        if (bestn == LLONG_MAX) continue;
        ll AA = A + (sft - bj) * m, BB = B + bj * m;
        if (found.insert({AA, BB}).second) record(F, u1, u2, q1, q2, AA, BB, c, out);
        got = true;
      }
      if (got) continue;
      // otherwise: shifts A + i m, B + j m giving odd n with |n| >= 3 minimal
      ll bestn = LLONG_MAX, bA = 0, bB = 0;
      for (ll i = -3; i <= 3; i++) for (ll j = -3; j <= 3; j++) { ll AA = A + i * m, BB = B + j * m, n = AA - BB; if (llabs(n) >= 3 && (n % 2 != 0) && llabs(n) < bestn) { bestn = llabs(n); bA = AA; bB = BB; } }
      if (bestn == LLONG_MAX) continue;
      if (found.insert({bA, bB}).second) record(F, u1, u2, q1, q2, bA, bB, c, out);
    }
    return;
  }
  ll L = (ll)gam.size(), cl = (ll)F.cbar.size();
  // (i) corners
  ll K = 1;
  for (;; K++) {
    if (K > MAXK) { g_undecided++; fprintf(stderr, "UNDECIDED %s slope (%lld,%lld)\n", F.label.c_str(), u1, u2); return; }
    bool good = true;
    for (int sa = -1; sa <= 1 && good; sa += 2) for (int sb = -1; sb <= 1 && good; sb += 2) {
      auto kk = consider(sa * K, sb * K);
      if (!(kk.first >= L + 2 && kk.second >= L + 2 && (ll)c.size() > cl)) good = false;
    }
    if (good) break;
  }
  g_maxK = max(g_maxK, K);
  // (ii) exact 1-D scans
  for (ll B = -K; B <= K; B++) for (int dir = 1; dir >= -1; dir -= 2) {
    for (ll A = (dir == 1 ? 0 : -1);; A += dir) {
      auto kk = consider(A, B);
      if (A != 0 && kk.first >= L + 2 && (ll)c.size() > cl) break;
    }
  }
  for (ll A = -K; A <= K; A++) for (int dir = 1; dir >= -1; dir -= 2) {
    for (ll B = (dir == 1 ? 0 : -1);; B += dir) {
      auto kk = consider(A, B);
      if (B != 0 && kk.second >= L + 2 && (ll)c.size() > cl) break;
    }
  }
}

// canonical representative of the slope +-u modulo Gamma0' (ping-pong reduction); type 0 = interior/boundary of
// the fundamental domain, 1 = cusp (1,0), 2 = cusp (0,1)
static ll ndiv(ll a, ll b) { // nearest integer to a/b, b > 0, ties toward floor((2a+b)/(2b))
  __int128 num = (__int128)2 * a + b, den = (__int128)2 * b; __int128 q = num / den; if ((num % den != 0) && ((num < 0) != (den < 0))) q--; return (ll)q; }
static tuple<ll, ll, int> canon_slope(ll u1, ll u2) {
  for (;;) {
    if (u1 < 0 || (u1 == 0 && u2 < 0)) { u1 = -u1; u2 = -u2; }
    if (u2 == 0) return {1, 0, 1};
    if (u1 == 0) return {0, 1, 2};
    if (2 * llabs(u1) > (ll)P * llabs(u2)) { ll s = u2 > 0 ? 1 : -1; ll uu1 = u1 * s, uu2 = u2 * s; ll k = ndiv(uu1, (ll)P * uu2); u1 = uu1 - k * P * uu2; u2 = uu2; continue; }
    if (2 * llabs(u2) > (ll)Q * llabs(u1)) { ll s = u1 > 0 ? 1 : -1; ll uu1 = u1 * s, uu2 = u2 * s; ll k = ndiv(uu2, (ll)Q * uu1); u2 = uu2 - k * Q * uu1; u1 = uu1; continue; }
    break;
  }
  // now u1 > 0, 2/Q <= |u1/u2| <= P/2; boundary identifications and the sign change for Q = 2
  if (2 * llabs(u1) == (ll)P * llabs(u2)) u2 = llabs(u2);       // r = -P/2 ~ P/2 (A)
  if (2 * llabs(u2) == (ll)Q * llabs(u1)) u2 = llabs(u2);       // r = -2/Q ~ 2/Q (B)
  if (Q == 2) u2 = llabs(u2);                                   // S = diag(1,-1)
  return {u1, u2, 0};
}

int main(int argc, char** argv) {
  string famfile, refs = "none"; ll H = 50; ll LIFT = 0; bool EXACT = false;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--families") famfile = nx();
    else if (a == "--H") H = stoll(nx());
    else if (a == "--ref") refs = nx();
    else if (a == "--lift") LIFT = stoll(nx());
    else if (a == "--maxK") MAXK = stoi(nx());
    else if (a == "--exactlift") EXACT = true;
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else { vector<M2> g; for (auto& s : split(refs, ';')) { auto v = split(s, ','); g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); } REF = closure(g, 100); }
  printf("# round27_twisted_gbar H=%lld ref=%s |ref|=%zu lift=%lld\n", H, refs.c_str(), REF.size(), LIFT);
  ifstream in(famfile); string line; vector<Family> fams;
  while (getline(in, line)) {
    if (line.rfind("FAMILY ", 0) != 0) continue;
    istringstream is(line.substr(7)); Family F; string fr, keys; is >> F.label >> F.P >> F.Q >> F.rep >> fr >> keys;
    auto v = split(fr, ','); F.Phi = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])};
    P = F.P; Q = F.Q;
    F.key = wkey(F.rep);
    ll ex = 0, ey = 0; for (char c : F.rep) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
    F.chi0 = (ll)F.Q * ex - (ll)F.P * ey;
    NF k, g; cyc_conj(nf_of_word(F.rep), k, g); F.cbar = g;
    if (key_cyc(F.cbar, F.chi0) != F.key) { fprintf(stderr, "internal key mismatch for %s\n", F.label.c_str()); return 2; }
    F.keyG = key_cyc(F.cbar, 0);
    fams.push_back(F);
  }
  for (auto& F : fams) {
    P = F.P; Q = F.Q;
    auto t0 = chrono::steady_clock::now();
    g_undecided = 0; g_maxK = 0;
    printf("FAMILY %s T(%d,%d) chi0=%lld |cbar|=%zu frame %s\n", F.label.c_str(), F.Q, F.P, F.chi0, F.cbar.size(), mstr(F.Phi).c_str());
    vector<GSol> sols; long long nslopes = 0;
    { NF gx = {{0, md(0, 1)}}, gy = {{1, md(1, 1)}}; scan_slope(F, 1, 0, gx, gy, 0, 1, sols); scan_slope(F, 0, 1, gy, gx, 1, 0, sols); nslopes += 2; }
    struct Node { ll la, lb, ra, rb; NF L, R; };
    vector<Node> stk; stk.push_back({1, 0, 0, 1, {{0, md(0, 1)}}, {{1, md(1, 1)}}});
    while (!stk.empty()) {
      Node N = std::move(stk.back()); stk.pop_back();
      ll a = N.la + N.ra, b = N.lb + N.rb;
      if (max(a, b) > H) continue;
      NF M = nfmul(N.L, N.R);
      scan_slope(F, a, b, M, N.L, N.la, N.lb, sols);
      scan_slope(F, a, -b, nfeps_y(M), nfeps_y(N.L), N.la, -N.lb, sols);
      nslopes += 2;
      stk.push_back({N.la, N.lb, a, b, N.L, M});
      stk.push_back({a, b, N.ra, N.rb, M, N.R});
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    // per-solution output and orbit bookkeeping
    map<tuple<ll, ll, int>, vector<int>> orb;     // canonical slope -> indices of solutions
    set<pair<ll, ll>> solslopes;
    int npartner = 0;
    for (int i = 0; i < (int)sols.size(); i++) {
      auto& s = sols[i];
      auto cs = canon_slope(s.u1, s.u2);
      orb[cs].push_back(i); solslopes.insert({s.u1, s.u2});
      string em; for (int j = 0; j < s.nok; j++) { em += " eps=" + to_string(s.eps[j]) + ",m=" + to_string(s.m[j]); if (s.m[j] == 0) npartner++; }
      printf("  GSOL u=(%lld,%lld) A=%lld B=%lld n=%lld t=%lld chi=%lld%s canon=(%lld,%lld)%s\n", s.u1, s.u2, s.A, s.B, s.A - s.B, s.A + s.B, s.chi,
             em.empty() ? " (no admissible sign)" : em.c_str(), get<0>(cs), get<1>(cs), get<2>(cs) == 1 ? " [cusp (1,0)]" : get<2>(cs) == 2 ? " [cusp (0,1)]" : "");
    }
    printf("  ORBITS %s: %zu Gamma0'-orbits of slopes with a Gbar-solution\n", F.label.c_str(), orb.size());
    for (auto& kv : orb) {
      ll hmin = LLONG_MAX; set<ll> ms; set<pair<ll,ll>> sl;
      for (int i : kv.second) { auto& s = sols[i]; hmin = min(hmin, max(llabs(s.u1), llabs(s.u2))); sl.insert({s.u1, s.u2}); for (int j = 0; j < s.nok; j++) ms.insert(s.m[j]); }
      string mstr2; for (ll m : ms) { if (!mstr2.empty()) mstr2 += ","; mstr2 += to_string(m); }
      printf("    ORBIT canon=(%lld,%lld)%s slopes=%zu solutions=%zu min-height=%lld defects={%s}\n", get<0>(kv.first), get<1>(kv.first),
             get<2>(kv.first) == 1 ? " [cusp (1,0)]" : get<2>(kv.first) == 2 ? " [cusp (0,1)]" : "", sl.size(), kv.second.size(), hmin, mstr2.c_str());
    }
    printf("  summary %s: slopes %lld, slopes with Gbar-solution %zu, Gbar-solutions %zu, partner solutions (m=0) %d, orbits %zu, undecided %lld, max K %lld, time %.1fs\n",
           F.label.c_str(), nslopes, solslopes.size(), sols.size(), npartner, orb.size(), g_undecided, g_maxK, el);
    fflush(stdout);
    // EXACT chi-lifts (report Theorem 4.5): reduce v = ab(w) into the fundamental domain by G in Gamma0'
    // (G v = +-v0); the only M in Gamma0' with chi(M v) = +-1 are M = s^-1 N0^-1 G with N0 in {I, S (Q=2)} and
    // s in Stab(+-rho0) = {I, betabar_P = S A^-1 (Q=2)}.  All candidates are tested.
    if (EXACT) {
      M2 Smat = {1, 0, 0, -1}, Ainv = {1, -(ll)P, 0, 1}, bet = mul(Smat, Ainv);
      M2 Binv = {1, 0, -(ll)Q, 1}, tau = mul(Smat, Binv);       // tau = S B^-1 fixes (1,1) (Q = 2)
      vector<M2> N0s = {I2}, ss = {I2};
      // Q = 2: N0 in {I, S} suffices if [G v] is interior to F; {tau, S tau = B^-1} cover the boundary case
      // [G v] = [1 : +-1] (report Theorem 4.6(b))
      if (Q == 2) { N0s.push_back(Smat); N0s.push_back(tau); N0s.push_back(Binv); ss.push_back(bet); }
      map<pair<ll, ll>, tuple<M2, M2, bool, ll, int>> lifted;
      map<pair<ll,ll>, set<pair<ll,ll>>> sig;   // canonical slope -> set of normalised G v (orbit signatures)
      long long nlift = 0, nboundary = 0;
      for (int i = 0; i < (int)sols.size(); i++) {
        auto& sl = sols[i]; if (sl.nok == 0) continue;
        ll t = sl.A + sl.B; ll v1 = t * sl.u1 + 2 * sl.q1, v2 = t * sl.u2 + 2 * sl.q2;
        // reduce v, tracking G
        M2 G = I2; ll a1 = v1, a2 = v2;
        for (int it = 0; it < 100000; it++) {
          if (a2 == 0 || a1 == 0) break;
          if (2 * llabs(a1) > (ll)P * llabs(a2)) { ll sg = a2 > 0 ? 1 : -1; ll k = ndiv(a1 * sg, (ll)P * a2 * sg); M2 E = {1, -k * P, 0, 1}; G = mul(E, G); a1 -= k * P * a2; continue; }
          if (2 * llabs(a2) > (ll)Q * llabs(a1)) { ll sg = a1 > 0 ? 1 : -1; ll k = ndiv(a2 * sg, (ll)Q * a1 * sg); M2 E = {1, 0, -k * Q, 1}; G = mul(E, G); a2 -= k * Q * a1; continue; }
          break;
        }
        if (a1 == 0 || a2 == 0) { printf("    WARNING v=(%lld,%lld) reduces to a cusp\n", v1, v2); continue; }
        // Theorem 4.5 needs [G v] in the interior of F; on the boundary (possible only for Q = 2, r = +-1) the
        // candidate list is not proved complete: flag it
        if (2 * llabs(a1) == (ll)P * llabs(a2) || 2 * llabs(a2) == (ll)Q * llabs(a1)) nboundary++;   // boundary case, Thm 4.6(b)
        if (2 * llabs(a1) == (ll)P * llabs(a2)) { printf("    UNEXPECTED v=(%lld,%lld) reduces to the A-side boundary (%lld,%lld)\n", v1, v2, a1, a2); }
        // orbit signature: canonical slope of u and G-image of v (normalised by sign; |.| of 2nd coord if Q=2)
        { ll g1 = G.a * sl.u1 + G.b * sl.u2, g2 = G.c * sl.u1 + G.d * sl.u2; ll w1 = a1, w2 = a2;
          if (w1 < 0 || (w1 == 0 && w2 < 0)) { w1 = -w1; w2 = -w2; }
          if (g1 < 0 || (g1 == 0 && g2 < 0)) { g1 = -g1; g2 = -g2; }
          if (Q == 2 && w2 < 0) { w2 = -w2; g2 = -g2; }
          sig[{g1, g2}].insert({w1, w2}); }
        M2 Mw = {sl.u1, sl.q1, sl.u2, sl.q2};
        M2 rho = mul(mul(Mw, M2{1, -t, 0, -1}), minv(Mw));
        for (auto& N0 : N0s) for (auto& sm : ss) {
          M2 M = mul(mul(minv(sm), minv(N0)), G);
          ll w1 = M.a * v1 + M.b * v2, w2 = M.c * v1 + M.d * v2;
          ll chiM = (ll)Q * w1 - (ll)P * w2;
          bool ok = false; for (int j = 0; j < sl.nok; j++) if (chiM == sl.eps[j] * F.chi0) ok = true;
          if (!ok) continue;
          nlift++;
          ll n1 = M.a * sl.u1 + M.b * sl.u2, n2 = M.c * sl.u1 + M.d * sl.u2;
          if (n1 < 0 || (n1 == 0 && n2 < 0)) { n1 = -n1; n2 = -n2; }
          M2 R = mul(mul(M, rho), minv(M));
          M2 Rs = pnorm(mul(mul(F.Phi, R), minv(F.Phi)));
          auto key = make_pair(n1, n2);
          if (!lifted.count(key)) lifted[key] = make_tuple(R, Rs, in_ref(Rs), max(llabs(n1), llabs(n2)), i);
          else if (!meq(get<1>(lifted[key]), Rs)) printf("    NOTE slope (%lld,%lld) lifted with two reflections %s %s\n", n1, n2, mstr(get<1>(lifted[key])).c_str(), mstr(Rs).c_str());
        }
      }
      int nout = 0, nbig = 0;
      for (auto& kv : lifted) {
        auto& [R, Rs, inr, h, si] = kv.second;
        auto& sl = sols[si];
        if (!inr) nout++;
        if (h > H) nbig++;
        printf("    EXACTLIFT u=(%lld,%lld) height=%lld Rstd=%s Rsrc=%s %s from GSOL u=(%lld,%lld) A=%lld B=%lld\n", kv.first.first, kv.first.second, h,
               mstr(R).c_str(), mstr(Rs).c_str(), inr ? "[in ref]" : "[OUTSIDE REF: ESCAPE]", sl.u1, sl.u2, sl.A, sl.B);
      }
      size_t nsig = 0; for (auto& kv : sig) nsig += kv.second.size();
      printf("  EXACTSUMMARY %s: Gbar-solutions lifted %lld times; partner slopes in their Stab0-orbits %zu, of height > H %d, outside ref %d; orbit signatures (canonical u, G v) %zu over %zu canonical slopes; boundary-reduced solutions %lld\n",
             F.label.c_str(), nlift, lifted.size(), nbig, nout, nsig, sig.size(), nboundary);
      fflush(stdout);
    }
    // chi-lifts through Gamma0' elements of norm <= LIFT
    if (LIFT > 0) {
      vector<M2> gens = {{1, (ll)P, 0, 1}, {1, -(ll)P, 0, 1}, {1, 0, (ll)Q, 1}, {1, 0, -(ll)Q, 1}};
      if (Q == 2) gens.push_back({1, 0, 0, -1});
      struct MH { size_t operator()(const M2& m) const { return std::hash<ll>()(m.a * 1000003LL ^ m.b * 998244353LL ^ m.c * 1000000007LL ^ m.d); } };
      struct ME { bool operator()(const M2& p, const M2& q) const { return meq(p, q); } };
      unordered_set<M2, MH, ME> seen; vector<M2> elts; seen.insert(I2); elts.push_back(I2);
      for (size_t i = 0; i < elts.size(); i++) for (auto& g : gens) {
        M2 n = mul(elts[i], g);
        if (max(max(llabs(n.a), llabs(n.b)), max(llabs(n.c), llabs(n.d))) > LIFT) continue;
        if (seen.insert(n).second) elts.push_back(n);
      }
      printf("  LIFT %s: %zu elements of Gamma0' with norm <= %lld\n", F.label.c_str(), elts.size(), LIFT);
      // distinct lifted partners: (normalised slope, Rsrc)
      map<pair<ll, ll>, tuple<M2, M2, bool, ll, int>> lifted;   // slope -> (Rstd, Rsrc, inref, height, source solution)
      for (int i = 0; i < (int)sols.size(); i++) {
        auto& s = sols[i]; if (s.nok == 0) continue;
        ll t = s.A + s.B; ll v1 = t * s.u1 + 2 * s.q1, v2 = t * s.u2 + 2 * s.q2;
        M2 Mw = {s.u1, s.q1, s.u2, s.q2};
        M2 rho = mul(mul(Mw, M2{1, -t, 0, -1}), minv(Mw));
        for (auto& M : elts) {
          ll w1 = M.a * v1 + M.b * v2, w2 = M.c * v1 + M.d * v2;
          ll chiM = (ll)Q * w1 - (ll)P * w2;
          bool ok = false; for (int j = 0; j < s.nok; j++) if (chiM == s.eps[j] * F.chi0) ok = true;
          if (!ok) continue;
          ll n1 = M.a * s.u1 + M.b * s.u2, n2 = M.c * s.u1 + M.d * s.u2;
          if (n1 < 0 || (n1 == 0 && n2 < 0)) { n1 = -n1; n2 = -n2; }
          M2 R = mul(mul(M, rho), minv(M));
          M2 Rs = pnorm(mul(mul(F.Phi, R), minv(F.Phi)));
          auto key = make_pair(n1, n2);
          if (!lifted.count(key)) lifted[key] = make_tuple(R, Rs, in_ref(Rs), max(llabs(n1), llabs(n2)), i);
          else if (!meq(get<1>(lifted[key]), Rs)) printf("    NOTE slope (%lld,%lld) lifted with two reflections %s %s\n", n1, n2, mstr(get<1>(lifted[key])).c_str(), mstr(Rs).c_str());
        }
      }
      int nout = 0, nbig = 0;
      for (auto& kv : lifted) {
        auto& [R, Rs, inr, h, si] = kv.second;
        auto& s = sols[si];
        if (!inr) nout++;
        if (h > H) nbig++;
        printf("    LIFTED u=(%lld,%lld) height=%lld Rstd=%s Rsrc=%s %s from GSOL u=(%lld,%lld) A=%lld B=%lld\n", kv.first.first, kv.first.second, h,
               mstr(R).c_str(), mstr(Rs).c_str(), inr ? "[in ref]" : "[OUTSIDE REF: ESCAPE]", s.u1, s.u2, s.A, s.B);
      }
      printf("  LIFTSUMMARY %s: lifted partner slopes %zu, of height > H %d, outside ref %d\n", F.label.c_str(), lifted.size(), nbig, nout);
      fflush(stdout);
    }
  }
  return 0;
}
