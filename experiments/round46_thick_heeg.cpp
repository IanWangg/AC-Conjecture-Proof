// round46_thick_heeg.cpp -- Round 46, track thick.
//
// DIRECT ENUMERATION OF GENUS-2 HEEGAARD-DIAGRAM READINGS AND A CHECK OF CONJECTURE M / THEOREM M.
//
// A balanced pair (r1, r2) is thickenable iff its cyclic words are read by two disjoint simple closed curves on the
// boundary of the genus-2 handlebody (research/round-45-thick.md, (iii)).  Every such curve system is described by a
// SKELETON (a loopless plane multigraph on the four holes x, X, y, Y without empty digons, up to mirror image),
// positive BAND WEIGHTS and two TWISTS t_x in Z/d_x, t_y in Z/d_y (round-45-thick.md section 2.5; the skeleton
// enumeration, the arc layout and the tracing below are copied from experiments/round45_thick_test.cpp, which is
// left unchanged).  This program runs the parametrisation forwards: for every skeleton, every weight vector with
// d_x = d_X, d_y = d_Y and total length <= LMAX and every pair of twists it traces the arcs; systems of exactly two
// curves are kept.  By Zieschang's theorem (Theorem A of round 45) every Whitehead-minimal representative of a
// thickenable orbit other than (x, y) is such a reading, so the orbits found at their minimal length are ALL
// thickenable orbits of minimal length <= LMAX.
//
// For every orbit with exponent-sum determinant +-1 the program records
//   * the exact test of round 45 on the key (must be THICKENABLE: consistency of the enumeration);
//   * pi-reducibility (Homma-Ochiai-Takahashi 1980, Corollary 2): at every minimal representative, is one relator,
//     up to inversion, a cyclic subword of the other?
//   * a DESCENT: replace r_j = cyc(rho v) (rho a rotation of r_k^{+-1}) by cyc(v), Whitehead-minimise, and repeat;
//     every step is a cyclic product cyc(rot(r_j) * rot(r_k)^{-+1}) of the round-25 engine taken at a minimal
//     representative, with strictly smaller total length.  The new orbit is looked up in the enumerated table
//     (it must be there: Theorem M of research/round-46-thick.md); reaching (x, y) proves AC-triviality inside the
//     orbit's own length.
//
// Modes:
//   --enum LMAX OUTPREFIX          enumerate and analyse; writes OUTPREFIX.orbits.tsv and OUTPREFIX.summary.json
//   --chain w1,w2                  print the descent chain of one pair (with the engine-edge data of each step)
//   --selftest
// Build: g++ -O2 -std=c++17 -o r46heeg round46_thick_heeg.cpp
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;

static const char LC[4] = {'x', 'X', 'y', 'Y'};
static inline int INV(int l) { return l ^ 1; }
static int lnum(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; }
typedef vector<int> Word;
static string w2s(const Word& w) { string s; for (int l : w) s += LC[l]; return s; }
static Word s2w(const string& s) { Word w; for (char c : s) { int l = lnum(c); if (l < 0) { fprintf(stderr, "bad letter %c\n", c); exit(2); } w.push_back(l); } return w; }

