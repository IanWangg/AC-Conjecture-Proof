// Round 49, track exact (research/round-49-exact.md section 1): the edge-consistent tiling filter T_sigma (Theorem G), as a test of
// given words and as a generator of the set Tile_sigma(u; L) of all cyclic words v, |v| <= L, that admit a tiling with exactly
// sigma shells, are cyclically reduced and Dehn-reduced and have phi(v) = +-phi(u).  Same definitions as
// experiments/round49_exact_gapfilter.py (the independent Python implementation of the test); written separately.
//
//   test  FILE SIGMA            FILE: CERT3 lines (W ... u U ... NEW3:v ...): prints KEEP / DROP per word (|v| = its own L)
//   cand  FILE L SIGMA [K NCH]  FILE: lines "W s [mult]": the weak C_sigma candidates (sigma disjoint 3-site arcs + <= L - sigma(n-P3)
//                               free letters), each tested with T_sigma: prints CAND lines with the kept words
//   gen   FILE L SIGMA [K NCH]  FILE: lines "W s [mult]" or CERT3 lines (u = Dehn reduction of s, given by the line's u field if
//                               present): prints TILE lines with every generated word not equal to u
// Tiles (doubled costs): S shell (complement = A M B, M one piece), B ((0,1), |M| >= 2, M <= k pieces: 2 max(0, k-2), k <= 6),
// C column, DL / DR bead corner regions, P (two v-edges, cost 1, 0 if n-2m <= gmax), DL*/DR* (3), F copy segment of u^{+-1};
// vertices: degree 3 (shared edge e: c_X[0,e) = inverse of the last e letters of r_Y, a piece; cost 0), wild vertex (4),
// bead corners (0), wild corners (6).  Total <= 2 sigma, non-shell length <= gmax = L - sigma (n - P3).
#include <bits/stdc++.h>
using namespace std;
static const int INF = 1000000000, FREE = -1, CORNER = 0, NONE = -2;
static char cinv(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static string winv(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = cinv(c); return r; }
static string freered(const string& w) { string s; for (char c : w) { if (!s.empty() && s.back() == cinv(c)) s.pop_back(); else s.push_back(c); } return s; }
static string cycred(string w) { w = freered(w); while (w.size() >= 2 && w[0] == cinv(w.back())) w = w.substr(1, w.size() - 2); return w; }
static string canon(const string& w) {
  string best = w, iv = winv(w); int N = w.size();
  for (int i = 0; i < N; i++) { string a = w.substr(i) + w.substr(0, i); if (a < best) best = a; string b = iv.substr(i) + iv.substr(0, i); if (b < best) best = b; }
  return best;
}
enum Typ { S_, B_, C_, P_, DL_, DR_, DLs_, DRs_ };
struct Rl {
  string W; int n, m, P3; vector<string> rot; map<string, int> idx;
  vector<vector<int>> mp, msuf; set<string> prefset; unordered_map<string, int> prefcnt;
  int gmax = 0, pcost = 1;
  unordered_map<long long, int> cc;      // cost cache
  explicit Rl(const string& W0) {
    W = cycred(W0); n = W.size();
    set<string> R; for (int i = 0; i < n; i++) { R.insert(W.substr(i) + W.substr(0, i)); string v = winv(W); R.insert(v.substr(i) + v.substr(0, i)); }
    rot.assign(R.begin(), R.end()); for (int i = 0; i < (int)rot.size(); i++) idx[rot[i]] = i;
    for (auto& r : rot) for (int l = 1; l <= n; l++) prefcnt[r.substr(0, l)]++;
    int K = rot.size(); mp.assign(K, vector<int>(n, 0)); msuf.assign(K, vector<int>(n + 1, 0));
    for (int i = 0; i < K; i++) for (int p = 0; p < n; p++) {
      string q = rot[i].substr(p) + rot[i].substr(0, p); int l = 0;
      while (l < n && prefcnt[q.substr(0, l + 1)] >= 2) l++;
      mp[i][p] = l;
    }
    for (int i = 0; i < K; i++) for (int p = 1; p <= n; p++) { int l = 0; while (l + 1 <= n && mp[i][((p - l - 1) % n + n) % n] >= l + 1) l++; msuf[i][p] = l; }
    // P_k (greedy)
    vector<int> P(9, 0);
    for (int i = 0; i < K; i++) { int pos = 0; for (int k = 1; k <= 8; k++) { if (pos < n) pos = min(n, pos + mp[i][pos % n]); P[k] = max(P[k], pos); } }
    m = P[1]; P3 = P[3]; Pk = P;
  }
  vector<int> Pk;
  int pc(int i, int a, int b) const { if (b <= a) return 0; int pos = a, k = 0; while (pos < b) { int add = mp[i][((pos % n) + n) % n]; if (add <= 0) return INF; pos += add; k++; } return k; }
  int reach(int i, int a, int k) const { int pos = a; for (int t = 0; t < k; t++) { int add = mp[i][((pos % n) + n) % n]; if (add <= 0) break; pos += add; } return pos - a; }
  int reachback(int i, int b, int k) const { int pos = b; for (int t = 0; t < k; t++) { int pp = ((pos % n) + n) % n; if (pp == 0) pp = n; int add = msuf[i][pp]; if (add <= 0) break; pos -= add; } return b - pos; }
  int common(int iX, int lX, int iY) const { const string& a = rot[iX]; const string& b = rot[iY]; int lim = mp[iX][lX % n], e = 0; while (e < lim && a[(lX + e) % n] == cinv(b[n - 1 - e])) e++; return e; }
  vector<int> sides(int i, int l, bool right, int val) const {
    if (val >= 1) return {val}; if (val == CORNER) return {0};
    vector<int> r; int mx = right ? mp[i][l % n] : msuf[i][n]; for (int a = mx; a >= 1; a--) r.push_back(a); return r;
  }
  int cost(int typ, int i, int l, int lL, int lR) {
    long long key = ((((long long)typ * 64 + i) * 64 + l) * 64 + (lL + 2)) * 64 + (lR + 2);
    auto it = cc.find(key); if (it != cc.end()) return it->second;
    int v = cost0(typ, i, l, lL, lR); cc[key] = v; return v;
  }
  int cost0(int typ, int i, int l, int lL, int lR) const {
    int c = n - l;
    if (typ == P_) return pcost; if (typ == DLs_ || typ == DRs_) return 3;
    if (typ == DL_) {
      if (lL != CORNER) return INF; int best = INF;
      for (int a : sides(i, l, true, lR)) for (int k = 1; k <= 5; k++) {   // cost 2(k-1) <= 8 = 2 sigma for sigma <= 4
        int x = reach(i, l + a, k - 1), tot = min(a + x, c - 1); if (tot < a) break;
        if (pc(i, 0, l + tot) >= 4) { best = min(best, 2 * (k - 1)); break; }
      }
      return best;
    }
    if (typ == DR_) {
      if (lR != CORNER) return INF; int best = INF;
      for (int b : sides(i, l, false, lL)) for (int k = 1; k <= 5; k++) {   // cost 2(k-1) <= 8 = 2 sigma for sigma <= 4
        int y = reachback(i, n - b, k - 1), tot = min(b + y, c - 1); if (tot < b) break;
        if (pc(i, n - tot, n + l) >= 4) { best = min(best, 2 * (k - 1)); break; }
      }
      return best;
    }
    if (lL == CORNER || lR == CORNER) return INF;
    int best = INF;
    for (int a : sides(i, l, true, lR)) for (int b : sides(i, l, false, lL)) {
      if (a + b > c) continue;
      if (typ == S_) { if (a + b <= c - 1 && pc(i, l + a, n - b) <= 1) return 0; }
      else if (typ == B_) { if (c - a - b >= 2) { int k = pc(i, l + a, n - b); if (k <= 6) best = min(best, 2 * max(0, k - 2)); } }
      else if (typ == C_) {
        if (a + b > c - 1) continue;
        for (int tot = 2; tot <= 6; tot++) {
          if (2 * (tot - 2) >= best) break; bool hit = false;
          for (int i1 = 1; i1 < tot && !hit; i1++) {
            int i2 = tot - i1; int X = reach(i, l + a, i2 - 1), Y = reachback(i, n - b, i1 - 1), room = c - 1 - a - b;
            for (int y = min(Y, room); y >= 0; y--) { int x = min(X, room - y); if (pc(i, n - b - y, n + l + a + x) >= 4) { hit = true; break; } }
          }
          if (hit) { best = min(best, 2 * (tot - 2)); break; }
        }
      }
    }
    return best;
  }
  // linear Dehn check of the subwords of z starting at positions >= from - n
  bool dehn_lin(const string& z, int from) const {
    int N = z.size();
    for (int p = max(0, from - n); p < N; p++) { int k = 0; while (p + k < N && k < n && prefcnt.count(z.substr(p, k + 1))) k++; if (2 * k > n) return false; }
    return true;
  }
  bool dehn_cyc(const string& z) const {
    int N = z.size(); string zz = z + z + z;
    for (int p = 0; p < N; p++) { int k = 0, lim = min(N, n); while (k < lim && prefcnt.count(zz.substr(p, k + 1))) k++; if (2 * k > n) return false; }
    return true;
  }
  string dehn_reduce(string z) const {   // greedy Dehn reduction (replace a subword > n/2 of a relator by the inverse of its complement)
    z = cycred(z);
    for (;;) {
      int N = z.size(); bool ch = false; string zz = z + z;
      for (int p = 0; p < N && !ch; p++) {
        for (auto& r : rot) {
          int k = 0; while (k < min(N, n) && zz[p + k] == r[k]) k++;
          if (2 * k > n) { string rest = zz.substr(p + k, N - k); string nw = cycred(winv(r.substr(k)) + rest); z = nw; ch = true; break; }
        }
      }
      if (!ch) return z;
    }
  }
};
static int phi_of(const string& W, const string& w) { int ex = 0, ey = 0; for (char c : W) { if (c == 'x') ex++; else if (c == 'X') ex--; else if (c == 'y') ey++; else ey--; } int px = ey, py = -ex, s = 0; for (char c : w) s += c == 'x' ? px : c == 'X' ? -px : c == 'y' ? py : -py; return s; }

struct Pend { int typ; int i; int l; int lL; };   // typ -1: at a corner (K), -2: after a copy segment (F)
struct Search {
  Rl& T; int sigma, budget, gmax, L, maxt; bool gen; string v; int N; int phiu; string W;
  set<string> cyc_u; vector<string> copies; set<string> out; long long nodes = 0, NODELIM = 400000000LL; bool hitlim = false;
  int typ0, i0, l0;
  bool pockets() const { return sigma >= 4; }   // Lemma NP
  string cur; bool found = false;
  unordered_set<unsigned long long> seen;   // test mode memo
  vector<vector<int>> lcp;                  // test mode: lcp[o][i] = longest common prefix of v[o..) and rot_i (<= maxt)
  vector<vector<pair<int,int>>> tat;        // test mode: tiles (l, i) matching v at offset o; gen mode: all tiles (in tat[0])
  vector<pair<int,int>> alltiles;
  Search(Rl& T_, int sig, int L_, bool gen_, const string& u, const string& v_) : T(T_), sigma(sig), L(L_), gen(gen_), v(v_) {
    budget = 2 * sig; gmax = T.gmax; maxt = T.n / 2; N = v.size(); W = T.W; phiu = phi_of(T.W, u);
    for (const string& w : {u, winv(u)}) { string ww = w + w; for (int p = 0; p < (int)w.size(); p++) for (int l = 1; l <= (int)w.size(); l++) cyc_u.insert(ww.substr(p, l)); }
    for (auto& s : cyc_u) if ((int)s.size() <= gmax) copies.push_back(s);
  }
  bool tile_ok(int o, int i, int l) {   // test mode: the tile r_i[0,l) matches v at offset o of the current rotation
    if (!gen) return o < N && lcp[o][i] >= l;
    return (int)cur.size() + l <= L;
  }
  bool shell(int i, int l) const { return T.pc(i, l, T.n) <= 3; }
  int fin(int typ, int i, int l, int lL, int lR) { if (lL == NONE) return 0; return T.cost(typ, i, l, lL, lR); }
  void accept() {
    if (!gen) { found = true; return; }
    const string& z = cur; int Z = z.size();
    if (Z < 2 || z[0] == cinv(z[Z - 1])) return;
    if (!T.dehn_cyc(z)) return;
    int f = phi_of(W, z); if (f != phiu && f != -phiu) return;
    out.insert(canon(z));
  }
  // closure: the vertex between the last tile (pend) and the anchor
  void closure(const Pend& pd, int cost, bool cs, int eA) {
    if (pd.typ < 0) {
      if (typ0 == DL_) { if (cost + T.cost(DL_, i0, l0, CORNER, eA) <= budget) accept(); return; }
      if (cost + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget) accept();
      return;
    }
    if (typ0 == DL_ || pd.typ == DR_ || pd.typ == DRs_ || pd.lL == NONE) return;
    if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 4 <= budget) { accept(); return; }
    int em = T.common(pd.i, pd.l, i0);
    for (int e = 1; e <= em; e++) if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, e) + T.cost(typ0, i0, l0, e, eA) <= budget) { accept(); return; }
    if (cs && cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget) accept();
  }
  void rec(int o, int nS, int cost, int gap, Pend pd, bool cs, int eA) {
    if (found) return;
    if (cost > budget || gap > gmax || nS > sigma) return;
    if (++nodes > NODELIM) { hitlim = true; return; }
    if (!gen) {
      unsigned long long key = (unsigned long long)o;
      key = key * 8 + nS; key = key * 16 + cost; key = key * 64 + gap; key = key * 16 + (pd.typ + 3); key = key * 64 + pd.i;
      key = key * 64 + pd.l; key = key * 64 + (pd.lL + 3); key = key * 2 + (cs ? 1 : 0); key = key * 64 + (eA + 3);
      if (!seen.insert(key).second) return;
    }
    int len = gen ? (int)cur.size() : o;
    if (gen && len + (sigma - nS) * (T.n - T.P3) > L) return;
    if (nS == sigma && (gen ? true : o == N)) closure(pd, cost, cs, eA);
    if (!gen && o == N) return;
    auto app = [&](int i, int l) -> bool {   // gen: append the tile and check free and Dehn reduction; test: match
      if (!gen) return true;
      if (!cur.empty() && cur.back() == cinv(T.rot[i][0])) return false;
      size_t old = cur.size(); cur += T.rot[i].substr(0, l);
      if (!T.dehn_lin(cur, old)) { cur.resize(old); return false; }
      return true;
    };
    auto pop = [&](int l) { if (gen) cur.resize(cur.size() - l); };
    const vector<pair<int,int>>& TL = gen ? alltiles : tat[o];
    if (pd.typ < 0) {
      for (auto [l, i] : TL) {
        if (!tile_ok(o, i, l)) continue;
        if (!app(i, l)) continue;
        rec(o + l, nS, cost, gap + l, Pend{DL_, i, l, CORNER}, cs, eA);
        if (pockets()) rec(o + l, nS, cost, gap + l, Pend{DLs_, i, l, CORNER}, cs, eA);
        for (int ty : {S_, B_, C_, P_}) {
          if (ty == P_ && !pockets()) continue;
          if (ty == S_) { if (shell(i, l)) rec(o + l, nS + 1, cost + 6, gap, Pend{S_, i, l, FREE}, cs, eA); }
          else rec(o + l, nS, cost + 6, gap + l, Pend{ty, i, l, FREE}, cs, eA);
        }
        pop(l);
      }
      if (pd.typ == -1) {   // copy segment after a corner
        if (gen) {
          for (auto& c : copies) {
            if ((int)cur.size() + (int)c.size() > L) continue;
            if (!cur.empty() && cur.back() == cinv(c[0])) continue;
            size_t old = cur.size(); cur += c;
            if (T.dehn_lin(cur, old)) rec(o + c.size(), nS, cost, gap + c.size(), Pend{-2, 0, 0, 0}, true, eA);
            cur.resize(old);
          }
        } else {
          for (int l = 1; o + l <= N; l++) { if (!cyc_u.count(v.substr(o, l))) break; rec(o + l, nS, cost, gap + l, Pend{-2, 0, 0, 0}, true, eA); }
        }
      }
      return;
    }
    bool isA = (pd.lL == NONE);
    if (pd.typ == DR_ || pd.typ == DRs_) {
      if (isA) return;
      int c = pd.typ == DR_ ? T.cost(DR_, pd.i, pd.l, pd.lL, CORNER) : 3;
      rec(o, nS, cost + c, gap, Pend{-1, 0, 0, 0}, true, eA);
      return;
    }
    // wild corner after a region tile
    int cfree = fin(pd.typ, pd.i, pd.l, pd.lL, FREE);
    rec(o, nS, cost + cfree + 6, gap, Pend{-1, 0, 0, 0}, true, isA ? FREE : eA);
    for (auto [l, i] : TL) {
      if (!tile_ok(o, i, l)) continue;
      int em = T.common(pd.i, pd.l, i);
      bool any = em >= 1 || cost + cfree + 4 <= budget;
      if (!any) continue;
      if (!app(i, l)) continue;
      bool sh = shell(i, l);
      for (int e = 1; e <= em; e++) {
        int c = fin(pd.typ, pd.i, pd.l, pd.lL, e); if (cost + c > budget) continue;
        int ne = isA ? e : eA;
        if (sh) rec(o + l, nS + 1, cost + c, gap, Pend{S_, i, l, e}, cs, ne);
        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; rec(o + l, nS, cost + c, gap + l, Pend{ty, i, l, e}, cs, ne); }
      }
      if (cost + cfree + 4 <= budget) {
        int ne = isA ? FREE : eA;
        if (sh) rec(o + l, nS + 1, cost + cfree + 4, gap, Pend{S_, i, l, FREE}, cs, ne);
        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; rec(o + l, nS, cost + cfree + 4, gap + l, Pend{ty, i, l, FREE}, cs, ne); }
      }
      pop(l);
    }
  }
  // run over anchors
  void run() {
    int K = T.rot.size();
    alltiles.clear(); for (int l = 1; l <= maxt; l++) for (int i = 0; i < K; i++) alltiles.push_back({l, i});
    vector<int> at = sigma >= 1 ? vector<int>{S_} : vector<int>{B_, C_, DL_};
    if (!gen) {
      string v0 = v;
      for (int j = 0; j < N && !found; j++) {
        v = v0.substr(j) + v0.substr(0, j); seen.clear();
        lcp.assign(N, vector<int>(K, 0));
        for (int o = 0; o < N; o++) for (int i = 0; i < K; i++) { int k = 0; while (k < maxt && o + k < N && v[o + k] == T.rot[i][k]) k++; lcp[o][i] = k; }
        tat.assign(N + 1, {});
        for (int o = 0; o < N; o++) for (int l = 1; l <= maxt; l++) for (int i = 0; i < K; i++) if (lcp[o][i] >= l) tat[o].push_back({l, i});
        for (int l = 1; l <= maxt && l <= N && !found; l++) for (int i = 0; i < K && !found; i++) {
          if (!tile_ok(0, i, l)) continue;
          for (int ty : at) {
            if (found) break;
            if (ty == S_ && !shell(i, l)) continue;
            typ0 = ty; i0 = i; l0 = l;
            if (l == N) continue;
            seen.clear();   // the memo is per anchor (closure conditions depend on the anchor)
            rec(l, ty == S_ ? 1 : 0, 0, ty == S_ ? 0 : l, Pend{ty, i, l, NONE}, ty == DL_, NONE);
          }
        }
      }
      v = v0;
    } else {
      for (int l = 1; l <= maxt; l++) for (int i = 0; i < K; i++) {
        if (!shell(i, l)) continue;
        if (l + (sigma - 1) * (T.n - T.P3) > L) continue;
        typ0 = S_; i0 = i; l0 = l; cur = T.rot[i].substr(0, l);
        if (!T.dehn_lin(cur, 0)) continue;
        rec(l, 1, 0, 0, Pend{S_, i, l, NONE}, false, NONE);
      }
    }
  }
};

