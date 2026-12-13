// round27_twisted_slopes.cpp -- Round 27, track `twisted`.  New code.
//
// TWIST-SLOPE SEARCH FOR T(2,.) PARTNERS OF A TORUS FAMILY, AT ALL PARTNER LENGTHS.
//
// A torus family V = Fam(x^P y^Q, c) (P > Q >= 2 coprime) is given by its standard relator x^P y^Q, a
// representative partner word c_w (so c = class of c_w in G = <x,y | x^P y^Q>) and a frame Phi
// (Phi = mu(gamma), gamma(standard state) ~AC U).  Gbar = G/<x^P> = Z/P * Z/Q.  chi(w) = Q e_x(w) - P e_y(w).
//
// Twist-basis lemma (report, Lemma 2.1): every T(2,n) word w (w ~ phi(x^n y^2)^{+-1}, phi in Aut F2) is, up to
// conjugacy and inversion, w_{a,b} = p^a q p^{-b} q for a basis (p,q) of F2 with p = phi(x) ~ c(u) the
// Christoffel word of the TWIST SLOPE u = ab(phi(x)) (the +1 eigenvector of the hidden reflection), q any fixed
// complement of p, and integers a, b with a + b = +-n.  Its hidden reflection is M [[1,b-a],[0,-1]] M^-1 with
// M = [u | ab(q)] (Round 26 Prop. 6.3 transported by x->p, y->q).
//
// Partner condition: w_{a,b} lies in the partner class of V (up to inversion and iota) iff its torus key in
// G_{P,Q} equals the family key.  The key contains chi(w) = (a-b) chi(u) + 2 chi(q), so a - b = t is FORCED
// (t = (eps*chi0 - 2 chi(q))/chi(u), eps = +-1, must be an integer).  Hence (report, Thm 2.3) ALL T(2,.)
// partners of V with twist slope u have the same hidden reflection R(u,eps) (one for each eps), and the only
// question is existence, which depends on gbar = image of c(u), hbar = image of q in Gbar:
//     exists a in Z with  gbar^a hbar gbar^(t-a) hbar  having the family's Gbar-necklace.
//   * gbar elliptic of order m: only a mod m matters (m candidates; every solution is a progression a + mZ).
//   * gbar hyperbolic: gbar = k gam k^-1 (gam cyclically reduced, L = |gam|); the cyclic word
//     gam^a eta gam^(t-a) eta (eta = k^-1 hbar k) is reduced with origin tracking; once both gam-blocks keep
//     >= L+2 untouched syllables, inserting a period changes the length by exactly L (locality of free-product
//     reduction), so beyond that point the cyclic length grows by 2L per step: the a-window is finite and exact.
// The engine enumerates all twist slopes u with max(|u1|,|u2|) <= H (Stern-Brocot tree, both quadrants),
// decides existence exactly for each, and reports every slope carrying a partner with its reflection, in
// standard and in source coordinates (Phi R Phi^-1), compared with the reference group (mod +-I).
// Optionally each found partner is rebuilt as a word of F2 and re-checked independently: its torus key
// (word-based, as in round26_families_skeleton.cpp) and its torus type T(2,|n|) (Whitehead reduction).
//
// Build: g++ -O2 -march=native -std=c++17 -o r27slopes experiments/round27_twisted_slopes.cpp
// Usage: r27slopes --families FILE --H N [--ref none|d6|"a,b,c,d;..."] [--verify MAXLEN] [--maxsol N]
//        FILE: lines  FAMILY <label> <P> <Q> <rep partner word in x,X,y,Y> <a,b,c,d frame> [key a,b,...]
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

// ------------------------------------------------------------------ family data and per-slope decision
struct Family { string label; int P, Q; string rep; M2 Phi; vector<int> key; ll chi0; NF cbar; size_t ell2; };
struct Hit { ll u1, u2; int eps; ll t; ll a; ll n; bool elliptic; ll period; M2 Rstd, Rsrc; bool inref; bool progression; bool primitive; };

static long long g_slopes = 0, g_integral = 0, g_elliptic = 0, g_hyper = 0, g_undecided = 0, g_windowmax = 0;
static int MAXSOL = 4;

// cyclic reduction of a concatenation of blocks, with origin tracking.  Returns cyclic syllable list and
// counts of untouched surviving syllables of blocks 0 and 2.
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

