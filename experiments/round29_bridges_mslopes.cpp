// round29_bridges_mslopes.cpp -- Round 29, track `bridges`: copy of experiments/round28_escape_mslopes.cpp with the
// m >= 3 word-rebuild bug fixed (see "ROUND 29 FIX" below; nothing else in the decision step is changed).
// Original header follows.
// round28_escape_mslopes.cpp -- Round 28, track `escape`.  New code (helpers copied verbatim from
// experiments/round27_twisted_slopes.cpp: 2x2 matrices, normal forms in Z/P*Z/Q, torus keys, word utilities,
// Whitehead torus-type test).
//
// EXACT PER-SLOPE SEARCH FOR T(m,.) PARTNERS (m >= 2) OF TORUS FAMILIES, AT ALL PARTNER LENGTHS, WITH DIRECT
// ENUMERATION OF THE chi-ADMISSIBLE SLOPES AND RECURSIVE EXPLORATION OF THE NEW FAMILIES.
//
// Twist form (report Lemma 2.1'): if w ~ theta(x^n y^m)^{+-1} (theta in Aut F2, gcd(m,n)=1) and u = ab(theta(x)) is
// its twist slope, then with p = c(u) (Christoffel word) and q = a fixed complement,
//        w ~ W_{n,s} = p^{n+s} q (p^s q)^{m-1}  (or its inverse),   W_{n,s} = theta_s(x^n y^m),
// theta_s: x -> p, y -> p^s q.  (Proof as in Round 27 Lemma 2.1: theta(x) ~ p, theta(y) = p^i q^{+-1} p^j.)
// ab(W) = (n+ms) u + m ab(q), so chi(W) = (n+ms) chi(u) + m chi(q) = eps*chi0 forces n + m s = N :=
// (eps chi0 - m chi(q))/chi(u); one free integer s remains, W_s = p^{N-(m-1)s} q (p^s q)^{m-1}, n = N - m s.
// Admissible slopes: det(u, ab W) = +-m with chi(ab W) = +-1, i.e. u = alpha v0 + beta rho0 (basis (v0,rho0),
// chi(v0) = 1, rho0 = (P,Q)) with beta = +-m mod alpha, gcd(alpha, m) = 1.  These are enumerated directly
// (O(H log H) slopes instead of O(H^2)).  For each slope the s-window is decided exactly: elliptic image of p ->
// s mod (order); hyperbolic -> locality of free-product reduction (Round 27 Thm 3.2, with m blocks): once every
// gamma-block keeps >= L+2 untouched syllables and the blocks have opposite signs, the cyclic length grows by
// 2(m-1)L per step, so no further partner.
// m = 2 reproduces the Round 27 slope engine (hidden reflection R = M[[1,-N],[0,-1]]M^-1, M = [u | ab q]).
// m >= 3 (|n| >= 3): the partner gives a NEW torus family V' = Fam(x^P' y^Q', theta2^-1(x^P y^Q)) of type
// T(min(m,|n|), max(m,|n|)) with frame Phi_V mu(theta2).  New families (from any m) are explored recursively;
// two occurrences of one family key give a frame comparison Phi1 Phi2^-1 in +-S^(U).
//
// Build: g++ -O2 -march=native -std=c++17 -o mslopes experiments/round28_escape_mslopes.cpp
// Usage: mslopes --families FILE --H "2:20000,3:4000,..." [--ref ...] [--depth D] [--maxfam N] [--verify LEN]
//                [--emit FILE] [--maxsol N] [--nprog K]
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