// ------------------------------------------------------------------------------------------------ words (copied from round45_thick_test.cpp)
static Word cyc_reduce(const Word& s) {
  Word m;
  for (int l : s) { if (!m.empty() && m.back() == INV(l)) m.pop_back(); else m.push_back(l); }
  size_t lo = 0, hi = m.size();
  while (hi - lo >= 2 && m[lo] == INV(m[hi - 1])) { lo++; hi--; }
  return Word(m.begin() + lo, m.begin() + hi);
}
static bool is_cyc_reduced(const Word& w) {
  if (w.empty()) return false;
  for (size_t i = 0; i < w.size(); i++) if (w[(i + 1) % w.size()] == INV(w[i])) return false;
  return true;
}
static Word inverse(const Word& w) { Word r(w.rbegin(), w.rend()); for (int& l : r) l = INV(l); return r; }
static Word least_rot(const Word& s) {
  int n = s.size(); if (n == 0) return s;
  int i = 0, j = 1, k = 0;
  while (i < n && j < n && k < n) {
    int a = s[(i + k) % n], b = s[(j + k) % n];
    if (a == b) { k++; continue; }
    if (a > b) i = i + k + 1; else j = j + k + 1;
    if (i == j) j++;
    k = 0;
  }
  int r = min(i, j); Word o(n); for (int t = 0; t < n; t++) o[t] = s[(r + t) % n]; return o;
}
static Word canon_cyc(const Word& s) { Word a = least_rot(s), b = least_rot(inverse(s)); return a <= b ? a : b; }
static int SP[8][4];
static void init_sp() {
  int k = 0;
  for (int sw = 0; sw < 2; sw++) for (int ex = 0; ex < 2; ex++) for (int ey = 0; ey < 2; ey++) {
    int ix = (sw ? 2 : 0) ^ ex, iy = (sw ? 0 : 2) ^ ey;
    SP[k][0] = ix; SP[k][1] = INV(ix); SP[k][2] = iy; SP[k][3] = INV(iy); k++;
  }
}
static string full_key(const vector<Word>& ws) {
  string best;
  for (int p = 0; p < 8; p++) {
    vector<string> parts;
    for (auto& w : ws) { Word t(w.size()); for (size_t i = 0; i < w.size(); i++) t[i] = SP[p][w[i]]; parts.push_back(w2s(canon_cyc(t))); }
    sort(parts.begin(), parts.end(), [](const string& a, const string& b) { return a.size() != b.size() ? a.size() < b.size() : a < b; });
    string k; for (size_t i = 0; i < parts.size(); i++) { if (i) k += ','; k += parts[i]; }
    if (best.empty() || k < best) best = k;
  }
  return best;
}
static Word wh_apply(int t, const Word& w) {
  Word img[4];
  for (int l = 0; l < 4; l++) img[l] = Word{l};
  switch (t) {
    case 0: img[2] = {2, 0}; break;
    case 1: img[2] = {1, 2}; break;
    case 2: img[2] = {2, 1}; break;
    case 3: img[2] = {0, 2}; break;
    case 4: img[0] = {0, 2}; break;
    case 5: img[0] = {3, 0}; break;
    case 6: img[0] = {0, 3}; break;
    case 7: img[0] = {2, 0}; break;
  }
  for (int g = 0; g < 4; g += 2) img[g + 1] = inverse(img[g]);
  Word o; for (int l : w) for (int m : img[l]) o.push_back(m);
  return cyc_reduce(o);
}
static int total_len(const vector<Word>& ws) { int s = 0; for (auto& w : ws) s += w.size(); return s; }
static vector<Word> wh_minimise(vector<Word> ws) {
  for (;;) {
    int L = total_len(ws), best = -1, bl = L;
    for (int t = 0; t < 8; t++) { int l = 0; for (auto& w : ws) l += wh_apply(t, w).size(); if (l < bl) { bl = l; best = t; } }
    if (best < 0) return ws;
    for (auto& w : ws) w = wh_apply(best, w);
  }
}
static bool level_classes(const vector<Word>& start, vector<vector<Word>>& out, int cap = 20000) {
  out.clear();
  int L = total_len(start);
  set<string> seen; seen.insert(full_key(start)); out.push_back(start);
  for (size_t q = 0; q < out.size(); q++) {
    for (int t = 0; t < 8; t++) {
      vector<Word> im; for (auto& w : out[q]) im.push_back(wh_apply(t, w));
      if (total_len(im) != L) continue;
      bool empty = false; for (auto& w : im) if (w.empty()) empty = true;
      if (empty) continue;
      string k = full_key(im);
      if (!seen.insert(k).second) continue;
      if ((int)out.size() >= cap) return false;
      out.push_back(im);
    }
  }
  return true;
}
// orbit key: minimal full key over the Whitehead level set of a minimal representative
static bool orbit_key(const vector<Word>& ws0, string& key, int& minlen, vector<vector<Word>>& reps) {
  vector<Word> ws; for (auto& w : ws0) ws.push_back(cyc_reduce(w));
  for (auto& w : ws) if (w.empty()) return false;
  vector<Word> mn = wh_minimise(ws);
  for (auto& w : mn) if (w.empty()) return false;
  if (!level_classes(mn, reps)) return false;
  key.clear(); for (auto& r : reps) { string k = full_key(r); if (key.empty() || k < key) key = k; }
  minlen = total_len(mn);
  return true;
}