static void decide_slope(const Family& F, ll u1, ll u2, const NF& gbar, const NF& hbar, ll q1, ll q2, vector<Hit>& hits) {
  g_slopes++;
  ll chiu = (ll)Q * u1 - (ll)P * u2, chiq = (ll)Q * q1 - (ll)P * q2;
  if (chiu == 0) return;   // u parallel to (P,Q): impossible for partners (chi(w) = 2 chi(q) is even)
  NF kap, gam; cyc_conj(gbar, kap, gam);
  NF eta = nfmul(nfmul(nfinv(kap), hbar), kap);
  for (int eps = 1; eps >= -1; eps -= 2) {
    ll num = eps * F.chi0 - 2 * chiq;
    if (num % chiu != 0) continue;
    ll t = num / chiu;
    g_integral++;
    M2 Mm = {u1, q1, u2, q2};
    M2 Rstd = mul(mul(Mm, M2{1, -t, 0, -1}), minv(Mm));
    M2 Rsrc = mul(mul(F.Phi, Rstd), minv(F.Phi));
    bool prog = (u1 == 0 || u2 == 0);
    auto record = [&](ll a, bool ell, ll period) {
      ll n = 2 * a - t;
      Hit h{u1, u2, eps, t, a, n, ell, period, Rstd, Rsrc, in_ref(Rsrc), prog, llabs(n) == 1};
      hits.push_back(h);
    };
    int nsol = 0;
    if (gam.size() <= 1) {   // elliptic
      g_elliptic++;
      ll m = 1;
      if (gam.size() == 1) { ll mg = modg(gam[0].g); m = mg / __gcd((ll)gam[0].e, mg); }
      for (ll a = 0; a < m; a++) {
        NF w = nfmul(nfmul(nfpow(gam, a), eta), nfmul(nfpow(gam, t - a), eta));
        NF k2, c; cyc_conj(w, k2, c);
        if (c.size() != F.cbar.size()) continue;
        if (key_cyc(c, eps * F.chi0) == F.key) { if (nsol++ < MAXSOL) record(a, true, m); }
      }
    } else {
      g_hyper++;
      size_t L = gam.size();
      NF ginv = nfinv(gam);
      // scan a upward from a0 and downward from a0-1; stop in each direction when the locality criterion holds
      // (both gamma-blocks keep >= L+2 untouched syllables, blocks of opposite sign) and the length exceeds 2*ell
      ll a0 = (t >= 0) ? (t + 1) / 2 : t / 2;
      for (int dir = 1; dir >= -1; dir -= 2) {
        ll a = (dir == 1) ? a0 : a0 - 1;
        for (ll steps = 0;; steps++, a += dir) {
          if (steps > 200000) { g_undecided++; fprintf(stderr, "UNDECIDED slope (%lld,%lld) eps %d\n", u1, u2, eps); break; }
          ll A = a, B = t - a;
          NF b0 = nfpow(gam, A), b2 = nfpow(gam, B);
          NF c; int k0, k2;
          reduce_blocks({&b0, &eta, &b2, &eta}, c, k0, k2);
          if (c.size() == F.cbar.size() && key_cyc(c, eps * F.chi0) == F.key) { if (nsol++ < MAXSOL) record(a, false, 0); }
          // growth direction: dir=+1 increases |A| and |B| only when A > 0 > B; dir=-1 only when A < 0 < B
          bool opp = (dir == 1) ? (A > 0 && B < 0) : (A < 0 && B > 0);
          if (opp && k0 >= (int)L + 2 && k2 >= (int)L + 2 && c.size() > F.cbar.size()) { g_windowmax = max(g_windowmax, (long long)steps); break; }
        }
      }
    }
  }
}

