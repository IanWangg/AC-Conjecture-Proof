// Round 46, track exact: C++ port of the DR_2 enumeration of round45_exact_dr2.py, with the length budget inside the core search
// and the extra shapes of the full Theorem S (research/round-46-exact.md section 1):
//   * singular cores (empty rungs = empty sides; bead chains = empty sides + copy segments), --sing;
//   * wrapped strips (a strip covering the whole core word, pinched at one non-junction point of w on v), --wrap;
//   * double layers (a ring of J <= 2 interior regions under a core with J <= 2 columns, then a layer on its inner word), --dbl;
//   * cores whose inner word is not cyclically reduced (a landing point at a junction), used for layers only, --raw.
// Without these flags the enumeration is the Round 45 one (non-singular cores, strips, layers) except that cores are keyed by
// (w, junction set) instead of w alone and there is no cap on the number of cores (the Python keeps the first junction set of a
// word and stops at 200,000 cores): a superset of the Python enumeration.
//
// Notation (Rounds 38-45): W cyclically reduced, not a proper power, n = |W|, R = the distinct rotations of W and W^-1 (sorted),
// piece = common prefix of two distinct elements of R, m = longest piece, P_k = greedy longest product of k pieces in an element of
// R; Dehn-reduced = no cyclic subword longer than n/2 that is a subword of an element of R; a k-site of z is a cyclic subword a with
// a.p in R, p a product of <= k pieces; strongly reduced = Dehn-reduced and no 3-site.
//
// Modes:
//   certify LINES L [K NCHUNK]   closure lines "W s" (distinct pairs (W, s), multiplicities counted): for C(7) \ P3 classes with
//                                2P2 < n: SKIP-SIGMA (floor(L/(n-P3)) > 2), U3SITE (u has a 3-site), SKIP-BUDGET (step budget hit),
//                                EXACT1 (DR2(u) restricted to length <= L is {u}), MULTI (further words, listed with shapes)
//   info W s L                   piece data, u, DR_1 and DR_2 words <= L with shapes
//   pairs FILE                   TWOLAYER / CAPCLOSED lines of results/round44_exact_twolayer.txt: is v in DR_1(u)? in DR_2(u)?
//   compare BALLFILE             `open42 --ballwords` lines: Dehn-reduced ball words <= min(LM, 3(n-P3)-1) against DR_2(u)
// Options (before the mode): --sing --wrap --dbl --raw --full (= all four) --steps N (step budget per (W,u), default 2e8)
//   --noLprune (no raw-length pruning in the ladder searches of DR_1; matches the Python output exactly)
#include <bits/stdc++.h>
using namespace std;