// ------------------------------------------------------------------------------------------------ skeletons (copied from round45_thick_test.cpp)
static const int PU[6] = {0, 0, 0, 1, 1, 2}, PV[6] = {1, 2, 3, 2, 3, 3};
static int pair_index(int a, int b) { if (a > b) swap(a, b); for (int p = 0; p < 6; p++) if (PU[p] == a && PV[p] == b) return p; return -1; }
struct Skel { vector<int> epair; int dbl = -1, de1 = -1, de2 = -1; array<vector<int>, 4> rot; string desc; };
static map<int, vector<Skel>> skelcache;
static string rot_string(const array<vector<int>, 4>& rot, const vector<int>& relabel, bool mirror) {
  string s;
  for (int v = 0; v < 4; v++) {
    vector<int> r; for (int d : rot[v]) r.push_back(2 * relabel[d >> 1] + (d & 1));
    if (mirror) reverse(r.begin(), r.end());
    string best;
    for (size_t i = 0; i < r.size(); i++) { string t; for (size_t j = 0; j < r.size(); j++) t += char('A' + r[(i + j) % r.size()]); if (best.empty() || t < best) best = t; }
    s += best + "|";
  }
  return s;
}
static const vector<Skel>& skeletons(int mask) {
  auto it = skelcache.find(mask); if (it != skelcache.end()) return it->second;
  vector<Skel> res; set<string> seen;
  vector<int> sup; for (int p = 0; p < 6; p++) if (mask >> p & 1) sup.push_back(p);
  for (int dbl = -1; dbl < 6; dbl++) {
    if (dbl >= 0 && !(mask >> dbl & 1)) continue;
    vector<int> ep = sup; if (dbl >= 0) ep.push_back(dbl);
    int E = ep.size();
    array<vector<int>, 4> ends;
    for (int e = 0; e < E; e++) { ends[PU[ep[e]]].push_back(2 * e); ends[PV[ep[e]]].push_back(2 * e + 1); }
    array<vector<vector<int>>, 4> orders;
    for (int v = 0; v < 4; v++) {
      vector<int> r = ends[v];
      if (r.size() <= 1) { orders[v].push_back(r); continue; }
      vector<int> tail(r.begin() + 1, r.end()); sort(tail.begin(), tail.end());
      do { vector<int> o; o.push_back(r[0]); for (int t : tail) o.push_back(t); orders[v].push_back(o); } while (next_permutation(tail.begin(), tail.end()));
    }
    int V = 0; array<int, 4> root{0, 1, 2, 3};
    function<int(int)> fr = [&](int a) { while (root[a] != a) a = root[a]; return a; };
    for (int e = 0; e < E; e++) root[fr(PU[ep[e]])] = fr(PV[ep[e]]);
    set<int> comps; for (int v = 0; v < 4; v++) if (!ends[v].empty()) { V++; comps.insert(fr(v)); }
    int C = comps.size();
    for (auto& o0 : orders[0]) for (auto& o1 : orders[1]) for (auto& o2 : orders[2]) for (auto& o3 : orders[3]) {
      array<vector<int>, 4> rot{o0, o1, o2, o3};
      vector<int> sigma(2 * E);
      for (int v = 0; v < 4; v++) for (size_t j = 0; j < rot[v].size(); j++) sigma[rot[v][j]] = rot[v][(j + 1) % rot[v].size()];
      vector<int> seenf(2 * E, 0); int F = 0; bool digon = false;
      for (int d = 0; d < 2 * E; d++) if (!seenf[d]) {
        F++; vector<int> face; int a = d;
        do { seenf[a] = 1; face.push_back(a); a = sigma[a ^ 1]; } while (a != d);
        if (face.size() == 2 && (face[0] >> 1) != (face[1] >> 1)) digon = true;
      }
      int twice = 2 * C - V + E - F;
      if (twice != 0 || digon) continue;
      vector<int> id(E); iota(id.begin(), id.end(), 0);
      vector<int> sw = id; if (dbl >= 0) swap(sw[E - 1], sw[pair_index(PU[dbl], PV[dbl]) >= 0 ? (int)(find(ep.begin(), ep.end(), dbl) - ep.begin()) : 0]);
      string k = min({rot_string(rot, id, false), rot_string(rot, id, true), rot_string(rot, sw, false), rot_string(rot, sw, true)});
      if (!seen.insert(to_string(dbl) + ":" + k).second) continue;
      Skel S; S.epair = ep; S.dbl = dbl; S.rot = rot;
      if (dbl >= 0) { S.de1 = find(ep.begin(), ep.end(), dbl) - ep.begin(); S.de2 = E - 1; }
      S.desc = to_string(dbl) + ":" + rot_string(rot, id, false);
      res.push_back(S);
    }
  }
  return skelcache[mask] = res;
}