// ------------------------------------------------------------------ Christoffel words (positive quadrant), O(a+b)
static string chr_word(ll a, ll b) {   // lower Christoffel word, a x's and b y's (gcd = 1)
  if (a == 1 && b == 0) return "x";
  if (a == 0 && b == 1) return "y";
  ll n = a + b; string w; w.reserve(n); ll prev = 0;
  for (ll i = 1; i <= n; i++) { ll cur = (ll)((__int128)i * b / n); w.push_back(cur > prev ? 'y' : 'x'); prev = cur; }
  return w;
}
static ll modinv(ll a, ll m) { ll g = m, x = 0, x1 = 1, a1 = a % m; if (a1 < 0) a1 += m; ll b1 = a1; while (b1) { ll qq = g / b1; ll t = g - qq * b1; g = b1; b1 = t; t = x - qq * x1; x = x1; x1 = t; } if (g != 1) return -1; x %= m; if (x < 0) x += m; return x; }
// left Farey parent (c,d) of (a,b), a,b >= 1 coprime: c*b - d*a = 1
static void left_parent(ll a, ll b, ll& c, ll& d) { if (a == 1) { c = 1; d = b - 1; return; } c = modinv(b % a, a); d = (ll)(((__int128)c * b - 1) / a); }
// Stern-Brocot path of (a,b) as runs: type 0 = left move (y -> x y), 1 = right move (x -> x y)
static vector<pair<int, ll>> sb_runs(ll a, ll b) {
  vector<pair<int, ll>> runs; ll la = 1, lb = 0, ra = 0, rb = 1;
  for (;;) {
    ll ma = la + ra, mb = lb + rb; if (ma == a && mb == b) break;
    int t; if ((__int128)b * ma < (__int128)mb * a) { t = 0; ra = ma; rb = mb; } else { t = 1; la = ma; lb = mb; }
    if (!runs.empty() && runs.back().first == t) runs.back().second++; else runs.push_back({t, 1});
  }
  return runs;
}
// substitution x -> X_, y -> Y_ on a word, freely reduced
static string subst(const string& w, const string& X_, const string& Y_) {
  string Xi = winv(X_), Yi = winv(Y_), r; r.reserve(w.size() * 2);
  for (char c : w) { const string& s = c == 'x' ? X_ : c == 'X' ? Xi : c == 'y' ? Y_ : Yi; for (char d : s) { if (!r.empty() && r.back() != d && toupper(r.back()) == toupper(d)) r.pop_back(); else r.push_back(d); } }
  return r;
}
static string xpow(char c, ll k) { char C = k >= 0 ? c : (char)toupper(c); return string((size_t)llabs(k), C); }

// basis data of a slope: theta0 = (x -> p, y -> q); inverse applied as a sequence of substitutions
struct Basis { ll u1, u2, q1, q2; string p, q; int kind; ll a, b; };   // kind 0: (1,0); 1: (0,1); 2: first quadrant; 3: fourth quadrant
static Basis make_basis(ll u1, ll u2) {
  Basis B; B.u1 = u1; B.u2 = u2;
  if (u1 == 1 && u2 == 0) { B.kind = 0; B.p = "x"; B.q = "y"; B.q1 = 0; B.q2 = 1; return B; }
  if (u1 == 0 && u2 == 1) { B.kind = 1; B.p = "y"; B.q = "x"; B.q1 = 1; B.q2 = 0; return B; }
  ll a = u1, b = llabs(u2); ll c, d; left_parent(a, b, c, d);
  B.a = a; B.b = b; B.p = chr_word(a, b); B.q = chr_word(c, d); B.q1 = c; B.q2 = d; B.kind = 2;
  if (u2 < 0) { B.kind = 3; B.q2 = -d; for (auto& ch : B.p) ch = ch == 'y' ? 'Y' : ch; for (auto& ch : B.q) ch = ch == 'y' ? 'Y' : ch; }
  return B;
}
static string theta0_inv(const Basis& B, string w) {
  if (B.kind == 0) return w;
  if (B.kind == 1) return subst(w, "y", "x");
  if (B.kind == 3) w = subst(w, "x", "Y");
  for (auto& r : sb_runs(B.a, B.b)) {
    if (r.first == 0) w = subst(w, "x", xpow('x', -r.second) + "y");   // (y -> x^k y)^-1
    else w = subst(w, "x" + xpow('y', -r.second), "y");                  // (x -> x y^k)^-1
  }
  return subst(w, "y", "Yx");   // kappa^-1
}