static inline int lid(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : 3; }
static inline char cinv(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static string winv(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = cinv(c); return r; }
static string free_reduce(const string& w) { string s; for (char c : w) { if (!s.empty() && s.back() == cinv(c)) s.pop_back(); else s.push_back(c); } return s; }
static string cyc_reduce(const string& w0) {
  string w = free_reduce(w0); size_t i = 0, j = w.size();
  while (j - i >= 2 && w[i] == cinv(w[j - 1])) { i++; j--; }
  return w.substr(i, j - i);
}
static string canon(const string& w) {
  if (w.empty()) return w;
  string iv = winv(w), best = w; size_t N = w.size();
  for (size_t i = 0; i < N; i++) { string a = w.substr(i) + w.substr(0, i); if (a < best) best = a; string b = iv.substr(i) + iv.substr(0, i); if (b < best) best = b; }
  return best;
}
static bool proper_power(const string& w) { size_t n = w.size(); for (size_t d = 1; d < n; d++) if (n % d == 0 && w == w.substr(d) + w.substr(0, d)) return true; return false; }

// options
static bool OSING = false, OWRAP = false, ODBL = false, ORAW = false, NOLPRUNE = false;
static long long STEPLIM = 200000000LL;
struct BudgetHit {};
static long long STEPS = 0;
static inline void step() { if (++STEPS > STEPLIM) throw BudgetHit(); }

struct Rel {
  string W; int n = 0; vector<string> R; unordered_map<string, int> idx;
  vector<array<int, 4>> ch; vector<int> cnt;
  int m = 0, P2 = 0, P3 = 0, P4 = 0, P6 = 0; bool pp = false, p3 = false;
  vector<int> mp; vector<vector<int>> rot; vector<int> byfirst[4];
  int node(int v, char c) const { return ch[v][lid(c)]; }
  explicit Rel(const string& W0) {
    W = cyc_reduce(W0); n = W.size();
    set<string> S; for (const string& v : {W, winv(W)}) for (int i = 0; i < n; i++) S.insert(v.substr(i) + v.substr(0, i));
    R.assign(S.begin(), S.end());
    for (int i = 0; i < (int)R.size(); i++) idx[R[i]] = i;
    ch.push_back({-1, -1, -1, -1}); cnt.push_back(0);
    for (auto& r : R) { int v = 0; for (char c : r) { int& nx = ch[v][lid(c)]; if (nx < 0) { nx = ch.size(); ch.push_back({-1, -1, -1, -1}); cnt.push_back(0); } v = ch[v][lid(c)]; cnt[v]++; } }
    mp.assign(R.size(), 0);
    for (int i = 0; i < (int)R.size(); i++) { int v = 0, l = 0; for (char c : R[i]) { v = node(v, c); if (cnt[v] >= 2) l++; else break; } mp[i] = l; }
    rot.assign(R.size(), vector<int>(n));
    for (int i = 0; i < (int)R.size(); i++) for (int o = 0; o < n; o++) rot[i][o] = idx.at(R[i].substr(o) + R[i].substr(0, o));
    for (int i = 0; i < (int)R.size(); i++) byfirst[lid(R[i][0])].push_back(i);
    int P[8] = {0};
    for (int i = 0; i < (int)R.size(); i++) { int pos = 0; for (int k = 1; k <= 7; k++) { if (pos < n) pos = min(n, pos + mp[rot[i][pos % n]]); P[k] = max(P[k], pos); } }
    m = P[1]; P2 = P[2]; P3 = P[3]; P4 = P[4]; P6 = P[6];
    p3 = 2 * P3 < n; pp = proper_power(W);
  }
  // piece test for r = R[i] restricted to [o, o+l): l <= mp[rot(i, o)]
  bool piece_at(int i, int o, int l) const { if (l <= 0) return l == 0; return l <= mp[rot[i][o % n]]; }
  bool is_piece(const string& s) const { int v = 0; for (char c : s) { v = node(v, c); if (v < 0 || cnt[v] < 2) return false; } return true; }
  // longest cyclic subword of z (from p) that is a subword of an element of R (prefix of an element of R), capped at min(N, n)
  pair<int, int> long_subword(const string& z) const {
    int N = z.size(); if (!N) return {-1, 0};
    for (int p = 0; p < N; p++) { int v = 0, k = 0, lim = min(N, n);
      while (k < lim) { int nx = node(v, z[(p + k) % N]); if (nx < 0) break; v = nx; k++; }
      if (2 * k > n) return {p, k}; }
    return {-1, 0};
  }
  bool dehn_reduced(const string& z) const { return long_subword(z).first < 0; }
  string dehn_reduce(const string& z0) const {
    string z = cyc_reduce(z0);
    while (true) {
      auto h = long_subword(z); if (h.first < 0) return z;
      int p = h.first, k = h.second, N = z.size(); string zz = z + z; string a = zz.substr(p, k);
      int ri = -1; for (int i = 0; i < (int)R.size(); i++) if (R[i].compare(0, k, a) == 0) { ri = i; break; }
      string b = R[ri].substr(k);
      string z2 = cyc_reduce(winv(b) + zz.substr(p + k, N - k));
      if (z2.size() >= z.size()) { fprintf(stderr, "dehn_reduce: no progress\n"); exit(3); }
      z = z2;
    }
  }
  bool has_3site(const string& z) const {
    int N = z.size(); string zz = z + z;
    for (int p = 0; p < N; p++) for (int i : byfirst[lid(zz[p])]) {
      const string& r = R[i]; int la = 0, lim = min(N, n);
      while (la < lim && r[la] == zz[p + la]) la++;
      for (int l = 1; l <= la; l++) {
        int lb = n - l; if (lb <= 0) continue; int pos = 0, k = 0;
        while (pos < lb && k < 3) { int add = min(mp[rot[i][(l + pos) % n]], lb - pos); if (add <= 0) break; pos += add; k++; }
        if (pos >= lb) return true;
      }
    }
    return false;
  }
};

// ---------------------------------------------------------------------------------------------------------------- ladders (DR_1)
// Rel.GL of round41_exact_dr.py: inner boundaries cyc(c_1 ... c_n) of annular ladders on z (with singular: bead chains);
// Lprune > 0: configurations whose raw inner length exceeds Lprune are cut (the inner label of a reduced diagram is the
// concatenation itself, so this loses no diagram with an inner word of length <= Lprune)
static void GL(const Rel& Rl, const string& z, int topmax, int botmin, int botmax, int topmin, bool singular, int Lprune, set<string>& out) {
  int N = z.size(); if (!N) return; int n = Rl.n, m = Rl.m; string zz = z + z; int smin = singular ? 0 : 1;
  vector<string> parts; string first_fl;
  auto emitw = [&](const string& extra) { string w; for (auto& s : parts) w += s; w += extra; out.insert(cyc_reduce(w)); };
  function<void(int, int, const string&, bool, int)> dfs = [&](int pos, int consumed, const string& fl, bool after_copy, int rawlen) {
    step();
    if (Lprune > 0 && rawlen > Lprune) return;
    if (consumed == N) { if (fl == first_fl) emitw(string()); return; }
    int rest = N - consumed;
    if (singular && fl.empty() && !after_copy) {
      for (int k = 1; k <= rest; k++) {
        if (consumed + k == N) { if (first_fl.empty()) emitw(zz.substr(pos, k)); }
        else { parts.push_back(zz.substr(pos, k)); dfs(pos + k, consumed + k, string(), true, rawlen + k); parts.pop_back(); }
      }
    }
    string flinv = winv(fl); int lfl = fl.size();
    for (int i : Rl.byfirst[lid(zz[pos])]) {
      const string& r = Rl.R[i];
      if (lfl && r.compare(n - lfl, lfl, flinv) != 0) continue;
      int la = 0, lim = min(min(topmax, rest), n - lfl);
      while (la < lim && r[la] == zz[pos + la]) {
        la++;
        if (la < topmin) continue;
        for (int lfr = smin; lfr <= m; lfr++) {
          int lc = n - la - lfr - lfl; if (lc < botmin || lc > botmax) continue;
          if (lfr && !Rl.piece_at(i, la, lfr)) continue;
          parts.push_back(winv(r.substr(la + lfr, lc)));
          dfs(pos + la, consumed + la, r.substr(la, lfr), false, rawlen + lc);
          parts.pop_back();
        }
      }
    }
  };
  for (int p = 0; p < N; p++) for (int i : Rl.byfirst[lid(zz[p])]) {
    const string& r = Rl.R[i];
    for (int lfl = smin; lfl <= m; lfl++) {
      string fl = lfl ? winv(r.substr(n - lfl)) : string();
      if (lfl && !Rl.is_piece(fl)) continue;
      int la = 0, lim = min(min(topmax, N), n - lfl);
      while (la < lim && r[la] == zz[p + la]) {
        la++;
        if (la < topmin) continue;
        for (int lfr = smin; lfr <= m; lfr++) {
          int lc = n - la - lfr - lfl; if (lc < botmin || lc > botmax) continue;
          if (lfr && !Rl.piece_at(i, la, lfr)) continue;
          first_fl = fl;
          parts.assign(1, winv(r.substr(la + lfr, lc)));
          dfs(p + la, la, r.substr(la, lfr), false, lc);
        }
      }
    }
  }
}

// ---------------------------------------------------------------------------------------------------------------- cores
struct Core { string w; vector<int> jn; vector<int> fb; vector<int> cl; int nempty = 0; };   // jn sorted positions; fb forbidden
struct CoreKey { string w; vector<int> jn; bool operator<(const CoreKey& o) const { return w != o.w ? w < o.w : jn < o.jn; } };

// annular ladders / bead chains on z: arcs 1..topmax on z, sides pieces (empty only if singular), inner edges 1..botmax, the total
// inner length <= wmax, at most maxlong columns longer than longthr, at most maxempty empty sides (singular), copy segments
// (singular) between empty sides; cores with |columns| <= maxcols only (maxcols = 0: no limit)
static void cores(const Rel& Rl, const string& z, bool singular, int botmax, int longthr, int maxlong, int wmax, bool raw, int maxcols,
                  bool allowcopy, map<CoreKey, Core>& out, int minempty = 0, int maxempty = 1 << 30) {
  int N = z.size(), n = Rl.n, m = Rl.m; string zz = z + z; int topmax = n / 2; int smin = singular ? 0 : 1;
  struct Part { string s; bool copy; };
  vector<Part> parts; string first_fl;
  int curempty = 0;
  auto emit = [&]() {
    if (curempty < minempty) return;
    string w; for (auto& p : parts) w += p.s;
    if (w.empty()) return;
    if (!raw && cyc_reduce(w) != w) return;
    if (raw) { int nc = 0, N2 = w.size(); for (int q = 0; q < N2; q++) if (w[q] == cinv(w[(q + 1) % N2])) nc++; if (nc > 1) return; }
    Core C; C.w = w; int p = 0; int nempty = 0;
    for (auto& q : parts) { C.jn.push_back(p % (int)w.size()); if (q.copy) for (int i = 1; i < (int)q.s.size(); i++) C.fb.push_back((p + i) % (int)w.size()); else C.cl.push_back(q.s.size()); p += q.s.size(); }
    sort(C.jn.begin(), C.jn.end()); C.jn.erase(unique(C.jn.begin(), C.jn.end()), C.jn.end());
    sort(C.fb.begin(), C.fb.end());
    (void)nempty;
    CoreKey K{w, C.jn};
    if (!out.count(K)) out.emplace(K, C);
  };
  function<void(int, int, const string&, bool, int, int, int, int)> dfs = [&](int pos, int consumed, const string& fl, bool after_copy, int nlong, int wlen, int ncols, int nempty) {
    step();
    if (consumed == N) { if (fl == first_fl) emit(); return; }
    int rest = N - consumed;
    if (singular && allowcopy && fl.empty() && !after_copy) {
      for (int k = 1; k <= rest; k++) {
        if (wlen + k > wmax) break;
        if (consumed + k == N) { if (first_fl.empty()) { parts.push_back({zz.substr(pos, k), true}); emit(); parts.pop_back(); } }
        else { parts.push_back({zz.substr(pos, k), true}); dfs(pos + k, consumed + k, string(), true, nlong, wlen + k, ncols, nempty); parts.pop_back(); }
      }
    }
    if (maxcols && ncols >= maxcols) return;
    string flinv = winv(fl); int lfl = fl.size();
    for (int i : Rl.byfirst[lid(zz[pos])]) {
      const string& r = Rl.R[i];
      if (lfl && r.compare(n - lfl, lfl, flinv) != 0) continue;
      int la = 0, lim = min(min(topmax, rest), n - lfl);
      while (la < lim && r[la] == zz[pos + la]) {
        la++;
        for (int lfr = smin; lfr <= m; lfr++) {
          int lc = n - la - lfr - lfl; if (lc < 1 || lc > botmax) continue;
          if (wlen + lc > wmax) continue;
          int nl = nlong + (lc > longthr); if (nl > maxlong) continue;
          if (lfr && !Rl.piece_at(i, la, lfr)) continue;
          int ne = nempty + (lfr == 0); if (ne > maxempty) continue;
          parts.push_back({winv(r.substr(la + lfr, lc)), false}); int sv = curempty; curempty = ne;
          dfs(pos + la, consumed + la, r.substr(la, lfr), false, nl, wlen + lc, ncols + 1, ne);
          curempty = sv; parts.pop_back();
        }
      }
    }
  };
  for (int p = 0; p < N; p++) for (int i : Rl.byfirst[lid(zz[p])]) {
    const string& r = Rl.R[i];
    for (int lfl = smin; lfl <= m; lfl++) {
      string fl = lfl ? winv(r.substr(n - lfl)) : string();
      if (lfl && !Rl.is_piece(fl)) continue;
      int la = 0, lim = min(min(topmax, N), n - lfl);
      while (la < lim && r[la] == zz[p + la]) {
        la++;
        for (int lfr = smin; lfr <= m; lfr++) {
          int lc = n - la - lfr - lfl; if (lc < 1 || lc > botmax) continue;
          if (lc > wmax) continue;
          if (lfr && !Rl.piece_at(i, la, lfr)) continue;
          // empty sides: the left side of the first column is the right side of the last one, so it is counted here once
          int ne0 = (lfl == 0) + (lfr == 0); if (ne0 > maxempty) continue;
          first_fl = fl; curempty = ne0;
          parts.assign(1, {winv(r.substr(la + lfr, lc)), false});
          dfs(p + la, la, r.substr(la, lfr), false, int(lc > longthr), lc, 1, ne0);
        }
      }
    }
  }
}

// ---------------------------------------------------------------------------------------------------------------- strips
// all strips on the cyclic core word w: one-layer discs attached along an arc pi of w, regions r_s = pi_s g_s delta_s^-1 g_{s-1}^-1
// in R (g_0 = g_t empty, other sides nonempty pieces, 1 <= |delta_s| <= n/2), at most one junction in every closed segment, no
// forbidden position strictly inside a segment; |pi| < |w|, or (wrap) pi = all of w starting and ending at a non-junction point
static void strips(const Rel& Rl, const Core& C, int L, bool wrap, map<string, int>& out) {
  int n = Rl.n, m = Rl.m, N = C.w.size(); int half = n / 2;
  int lam = L - 2 * (n - Rl.P3); if (lam < 0) return;
  vector<char> isj(N, 0), isf(N, 0); for (int j : C.jn) isj[j] = 1; for (int f : C.fb) isf[f] = 1;
  for (int a0 = 0; a0 < N; a0++) {
    if (isf[a0]) continue;
    string ww = C.w.substr(a0) + C.w.substr(0, a0);
    vector<char> J(N + 1, 0), F(N + 1, 0); for (int q = 0; q < N; q++) { J[q] = isj[(q + a0) % N]; F[q] = isf[(q + a0) % N]; } J[N] = J[0]; F[N] = F[0];
    vector<int> pre(N + 2, 0); for (int q = 0; q <= N; q++) pre[q + 1] = pre[q] + J[q];
    auto njn = [&](int lo, int hi) { return pre[hi + 1] - pre[lo]; };   // closed [lo, hi], hi <= N
    bool canwrap = wrap && !J[0];
    vector<string> parts;
    function<void(int, int, const string&, int)> dfs = [&](int pos, int gi, const string& gp, int dl) {
      step();
      if (dl + (n - Rl.P3) * (parts.empty() ? 2 : 1) > L) return;
      string gpinv = winv(gp); int lgp = gp.size();
      for (int i : Rl.byfirst[lid(ww[pos])]) {
        const string& r = Rl.R[i];
        if (lgp && r.compare(n - lgp, lgp, gpinv) != 0) continue;
        int lim = min(N - 1 - pos, n - lgp - 1); if (canwrap) lim = min(N - pos, n - lgp - 1);
        int la = 0; int innerj = -1;
        while (la < lim && r[la] == ww[pos + la]) {
          la++; int end = pos + la;
          bool fbad = false; if (F[end - 1] && end - 1 > pos) fbad = true;   // forbidden position strictly inside (pos, end)
          if (fbad) break;
          if (njn(pos, end) > 1) break;
          if (innerj < 0 && end - 1 > pos && J[end - 1]) innerj = end - 1;
          if (innerj >= 0) {
            if (!Rl.piece_at(i, 0, innerj - pos) || !Rl.piece_at(i, innerj - pos, end - innerj)) continue;
          } else if (!Rl.piece_at(i, 0, la)) break;
          bool full = (end == N);
          // end the strip here (g_t empty)
          int ld = n - la - lgp;
          if (ld >= 1 && ld <= half && (N - end) <= lam && dl + ld + (N - end) <= L) {
            if (!full || canwrap) {
              string d = winv(r.substr(la, ld)); string v; for (auto& s : parts) v += s; v += d; v += ww.substr(end);
              v = cyc_reduce(v);
              if (!v.empty()) { auto it = out.find(v); if (it == out.end()) out.emplace(v, (int)parts.size() + 1 + (full ? 100 : 0)); }
            }
          }
          if (full) continue;   // a wrapped strip must end at N
          for (int lg = 1; lg <= m; lg++) {
            int ld2 = n - la - lg - lgp; if (ld2 < 1) break; if (ld2 > half) continue;
            if (!Rl.piece_at(i, la, lg)) continue;
            if (end < N - 1 || (canwrap && end < N)) {
              parts.push_back(winv(r.substr(la + lg, ld2)));
              dfs(end, i, r.substr(la, lg), dl + ld2);
              parts.pop_back();
            }
          }
        }
      }
    };
    dfs(0, -1, string(), 0);
  }
}

// ---------------------------------------------------------------------------------------------------------------- layers
// annular one-layer diagrams on the cyclic word w with junction set jn (no copy segments): segments with at most one junction in
// each closed segment, nonempty piece sides, bottoms 1..botmax; interior = true: bottoms of any length 1..n-1, every segment straddles
// exactly one junction, exactly nreg regions, and the output is the inner word with its junction set (for double layers)
static void layers(const Rel& Rl, const string& w, const vector<int>& jn, int L, int botmax, bool interior, int nreg,
                   set<string>* outv, vector<pair<string, vector<int>>>* outi) {
  int n = Rl.n, m = Rl.m, N = w.size(); string ww = w + w + w;
  vector<char> isj(3 * N + 1, 0); for (int j : jn) for (int k = 0; k < 3; k++) if (j + k * N <= 3 * N) isj[j + k * N] = 1;
  vector<int> pre(3 * N + 2, 0); for (int q = 0; q <= 3 * N; q++) pre[q + 1] = pre[q] + isj[q];
  auto njn = [&](int lo, int hi) { return pre[hi + 1] - pre[lo]; };
  auto inner_count = [&](int lo, int hi) { return hi - lo >= 2 ? pre[hi] - pre[lo + 1] : 0; };   // junctions strictly inside
  vector<string> parts;
  int start = 0; string g0;
  function<void(int, const string&, int)> dfs = [&](int pos, const string& gp, int dl) {
    step();
    if (!interior && dl > L) return;
    int consumed = pos - start;
    if (consumed == N) {
      if (gp == g0) {
        if (!interior) { string v; for (auto& s : parts) v += s; outv->insert(cyc_reduce(v)); }
        else if ((int)parts.size() == nreg) { string v; vector<int> J1; for (auto& s : parts) { J1.push_back(v.size()); v += s; } outi->push_back({v, J1}); }
      }
      return;
    }
    if (interior && (int)parts.size() >= nreg) return;
    string gpinv = winv(gp); int lgp = gp.size();
    for (int i : Rl.byfirst[lid(ww[pos])]) {
      const string& r = Rl.R[i];
      if (r.compare(n - lgp, lgp, gpinv) != 0) continue;
      int la = 0, lim = min(N - consumed, n - lgp - 1);
      while (la < lim && r[la] == ww[pos + la]) {
        la++;
        if (njn(pos, pos + la) > 1) break;
        int ic = inner_count(pos, pos + la);
        if (interior && ic != 1) { if (ic > 1) break; continue; }
        // the segments between junctions strictly inside are pieces
        bool ok = true; { int a = pos; for (int q = pos + 1; q < pos + la; q++) if (isj[q]) { if (!Rl.piece_at(i, a - pos, q - a)) { ok = false; break; } a = q; } if (ok && !Rl.piece_at(i, a - pos, pos + la - a)) ok = false; }
        if (!ok) continue;
        for (int lg = 1; lg <= m; lg++) {
          int ld = n - la - lg - lgp; if (ld < 1) break; if (ld > botmax) continue;
          if (!Rl.piece_at(i, la, lg)) continue;
          string g = r.substr(la, lg);
          if (pos + la - start == N && g != g0) continue;
          parts.push_back(winv(r.substr(la + lg, ld)));
          dfs(pos + la, g, dl + ld);
          parts.pop_back();
        }
      }
    }
  };
  for (int p = 0; p < N; p++) {
    for (int i : Rl.byfirst[lid(ww[p])]) {
      const string& r = Rl.R[i];
      for (int lg0 = 1; lg0 <= m; lg0++) {
        string gg0 = winv(r.substr(n - lg0)); if (!Rl.is_piece(gg0)) continue;
        int la = 0, lim = min(N, n - lg0 - 1);
        while (la < lim && r[la] == ww[p + la]) {
          la++;
          if (njn(p, p + la) > 1) break;
          int ic = inner_count(p, p + la);
          if (interior && ic != 1) { if (ic > 1) break; continue; }
          bool ok = true; { int a = p; for (int q = p + 1; q < p + la; q++) if (isj[q]) { if (!Rl.piece_at(i, a - p, q - a)) { ok = false; break; } a = q; } if (ok && !Rl.piece_at(i, a - p, p + la - a)) ok = false; }
          if (!ok) continue;
          for (int lg = 1; lg <= m; lg++) {
            int ld = n - la - lg - lg0; if (ld < 1) break; if (ld > botmax) continue;
            if (!Rl.piece_at(i, la, lg)) continue;
            string g = r.substr(la, lg);
            if (la == N && g != gg0) continue;
            start = p; g0 = gg0;
            parts.assign(1, winv(r.substr(la + lg, ld)));
            dfs(p + la, g, ld);
          }
        }
      }
    }
  }
}

// ---------------------------------------------------------------------------------------------------------------- DR_2
struct DRres { string u; map<string, set<string>> shapes; long long ncores = 0; };

static DRres DR2(const Rel& Rl, const string& s, int L) {
  DRres res; int n = Rl.n, m = Rl.m, half = n / 2;
  string u = Rl.dehn_reduce(s); res.u = u;
  map<string, set<string>> cand;
  auto add = [&](const string& v, const string& sh) { if (v.empty() || (int)v.size() > L) return; if (!Rl.dehn_reduced(v)) return; res.shapes[canon(v)].insert(sh); };
  add(u, "u");
  { set<string> S; GL(Rl, u, half, 1, half, 1, true, NOLPRUNE ? 0 : L, S); for (auto& v : S) add(v, "ladder/beads"); }
  { set<string> Ms; GL(Rl, u, half, 2, Rl.P2, max(1, n - Rl.P4), false, 0, Ms);
    for (auto& M : Ms) { set<string> S; GL(Rl, M, Rl.P2, max(1, n - Rl.P4), half, 2, false, NOLPRUNE ? 0 : L, S); for (auto& v : S) add(v, "brick"); } }
  int lam = L - 2 * (n - Rl.P3);
  int bs = lam >= 0 ? min(n - 1, lam + 2 * m) : 0, bl = min(n - 1, 4 * m);
  int tmax = lam >= 0 ? 2 + lam / max(1, n - Rl.P4) : 0;
  int wstrip = lam >= 0 ? lam + tmax * Rl.P2 : 0;                 // |w| = U + |pi| <= lam + t P2
  // layers: J straddlers (bottoms >= n - P4, tops <= P2) and sigma <= 2 fan shells (bottoms >= n - P3, tops <= m)
  int wlayer = 0;
  for (int sg = 0; sg <= 2; sg++) { int rest = L - sg * (n - Rl.P3); if (rest < 0) break; wlayer = max(wlayer, (rest / max(1, n - Rl.P4)) * Rl.P2 + sg * m); }
  // empty rung: exactly two fan shells (sigma = 2), J columns with J (n - P4) <= lam, columns <= 3m
  int jrung = lam >= 0 ? lam / max(1, n - Rl.P4) : 0, wrung = jrung * Rl.P2 + 2 * m;
  int wmax = max(wstrip, wlayer);
  auto sok = [&](const Core& C) { if (lam < 0) return false; int mx = 0, nl = 0; for (int c : C.cl) { mx = max(mx, c); if (c > max(lam, 2 * m)) nl++; } return mx <= bs && nl <= 2 && (int)C.w.size() <= wstrip; };
  auto lok = [&](const Core& C) { int mx = 0, nl = 0; for (int c : C.cl) { mx = max(mx, c); if (c > 2 * m) nl++; } return mx <= bl && nl <= 2 && C.fb.empty() && (int)C.w.size() <= wlayer; };
  // (1) non-singular cores (Round 45): strips (+ wrapped strips), layers (raw cores: layers only)
  map<CoreKey, Core> CS;
  cores(Rl, u, false, max(bs, bl), max(lam, 2 * m), 2, wmax, ORAW, 0, false, CS);
  res.ncores = CS.size();
  for (auto& kv : CS) {
    const Core& C = kv.second;
    bool reduced = cyc_reduce(C.w) == C.w;
    if (sok(C) && reduced) { map<string, int> SV; strips(Rl, C, L, OWRAP, SV); for (auto& sv : SV) if ((int)sv.first.size() <= L) add(sv.first, sv.second >= 100 ? "wrapstrip" : "strip" + to_string(min(sv.second, 9))); }
    if (lok(C)) { set<string> SV; layers(Rl, C.w, C.jn, L, half, false, 0, &SV, nullptr); for (auto& v : SV) add(v, "layer"); }
  }
  if (OSING) {
    // (2) bead chains (empty sides at contact vertices, copy segments): strips only, |w| <= wstrip (report section 1.7)
    if (lam >= 0) {
      map<CoreKey, Core> CB;
      cores(Rl, u, true, bs, max(lam, 2 * m), 2, wstrip, false, 0, true, CB, 1);
      res.ncores += CB.size();
      for (auto& kv : CB) { const Core& C = kv.second; if (!sok(C)) continue; map<string, int> SV; strips(Rl, C, L, false, SV); for (auto& sv : SV) if ((int)sv.first.size() <= L) add(sv.first, "beadstrip" + to_string(min(sv.second, 9))); }
    }
    // (3) one empty rung (a vertex of degree 4 on u), no copy segment: layers only (report section 1.5)
    map<CoreKey, Core> CE;
    if (lam >= 0 && jrung >= 1) cores(Rl, u, true, min(n - 1, 3 * m), 2 * m, 2, wrung, false, jrung, false, CE, 1, 1);
    res.ncores += CE.size();
    for (auto& kv : CE) { const Core& C = kv.second; if (!lok(C)) continue; set<string> SV; layers(Rl, C.w, C.jn, L, half, false, 0, &SV, nullptr); for (auto& v : SV) add(v, "runglayer"); }
  }
  if (ODBL) {
    // double layers: cores with at most two columns (any column length), a ring of J interior regions each straddling one junction,
    // then a layer on the inner word of the ring
    map<CoreKey, Core> C2;
    cores(Rl, u, false, n - 1, n, 99, 2 * Rl.P2, false, 2, false, C2);
    for (auto& kv : C2) {
      const Core& C = kv.second; int J = C.jn.size(); if (J < 1 || J > 2) continue;
      vector<pair<string, vector<int>>> I; layers(Rl, C.w, C.jn, L, n - 1, true, J, nullptr, &I);
      for (auto& wi : I) { set<string> SV; layers(Rl, wi.first, wi.second, L, half, false, 0, &SV, nullptr); for (auto& v : SV) add(v, "dbllayer"); }
    }
  }
  return res;
}

// ---------------------------------------------------------------------------------------------------------------- main
static string pkcat(const Rel& R) { if (R.pp) return "pp"; if (R.p3) return "P3"; return 2 * R.P2 < R.n ? "2P2<n" : "2P2>=n"; }

int main(int argc, char** argv) {
  int a = 1;
  for (; a < argc && argv[a][0] == '-' && argv[a][1] == '-'; a++) {
    string o = argv[a];
    if (o == "--sing") OSING = true; else if (o == "--wrap") OWRAP = true; else if (o == "--dbl") ODBL = true; else if (o == "--raw") ORAW = true;
    else if (o == "--full") OSING = OWRAP = ODBL = ORAW = true;
    else if (o == "--noLprune") NOLPRUNE = true;
    else if (o == "--steps") STEPLIM = atoll(argv[++a]);
    else { fprintf(stderr, "unknown option %s\n", o.c_str()); return 1; }
  }
  if (a >= argc) { fprintf(stderr, "usage: dr2 [options] certify|info|pairs|compare ...\n"); return 1; }
  string mode = argv[a++];
  string flags = string(OSING ? " sing" : "") + (OWRAP ? " wrap" : "") + (ODBL ? " dbl" : "") + (ORAW ? " raw" : "");
  if (mode == "info") {
    Rel R(argv[a]); string s = argv[a + 1]; int L = atoi(argv[a + 2]);
    printf("n %d m %d P2 %d P3 %d P4 %d P6 %d %s\n", R.n, R.m, R.P2, R.P3, R.P4, R.P6, pkcat(R).c_str());
    STEPS = 0; DRres r = DR2(R, s, L);
    printf("u %s strong %d cores %lld steps %lld\n", r.u.c_str(), (int)(R.dehn_reduced(r.u) && !R.has_3site(r.u)), r.ncores, STEPS);
    vector<pair<string, set<string>>> V(r.shapes.begin(), r.shapes.end());
    sort(V.begin(), V.end(), [](auto& x, auto& y) { return x.first.size() != y.first.size() ? x.first.size() < y.first.size() : x.first < y.first; });
    for (auto& kv : V) { printf("%zu %s", kv.first.size(), kv.first.c_str()); for (auto& sh : kv.second) printf(" %s", sh.c_str()); printf("\n"); }
    return 0;
  }
  if (mode == "certify") {
    string fn = argv[a]; int L = atoi(argv[a + 1]); int K = 0, NCH = 1; if (a + 3 < argc) { K = atoi(argv[a + 2]); NCH = atoi(argv[a + 3]); }
    // pass 1: multiplicities
    map<pair<string, string>, int> mult; vector<pair<string, string>> order;
    { ifstream in(fn); string W, s0, line; while (getline(in, line)) { istringstream is(line); if (!(is >> W >> s0)) continue; auto k = make_pair(W, s0); auto it = mult.find(k); if (it == mult.end()) { mult[k] = 1; order.push_back(k); } else it->second++; } }
    map<string, long long> tot, totl; unordered_map<string, unique_ptr<Rel>> cache; unordered_map<string, int> okc;
    map<pair<string, string>, pair<string, vector<string>>> ucache;   // (W, canon u) -> status, others
    printf("# round46_exact_dr2 certify %s L %d flags%s steps %lld chunk %d/%d\n", fn.c_str(), L, flags.c_str(), STEPLIM, K, NCH);
    for (size_t ix = 0; ix < order.size(); ix++) {
      if ((int)(ix % NCH) != K) continue;
      const string& W = order[ix].first; const string& s0 = order[ix].second; int ml = mult[order[ix]];
      if (!okc.count(W)) { if (cache.size() > 20000) cache.clear(); auto R = make_unique<Rel>(W); okc[W] = (!R->pp && !R->p3 && R->P6 < R->n && 2 * R->P2 < R->n); cache[W] = move(R); }
      if (!okc[W]) continue;
      if (!cache.count(W)) cache[W] = make_unique<Rel>(W);
      const Rel& R = *cache[W];
      tot["pairs C7-P3 2P2<n"]++; totl["pairs C7-P3 2P2<n"] += ml;
      int sig = L / (R.n - R.P3);
      if (sig > 2) { tot["SKIP-SIGMA"]++; totl["SKIP-SIGMA"] += ml; printf("CERT2 W %s s %s L %d sigma %d lines %d SKIP-SIGMA\n", W.c_str(), s0.c_str(), L, sig, ml); continue; }
      string u = R.dehn_reduce(s0);
      if (!R.dehn_reduced(u) || R.has_3site(u)) { tot["U3SITE"]++; totl["U3SITE"] += ml; printf("CERT2 W %s s %s L %d sigma %d u %s lines %d U3SITE\n", W.c_str(), s0.c_str(), L, sig, u.c_str(), ml); continue; }
      auto key = make_pair(W, canon(u)); string st; vector<string> others; long long nc = -1, stp = 0;
      auto it = ucache.find(key);
      if (it != ucache.end()) { st = it->second.first; others = it->second.second; }
      else {
        STEPS = 0;
        try {
          DRres r = DR2(R, u, L); nc = r.ncores; stp = STEPS;
          for (auto& kv : r.shapes) if (kv.first != canon(u)) { string t = kv.first + "["; bool f = true; for (auto& sh : kv.second) { t += (f ? "" : ",") + sh; f = false; } t += "]"; others.push_back(t); }
          sort(others.begin(), others.end(), [](const string& x, const string& y) { size_t a1 = x.find('['), b1 = y.find('['); return a1 != b1 ? a1 < b1 : x < y; });
          st = others.empty() ? "EXACT1" : "MULTI";
        } catch (BudgetHit&) { st = "SKIP-BUDGET"; stp = STEPS; }
        if (ucache.size() > 400000) ucache.clear();
        ucache[key] = {st, others};
      }
      tot[st]++; totl[st] += ml;
      for (auto& o : others) { string sh = o.substr(o.find('[') + 1); tot["MULTI shape " + sh]++; }
      printf("CERT2 W %s s %s L %d sigma %d u %s lines %d cores %lld steps %lld DR2<=L %zu %s", W.c_str(), s0.c_str(), L, sig, u.c_str(), ml, nc, stp, 1 + others.size(), st.c_str());
      for (size_t q = 0; q < others.size() && q < 6; q++) printf(" %s", others[q].c_str());
      printf("\n"); fflush(stdout);
    }
    printf("# certify pairs:"); for (auto& kv : tot) printf(" '%s': %lld,", kv.first.c_str(), kv.second); printf("\n");
    printf("# certify lines:"); for (auto& kv : totl) printf(" '%s': %lld,", kv.first.c_str(), kv.second); printf("\n");
    return 0;
  }
  if (mode == "pairs") {
    ifstream in(argv[a]); string line; map<string, long long> tot;
    while (getline(in, line)) {
      istringstream is(line); vector<string> f; string x; while (is >> x) f.push_back(x);
      if (f.empty() || (f[0] != "TWOLAYER" && f[0] != "CAPCLOSED")) continue;
      string W = f[2], u, v; for (size_t i = 0; i + 1 < f.size(); i++) { if (f[i] == "u" && u.empty()) u = f[i + 1]; if (f[i] == "v" && v.empty()) v = f[i + 1]; }
      Rel R(W); string cv = canon(v); STEPS = 0;
      int L = max((int)v.size(), (int)u.size());
      bool in2 = false; string sh;
      try { DRres r = DR2(R, u, L); auto it = r.shapes.find(cv); in2 = it != r.shapes.end(); if (in2) for (auto& q : it->second) sh += q + ","; } catch (BudgetHit&) { sh = "BUDGET"; }
      string key = f[0] + "/" + pkcat(R); tot[key + " pairs"]++; tot[key + " in DR2"] += in2;
      printf("PAIR %s W %s u %s v %s |v| %zu L %d: in DR2 %d %s steps %lld\n", key.c_str(), W.c_str(), u.c_str(), v.c_str(), v.size(), L, (int)in2, sh.c_str(), STEPS);
      fflush(stdout);
    }
    printf("# pairs:"); for (auto& kv : tot) printf(" '%s': %lld,", kv.first.c_str(), kv.second); printf("\n");
    return 0;
  }
  if (mode == "compare") {
    ifstream in(argv[a]); string line; map<string, long long> tot;
    while (getline(in, line)) {
      if (line.rfind("BALLW ", 0) != 0) continue;
      istringstream is(line); vector<string> f; string x; while (is >> x) f.push_back(x);
      string W = f[1], u0 = f[2]; int cap = stoi(f[3]), LM = stoi(f[4]); bool full = f[6] == "1";
      Rel R(W); tot["lines"]++;
      LM = min(LM, 3 * (R.n - R.P3) - 1);
      if (LM < (int)u0.size()) { tot["u longer than 3(n-P3)-1"]++; continue; }
      set<string> A; for (size_t i = 11; i < f.size(); i++) if ((int)f[i].size() <= LM && R.dehn_reduced(f[i])) A.insert(canon(f[i]));
      STEPS = 0; set<string> B;
      try { DRres r = DR2(R, u0, LM); for (auto& kv : r.shapes) B.insert(kv.first); } catch (BudgetHit&) { tot["SKIP-BUDGET"]++; printf("DR2CMP W %s u %s SKIP-BUDGET\n", W.c_str(), u0.c_str()); continue; }
      int oa = 0, ob = 0; string ex; for (auto& w : A) if (!B.count(w)) { oa++; ex += " " + w; } for (auto& w : B) if (!A.count(w)) ob++;
      tot["compared"]++; if (oa) tot["BALL-ONLY lines"]++; if (ob) tot["enum-only lines"]++; if (full) tot["ball at budget"]++;
      printf("DR2CMP W %s u %s cap %d LM %d full %d: ball %zu DR2 %zu ball-only %d enum-only %d%s%s\n", W.c_str(), u0.c_str(), cap, LM, (int)full, A.size(), B.size(), oa, ob, oa ? " BALL-ONLY" : "", ex.c_str());
      fflush(stdout);
    }
    printf("# compare:"); for (auto& kv : tot) printf(" '%s': %lld,", kv.first.c_str(), kv.second); printf("\n");
    return 0;
  }
  fprintf(stderr, "unknown mode %s\n", mode.c_str()); return 1;
}