// ------------------------------------------------------------------------------------------------ the exact test (copied, witness part dropped)
static int thick_stage(const vector<Word>& ws) {
  int m[6] = {}; int d[4] = {}; int L = 0;
  for (auto& w : ws) for (size_t i = 0; i < w.size(); i++) {
    int a = INV(w[i]), b = w[(i + 1) % w.size()];
    if (a == b) return -1;
    m[pair_index(a, b)]++; d[a]++; d[b]++; L++;
  }
  int mask = 0; for (int p = 0; p < 6; p++) if (m[p]) mask |= 1 << p;
  int tgt[4][16] = {};
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) {
    int c = w[i], pr = w[(i + n - 1) % n], nx = w[(i + 1) % n];
    if (c == 0 || c == 2) tgt[c][pr * 4 + nx]++; else tgt[c ^ 1][INV(nx) * 4 + INV(pr)]++;
  } }
  multiset<Word> target; size_t maxlen = 0; set<size_t> lens;
  for (auto& w : ws) { target.insert(least_rot(w)); target.insert(least_rot(inverse(w))); maxlen = max(maxlen, w.size()); lens.insert(w.size()); }
  const vector<Skel>& SK = skeletons(mask);
  int stage = SK.empty() ? 0 : 1;
  int off[5] = {0, d[0], d[0] + d[1], d[0] + d[1] + d[2], 2 * L};
  vector<int> arcH(2 * L), arcP(2 * L), visited(2 * L, 0); int stamp = 0; vector<int> wt;
  for (auto& S : SK) {
    int E = S.epair.size(); int nsplit = 1;
    if (S.dbl >= 0) { if (m[S.dbl] < 2) continue; nsplit = m[S.dbl] - 1; }
    for (int sp = 0; sp < nsplit; sp++) {
      wt.assign(E, 0); for (int e = 0; e < E; e++) wt[e] = m[S.epair[e]];
      if (S.dbl >= 0) { wt[S.de1] = sp + 1; wt[S.de2] = m[S.dbl] - (sp + 1); }
      vector<array<int, 2>> start(E);
      for (int v = 0; v < 4; v++) { int pos = 0; for (int de : S.rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } }
      for (int e = 0; e < E; e++) { int u = PU[S.epair[e]], v = PV[S.epair[e]], w = wt[e];
        for (int j = 0; j < w; j++) { int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
      vector<int> valid[2];
      for (int g = 0; g < 2; g++) { int h = 2 * g, dd = d[h]; if (dd == 0) { valid[g].push_back(0); continue; }
        for (int t = 0; t < dd; t++) { int cnt[16] = {};
          for (int p = 0; p < dd; p++) { int prev = INV(arcH[off[h] + p]); int q = ((t - p) % dd + dd) % dd; int next = arcH[off[h + 1] + q]; cnt[prev * 4 + next]++; }
          bool ok = true; for (int k = 0; k < 16; k++) if (cnt[k] != tgt[h][k]) { ok = false; break; } if (ok) valid[g].push_back(t); } }
      if (valid[0].empty()) continue; stage = max(stage, 2);
      if (valid[1].empty()) continue; stage = max(stage, 3);
      for (int tx : valid[0]) for (int ty : valid[1]) {
        int tw[2] = {tx, ty}; stamp++; multiset<Word> got; bool fail = false;
        for (int h = 0; h < 4 && !fail; h++) for (int p = 0; p < d[h] && !fail; p++) {
          if (visited[off[h] + p] == stamp) continue;
          Word cw; int ch = h, cp = p;
          do { visited[off[ch] + cp] = stamp; cw.push_back(ch); if (cw.size() > maxlen) { fail = true; break; }
               int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
          } while (!(ch == h && cp == p));
          if (fail) break; if (!lens.count(cw.size())) { fail = true; break; }
          got.insert(least_rot(cw));
        }
        if (!fail && got == target) return 4;
      }
    }
  }
  return stage;
}

// ------------------------------------------------------------------------------------------------ pi-reduction and descent
// Find r_j = cyclic(rho v) with rho a rotation of r_k^{eps}, 0 < |v|.  Returns all reductions (new pairs).
struct Red { int j; int eps; int start; vector<Word> np; };
static vector<Red> pi_reductions(const vector<Word>& P) {
  vector<Red> out;
  for (int j = 0; j < 2; j++) {
    const Word& A = P[j]; const Word& B = P[1 - j];
    int m = A.size(), n = B.size();
    if (n >= m) continue;
    for (int eps = 0; eps < 2; eps++) {
      Word Bt = eps ? inverse(B) : B;
      for (int s = 0; s < m; s++) {        // occurrence of a rotation of Bt starting at position s of A
        for (int r = 0; r < n; r++) {
          bool ok = true;
          for (int q = 0; q < n && ok; q++) if (A[(s + q) % m] != Bt[(r + q) % n]) ok = false;
          if (!ok) continue;
          Word v; for (int q = n; q < m; q++) v.push_back(A[(s + q) % m]);
          Word vr = cyc_reduce(v);
          if (vr.empty()) continue;
          Red R; R.j = j; R.eps = eps; R.start = s; R.np = {vr, B};
          out.push_back(R);
        }
      }
    }
  }
  return out;
}
static bool is_pi_reducible(const vector<Word>& P) { return !pi_reductions(P).empty(); }

static int det_of(const vector<Word>& P) {
  int e[2][2] = {};
  for (int i = 0; i < 2; i++) for (int l : P[i]) e[i][l >> 1] += (l & 1) ? -1 : 1;
  return e[0][0] * e[1][1] - e[0][1] * e[1][0];
}

struct Orb { int minlen; vector<Word> rep; string diag; int stage = -2; int nmin = 0; int pired_all = -1, pired_some = -1; int desc = -1; int desc_steps = 0; string fail; };

static void selftest() {
  init_sp();
  vector<Word> P{s2w("xxyXy"), s2w("xyyyyxY")};
  printf("pi-reducible(%s,%s) = %d (expected 0: Poincare-sphere type)\n", "xxyXy", "xyyyyxY", (int)is_pi_reducible(P));
  vector<Word> Q{s2w("x"), s2w("xyxYY")};
  printf("pi-reducible(x,xyxYY) = %d (expected 1)\n", (int)is_pi_reducible(Q));
  printf("stage(xxYYY,xxxYYYY) = %d (expected 4)\n", thick_stage({s2w("xxYYY"), s2w("xxxYYYY")}));
}

int main(int argc, char** argv) {
  init_sp();
  if (argc >= 2 && string(argv[1]) == "--selftest") { selftest(); return 0; }
  if (argc >= 2 && string(argv[1]) == "--keys") {      // stdin "w1,w2" -> "minlen key"
    string line;
    while (getline(cin, line)) {
      if (line.empty() || line[0] == '#') continue;
      for (char& c : line) if (c == ',' || c == '\t') c = ' ';
      stringstream ss(line); string a, b; ss >> a >> b;
      string key; int ml; vector<vector<Word>> reps;
      if (!orbit_key({s2w(a), s2w(b)}, key, ml, reps)) { printf("FAIL %s,%s\n", a.c_str(), b.c_str()); continue; }
      printf("%d %s\n", ml, key.c_str());
    }
    return 0;
  }
  if (argc >= 3 && string(argv[1]) == "--chain") {
    string s = argv[2]; for (char& c : s) if (c == ',') c = ' ';
    stringstream ss(s); string a, b; ss >> a >> b;
    vector<Word> P{cyc_reduce(s2w(a)), cyc_reduce(s2w(b))};
    for (int step = 0; step < 200; step++) {
      string key; int ml; vector<vector<Word>> reps;
      if (!orbit_key(P, key, ml, reps)) { printf("orbit failure\n"); return 1; }
      vector<Word> R = reps[0];
      printf("step %d: state %s,%s  minimal rep %s,%s  minlen %d  stage %d\n", step, w2s(P[0]).c_str(), w2s(P[1]).c_str(), w2s(R[0]).c_str(), w2s(R[1]).c_str(), ml, thick_stage(R));
      if (ml <= 2) { printf("reached the trivial orbit\n"); return 0; }
      auto rs = pi_reductions(R);
      if (rs.empty()) { printf("no pi-reduction at the minimal representative\n"); return 0; }
      auto& X = rs[0];
      printf("   engine edge: r_%d = cyc(rho v), rho = rotation of r_%d^%s at position %d; new pair %s,%s (length %d)\n", X.j, 1 - X.j, X.eps ? "-1" : "+1", X.start,
             w2s(X.np[0]).c_str(), w2s(X.np[1]).c_str(), total_len(X.np));
      P = X.np;
    }
    return 0;
  }
  if (argc >= 4 && string(argv[1]) == "--enum") {
    int LMAX = atoi(argv[2]); string pre = argv[3];
    auto t0 = chrono::steady_clock::now();
    unordered_set<string> rawseen;          // full keys of traced multiwords already processed
    unordered_map<string, Orb> orbs;        // orbit key -> data (det +-1 only)
    map<int, u64> ntwo_by_L, ndiag_by_L;
    u64 ntraces = 0, nother = 0, nnondet = 0;
    for (int mask = 1; mask < 64; mask++) {
      const vector<Skel>& SK = skeletons(mask);
      for (auto& S : SK) {
        int E = S.epair.size();
        vector<int> wt(E, 1);
        // enumerate weights >= 1 with total <= LMAX (odometer)
        function<void(int, int)> rec = [&](int e, int used) {
          if (e == E) {
            int d[4] = {};
            for (int k = 0; k < E; k++) { d[PU[S.epair[k]]] += wt[k]; d[PV[S.epair[k]]] += wt[k]; }
            if (d[0] != d[1] || d[2] != d[3] || d[0] == 0 || d[2] == 0) return;
            int L = d[0] + d[2];
            int off[5] = {0, d[0], d[0] + d[1], d[0] + d[1] + d[2], 2 * L};
            vector<int> arcH(2 * L), arcP(2 * L), vis(2 * L, 0); int stamp = 0;
            vector<array<int, 2>> start(E);
            for (int v = 0; v < 4; v++) { int pos = 0; for (int de : S.rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } }
            for (int k = 0; k < E; k++) { int u = PU[S.epair[k]], v = PV[S.epair[k]], w = wt[k];
              for (int j = 0; j < w; j++) { int pu = start[k][0] + j, pv = start[k][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
            for (int tx = 0; tx < d[0]; tx++) for (int ty = 0; ty < d[2]; ty++) {
              int tw[2] = {tx, ty}; stamp++; ntraces++;
              vector<Word> cyc; bool over = false;
              for (int h = 0; h < 4 && !over; h++) for (int p = 0; p < d[h] && !over; p++) {
                if (vis[off[h] + p] == stamp) continue;
                Word cw; int ch = h, cp = p;
                do { vis[off[ch] + cp] = stamp; cw.push_back(ch);
                     int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
                } while (!(ch == h && cp == p));
                cyc.push_back(cw);
                if (cyc.size() > 4) over = true;
              }
              if (over || cyc.size() != 4) { nother++; continue; }
              // two curves, each traced in both orientations: pick one orientation per curve
              vector<Word> ws; vector<string> cs;
              for (auto& c : cyc) { string k = w2s(canon_cyc(c)); bool dup = false; for (auto& z : cs) if (z == k) dup = true; if (!dup) { cs.push_back(k); ws.push_back(c); } }
              if (ws.size() == 1) { ws.push_back(ws[0]); }     // two parallel curves reading the same word
              if (ws.size() != 2) { nother++; continue; }
              ntwo_by_L[L]++;
              if (abs(det_of(ws)) != 1) { nnondet++; continue; }
              string fk = full_key(ws);
              if (!rawseen.insert(fk).second) continue;
              ndiag_by_L[L]++;
              string key; int ml; vector<vector<Word>> reps;
              if (!orbit_key(ws, key, ml, reps)) { fprintf(stderr, "orbit failure %s\n", fk.c_str()); continue; }
              auto it = orbs.find(key);
              if (it == orbs.end()) {
                Orb O; O.minlen = ml; O.rep = reps[0];
                char buf[200]; snprintf(buf, sizeof buf, "skel=%s w=", S.desc.c_str()); O.diag = buf;
                for (int k = 0; k < E; k++) O.diag += (k ? "." : "") + to_string(wt[k]);
                O.diag += " tx=" + to_string(tx) + " ty=" + to_string(ty) + " L=" + to_string(L) + " read=" + w2s(ws[0]) + "," + w2s(ws[1]);
                orbs[key] = O;
              }
            }
            return;
          }
          for (int w = 1; used + w + (E - e - 1) <= LMAX; w++) { wt[e] = w; rec(e + 1, used + w); }
        };
        rec(0, 0);
      }
    }
    double tenum = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fprintf(stderr, "enumeration done: %zu orbits (det +-1), %llu traces, %.1fs\n", orbs.size(), (unsigned long long)ntraces, tenum);
    // analyse
    map<int, map<string, u64>> stats;
    vector<pair<int, string>> order; for (auto& kv : orbs) order.push_back({kv.second.minlen, kv.first});
    sort(order.begin(), order.end());
    for (auto& ok : order) {
      Orb& O = orbs[ok.second];
      auto& st = stats[O.minlen];
      st["orbits"]++;
      if (O.minlen <= 2) { O.stage = 4; O.desc = 1; O.pired_all = O.pired_some = 0; st["trivial_orbit"]++; continue; }
      O.stage = thick_stage(O.rep);
      st[O.stage == 4 ? "exact_test_thickenable" : "exact_test_NOT_thickenable"]++;
      vector<vector<Word>> reps; level_classes(O.rep, reps); O.nmin = reps.size();
      int npi = 0; for (auto& r : reps) if (is_pi_reducible(r)) npi++;
      O.pired_all = (npi == (int)reps.size()); O.pired_some = (npi > 0);
      st[O.pired_all ? "pi_reducible_at_all_minreps" : (O.pired_some ? "pi_reducible_at_some_minreps" : "pi_reducible_at_no_minrep")]++;
      // descent from the key representative: one step to a smaller orbit in the table
      auto rs = pi_reductions(O.rep);
      bool okstep = false, outside = false; int beststeps = 1 << 30;
      for (auto& X : rs) {
        string key2; int ml2; vector<vector<Word>> reps2;
        if (!orbit_key(X.np, key2, ml2, reps2)) continue;
        if (ml2 >= O.minlen) continue;
        if (ml2 <= 2) { okstep = true; beststeps = 1; continue; }
        auto it = orbs.find(key2);
        if (it == orbs.end()) { outside = true; continue; }
        if (it->second.desc == 1) { okstep = true; beststeps = min(beststeps, it->second.desc_steps + 1); }
      }
      if (outside) st["some_pi_reduction_leaves_table"]++;
      O.desc = okstep ? 1 : 0; O.desc_steps = okstep ? beststeps : 0;
      st[O.desc == 1 ? "descends_to_xy" : "does_not_descend"]++;
    }
    // output
    FILE* fo = fopen((pre + ".orbits.tsv").c_str(), "w");
    fprintf(fo, "# key\tminlen\tminreps\texact_stage\tpi_all\tpi_some\tdescends\tsteps\tdiagram\n");
    for (auto& ok : order) { Orb& O = orbs[ok.second];
      fprintf(fo, "%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\n", ok.second.c_str(), O.minlen, O.nmin, O.stage, O.pired_all, O.pired_some, O.desc, O.desc_steps, O.diag.c_str()); }
    fclose(fo);
    FILE* fs = fopen((pre + ".summary.json").c_str(), "w");
    fprintf(fs, "{\n  \"LMAX\": %d,\n  \"traces\": %llu,\n  \"two_curve_systems_by_L\": {", LMAX, (unsigned long long)ntraces);
    bool first = true; for (auto& kv : ntwo_by_L) { fprintf(fs, "%s\"%d\": %llu", first ? "" : ", ", kv.first, (unsigned long long)kv.second); first = false; }
    fprintf(fs, "},\n  \"distinct_det1_multiwords_by_L\": {"); first = true;
    for (auto& kv : ndiag_by_L) { fprintf(fs, "%s\"%d\": %llu", first ? "" : ", ", kv.first, (unsigned long long)kv.second); first = false; }
    fprintf(fs, "},\n  \"det_not_pm1_systems\": %llu,\n  \"orbits_det_pm1\": %zu,\n  \"by_minlen\": {\n", (unsigned long long)nnondet, orbs.size());
    bool f1 = true;
    for (auto& kv : stats) { fprintf(fs, "%s    \"%d\": {", f1 ? "" : ",\n", kv.first); f1 = false; bool f2 = true;
      for (auto& s : kv.second) { fprintf(fs, "%s\"%s\": %llu", f2 ? "" : ", ", s.first.c_str(), (unsigned long long)s.second); f2 = false; } fprintf(fs, "}"); }
    double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fprintf(fs, "\n  },\n  \"seconds\": %.1f\n}\n", secs);
    fclose(fs);
    printf("done: %zu orbits, %.1fs\n", orbs.size(), secs);
    return 0;
  }
  fprintf(stderr, "usage: see header\n");
  return 1;
}