// ------------------------------------------------------------------ families, hits
struct Family { string label; int P, Q; string rep; M2 Phi; vector<int> key; ll chi0; NF cbar; int depth; string parent; };
static long long g_slopes, g_integral, g_elliptic, g_hyper, g_undecided, g_windowmax;
static int MAXSOL = 6, NPROG = 2;
struct TS { int g, e; int blk; bool mod; };
// cyclic reduction of a concatenation of blocks with origin tracking; untouched counts per block
static void reduce_blocks(const vector<const NF*>& blocks, NF& out, vector<int>& keep) {
  static vector<TS> st; st.clear(); keep.assign(blocks.size(), 0);
  for (int bi = 0; bi < (int)blocks.size(); bi++) for (auto& s : *blocks[bi]) {
    if (!st.empty() && st.back().g == s.g) { int e = md(s.g, (ll)st.back().e + s.e); if (e == 0) st.pop_back(); else { st.back().e = e; st.back().mod = true; } }
    else st.push_back({s.g, s.e, bi, false});
  }
  size_t lo = 0, hi = st.size();
  while (hi - lo >= 2 && st[lo].g == st[hi - 1].g) { int e = md(st[lo].g, (ll)st[lo].e + st[hi - 1].e); if (e == 0) { lo++; hi--; } else { st[lo].e = e; st[lo].mod = true; hi--; break; } }
  out.clear();
  for (size_t i = lo; i < hi; i++) { out.push_back({st[i].g, st[i].e}); if (!st[i].mod) keep[st[i].blk]++; }
}
struct Hit { int m; ll u1, u2, q1, q2; int eps; ll N, s, n; bool elliptic; ll period; M2 Rstd, Rsrc; bool inref; };

static void decide_slope_m(const Family& F, int m, const Basis& B, const NF& gbar, const NF& hbar, vector<Hit>& hits) {
  g_slopes++;
  ll u1 = B.u1, u2 = B.u2, q1 = B.q1, q2 = B.q2;
  ll chiu = (ll)Q * u1 - (ll)P * u2, chiq = (ll)Q * q1 - (ll)P * q2;
  if (chiu == 0) return;
  bool any = false; for (int eps = 1; eps >= -1; eps -= 2) if ((eps * F.chi0 - m * chiq) % chiu == 0) any = true;
  if (!any) return;
  NF kap, gam; cyc_conj(gbar, kap, gam);
  NF eta = nfmul(nfmul(nfinv(kap), hbar), kap);
  for (int eps = 1; eps >= -1; eps -= 2) {
    ll num = eps * F.chi0 - m * chiq; if (num % chiu != 0) continue;
    ll N = num / chiu; g_integral++;
    M2 Mm = {u1, q1, u2, q2};
    M2 Rstd = mul(mul(Mm, M2{1, -N, 0, -1}), minv(Mm)); M2 Rsrc = mul(mul(F.Phi, Rstd), minv(F.Phi));
    int nsol = 0;
    auto record = [&](ll s, bool ell, ll period) { Hit h{m, u1, u2, q1, q2, eps, N, s, N - (ll)m * s, ell, period, Rstd, Rsrc, m == 2 ? in_ref(Rsrc) : true}; hits.push_back(h); };
    auto test = [&](ll s, NF& c, vector<int>& keep) {
      ll A = N - (ll)(m - 1) * s;
      NF b0 = nfpow(gam, A), bs = nfpow(gam, s);
      vector<const NF*> bl; bl.push_back(&b0); bl.push_back(&eta); for (int i = 1; i < m; i++) { bl.push_back(&bs); bl.push_back(&eta); }
      reduce_blocks(bl, c, keep);
      return c.size() == F.cbar.size() && key_cyc(c, eps * F.chi0) == F.key;
    };
    if (gam.size() <= 1) {
      g_elliptic++;
      ll k = 1; if (gam.size() == 1) { ll mg = modg(gam[0].g); k = mg / __gcd((ll)gam[0].e, mg); }
      for (ll s = 0; s < k; s++) { NF c; vector<int> keep; if (test(s, c, keep)) { if (nsol++ < MAXSOL) record(s, true, k); } }
    } else {
      g_hyper++;
      size_t L = gam.size();
      ll s0 = (m >= 2) ? (N >= 0 ? N / (m - 1) : -((-N + m - 2) / (m - 1))) : 0;
      for (int dir = 1; dir >= -1; dir -= 2) {
        ll s = (dir == 1) ? s0 : s0 - 1;
        for (ll steps = 0;; steps++, s += dir) {
          if (steps > 200000) { g_undecided++; fprintf(stderr, "UNDECIDED m=%d slope (%lld,%lld) eps %d\n", m, u1, u2, eps); break; }
          NF c; vector<int> keep;
          if (test(s, c, keep)) { if (nsol++ < MAXSOL) record(s, false, 0); }
          ll A = N - (ll)(m - 1) * s;
          bool opp = (dir == 1) ? (s > 0 && A < 0) : (s < 0 && A > 0);
          bool untouched = keep[0] >= (int)L + 2; for (int i = 2; i < (int)keep.size(); i += 2) untouched = untouched && keep[i] >= (int)L + 2;
          if (opp && untouched && c.size() > F.cbar.size()) { g_windowmax = max(g_windowmax, (long long)steps); break; }
        }
      }
    }
  }
}