// Theorem G applies when no disc hangs off v (sigma = 4: a leaf block on v holds >= 3 shells and its corner region has i <= 2, so its
// two v-arcs have length >= n - 2m) and no one-region bead fits (|beta| = n/2):  n - 2m > gmax (sigma = 4)  and  n > 2 gmax.
// Lemma NP (no pockets for sigma <= 3): a region with two v-edges, a bead region holding both corners and a disc hanging off v
// are impossible when sigma <= 3, so P, DL*, DR* tiles are used only for sigma >= 4 and the hanging-disc bound only then.
static bool applicable(const Rl& T, int sig) {
  if (sig >= 4 && T.n - (sig - 2) * T.m <= T.gmax) return false;
  if (2 * T.gmax >= T.n) return false;
  return true;
}
// weak C_sigma candidates (sigma disjoint 3-site arcs, each a relator subword r_i[0,l) with complement <= 3 pieces, and at most
// gmax = L - sigma (n - P3) further letters), cyclically reduced, Dehn-reduced, phi = +-phi(u); each is then tested with T_sigma.
struct CandGen {
  Rl& T; int sigma, L, gmax, phiu; string u, cur; vector<pair<int,int>> arcs; set<string> out; long long raw = 0, nodes = 0;
  CandGen(Rl& T_, int sig, int L_, const string& u_) : T(T_), sigma(sig), L(L_), u(u_) {
    gmax = L - sig * (T.n - T.P3); phiu = phi_of(T.W, u);
    for (int i = 0; i < (int)T.rot.size(); i++) for (int l = T.n - T.P3; 2 * l <= T.n; l++) if (T.pc(i, l, T.n) <= 3) arcs.push_back({i, l});
  }
  void rec(int nA, int gap) {
    nodes++;
    int Z = cur.size();
    if (nA == sigma && Z >= 2 && cur[0] != cinv(cur[Z - 1]) && T.dehn_cyc(cur)) { int f = phi_of(T.W, cur); if (f == phiu || f == -phiu) { raw++; out.insert(canon(cur)); } }
    int need = (sigma - nA) * (T.n - T.P3);
    if (gap < gmax && Z + 1 + need <= L) for (char c : string("xXyY")) {
      if (cur[Z - 1] == cinv(c)) continue;
      cur.push_back(c); if (T.dehn_lin(cur, Z)) rec(nA, gap + 1); cur.pop_back();
    }
    if (nA < sigma) for (auto [i, l] : arcs) {
      if (Z + l + need - (T.n - T.P3) > L) continue;
      if (cur[Z - 1] == cinv(T.rot[i][0])) continue;
      cur += T.rot[i].substr(0, l); if (T.dehn_lin(cur, Z)) rec(nA + 1, gap); cur.resize(Z);
    }
  }
  void run() { for (auto [i, l] : arcs) { cur = T.rot[i].substr(0, l); if (T.dehn_lin(cur, 0)) rec(1, 0); } }
};
int main(int argc, char** argv) {
  if (argc < 3) { fprintf(stderr, "usage: tile test FILE SIGMA | gen FILE L SIGMA [K NCH]\n"); return 1; }
  string mode = argv[1];
  if (mode == "test") {
    string fn = argv[2]; int sig = atoi(argv[3]); int K = 0, NCH = 1; if (argc > 5) { K = atoi(argv[4]); NCH = atoi(argv[5]); }
    ifstream in(fn); string line; long long tot = 0, kept = 0, ix = -1, lim = 0; map<pair<string,int>, unique_ptr<Rl>> cache;
    while (getline(in, line)) {
      if (line.rfind("CERT3", 0) != 0) continue;
      ix++; if (ix % NCH != K) continue;
      istringstream is(line); vector<string> f; string t; while (is >> t) f.push_back(t);
      string W = f[2], u; for (size_t q = 0; q + 1 < f.size(); q++) if (f[q] == "u") { u = f[q + 1]; break; }
      for (auto& x : f) if (x.rfind("NEW3:", 0) == 0) {
        string v = x.substr(5);
        auto key = make_pair(W, (int)v.size());
        if (!cache.count(key)) { if (cache.size() > 64) cache.clear(); auto R = make_unique<Rl>(W); R->gmax = (int)v.size() - sig * (R->n - R->P3); R->pcost = (R->n - 2 * R->m > R->gmax) ? 1 : 0; cache[key] = move(R); }
        Rl& T = *cache[key];
        tot++;
        if (!applicable(T, sig)) { printf("HANG W %s u %s v %s\n", W.c_str(), u.c_str(), v.c_str()); kept++; continue; }
        Search S(T, sig, v.size(), false, u, v); S.run();
        if (S.hitlim) { printf("LIMIT W %s u %s v %s\n", W.c_str(), u.c_str(), v.c_str()); kept++; lim++; continue; }
        kept += S.found;
        printf("%s W %s u %s v %s\n", S.found ? "KEEP" : "DROP", W.c_str(), u.c_str(), v.c_str()); fflush(stdout);
      }
    }
    printf("# test sigma %d words %lld kept %lld limit %lld\n", sig, tot, kept, lim);
    return 0;
  }
  if (mode == "cand") {   // cand FILE L SIGMA [K NCH]: weak C_sigma candidates of each line, tested with T_sigma
    string fn = argv[2]; int L = atoi(argv[3]), sig = atoi(argv[4]); int K = 0, NCH = 1; if (argc > 6) { K = atoi(argv[5]); NCH = atoi(argv[6]); }
    ifstream in(fn); string line; long long ix = -1;
    printf("# round49_exact_tile cand %s L %d sigma %d chunk %d/%d\n", fn.c_str(), L, sig, K, NCH);
    while (getline(in, line)) {
      istringstream is(line); vector<string> f; string t; while (is >> t) f.push_back(t);
      if (f.empty() || f[0][0] == '#') continue;
      string W = f[0], s = f[1]; int ml = f.size() > 2 ? atoi(f[2].c_str()) : 1;
      ix++; if (ix % NCH != K) continue;
      Rl T0(W); string u = T0.dehn_reduce(s); string cu = canon(cycred(u));
      CandGen G(T0, sig, L, u);
      if (G.gmax < 0) { printf("CAND W %s s %s L %d sigma %d u %s lines %d NONE\n", W.c_str(), s.c_str(), L, sig, u.c_str(), ml); fflush(stdout); continue; }
      G.run();
      vector<string> kept; long long hang = 0, lim = 0, cands = 0;
      map<int, unique_ptr<Rl>> byL;
      for (auto& v : G.out) {
        if (v == cu) continue;
        cands++;
        int N = v.size();
        if (!byL.count(N)) { auto R = make_unique<Rl>(W); R->gmax = N - sig * (R->n - R->P3); R->pcost = (R->n - 2 * R->m > R->gmax) ? 1 : 0; byL[N] = move(R); }
        Rl& T = *byL[N];
        if (!applicable(T, sig)) { hang++; kept.push_back(v + "[HANG]"); continue; }
        Search S(T, sig, N, false, u, v); S.run();
        if (S.hitlim) { lim++; kept.push_back(v + "[LIMIT]"); continue; }
        if (S.found) kept.push_back(v);
      }
      printf("CAND W %s s %s L %d sigma %d u %s lines %d gmax %d arcs %zu nodes %lld raw %lld cands %lld hang %lld limit %lld kept %zu",
             W.c_str(), s.c_str(), L, sig, u.c_str(), ml, G.gmax, G.arcs.size(), G.nodes, G.raw, cands, hang, lim, kept.size());
      for (auto& w : kept) printf(" %s", w.c_str());
      printf("\n"); fflush(stdout);
    }
    return 0;
  }
  if (mode == "gen") {
    string fn = argv[2]; int L = atoi(argv[3]), sig = atoi(argv[4]); int K = 0, NCH = 1; if (argc > 6) { K = atoi(argv[5]); NCH = atoi(argv[6]); }
    ifstream in(fn); string line; long long ix = -1;
    printf("# round49_exact_tile gen %s L %d sigma %d chunk %d/%d\n", fn.c_str(), L, sig, K, NCH);
    while (getline(in, line)) {
      istringstream is(line); vector<string> f; string t; while (is >> t) f.push_back(t);
      if (f.empty() || f[0][0] == '#') continue;
      string W, s, u; int ml = 1;
      if (f[0] == "CERT3") { W = f[2]; s = f[4]; for (size_t q = 0; q + 1 < f.size(); q++) if (f[q] == "u") { u = f[q + 1]; break; } for (size_t q = 0; q + 1 < f.size(); q++) if (f[q] == "lines") ml = atoi(f[q + 1].c_str()); }
      else { W = f[0]; s = f[1]; if (f.size() > 2) ml = atoi(f[2].c_str()); }
      ix++; if (ix % NCH != K) continue;
      Rl T(W);
      if (u.empty()) u = T.dehn_reduce(s);
      T.gmax = L - sig * (T.n - T.P3); T.pcost = (T.n - 2 * T.m > T.gmax) ? 1 : 0;
      if (T.gmax < 0) { printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d NONE\n", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax); continue; }
      if (!applicable(T, sig)) { printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d HANG\n", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax); continue; }
      Search S(T, sig, L, true, u, ""); S.run();
      string cu = canon(cycred(u));
      vector<string> ws; for (auto& w : S.out) if (w != cu) ws.push_back(w);
      printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d nodes %lld%s words %zu", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax, S.nodes, S.hitlim ? " LIMIT" : "", ws.size());
      for (auto& w : ws) printf(" %s", w.c_str());
      printf("\n"); fflush(stdout);
    }
    return 0;
  }
  return 1;
}