int main(int argc, char** argv) {
  string famfile, refs = "none"; ll H = 50; int verify = 0;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nx = [&]() -> string { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return argv[++i]; };
    if (a == "--families") famfile = nx();
    else if (a == "--H") H = stoll(nx());
    else if (a == "--ref") refs = nx();
    else if (a == "--verify") verify = stoi(nx());
    else if (a == "--maxsol") MAXSOL = stoi(nx());
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (refs == "none") REF = {I2};
  else if (refs == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else { vector<M2> g; for (auto& s : split(refs, ';')) { auto v = split(s, ','); g.push_back({stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])}); } REF = closure(g, 100); }
  printf("# round27_twisted_slopes H=%lld ref=%s |ref|=%zu verify=%d\n", H, refs.c_str(), REF.size(), verify);
  ifstream in(famfile); string line; vector<Family> fams;
  while (getline(in, line)) {
    if (line.rfind("FAMILY ", 0) != 0) continue;
    istringstream is(line.substr(7)); Family F; string fr, keys; is >> F.label >> F.P >> F.Q >> F.rep >> fr >> keys;
    auto v = split(fr, ','); F.Phi = {stoll(v[0]), stoll(v[1]), stoll(v[2]), stoll(v[3])};
    P = F.P; Q = F.Q;
    F.key = wkey(F.rep);
    if (!keys.empty()) { vector<int> k2; for (auto& s : split(keys, ',')) k2.push_back(stoi(s)); if (k2 != F.key) { fprintf(stderr, "key mismatch for %s: given %s computed %s\n", F.label.c_str(), keys.c_str(), vstr(F.key).c_str()); return 2; } }
    ll ex = 0, ey = 0; for (char c : F.rep) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; }
    F.chi0 = (ll)F.Q * ex - (ll)F.P * ey;
    NF k, g; cyc_conj(nf_of_word(F.rep), k, g); F.cbar = g;
    // the NF-based key must agree with the word-based key
    if (key_cyc(F.cbar, F.chi0) != F.key) { fprintf(stderr, "internal key mismatch for %s\n", F.label.c_str()); return 2; }
    fams.push_back(F);
  }
  long long total_hits = 0, total_out = 0, total_prim = 0, total_verified = 0, total_verify_fail = 0;
  for (auto& F : fams) {
    P = F.P; Q = F.Q;
    auto t0 = chrono::steady_clock::now();
    g_slopes = g_integral = g_elliptic = g_hyper = g_undecided = 0; g_windowmax = 0;
    printf("FAMILY %s T(%d,%d) chi0=%lld |cbar|=%zu key %s frame %s\n", F.label.c_str(), F.Q, F.P, F.chi0, F.cbar.size(), vstr(F.key).c_str(), mstr(F.Phi).c_str());
    if (llabs(F.chi0) != 1) printf("  WARNING: chi0 = %lld, not +-1 (not a presentation of the trivial group?)\n", F.chi0);
    vector<Hit> hits;
    // axes: u = (1,0) with q = y; u = (0,1) with q = x
    { NF gx = {{0, md(0, 1)}}, gy = {{1, md(1, 1)}}; decide_slope(F, 1, 0, gx, gy, 0, 1, hits); decide_slope(F, 0, 1, gy, gx, 1, 0, hits); }
    // Stern-Brocot DFS: node = (left u', right u''), with normal forms of c(u'), c(u'')
    struct Node { ll la, lb, ra, rb; NF L, R; };
    vector<Node> stk; stk.push_back({1, 0, 0, 1, {{0, md(0, 1)}}, {{1, md(1, 1)}}});
    while (!stk.empty()) {
      Node N = std::move(stk.back()); stk.pop_back();
      ll a = N.la + N.ra, b = N.lb + N.rb;
      if (max(a, b) > H) continue;
      NF M = nfmul(N.L, N.R);
      // positive quadrant: p = c(a,b), q = c(u') (left parent), ab(q) = (la, lb)
      decide_slope(F, a, b, M, N.L, N.la, N.lb, hits);
      // fourth quadrant: apply y -> Y
      decide_slope(F, a, -b, nfeps_y(M), nfeps_y(N.L), N.la, -N.lb, hits);
      stk.push_back({N.la, N.lb, a, b, N.L, M});
      stk.push_back({a, b, N.ra, N.rb, M, N.R});
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    // summarise hits by slope
    map<tuple<ll, ll, int>, vector<Hit>> bys;
    for (auto& h : hits) bys[{h.u1, h.u2, h.eps}].push_back(h);
    int nout = 0, nprim = 0;
    for (auto& kv : bys) {
      const Hit& h0 = kv.second[0];
      string sols; for (auto& h : kv.second) { if (!sols.empty()) sols += " "; sols += "a=" + to_string(h.a) + "(n=" + to_string(h.n) + ")"; }
      bool anyprim = false; for (auto& h : kv.second) anyprim |= h.primitive;
      // elliptic progression containing n = +-1 ?
      if (h0.elliptic) for (auto& h : kv.second) { ll m = h.period; for (int s = -1; s <= 1; s += 2) { ll a1 = (h.t + s); if (a1 % 2 == 0) { a1 /= 2; if ((((a1 - h.a) % m) + m) % m == 0) anyprim = true; } } }
      printf("  SLOPE u=(%lld,%lld) eps=%+d t=%lld %s %s Rstd=%s Rsrc=%s %s%s  solutions: %s%s\n", h0.u1, h0.u2, h0.eps, h0.t,
             h0.progression ? "progression" : "TWISTED", h0.elliptic ? ("elliptic(period " + to_string(h0.period) + ")").c_str() : "hyperbolic",
             mstr(h0.Rstd).c_str(), mstr(pnorm(h0.Rsrc)).c_str(), h0.inref ? "[in ref]" : "[OUTSIDE REF: ESCAPE]", anyprim ? " [PRIMITIVE PARTNER]" : "",
             sols.c_str(), kv.second.size() >= (size_t)MAXSOL ? " ..." : "");
      if (!h0.inref) nout++;
      if (anyprim) nprim++;
      // independent re-check on words
      if (verify > 0) {
        for (auto& h : kv.second) {
          if (llabs(h.n) < 3 && !h.elliptic) continue;
          ll aa = h.a; if (h.elliptic) { // choose a representative with |n| >= 3, smallest |n|
            ll best = LLONG_MAX, besta = 0; for (ll k = -3; k <= 3; k++) { ll a2 = h.a + k * h.period; ll n2 = llabs(2 * a2 - h.t); if (n2 >= 3 && n2 < best) { best = n2; besta = a2; } } aa = besta; }
          // build p, q as words: positive quadrant Christoffel words, fourth quadrant via y -> Y
          ll A1 = h.u1, A2 = h.u2; bool neg4 = A2 < 0;
          string p, q;
          if (A1 == 1 && A2 == 0) { p = "x"; q = "y"; }
          else if (A1 == 0 && A2 == 1) { p = "y"; q = "x"; }
          else {
            ll b = neg4 ? -A2 : A2;
            p = christoffel(A1, b);
            // left parent: walk the tree again
            ll la = 1, lb = 0, ra = 0, rb = 1; string L = "x", R = "y";
            for (;;) { ll ma = la + ra, mb = lb + rb; string Mw = L + R; if (ma == A1 && mb == b) break;
              if ((__int128)b * ma < (__int128)mb * A1) { ra = ma; rb = mb; R = Mw; } else { la = ma; lb = mb; L = Mw; } }
            q = L;
            if (neg4) { for (auto& c : p) c = (c == 'y' ? 'Y' : c); for (auto& c : q) c = (c == 'y' ? 'Y' : c); }
          }
          string w = cycred(wpow(p, aa) + q + wpow(p, h.t - aa) + q);
          if ((ll)w.size() > verify) continue;
          vector<int> kw = wkey(w);
          pair<int, int> ty = torus_type_word(w);
          bool ok = (kw == F.key) && ty.first == (int)llabs(2 * aa - h.t) && ty.second == 2;
          total_verified++; if (!ok) total_verify_fail++;
          printf("    WORD a=%lld n=%lld |w|=%zu key %s type (%d,%d) %s  w=%s\n", aa, 2 * aa - h.t, w.size(), kw == F.key ? "ok" : "MISMATCH", ty.first, ty.second, ok ? "VERIFIED" : "FAILED", w.size() <= 400 ? w.c_str() : "(long)");
          break;
        }
      }
    }
    total_hits += bys.size(); total_out += nout; total_prim += nprim;
    printf("  summary %s: slopes %lld, chi-integral %lld (elliptic %lld, hyperbolic %lld), undecided %lld, max window %lld, partner slopes %zu, outside ref %d, primitive %d, time %.1fs\n",
           F.label.c_str(), g_slopes, g_integral, g_elliptic, g_hyper, g_undecided, g_windowmax, bys.size(), nout, nprim, el);
  }
  printf("TOTAL families %zu partner-slopes %lld outside-ref %lld primitive %lld verified-words %lld verify-failures %lld\n", fams.size(), total_hits, total_out, total_prim, total_verified, total_verify_fail);
  return 0;
}