static string matstr(const M2& m) { return mstr(m); }
static vector<string> ESCAPES;

int main(int argc, char** argv) {
  string famfile, refs = "none", Hspec = "2:2000", emitf; int depth = 0, maxfam = 200, verify = 0;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--families") famfile = nx(); else if (a == "--H") Hspec = nx(); else if (a == "--ref") refs = nx();
    else if (a == "--depth") depth = stoi(nx()); else if (a == "--maxfam") maxfam = stoi(nx()); else if (a == "--verify") verify = stoi(nx());
    else if (a == "--emit") emitf = nx(); else if (a == "--maxsol") MAXSOL = stoi(nx()); else if (a == "--nprog") NPROG = stoi(nx());
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  vector<pair<int, ll>> HM; for (auto& t : split(Hspec, ',')) { auto v = split(t, ':'); HM.push_back({stoi(v[0]), stoll(v[1])}); }
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else { vector<M2> g; for (auto& s : split(refs, ';')) { auto v = split(s, ','); g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); } REF = closure(g, 100); }
  printf("# round29_bridges_mslopes H=%s ref=%s |ref|=%zu depth=%d maxfam=%d verify=%d\n", Hspec.c_str(), refs.c_str(), REF.size(), depth, maxfam, verify);
  FILE* EM = emitf.empty() ? nullptr : fopen(emitf.c_str(), "w");
  deque<Family> queue; map<string, pair<string, M2>> seen;   // key string -> (label, frame)
  auto add_family = [&](Family F, bool source) -> int {
    P = F.P; Q = F.Q;
    F.key = wkey(F.rep);
    ll ex = 0, ey = 0; for (char c : F.rep) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
    F.chi0 = (ll)F.Q * ex - (ll)F.P * ey;
    NF k, g; cyc_conj(nf_of_word(F.rep), k, g); F.cbar = g;
    if (key_cyc(F.cbar, F.chi0) != F.key) { fprintf(stderr, "internal key mismatch for %s\n", F.label.c_str()); exit(2); }
    string ks = vstr(F.key);
    auto it = seen.find(ks);
    if (it != seen.end()) {
      M2 cmp = mul(F.Phi, minv(it->second.second));
      bool ok = in_ref(cmp);
      printf("  FRAMECMP %s = %s : Phi_new Phi_old^-1 = %s %s\n", F.label.c_str(), it->second.first.c_str(), mstr(pnorm(cmp)).c_str(), ok ? "[in ref]" : "[OUTSIDE REF: ESCAPE]");
      if (!ok) ESCAPES.push_back("framecmp " + F.label + " vs " + it->second.first + " " + mstr(pnorm(cmp)));
      return 0;
    }
    seen[ks] = {F.label, F.Phi};
    if (llabs(F.chi0) != 1) printf("  WARNING: %s chi0 = %lld\n", F.label.c_str(), F.chi0);
    queue.push_back(F);
    if (EM) fprintf(EM, "FAMILY %s %d %d %s %lld,%lld,%lld,%lld %s\n", F.label.c_str(), F.P, F.Q, F.rep.c_str(), (long long)F.Phi.a, (long long)F.Phi.b, (long long)F.Phi.c, (long long)F.Phi.d, ks.c_str());
    return 1;
  };
  { ifstream in(famfile); string line;
    while (getline(in, line)) {
      if (line.rfind("FAMILY ", 0) != 0) continue;
      istringstream is(line.substr(7)); Family F; string fr, keys; is >> F.label >> F.P >> F.Q >> F.rep >> fr;
      auto v = split(fr, ','); F.Phi = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}; F.depth = 0; F.parent = "-";
      add_family(F, true);
    } }
  long long totfam = 0, tothits = 0, totout = 0, totprim = 0, totnew = 0, vfail = 0, vok = 0;
  while (!queue.empty()) {
    Family F = queue.front(); queue.pop_front(); totfam++;
    P = F.P; Q = F.Q;
    printf("FAMILY %s T(%d,%d) depth %d parent %s chi0=%lld |cbar|=%zu key %s frame %s rep %s\n", F.label.c_str(), F.Q, F.P, F.depth, F.parent.c_str(), F.chi0, F.cbar.size(), vstr(F.key).c_str(), mstr(F.Phi).c_str(), F.rep.size() <= 300 ? F.rep.c_str() : "(long)");
    ll v01, v02; { ll x0 = modinv(((Q % P) + P) % P, P); // Q*v01 - P*v02 = 1 with v01 = Q^-1 mod P
      v01 = x0; v02 = ((ll)Q * v01 - 1) / P; if (P == 1) { v01 = 1; v02 = Q - 1; } }
    for (auto& hm : HM) {
      int m = hm.first; ll H = hm.second;
      auto t0 = chrono::steady_clock::now();
      g_slopes = g_integral = g_elliptic = g_hyper = g_undecided = g_windowmax = 0;
      vector<Hit> hits; unordered_set<ll> done;
      auto consider = [&](ll a1, ll a2) {
        if (a1 < 0 || (a1 == 0 && a2 < 0)) { a1 = -a1; a2 = -a2; }
        if (max(llabs(a1), llabs(a2)) > H) return;
        if (__gcd(llabs(a1), llabs(a2)) != 1) return;
        ll code = a1 * (2 * H + 1) + (a2 + H); if (!done.insert(code).second) return;
        Basis B = make_basis(a1, a2);
        NF gb = nf_of_word(B.p), hb = nf_of_word(B.q);
        decide_slope_m(F, m, B, gb, hb, hits);
      };
      consider(1, 0); consider(0, 1);
      ll Amax = (ll)(P + Q) * H;
      for (ll al = -Amax; al <= Amax; al++) {
        if (al == 0 || __gcd(llabs(al), (ll)m) != 1) continue;
        // u = al*v0 + be*rho0, |al*v01 + be*P| <= H, |al*v02 + be*Q| <= H
        auto cdiv = [](ll a, ll b) { return a >= 0 ? (a + b - 1) / b : -((-a) / b); };
        auto fdiv = [](ll a, ll b) { return a >= 0 ? a / b : -((-a + b - 1) / b); };
        ll lo = max(cdiv(-H - al * v01, P), cdiv(-H - al * v02, Q)), hi = min(fdiv(H - al * v01, P), fdiv(H - al * v02, Q));
        if (lo > hi) continue;
        ll A = llabs(al); ll r = (((ll)m - lo) % A + A) % A; // first be >= lo with be = m mod A
        for (ll be = lo + r; be <= hi; be += A) consider(al * v01 + be * P, al * v02 + be * Q);
      }
      double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      // report hits by slope
      map<tuple<ll, ll, int>, vector<Hit>> bys; for (auto& h : hits) bys[{h.u1, h.u2, h.eps}].push_back(h);
      int nout = 0, nprim = 0, nnew = 0;
      for (auto& kv : bys) {
        const Hit& h0 = kv.second[0];
        string sols; for (auto& h : kv.second) { if (!sols.empty()) sols += " "; sols += "s=" + to_string(h.s) + "(n=" + to_string(h.n) + ")"; }
        bool prim = false; for (auto& h : kv.second) if (llabs(h.n) == 1) prim = true;
        if (h0.elliptic) for (auto& h : kv.second) { for (int sg = -1; sg <= 1; sg += 2) { ll num = h0.N - sg; if (num % m == 0) { ll s1 = num / m; if ((((s1 - h.s) % h.period) + h.period) % h.period == 0) prim = true; } } }
        printf("  [m=%d] SLOPE u=(%lld,%lld) eps=%+d N=%lld %s", m, h0.u1, h0.u2, h0.eps, h0.N, h0.elliptic ? ("elliptic(period " + to_string(h0.period) + ")").c_str() : "hyperbolic");
        if (m == 2) printf(" Rstd=%s Rsrc=%s %s", mstr(h0.Rstd).c_str(), mstr(pnorm(h0.Rsrc)).c_str(), h0.inref ? "[in ref]" : "[OUTSIDE REF: ESCAPE]");
        printf("%s solutions: %s\n", prim ? " [PRIMITIVE PARTNER]" : "", sols.c_str());
        if (m == 2 && !h0.inref) { nout++; ESCAPES.push_back("reflection " + F.label + " u=(" + to_string(h0.u1) + "," + to_string(h0.u2) + ") " + mstr(pnorm(h0.Rsrc))); }
        if (prim) { nprim++; ESCAPES.push_back("PRIMITIVE " + F.label); }
        // representatives: hyperbolic -> each solution; elliptic -> NPROG smallest |n| >= 3 per residue
        vector<ll> reps;
        for (auto& h : kv.second) {
          if (!h.elliptic) { if (llabs(h.n) >= 2) reps.push_back(h.s); continue; }
          vector<pair<ll, ll>> cand; for (ll k = -40; k <= 40; k++) { ll s2 = h.s + k * h.period; ll n2 = h0.N - (ll)m * s2; if (llabs(n2) >= 3) cand.push_back({llabs(n2), s2}); }
          sort(cand.begin(), cand.end()); for (int i = 0; i < (int)cand.size() && i < NPROG; i++) reps.push_back(cand[i].second);
        }
        Basis B = make_basis(h0.u1, h0.u2);
        for (ll s : reps) {
          ll n = h0.N - (ll)m * s;
          if (llabs(n) == 2 && m != 2) { printf("    s=%lld n=%lld: T(2,%d) word (covered by the m=2 search at its own twist slope)\n", s, n, m); continue; }
          // verify the partner word (if short) : key and torus type
          ll estlen = (llabs(h0.N - (ll)(m - 1) * s) + (ll)(m - 1) * llabs(s)) * (ll)B.p.size() + (ll)m * B.q.size();
          if (verify > 0 && estlen <= verify) {
            // ROUND 29 FIX: build the whole word p^A q (p^s q)^(m-1), freely reduce, and cyclically reduce ONCE.
            // (Round 28 cyclically reduced after every block; cycred conjugates the partial word, and appending the
            //  next block to a conjugate is not a conjugate of the full word.  For m = 2 the partial word p^A q is a
            //  positive or negative word, hence already cyclically reduced, which is why m = 2 always verified.)
            string w = wpow(B.p, h0.N - (ll)(m - 1) * s) + B.q; for (int i = 1; i < m; i++) w = fred(w + wpow(B.p, s) + B.q);
            w = cycred(w);
            vector<int> kw = wkey(w); pair<int, int> ty = torus_type_word(w);
            int A_ = (int)max((ll)m, llabs(n)), B_ = (int)min((ll)m, llabs(n));
            bool ok = kw == F.key && ty.first == A_ && ty.second == B_;
            if (ok) vok++; else vfail++;
            printf("    WORD s=%lld n=%lld |w|=%zu key %s type (%d,%d) %s w=%s\n", s, n, w.size(), kw == F.key ? "ok" : "MISMATCH", ty.first, ty.second, ok ? "VERIFIED" : "FAILED", w.size() <= 400 ? w.c_str() : "(long)");
          }
          // new family V' from W = theta(x^n y^m), theta: x -> p, y -> p^s q
          string thx = B.p, thy = cycred(wpow(B.p, s) + B.q); (void)thy;
          string w0 = string(P, 'x') + string(Q, 'y');
          string r = theta0_inv(B, w0);
          r = subst(r, "x", xpow('x', -s) + "y");          // tau_s^-1
          M2 mu = {h0.u1, s * h0.u1 + h0.q1, h0.u2, s * h0.u2 + h0.q2};
          int Pp = (int)llabs(n), Qp = m;
          if (n < 0) { r = subst(r, "X", "y"); mu = mul(mu, M2{-1, 0, 0, 1}); }
          if (Pp < Qp) { r = subst(r, "y", "x"); mu = mul(mu, M2{0, 1, 1, 0}); swap(Pp, Qp); }
          r = cycred(r);
          Family G; G.P = Pp; G.Q = Qp; G.rep = r; G.Phi = mul(F.Phi, mu); G.depth = F.depth + 1; G.parent = F.label;
          char lab[256]; snprintf(lab, sizeof lab, "%s>m%d(%lld,%lld)s%lld", F.label.c_str(), m, h0.u1, h0.u2, s); G.label = lab;
          // sanity: theta2(rep') ~ x^P y^Q (cyclic, up to inversion)
          { string tx = B.p, ty = cycred(wpow(B.p, s) + B.q); string t2x = tx, t2y = ty;
            if (n < 0) t2x = winv(tx);
            if ((int)llabs(n) < m) swap(t2x, t2y);
            string back = cycred(subst(r, t2x, t2y));
            int sP = P, sQ = Q; string target = string(sP, 'x') + string(sQ, 'y');
            bool okb = canon_cyc_s(back) == canon_cyc_s(target);
            if (!okb) { printf("    !! inverse check FAILED for %s\n", G.label.c_str()); vfail++; continue; }
          }
          if (F.depth >= depth) { printf("    new-family candidate %s T(%d,%d) |rep|=%zu frame %s (depth limit, not explored)\n", G.label.c_str(), G.Q, G.P, G.rep.size(), mstr(G.Phi).c_str()); 
            // still do the frame comparison against seen keys
            int sp = P, sq = Q; P = G.P; Q = G.Q; string ks = vstr(wkey(G.rep)); auto it = seen.find(ks);
            if (it != seen.end()) { M2 cmp = mul(G.Phi, minv(it->second.second)); bool ok = in_ref(cmp); printf("  FRAMECMP %s = %s : %s %s\n", G.label.c_str(), it->second.first.c_str(), mstr(pnorm(cmp)).c_str(), ok ? "[in ref]" : "[OUTSIDE REF: ESCAPE]"); if (!ok) ESCAPES.push_back("framecmp " + G.label); }
            P = sp; Q = sq; continue; }
          if ((int)seen.size() >= maxfam) { printf("    maxfam reached; %s not added\n", G.label.c_str()); continue; }
          int sp = P, sq = Q; int added = add_family(G, false); P = sp; Q = sq;
          if (added) { nnew++; printf("    NEW FAMILY %s T(%d,%d) |rep|=%zu frame %s\n", G.label.c_str(), G.Q, G.P, G.rep.size(), mstr(G.Phi).c_str()); }
        }
      }
      tothits += bys.size(); totout += nout; totprim += nprim; totnew += nnew;
      printf("  summary %s m=%d H=%lld: slopes %lld, admissible %lld (elliptic %lld, hyperbolic %lld), undecided %lld, max window %lld, partner slopes %zu, outside ref %d, primitive %d, new families %d, time %.1fs\n",
             F.label.c_str(), m, H, g_slopes, g_integral, g_elliptic, g_hyper, g_undecided, g_windowmax, bys.size(), nout, nprim, nnew, el);
      fflush(stdout);
    }
  }
  printf("TOTAL families-explored %lld partner-slopes %lld outside-ref %lld primitive %lld new-families %lld verified %lld verify-failures %lld\n", totfam, tothits, totout, totprim, totnew, vok, vfail);
  printf("ESCAPES %zu\n", ESCAPES.size()); for (auto& e : ESCAPES) printf("  %s\n", e.c_str());
  if (EM) fclose(EM);
}
