// round47_thick_g3x.cpp -- Round 47, track thick.  Written for this round.
//
// GENUS-3 HEEGAARD DIAGRAMS (THREE-CURVE SYSTEMS ON THE GENUS-3 HANDLEBODY), ORBIT-LEVEL DESCENT, AND
// AUT(F_3)-CANONICAL STABILISED WALKS.
//
// Letters 0..5 = x X y Y z Z; capitals are inverses.  Whitehead graph: a cyclic corner "a b" (a followed by b) gives
// the edge inv(a) -- b on the six holes (the convention of experiments/round46_thick_g3.cpp).
//
// The fixed-basis exact thickenability test thick_test() and its skeleton cache are copied verbatim (with
// attribution) from experiments/round46_thick_g3.cpp (Round 46, validated there against an independent brute force).
// Everything else is new:
//   * Whitehead length changes are computed from the Whitehead graph by the classical cut formula
//     |phi(W)| - |W| = cut(inv(A u {a})) - deg(a) (checked against explicit application in --selftest);
//   * ORBIT KEYS: the minimum of the signed-permutation key over the whole Whitehead level set (Aut(F_3)-canonical
//     form; level sets are capped, overflow is reported);
//   * --enum LMAX OUT: forward enumeration of all connected genus-3 arc systems (plane skeleta on the six holes,
//     generated edge by edge with canonical-code deduplication up to the 48 signed permutations and mirror image;
//     band weights; twists), keeping the Whitehead-minimal readings with exponent-sum determinant +-1 whose skeleton
//     is 2-connected; orbits are the components of the length-preserving Whitehead moves inside the found set
//     (Zieschang: every minimal representative of a geometric disk-busting orbit is geometric, so a move leaving the
//     set is an inconsistency and is counted); per orbit: wave descent (pi-reductions), and for non-descending orbits
//     a monotone AC search inside the orbit's own length;
//   * --census L0: independent brute force -- all cyclically reduced triples of total length <= L0, Whitehead-minimal,
//     determinant +-1, connected Whitehead graph, tested with thick_test (the Round 46 exact test);
//   * --walk "r1,r2[,r3]" SLACK ...: breadth-first stabilised walk on Aut(F_3)-orbits (canonical keys), products
//     r_i <- cyc(rot(r_i) rot(r_j)^{+-1}) at every level-set representative, optional z-mixing moves (products taken
//     at the representatives phi(R), phi a Whitehead automorphism raising the length by at most ZMIX), a cache from
//     minimised representatives to orbit keys, every orbit tested with thick_test; checkpoint/resume.
//   * --orbit: stdin triples -> minimal length, orbit key, level-set size, thick verdict, wave descent, monotone search.
// Build: g++ -O2 -std=c++17 -o r47g3x round47_thick_g3x.cpp
#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Word;
static const char LC[6] = {'x', 'X', 'y', 'Y', 'z', 'Z'};
static inline int INV(int l) { return l ^ 1; }
static int lnum(char c) { const char* s = "xXyYzZ"; const char* p = strchr(s, c); return (p && c) ? int(p - s) : -1; }
static string w2s(const Word& w) { string s; for (int l : w) s += LC[l]; return s; }
static Word s2w(const string& s) { Word w; for (char c : s) { int l = lnum(c); if (l < 0) { fprintf(stderr, "bad letter %c\n", c); exit(2); } w.push_back(l); } return w; }
static Word cyc_reduce(const Word& s) {
  Word m; for (int l : s) { if (!m.empty() && m.back() == INV(l)) m.pop_back(); else m.push_back(l); }
  size_t lo = 0, hi = m.size(); while (hi - lo >= 2 && m[lo] == INV(m[hi - 1])) { lo++; hi--; }
  return Word(m.begin() + lo, m.begin() + hi);
}
static Word inverse(const Word& w) { Word r(w.rbegin(), w.rend()); for (int& l : r) l = INV(l); return r; }
static Word least_rot(const Word& s) {
  int n = s.size(); if (n == 0) return s; int i = 0, j = 1, k = 0;
  while (i < n && j < n && k < n) { int a = s[(i + k) % n], b = s[(j + k) % n]; if (a == b) { k++; continue; } if (a > b) i = i + k + 1; else j = j + k + 1; if (i == j) j++; k = 0; }
  int r = min(i, j); Word o(n); for (int t = 0; t < n; t++) o[t] = s[(r + t) % n]; return o;
}
static Word canon_cyc(const Word& s) { Word a = least_rot(s), b = least_rot(inverse(s)); return a <= b ? a : b; }
static int total_len(const vector<Word>& ws) { int s = 0; for (auto& w : ws) s += w.size(); return s; }
static string tstr(const vector<Word>& ws) { string s; for (size_t i = 0; i < ws.size(); i++) { if (i) s += ','; s += w2s(ws[i]); } return s; }
static vector<Word> parse_words(string line) {
  for (char& c : line) if (c == '\t' || c == ',') c = ' ';
  stringstream ss(line); string a; vector<Word> ws; while (ss >> a) ws.push_back(cyc_reduce(s2w(a))); return ws;
}
static vector<array<int, 6>> SPs;   // 48 signed permutations of the generators (letter maps)
static void init_sp() {
  int perm[3] = {0, 1, 2};
  do { for (int s = 0; s < 8; s++) { array<int, 6> m; for (int g = 0; g < 3; g++) { int im = 2 * perm[g] ^ ((s >> g) & 1); m[2 * g] = im; m[2 * g + 1] = INV(im); } SPs.push_back(m); } } while (next_permutation(perm, perm + 3));
}
static string full_key(const vector<Word>& ws) {     // key up to signed permutations, rotation, inversion, order
  string best;
  for (auto& P : SPs) {
    vector<string> parts;
    for (auto& w : ws) { Word t(w.size()); for (size_t i = 0; i < w.size(); i++) t[i] = P[w[i]]; parts.push_back(w2s(canon_cyc(t))); }
    sort(parts.begin(), parts.end(), [](const string& a, const string& b) { return a.size() != b.size() ? a.size() < b.size() : a < b; });
    string k; for (size_t i = 0; i < parts.size(); i++) { if (i) k += ','; k += parts[i]; }
    if (best.empty() || k < best) best = k;
  }
  return best;
}
static vector<Word> key_words(const string& k) { return parse_words(k); }
// Whitehead automorphism (A, a), A a subset (bitmask over letters) of the letters other than a, a^-1 (copied from
// round46_thick_g3.cpp): b -> (a^-1 if b^-1 in A) b (a if b in A)
static Word wh_apply(int a, int A, const Word& w) {
  Word o; o.reserve(w.size() * 3);
  for (int l : w) {
    if ((l >> 1) == (a >> 1)) { o.push_back(l); continue; }
    int b = l & ~1; bool inB = A >> b & 1, inBi = A >> (b + 1) & 1;
    if (!(l & 1)) { if (inBi) o.push_back(INV(a)); o.push_back(l); if (inB) o.push_back(a); }
    else { if (inB) o.push_back(INV(a)); o.push_back(l); if (inBi) o.push_back(a); }
  }
  return cyc_reduce(o);
}
static vector<pair<int, int>> WHS;   // the 84 non-trivial, non-inner Whitehead automorphisms
static void init_wh() {
  for (int a = 0; a < 6; a++) {
    vector<int> others; for (int l = 0; l < 6; l++) if ((l >> 1) != (a >> 1)) others.push_back(l);
    for (int s = 1; s < 15; s++) { int A = 0; for (int k = 0; k < 4; k++) if (s >> k & 1) A |= 1 << others[k]; WHS.push_back({a, A}); }
  }
}
static int PU[15], PV[15], PIDX[6][6];
static void init_pairs() { int k = 0; for (int a = 0; a < 6; a++) for (int b = a + 1; b < 6; b++) { PU[k] = a; PV[k] = b; PIDX[a][b] = PIDX[b][a] = k; k++; } }
// cut masks: for Whitehead automorphism i, the vertex set S_i = inv(A u {a}) (bitmask over the six holes)
static vector<int> WHCUT;
static void init_whcut() { for (auto& wa : WHS) { int S = 0; int A2 = wa.second | (1 << wa.first); for (int l = 0; l < 6; l++) if (A2 >> l & 1) S |= 1 << INV(l); WHCUT.push_back(S); } }
static void wgraph(const vector<Word>& ws, int m[15], int d[6]) {
  for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) { int a = INV(w[i]), b = w[(i + 1) % n]; if (a == b) continue; m[PIDX[a][b]]++; d[a]++; d[b]++; } }
}
static inline int cutval(const int m[15], int S) { int c = 0; for (int p = 0; p < 15; p++) if (((S >> PU[p]) ^ (S >> PV[p])) & 1) c += m[p]; return c; }
static inline int wh_delta(const int m[15], const int d[6], int i) { return cutval(m, WHCUT[i]) - d[WHS[i].first]; }
static bool is_minimal_graph(const int m[15], const int d[6]) { for (size_t i = 0; i < WHS.size(); i++) if (wh_delta(m, d, i) < 0) return false; return true; }
static vector<Word> wh_minimise(vector<Word> ws) {
  for (;;) {
    for (auto& w : ws) if (w.empty()) return ws;
    int m[15], d[6]; wgraph(ws, m, d);
    int best = 0, bi = -1; for (size_t i = 0; i < WHS.size(); i++) { int dl = wh_delta(m, d, i); if (dl < best) { best = dl; bi = i; } }
    if (bi < 0) return ws;
    int L0 = total_len(ws);
    for (auto& w : ws) w = wh_apply(WHS[bi].first, WHS[bi].second, w);
    if (total_len(ws) != L0 + best) { fprintf(stderr, "cut formula mismatch\n"); exit(3); }
  }
}
// level set of a minimal multiword (members up to signed permutation); returns false on overflow
static int LEVELCAP = 4000;
static bool level_set(const vector<Word>& start, vector<vector<Word>>& out, vector<string>& keys, int cap) {
  out.clear(); keys.clear(); unordered_set<string> seen; string k0 = full_key(start); seen.insert(k0); out.push_back(start); keys.push_back(k0);
  for (size_t q = 0; q < out.size(); q++) {
    int m[15], d[6]; wgraph(out[q], m, d);
    for (size_t i = 0; i < WHS.size(); i++) {
      if (wh_delta(m, d, i) != 0) continue;
      vector<Word> im; bool empty = false; for (auto& w : out[q]) { im.push_back(wh_apply(WHS[i].first, WHS[i].second, w)); if (im.back().empty()) empty = true; }
      if (empty) continue;
      string k = full_key(im); if (!seen.insert(k).second) continue;
      if ((int)out.size() >= cap) return false;
      out.push_back(im); keys.push_back(k);
    }
  }
  return true;
}
static string orbit_key_of_min(const vector<Word>& mn, bool* overflow = nullptr, int* lsize = nullptr) {
  vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(mn, reps, keys, LEVELCAP);
  if (overflow) *overflow = !ok; if (lsize) *lsize = reps.size();
  return *min_element(keys.begin(), keys.end());
}
static long long det3(const vector<Word>& ws) {
  long long M[3][3] = {}; for (int i = 0; i < 3; i++) for (int l : ws[i]) M[i][l >> 1] += (l & 1) ? -1 : 1;
  return M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
}

// ================================================================================================ thick_test
// ---- copied verbatim from experiments/round46_thick_g3.cpp (Round 46, track thick) --------------------------------
struct Skel { vector<int> epair; array<vector<int>, 6> rot; };
static map<string, vector<Skel>> skelcache;
static long long SKEL_ROT_BUDGET = 20000000;
static string rot_canon(const array<vector<int>, 6>& rot, const vector<int>& ep, bool mirror) {
  string s;
  for (int v = 0; v < 6; v++) {
    vector<int> r = rot[v]; if (mirror) reverse(r.begin(), r.end());
    string best;
    for (size_t i = 0; i < r.size(); i++) { string t; for (size_t j = 0; j < r.size(); j++) t += char('A' + r[(i + j) % r.size()]); if (best.empty() || t < best) best = t; }
    s += best + "|";
  }
  return s;
}
static bool skel_incomplete = false;
static const vector<Skel>& skeletons(const vector<int>& ep) {
  string key; for (int p : ep) key += char('a' + p);
  auto it = skelcache.find(key); if (it != skelcache.end()) return it->second;
  vector<Skel> res; set<string> seen;
  int E = ep.size();
  array<vector<int>, 6> ends;
  for (int e = 0; e < E; e++) { ends[PU[ep[e]]].push_back(2 * e); ends[PV[ep[e]]].push_back(2 * e + 1); }
  array<vector<vector<int>>, 6> orders;
  for (int v = 0; v < 6; v++) {
    vector<int> r = ends[v];
    if (r.size() <= 1) { orders[v].push_back(r); continue; }
    vector<int> tail(r.begin() + 1, r.end()); sort(tail.begin(), tail.end());
    do { vector<int> o; o.push_back(r[0]); for (int t : tail) o.push_back(t); orders[v].push_back(o); } while (next_permutation(tail.begin(), tail.end()));
  }
  int V = 0; array<int, 6> root; for (int v = 0; v < 6; v++) root[v] = v;
  function<int(int)> fr = [&](int a) { while (root[a] != a) a = root[a]; return a; };
  for (int e = 0; e < E; e++) root[fr(PU[ep[e]])] = fr(PV[ep[e]]);
  set<int> comps; for (int v = 0; v < 6; v++) if (!ends[v].empty()) { V++; comps.insert(fr(v)); }
  int C = comps.size();
  array<size_t, 6> idx{}; long long examined = 0;
  vector<int> sigma(2 * E), seenf(2 * E);
  for (;;) {
    examined++;
    if (examined > SKEL_ROT_BUDGET) { skel_incomplete = true; break; }
    for (int v = 0; v < 6; v++) { auto& o = orders[v][idx[v]]; for (size_t j = 0; j < o.size(); j++) sigma[o[j]] = o[(j + 1) % o.size()]; }
    fill(seenf.begin(), seenf.end(), 0); int F = 0; bool digon = false;
    for (int d = 0; d < 2 * E; d++) if (!seenf[d]) {
      F++; int a = d, len = 0, first = d, second = -1;
      do { seenf[a] = 1; if (len == 1) second = a; len++; a = sigma[a ^ 1]; } while (a != d);
      if (len == 2 && (first >> 1) != (second >> 1)) digon = true;
    }
    if (2 * C - V + E - F == 0 && !digon) {
      array<vector<int>, 6> rot; for (int v = 0; v < 6; v++) rot[v] = orders[v][idx[v]];
      string k = min(rot_canon(rot, ep, false), rot_canon(rot, ep, true));
      if (seen.insert(k).second) { Skel S; S.epair = ep; S.rot = rot; res.push_back(S); }
    }
    int v = 0; while (v < 6) { idx[v]++; if (idx[v] < orders[v].size()) break; idx[v] = 0; v++; }
    if (v == 6) break;
  }
  return skelcache[key] = res;
}
struct Result { int stage = 0; bool pos = false; bool incomplete = false; string desc; int support = 0; int npairs = 0; bool connected = true, cut = false; };
static const char* stage_name(int s) { static const char* N[5] = {"NO_SKELETON", "NO_TWIST", "NO_TWIST", "TRACE", "THICKENABLE"}; return N[s]; }
static void wh_graph(const vector<Word>& ws, int m[15], int d[6]) {
  for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
  for (auto& w : ws) for (size_t i = 0; i < w.size(); i++) { int a = INV(w[i]), b = w[(i + 1) % w.size()]; if (a == b) { fprintf(stderr, "loop: word not cyclically reduced\n"); exit(2); } m[PIDX[a][b]]++; d[a]++; d[b]++; }
}
static void connectivity(const int m[15], const int d[6], bool& conn, bool& cut) {
  auto cc = [&](int skip) { int st = -1; for (int v = 0; v < 6; v++) if (v != skip && d[v]) { st = v; break; } if (st < 0) return 1;
    int vis[6] = {}; vector<int> q{st}; vis[st] = 1;
    while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 6; v++) if (v != skip && d[v] && u != v && m[PIDX[u][v]] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
    for (int v = 0; v < 6; v++) if (v != skip && d[v] && !vis[v]) return 0; return 1; };
  conn = cc(-1); cut = false; if (conn) for (int v = 0; v < 6; v++) if (d[v] && !cc(v)) cut = true;
}
static bool COLLECT_ALL = false; static vector<string> WITNESSES;   // (round 47 addition) collect every embedding
// (round 47 addition) FAST SKELETA: when FAST_ON, skeleta of 2-connected supports are looked up in a table built from
// the generated plane maps (gen_skeleta: all connected loopless plane multigraphs on the six holes without empty digon
// faces, up to signed permutations and mirror image), instead of enumerating rotation systems.
static bool FAST_ON = false; static unordered_map<string, vector<Skel>> FASTSK;
static bool support_2connected(const vector<int>& ep) {
  int adj[6][6] = {}; int has[6] = {}; for (int p : ep) { adj[PU[p]][PV[p]] = adj[PV[p]][PU[p]] = 1; has[PU[p]] = has[PV[p]] = 1; }
  for (int v = 0; v < 6; v++) if (!has[v]) return false;
  for (int skip = -1; skip < 6; skip++) { int st = skip == 0 ? 1 : 0; int vis[6] = {}; vis[st] = 1; vector<int> q{st};
    while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 6; v++) if (v != skip && adj[u][v] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
    for (int v = 0; v < 6; v++) if (v != skip && !vis[v]) return false; }
  return true;
}
static const vector<Skel>& skeletons_any(const vector<int>& ep) {
  static const vector<Skel> EMPTY;
  if (FAST_ON && support_2connected(ep)) { string key; for (int p : ep) key += char('a' + p); auto it = FASTSK.find(key); return it == FASTSK.end() ? EMPTY : it->second; }
  return skeletons(ep);
}
static Result thick_test(const vector<Word>& ws) {
  Result R;
  int m[15], d[6]; wh_graph(ws, m, d);
  connectivity(m, d, R.connected, R.cut);
  int L = 0; for (int v = 0; v < 6; v += 2) L += d[v];
  vector<int> sup; for (int p = 0; p < 15; p++) if (m[p]) { sup.push_back(p); R.support |= 1 << p; }
  R.npairs = sup.size();
  vector<array<int, 36>> tgt(6); for (auto& t : tgt) t.fill(0);
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) { int c = w[i], pr = w[(i + n - 1) % n], nx = w[(i + 1) % n];
    if (!(c & 1)) tgt[c][pr * 6 + nx]++; else tgt[c ^ 1][INV(nx) * 6 + INV(pr)]++; } }
  multiset<Word> target; size_t maxlen = 0; set<size_t> lens;
  for (auto& w : ws) { target.insert(least_rot(w)); target.insert(least_rot(inverse(w))); maxlen = max(maxlen, w.size()); lens.insert(w.size()); }
  int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
  int ND = off[6];
  vector<int> arcH(ND), arcP(ND), visited(ND, 0); int stamp = 0;
  int comp[6]; for (int v = 0; v < 6; v++) comp[v] = v;
  function<int(int)> fc = [&](int a) { while (comp[a] != a) a = comp[a]; return a; };
  for (int p : sup) comp[fc(PU[p])] = fc(PV[p]);
  map<int, int> cv; for (int v = 0; v < 6; v++) if (d[v]) cv[fc(v)]++;
  map<int, int> cbound, cused, cneed; for (auto& kv : cv) cbound[kv.first] = kv.second >= 3 ? 3 * kv.second - 6 : 1;
  for (int p : sup) cneed[fc(PU[p])]++;
  for (auto& kv : cneed) if (kv.second > cbound[kv.first]) { return R; }
  vector<int> kp(sup.size(), 1);
  bool found = false;
  function<void(size_t, int)> recK = [&](size_t i, int tot) {
    if (found) return;
    if (i == sup.size()) {
      vector<int> ep; for (size_t q = 0; q < sup.size(); q++) for (int r = 0; r < kp[q]; r++) ep.push_back(sup[q]);
      bool inc0 = skel_incomplete; skel_incomplete = false;
      const vector<Skel>& SK = skeletons_any(ep);
      if (skel_incomplete) R.incomplete = true; skel_incomplete = inc0 || skel_incomplete;
      if (!SK.empty()) R.stage = max(R.stage, 1);
      int E = ep.size();
      for (auto& S : SK) {
        vector<int> wt(E, 0);
        vector<vector<int>> groups(15); for (int e = 0; e < E; e++) groups[ep[e]].push_back(e);
        vector<int> multi; for (int p = 0; p < 15; p++) if (groups[p].size() >= 2) multi.push_back(p); else if (groups[p].size() == 1) wt[groups[p][0]] = m[p];
        function<void(size_t)> recW = [&](size_t gi) {
          if (found) return;
          if (gi < multi.size()) {
            int p = multi[gi]; auto& g = groups[p]; int k = g.size();
            vector<int> parts(k, 1);
            function<void(int, int)> comp = [&](int j, int rem) {
              if (found) return;
              if (j == k - 1) { parts[j] = rem; if (rem >= 1) { for (int q = 0; q < k; q++) wt[g[q]] = parts[q]; recW(gi + 1); } return; }
              for (int a = 1; a <= rem - (k - 1 - j); a++) { parts[j] = a; comp(j + 1, rem - a); }
            };
            comp(0, m[p]);
            return;
          }
          vector<array<int, 2>> start(E);
          for (int v = 0; v < 6; v++) { int pos = 0; for (int de : S.rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } if (pos != d[v]) { fprintf(stderr, "degree mismatch\n"); exit(3); } }
          for (int e = 0; e < E; e++) { int u = PU[S.epair[e]], v = PV[S.epair[e]], w = wt[e];
            for (int j = 0; j < w; j++) { int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
          vector<int> valid[3];
          for (int g = 0; g < 3; g++) { int h = 2 * g, dd = d[h]; if (dd == 0) { valid[g].push_back(0); continue; }
            for (int t = 0; t < dd; t++) { int cnt[36] = {};
              for (int p = 0; p < dd; p++) { int prev = INV(arcH[off[h] + p]); int q = ((t - p) % dd + dd) % dd; int next = arcH[off[h + 1] + q]; cnt[prev * 6 + next]++; }
              bool ok = true; for (int k = 0; k < 36; k++) if (cnt[k] != tgt[h][k]) { ok = false; break; } if (ok) valid[g].push_back(t); }
            if (valid[g].empty()) return; }
          R.stage = max(R.stage, 3);
          for (int tx : valid[0]) for (int ty : valid[1]) for (int tz : valid[2]) {
            int tw[3] = {tx, ty, tz}; stamp++; multiset<Word> got; bool fail = false;
            for (int h = 0; h < 6 && !fail; h++) for (int p = 0; p < d[h] && !fail; p++) {
              if (visited[off[h] + p] == stamp) continue;
              Word cw; int ch = h, cp = p;
              do { visited[off[ch] + cp] = stamp; cw.push_back(ch); if (cw.size() > maxlen) { fail = true; break; }
                   int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
              } while (!(ch == h && cp == p));
              if (fail) break; if (!lens.count(cw.size())) { fail = true; break; }
              got.insert(least_rot(cw));
            }
            if (fail || got != target) continue;
            R.pos = true; R.stage = 4;
            string ds = "pairs="; for (int e = 0; e < E; e++) ds += (e ? "." : "") + to_string(S.epair[e]) + ":" + to_string(wt[e]);
            ds += " rot="; for (int v = 0; v < 6; v++) { ds += (v ? "|" : ""); for (size_t j = 0; j < S.rot[v].size(); j++) ds += (j ? "," : "") + to_string(S.rot[v][j]); }
            ds += " t=" + to_string(tx) + "," + to_string(ty) + "," + to_string(tz);
            if (COLLECT_ALL) { WITNESSES.push_back(ds); if (R.desc.empty()) R.desc = ds; continue; }   // round 47 addition
            found = true; R.desc = ds; return;
          }
        };
        recW(0);
        if (found) return;
      }
      return;
    }
    int p = sup[i]; int c = fc(PU[p]);
    int later = 0; for (size_t q = i + 1; q < sup.size(); q++) if (fc(PU[sup[q]]) == c) later++;
    for (int k = 1; k <= min(m[p], 4) && cused[c] + k + later <= cbound[c]; k++) { kp[i] = k; cused[c] += k; recK(i + 1, tot + k); cused[c] -= k; if (found) return; }
    kp[i] = 1;
  };
  recK(0, 0);
  return R;
}
// ---- end of the copied part ----------------------------------------------------------------------------------------

// ================================================================================================ wave descent
// pi-reductions: r_j = cyc(rho v), rho a rotation of r_k^{+-1} (k != j, |r_k| < |r_j|) -> r_j := cyc(v) (non-empty)
// GENPI (flag --genpi): also the generalised reduction r_j = cyc(g rho g^-1 v) -> cyc(v), g != 1 (the AC move
// r_j <- (g rho g^-1)^-1 r_j), which is what a single-side beta-wave provides (round-47-thick.md, Lemma W).
static bool GENPI = false;
static void pi_reductions(const vector<Word>& R, vector<vector<Word>>& out) {
  out.clear(); int n = R.size();
  if (GENPI) for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) if (j != k) {
    const Word& A = R[j]; int m = A.size(), nk = R[k].size();
    for (int t = 1; 2 * t + nk < m; t++) for (int sg = 0; sg < 2; sg++) { Word B = sg ? inverse(R[k]) : R[k];
      for (int s0 = 0; s0 < m; s0++) { bool okg = true; for (int q = 0; q < t && okg; q++) if (A[(s0 + t + nk + q) % m] != INV(A[(s0 + t - 1 - q) % m])) okg = false; if (!okg) continue;
        for (int r = 0; r < nk; r++) { bool ok = true; for (int q = 0; q < nk && ok; q++) if (A[(s0 + t + q) % m] != B[(r + q) % nk]) ok = false; if (!ok) continue;
          Word v; for (int q = 2 * t + nk; q < m; q++) v.push_back(A[(s0 + q) % m]); v = cyc_reduce(v); if (v.empty()) continue;
          vector<Word> N = R; N[j] = v; out.push_back(N); } } }
  }
  for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) if (j != k) {
    const Word& A = R[j]; int m = A.size(), nk = R[k].size(); if (nk >= m) continue;
    for (int sg = 0; sg < 2; sg++) { Word B = sg ? inverse(R[k]) : R[k];
      for (int s0 = 0; s0 < m; s0++) for (int r = 0; r < nk; r++) { bool ok = true; for (int q = 0; q < nk && ok; q++) if (A[(s0 + q) % m] != B[(r + q) % nk]) ok = false; if (!ok) continue;
        Word v; for (int q = nk; q < m; q++) v.push_back(A[(s0 + q) % m]); v = cyc_reduce(v); if (v.empty()) continue;
        vector<Word> N = R; N[j] = v; out.push_back(N); } }
  }
}
// TWOSTEP (flag --twostep): the algebraic form of a reduction along a multi-side beta-wave: one relator r_i is
// multiplied by two cyclic conjugates of the others, r_i <- cyc(rot(cyc(rot(r_i) rot(r_j)^{+-1})) rot(r_l)^{+-1})
// (j, l != i, j == l allowed), with any intermediate length; kept when the total length strictly drops.
static bool TWOSTEP = false;
static void two_step_reductions(const vector<Word>& R, vector<vector<Word>>& out) {
  out.clear(); int n = R.size(), L0 = total_len(R); set<vector<Word>> seen;
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (j != i) for (int s1 = 0; s1 < 2; s1++) {
    Word B = s1 ? inverse(R[j]) : R[j]; const Word& A = R[i]; int m = A.size(), nb = B.size();
    for (int a = 0; a < m; a++) for (int b = 0; b < nb; b++) {
      Word w; for (int q = 0; q < m; q++) w.push_back(A[(a + q) % m]); for (int q = 0; q < nb; q++) w.push_back(B[(b + q) % nb]);
      w = cyc_reduce(w); if (w.empty()) continue; int m2 = w.size();
      for (int l = 0; l < n; l++) if (l != i) for (int s2 = 0; s2 < 2; s2++) { Word C = s2 ? inverse(R[l]) : R[l]; int nc = C.size();
        if (L0 - m + (m2 - nc) >= L0) { /* even full cancellation of C cannot make it shorter */ if (m2 - nc >= m) continue; }
        for (int a2 = 0; a2 < m2; a2++) for (int c = 0; c < nc; c++) {
          Word v; for (int q = 0; q < m2; q++) v.push_back(w[(a2 + q) % m2]); for (int q = 0; q < nc; q++) v.push_back(C[(c + q) % nc]);
          v = cyc_reduce(v); if (v.empty() || (int)v.size() >= m) continue;
          vector<Word> N = R; N[i] = v; if (seen.insert(N).second) out.push_back(N); } } } }
}
// global memo for descent: key of minimised state -> 1 descends / 0 not
static unordered_map<string, int> DESC_MEMO; static unordered_map<string, int> DESC_STEPS;
static int descend_rec(const vector<Word>& P, int depth, int& steps) {
  vector<Word> R = wh_minimise(P); for (auto& w : R) if (w.empty()) return 0;
  if (total_len(R) == (int)R.size()) { steps = 0; return 1; }
  string k = full_key(R); auto it = DESC_MEMO.find(k); if (it != DESC_MEMO.end()) { steps = DESC_STEPS[k]; return it->second; }
  if (depth > 200) return 0;
  vector<vector<Word>> reps; vector<string> keys; level_set(R, reps, keys, 64);
  int res = 0, best = 1 << 30;
  for (auto& Rr : reps) { vector<vector<Word>> nx; pi_reductions(Rr, nx);
    for (auto& N : nx) { int st; if (descend_rec(N, depth + 1, st)) { res = 1; best = min(best, st + 1); break; } }
    if (res) break; }
  if (!res && TWOSTEP) for (auto& Rr : reps) { vector<vector<Word>> nx; two_step_reductions(Rr, nx);
    for (auto& N : nx) { int st; if (descend_rec(N, depth + 1, st)) { res = 1; best = min(best, st + 1); break; } }
    if (res) break; }
  DESC_MEMO[k] = res; DESC_STEPS[k] = res ? best : 0; steps = res ? best : 0; return res;
}

// ================================================================================================ walk engine
// Breadth-first search on Aut(F_3)-orbits.  A state is stored by its orbit key (min signed-permutation key over the
// Whitehead level set).  Expansion of a state: for every level-set member R (up to EXPCAP members) and, with zmix > 0,
// for every phi(R) with phi a Whitehead automorphism raising the length by 1..zmix (applied to the key representative
// only), all products r_i <- cyc(rot(r_i) rot(r_j)^{+-1}) (i != j); the product state is minimised and kept if its
// minimal length is <= cap.  canon_cache: full key of a minimised state -> orbit key.
struct WalkOpts { int cap = 0; size_t maxstates = 1000000; double tlim = 600; int zmix = 0; int expcap = 256; int prodslack = 1000; bool test = true; bool stop_on_basis = false; bool bestfirst = false; string out, ckpt, dump; bool resume = false; };
struct WalkStats { size_t states = 0, expanded = 0; long long products = 0, cachehits = 0, leveloverflow = 0; map<string, long long> verdicts; map<int, long long> bylen; bool timeout = false, capped = false, complete = false, basis = false; double secs = 0; };
static unordered_map<string, string> CANON_CACHE;
static string canon_state(const vector<Word>& mn, long long& hits, long long& ovf) {
  string fk = full_key(mn); auto it = CANON_CACHE.find(fk); if (it != CANON_CACHE.end()) { hits++; return it->second; }
  bool of = false; string k = orbit_key_of_min(mn, &of); if (of) ovf++;
  if (CANON_CACHE.size() > 4000000) CANON_CACHE.clear();
  CANON_CACHE[fk] = k; return k;
}
static WalkStats walk(const vector<Word>& start, const WalkOpts& O, vector<string>* positives = nullptr) {
  WalkStats W; auto t0 = chrono::steady_clock::now();
  vector<string> Q; unordered_map<string, int> idx; vector<int> parent; vector<string> how; size_t qhead = 0;
  FILE* fo = nullptr;
  if (O.resume && !O.ckpt.empty()) {
    FILE* fc = fopen(O.ckpt.c_str(), "r");
    if (fc) { char buf[1 << 16]; size_t qh = 0; if (fgets(buf, sizeof buf, fc)) qh = atoll(buf);
      while (fgets(buf, sizeof buf, fc)) { string ln(buf); if (!ln.empty() && ln.back() == '\n') ln.pop_back(); size_t t1 = ln.find('\t'), t2 = ln.find('\t', t1 + 1);
        string k = ln.substr(0, t1); int par = atoi(ln.substr(t1 + 1, t2 - t1 - 1).c_str()); string hw = ln.substr(t2 + 1);
        idx[k] = Q.size(); Q.push_back(k); parent.push_back(par); how.push_back(hw); }
      fclose(fc); qhead = qh; fprintf(stderr, "resumed: %zu states, head %zu\n", Q.size(), qhead); }
  }
  if (Q.empty()) { vector<Word> m0 = wh_minimise(start); long long h = 0, o = 0; string k = canon_state(m0, h, o); idx[k] = 0; Q.push_back(k); parent.push_back(-1); how.push_back("start"); }
  if (!O.out.empty()) fo = fopen(O.out.c_str(), O.resume ? "a" : "w");
  auto save = [&](size_t head) { if (O.ckpt.empty()) return; string tmp = O.ckpt + ".tmp"; FILE* fc = fopen(tmp.c_str(), "w"); fprintf(fc, "%zu\n", head);
    for (size_t i = 0; i < Q.size(); i++) fprintf(fc, "%s\t%d\t%s\n", Q[i].c_str(), parent[i], how[i].c_str()); fclose(fc); rename(tmp.c_str(), O.ckpt.c_str()); };
  double lastsave = 0;
  // best-first order (shortest state first) when O.bestfirst; breadth-first otherwise (checkpointable)
  priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> PQ; size_t qcur = qhead;
  if (O.bestfirst) for (size_t i = qhead; i < Q.size(); i++) PQ.push({(int)Q[i].size() - 2, (int)i});
  for (;;) {
    size_t q;
    if (O.bestfirst) { if (PQ.empty()) break; q = PQ.top().second; PQ.pop(); } else { if (qcur >= Q.size()) break; q = qcur++; }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    if (el > O.tlim) { W.timeout = true; if (!O.bestfirst) save(q); break; }
    if (!O.bestfirst && el - lastsave > 300) { save(q); lastsave = el; }
    vector<Word> R = key_words(Q[q]);
    int L = total_len(R);
    if (L == 3) { W.basis = true; if (fo) { fprintf(fo, "BASIS\t%s\tidx %zu parent %d\n", Q[q].c_str(), q, parent[q]); fflush(fo); } if (O.stop_on_basis) break; }
    if (O.test) { Result T = thick_test(R);
      string kind = !T.connected ? "SEPARABLE" : (T.cut ? "CUTVERTEX" : "DISKBUSTING");
      string v = string(T.pos ? "THICKENABLE" : (T.incomplete ? "INCOMPLETE" : "NOT")) + "/" + kind; W.verdicts[v]++;
      if ((T.pos || T.incomplete) && fo) { fprintf(fo, "%s\t%s\t%d\tidx %zu parent %d\t%s\t%s\n", v.c_str(), Q[q].c_str(), L, q, parent[q], how[q].c_str(), T.desc.c_str()); fflush(fo); }
      if (T.pos && positives) positives->push_back(Q[q]); }
    W.bylen[L]++;
    W.expanded++;
    if (Q.size() >= O.maxstates) { W.capped = true; continue; }
    vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(R, reps, keys, O.expcap); if (!ok) W.leveloverflow++;
    vector<pair<vector<Word>, string>> bases; for (size_t r = 0; r < reps.size(); r++) bases.push_back({reps[r], "L" + to_string(r)});
    if (O.zmix > 0) { int m[15], d[6]; wgraph(R, m, d);
      for (size_t i = 0; i < WHS.size(); i++) { int dl = wh_delta(m, d, i); if (dl < 1 || dl > O.zmix) continue;
        vector<Word> im; for (auto& w : R) im.push_back(wh_apply(WHS[i].first, WHS[i].second, w)); bases.push_back({im, "Z" + to_string(i)}); } }
    for (auto& B : bases) { const vector<Word>& Rr = B.first;
      for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) for (int sg = 0; sg < 2; sg++) {
        const Word& A = Rr[i]; Word Bw = sg ? inverse(Rr[j]) : Rr[j]; int m = A.size(), n = Bw.size();
        int restlen = total_len(Rr) - m;
        for (int a = 0; a < m; a++) for (int b = 0; b < n; b++) {
          Word w; w.reserve(m + n); for (int k = 0; k < m; k++) w.push_back(A[(a + k) % m]); for (int k = 0; k < n; k++) w.push_back(Bw[(b + k) % n]);
          w = cyc_reduce(w); W.products++;
          if (w.empty()) continue;
          if ((int)w.size() + restlen > O.cap + O.prodslack) continue;     // raw product length bound (before minimisation)
          vector<Word> N = Rr; N[i] = w;
          vector<Word> Nm = wh_minimise(N);
          bool empty = false; for (auto& x : Nm) if (x.empty()) empty = true; if (empty) continue;
          if (total_len(Nm) > O.cap) continue;
          string k = canon_state(Nm, W.cachehits, W.leveloverflow);
          if (idx.count(k)) continue;
          idx[k] = Q.size(); Q.push_back(k); parent.push_back(q); if (O.bestfirst) PQ.push({(int)k.size() - 2, (int)Q.size() - 1});
          how.push_back(B.second + ":r" + to_string(i) + "<-rot" + to_string(a) + "*rot" + to_string(b) + "(r" + to_string(j) + ")^" + (sg ? "-1" : "+1"));
          if (Q.size() >= O.maxstates) { W.capped = true; break; }
        }
        if (Q.size() >= O.maxstates) break;
      }
      if (Q.size() >= O.maxstates) break;
    }
  }
  if (!W.timeout && !(O.stop_on_basis && W.basis)) { W.complete = !W.capped; if (!O.bestfirst) save(Q.size()); }
  if (fo) fclose(fo);
  if (!O.dump.empty()) { FILE* fd = fopen(O.dump.c_str(), "w"); for (size_t i = 0; i < Q.size(); i++) fprintf(fd, "%s\t%d\t%s\n", Q[i].c_str(), parent[i], how[i].c_str()); fclose(fd); }
  W.states = Q.size(); W.secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  return W;
}
// monotone AC search inside the orbit's own minimal length (products at level-set members, cap = own length)
static int monotone(const vector<Word>& R, size_t maxstates, double tlim, size_t& nst) {
  WalkOpts O; O.cap = total_len(wh_minimise(R)); O.maxstates = maxstates; O.tlim = tlim; O.test = false; O.stop_on_basis = true; O.expcap = 512; O.bestfirst = true;
  WalkStats W = walk(R, O); nst = W.states;
  if (W.basis) return 1; if (W.complete) return 0; return -1;
}

// ================================================================================================ dual reading
// Rebuild the embedding found by thick_test from its witness string ("pairs=p:w.p:w... rot=v0darts|...| t=tx,ty,tz"),
// trace the curves, and read the alpha curves (hole boundaries, positions counter-clockwise) with respect to the beta
// curves: at position p of hole 2g the chosen orientation of curve i crosses from side 2g to side 2g+1 (letter 2i) or
// back (letter 2i+1).  A beta-side wave (distinguished domain on a beta curve) exists iff the dual Whitehead graph has a
// cut vertex (a face of the plane dual graph meeting a vertex twice; cf. Lemma 4 of research/round-46-thick.md).
static bool dual_reading(const vector<Word>& ws, const string& desc, vector<Word>& dual) {
  size_t a = desc.find("pairs="), b = desc.find(" rot="), c = desc.find(" t=");
  if (a == string::npos || b == string::npos || c == string::npos) return false;
  string ps = desc.substr(a + 6, b - a - 6), rs = desc.substr(b + 5, c - b - 5), ts = desc.substr(c + 3);
  vector<int> ep, wt; { stringstream ss(ps); string tok; while (getline(ss, tok, '.')) { size_t k = tok.find(':'); ep.push_back(stoi(tok.substr(0, k))); wt.push_back(stoi(tok.substr(k + 1))); } }
  array<vector<int>, 6> rot; { stringstream ss(rs); string tok; int v = 0; while (getline(ss, tok, '|')) { stringstream s2(tok); string t2; while (getline(s2, t2, ',')) if (!t2.empty()) rot[v].push_back(stoi(t2)); v++; } }
  int tw[3]; sscanf(ts.c_str(), "%d,%d,%d", &tw[0], &tw[1], &tw[2]);
  int m[15], d[6]; wh_graph(ws, m, d); int E = ep.size();
  int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
  vector<int> arcH(off[6]), arcP(off[6]); vector<array<int, 2>> start(E);
  for (int v = 0; v < 6; v++) { int pos = 0; for (int de : rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } if (pos != d[v]) return false; }
  for (int e = 0; e < E; e++) { int u = PU[ep[e]], v = PV[ep[e]], w = wt[e]; for (int j = 0; j < w; j++) { int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
  vector<int> owner(off[6], -1); vector<int> used(3, 0); vector<int> vis(off[6], 0);
  for (int h = 0; h < 6; h++) for (int p = 0; p < d[h]; p++) { if (vis[off[h] + p]) continue; Word cw; vector<int> darts; int ch = h, cp = p;
    do { vis[off[ch] + cp] = 1; cw.push_back(ch); darts.push_back(off[ch] + cp); int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2; } while (!(ch == h && cp == p));
    Word lr = least_rot(cw);
    for (int i = 0; i < 3; i++) if (!used[i] && least_rot(ws[i]) == lr) { used[i] = 1; for (int x : darts) owner[x] = i; break; } }
  if (!(used[0] && used[1] && used[2])) return false;
  dual.assign(3, Word());
  for (int g = 0; g < 3; g++) { int h = 2 * g, dd = d[h];
    for (int p = 0; p < dd; p++) { int o = owner[off[h] + p]; if (o >= 0) { dual[g].push_back(2 * o); continue; }
      int q = ((tw[g] - p) % dd + dd) % dd; int o2 = owner[off[h + 1] + q]; if (o2 < 0) return false; dual[g].push_back(2 * o2 + 1); } }
  return true;
}

// ================================================================================================ skeleton maps
// A connected plane loopless multigraph on the six holes without empty digon faces.  Edge e has darts 2e (at eu[e])
// and 2e+1 (at ev[e]); sigma = counter-clockwise successor at the vertex; faces = orbits of d -> sigma(d ^ 1).
struct PMap { int E; vector<int> ev; vector<int> sg; };   // ev[d] = vertex of dart d, sg[d] = sigma(d)
static vector<int> map_code(const PMap& M, const array<int, 6>& lab, bool mirror) {
  int D = 2 * M.E; vector<int> sgi(D); for (int d = 0; d < D; d++) sgi[M.sg[d]] = d;
  int v0 = -1; for (int d = 0; d < D; d++) if (lab[M.ev[d]] == 0) { v0 = M.ev[d]; break; }
  vector<int> best;
  vector<int> num(D), order(D);
  for (int s = 0; s < D; s++) if (M.ev[s] == v0) {
    fill(num.begin(), num.end(), -1); int cnt = 0; num[s] = cnt; order[cnt++] = s;
    vector<int> code; code.reserve(3 * D); bool worse = false; bool better = best.empty();
    for (int i = 0; i < D; i++) {
      int d = order[i]; int a = mirror ? sgi[d] : M.sg[d]; int b = d ^ 1;
      if (num[a] < 0) { num[a] = cnt; order[cnt++] = a; } if (num[b] < 0) { num[b] = cnt; order[cnt++] = b; }
      int c3[3] = {lab[M.ev[d]], num[a], num[b]};
      for (int t = 0; t < 3; t++) { code.push_back(c3[t]); if (!better) { size_t p = code.size() - 1; if (code[p] < best[p]) better = true; else if (code[p] > best[p]) { worse = true; break; } } }
      if (worse) break;
    }
    if (!worse && (better || best.empty())) best = code;
  }
  return best;
}
static vector<array<int, 6>> HOLEPERM;  // the 48 signed permutations acting on hole labels
static string map_canon(const PMap& M) {
  vector<int> best;
  for (auto& lab : HOLEPERM) for (int mir = 0; mir < 2; mir++) { vector<int> c = map_code(M, lab, mir); if (best.empty() || c < best) best = c; }
  string s; s.reserve(best.size()); for (int v : best) s += char(v + 1); return s;
}
static void faces_of(const PMap& M, vector<vector<int>>& F) {
  int D = 2 * M.E; vector<int> seen(D, 0); F.clear();
  for (int d = 0; d < D; d++) if (!seen[d]) { vector<int> f; int a = d; do { seen[a] = 1; f.push_back(a); a = M.sg[a ^ 1]; } while (a != d); F.push_back(f); }
}
static bool two_connected(const PMap& M) {
  int adj[6][6] = {}; for (int e = 0; e < M.E; e++) { int u = M.ev[2 * e], v = M.ev[2 * e + 1]; adj[u][v] = adj[v][u] = 1; }
  for (int skip = -1; skip < 6; skip++) { int st = skip == 0 ? 1 : 0; int vis[6] = {}; vis[st] = 1; vector<int> q{st};
    while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 6; v++) if (v != skip && adj[u][v] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
    for (int v = 0; v < 6; v++) if (v != skip && !vis[v]) return false; }
  return true;
}
static vector<vector<PMap>> gen_skeleta(int Emax) {
  vector<vector<PMap>> levels(Emax + 1);
  // spanning trees (Pruefer sequences) with all rotation systems
  unordered_set<string> seen;
  for (int code = 0; code < 1296; code++) {
    int pr[4]; int c = code; for (int i = 0; i < 4; i++) { pr[i] = c % 6; c /= 6; }
    int deg[6]; for (int v = 0; v < 6; v++) deg[v] = 1; for (int i = 0; i < 4; i++) deg[pr[i]]++;
    vector<pair<int, int>> ed; int dg[6]; memcpy(dg, deg, sizeof dg);
    for (int i = 0; i < 4; i++) { for (int v = 0; v < 6; v++) if (dg[v] == 1) { ed.push_back({v, pr[i]}); dg[v]--; dg[pr[i]]--; break; } }
    int u = -1, w = -1; for (int v = 0; v < 6; v++) if (dg[v] == 1) { if (u < 0) u = v; else w = v; } ed.push_back({u, w});
    PMap M; M.E = 5; M.ev.assign(10, 0); M.sg.assign(10, 0);
    array<vector<int>, 6> ends; for (int e = 0; e < 5; e++) { M.ev[2 * e] = ed[e].first; M.ev[2 * e + 1] = ed[e].second; ends[ed[e].first].push_back(2 * e); ends[ed[e].second].push_back(2 * e + 1); }
    array<vector<vector<int>>, 6> orders;
    for (int v = 0; v < 6; v++) { vector<int> r = ends[v]; vector<int> tail(r.begin() + 1, r.end()); sort(tail.begin(), tail.end());
      do { vector<int> o; o.push_back(r[0]); for (int t : tail) o.push_back(t); orders[v].push_back(o); } while (next_permutation(tail.begin(), tail.end())); }
    array<size_t, 6> id{};
    for (;;) {
      for (int v = 0; v < 6; v++) { auto& o = orders[v][id[v]]; for (size_t j = 0; j < o.size(); j++) M.sg[o[j]] = o[(j + 1) % o.size()]; }
      string k = map_canon(M); if (seen.insert(k).second) levels[5].push_back(M);
      int v = 0; while (v < 6) { id[v]++; if (id[v] < orders[v].size()) break; id[v] = 0; v++; } if (v == 6) break;
    }
  }
  for (int E = 5; E < Emax; E++) {
    unordered_set<string> nseen;
    for (auto& M : levels[E]) {
      vector<vector<int>> F; faces_of(M, F);
      for (auto& f : F) { int n = f.size();
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
          if (j - i == 1 || n - (j - i) == 1) continue;            // would create an empty digon
          int ci = M.ev[f[(i + 1) % n]], cj = M.ev[f[(j + 1) % n]];  // corner t lies at the vertex of f[t+1]
          if (ci == cj) continue;                                     // loop
          PMap N = M; N.E = E + 1; N.ev.push_back(ci); N.ev.push_back(cj); N.sg.push_back(0); N.sg.push_back(0);
          int p = 2 * E, q = 2 * E + 1;
          int di = f[i] ^ 1, dj = f[j] ^ 1;   // corner i is between di and sigma(di) at vertex ci
          N.sg[p] = M.sg[di]; N.sg[di] = p; N.sg[q] = M.sg[dj]; N.sg[dj] = q;
          string k = map_canon(N); if (nseen.insert(k).second) levels[E + 1].push_back(N);
        }
      }
    }
    fprintf(stderr, "skeleta with %d edges: %zu\n", E + 1, levels[E + 1].size());
  }
  return levels;
}

static void build_fast_skeleta() {
  vector<vector<PMap>> levels = gen_skeleta(12); size_t n = 0;
  unordered_map<string, set<string>> seen;
  for (int E = 5; E <= 12; E++) for (auto& M : levels[E]) { if (!two_connected(M)) continue;
    int D = 2 * E; vector<int> sgi(D); for (int d = 0; d < D; d++) sgi[M.sg[d]] = d;
    for (auto& lab : HOLEPERM) for (int mir = 0; mir < 2; mir++) {
      vector<pair<int, int>> ord; for (int e = 0; e < E; e++) ord.push_back({PIDX[lab[M.ev[2 * e]]][lab[M.ev[2 * e + 1]]], e});
      sort(ord.begin(), ord.end()); vector<int> newe(E); Skel S; for (int k = 0; k < E; k++) { newe[ord[k].second] = k; S.epair.push_back(ord[k].first); }
      auto mapd = [&](int d) { int e = d >> 1; int v = lab[M.ev[d]]; int p = S.epair[newe[e]]; return 2 * newe[e] + (v == PU[p] ? 0 : 1); };
      for (int v = 0; v < 6; v++) { int d0 = -1; for (int d = 0; d < D; d++) if (M.ev[d] == v) { d0 = d; break; } int a = d0; vector<int> r; do { r.push_back(mapd(a)); a = mir ? sgi[a] : M.sg[a]; } while (a != d0); S.rot[lab[v]] = r; }
      string key; for (int p : S.epair) key += char('a' + p);
      string rc = min(rot_canon(S.rot, S.epair, false), rot_canon(S.rot, S.epair, true));
      if (!seen[key].insert(rc).second) continue;
      FASTSK[key].push_back(S); n++; } }
  FAST_ON = true; fprintf(stderr, "fast skeleta: %zu labelled 2-connected skeleta, %zu edge multisets\n", n, FASTSK.size());
}

// ================================================================================================ enumeration
struct OrbRec { int minlen = 0; string rep; int members = 0; string diag; };
static int UF_find(vector<int>& p, int a) { while (p[a] != a) { p[a] = p[p[a]]; a = p[a]; } return a; }

int main(int argc, char** argv) {
  init_sp(); init_wh(); init_pairs(); init_whcut();
  for (auto& P : SPs) { array<int, 6> lab; for (int h = 0; h < 6; h++) lab[h] = P[h]; HOLEPERM.push_back(lab); }
  for (int i = 1; i + 1 < argc; i++) if (string(argv[i]) == "--levelcap") LEVELCAP = atoi(argv[i + 1]);
  for (int i = 1; i < argc; i++) if (string(argv[i]) == "--fast") build_fast_skeleta();
  for (int i = 1; i < argc; i++) if (string(argv[i]) == "--genpi") GENPI = true;
  for (int i = 1; i < argc; i++) if (string(argv[i]) == "--twostep") TWOSTEP = true;
  string mode = argc >= 2 ? argv[1] : "";
  if (mode == "--selftest") {
    // (1) cut formula against explicit application on random multiwords
    mt19937 rng(47); long long checks = 0;
    for (int it = 0; it < 3000; it++) { vector<Word> ws; int k = 1 + rng() % 3;
      for (int i = 0; i < k; i++) { Word w; int n = 1 + rng() % 12; for (int j = 0; j < n; j++) w.push_back(rng() % 6); w = cyc_reduce(w); if (w.empty()) w = {0}; ws.push_back(w); }
      int m[15], d[6]; wgraph(ws, m, d); int L = total_len(ws);
      for (size_t i = 0; i < WHS.size(); i++) { int l = 0; for (auto& w : ws) l += wh_apply(WHS[i].first, WHS[i].second, w).size(); checks++;
        if (l - L != wh_delta(m, d, i)) { printf("cut formula FAILED on %s (aut %zu): %d vs %d\n", tstr(ws).c_str(), i, l - L, wh_delta(m, d, i)); return 1; } } }
    printf("cut formula: %lld checks OK\n", checks);
    // (2) thick_test controls (Round 46)
    auto chk = [](const char* s, bool expect) { vector<Word> ws = parse_words(s); Result R = thick_test(ws); printf("%-40s -> %s\n", s, stage_name(R.stage)); if (R.pos != expect) { printf("SELFTEST FAILED\n"); exit(1); } };
    chk("x y z", true); chk("xxYYY xxxYYYY z", true); chk("xxxYYYY xyxYXY z", false); chk("xxxxyXy xyyyxYY z", false); chk("xyxYY x z", true);
    // (3) orbit key invariance under random automorphisms (Nielsen moves) of a minimal triple
    vector<Word> T = parse_words("ZyZYY,zxzXX,ZyZyZYYY"); vector<Word> mn = wh_minimise(T); string k0 = orbit_key_of_min(mn);
    for (int it = 0; it < 200; it++) { vector<Word> U = mn; for (int s = 0; s < 3; s++) { auto& wa = WHS[rng() % WHS.size()]; for (auto& w : U) w = wh_apply(wa.first, wa.second, w); }
      vector<Word> um = wh_minimise(U); if (total_len(um) != total_len(mn)) { printf("minimisation not to the minimum: %s\n", tstr(um).c_str()); return 1; }
      if (orbit_key_of_min(um) != k0) { printf("orbit key not invariant\n"); return 1; } }
    printf("orbit key invariance: 200 random images OK (key %s)\n", k0.c_str());
    printf("selftest OK\n"); return 0;
  }
  if (mode == "--orbit") {
    // stdin "[name] w1,w2,w3": minimise, orbit key, thick test, wave descent, monotone search
    size_t maxst = 200000; double tl = 120;
    for (int i = 2; i + 1 < argc; i++) { if (string(argv[i]) == "--maxstates") maxst = atoll(argv[i + 1]); if (string(argv[i]) == "--timelimit") tl = atof(argv[i + 1]); }
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = parse_words(pr); vector<Word> mn = wh_minimise(ws); bool of; int ls; string key = orbit_key_of_min(mn, &of, &ls);
      Result R = thick_test(mn); int st = 0; int dsc = descend_rec(mn, 0, st);
      size_t nst = 0; int mono = dsc ? 1 : monotone(mn, maxst, tl, nst);
      printf("%s start_len %d minlen %d key %s levelset %d%s det %lld thick %s wave %s%s monotone %s (states %zu)\n", name.c_str(), total_len(ws), total_len(mn), key.c_str(), ls, of ? "+" : "", det3(mn),
             stage_name(R.stage), dsc ? "DESCENDS" : "STUCK", dsc ? (" steps " + to_string(st)).c_str() : "", mono == 1 ? "YES" : (mono == 0 ? "NO(closed)" : "UNKNOWN"), nst);
      fflush(stdout); }
    return 0;
  }
  if (mode == "--dual") {
    // stdin "[name] w1,w2,w3": embedding (thick_test witness), dual reading, dual Whitehead graph (connected, cut vertex
    // = beta-side wave), alpha-side cut vertex (= alpha-side wave), dual geometricity check (must be THICKENABLE)
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = parse_words(pr); Result R = thick_test(ws);
      if (!R.pos) { printf("%s %s NOT_GEOMETRIC\n", name.c_str(), pr.c_str()); continue; }
      vector<Word> du; if (!dual_reading(ws, R.desc, du)) { printf("%s %s DUAL_FAILED\n", name.c_str(), pr.c_str()); continue; }
      // dual graph with loops allowed: a loop (cancelling pair in a dual word) or a cut vertex is a beta-side wave
      int m[15], d[6]; bool conn, cut, aconn, acut; int loops = 0;
      for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
      for (auto& w : du) { int n = w.size(); for (int i = 0; i < n; i++) { int a2 = INV(w[i]), b2 = w[(i + 1) % n]; if (a2 == b2) { loops++; continue; } m[PIDX[a2][b2]]++; d[a2]++; d[b2]++; } }
      connectivity(m, d, conn, cut); wh_graph(ws, m, d); connectivity(m, d, aconn, acut);
      vector<Word> dr; for (auto& w : du) dr.push_back(cyc_reduce(w)); vector<Word> dm = wh_minimise(dr);
      int dgeo = -1; if (loops == 0) dgeo = thick_test(du).pos;
      printf("%s %s dual %s alpha_cut %d beta_loops %d beta_cut %d wave_free %d dual_len %d dual_minlen %d dual_geometric %d\n", name.c_str(), tstr(ws).c_str(), tstr(du).c_str(), (int)acut, loops, (int)cut,
             (int)(!acut && !cut && loops == 0 && conn), total_len(du), total_len(dm), dgeo);
      fflush(stdout); }
    return 0;
  }
  if (mode == "--wavefree") {
    // stdin lines "[name] w1,w2,w3" (minimal triples): for every member of the Whitehead level set and every admissible
    // planar embedding of it (all skeleta, weights and twists), compute the dual reading and decide whether the
    // diagram has a wave (alpha side: cut vertex of the Whitehead graph; beta side: loop or cut vertex of the dual
    // graph).  Prints the number of embeddings and of wave-free ones, with the first wave-free diagram.
    // optional "--wavelist FILE": every embedding as "triple<TAB>witness<TAB>verdict<TAB>dual reading" (for
    // round47_thick_wavecheck.py and round47_thick_wavetype.py)
    FILE* wl = nullptr; for (int i = 2; i + 1 < argc; i++) if (string(argv[i]) == "--wavelist") wl = fopen(argv[i + 1], "w");
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = wh_minimise(parse_words(pr)); vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(ws, reps, keys, 2000);
      long long nemb = 0, nfree = 0, nfail = 0; string first;
      for (auto& Rr : reps) { COLLECT_ALL = true; WITNESSES.clear(); Result R = thick_test(Rr); COLLECT_ALL = false;
        for (auto& wd : WITNESSES) { nemb++; vector<Word> du; if (!dual_reading(Rr, wd, du)) { nfail++; continue; }
          int m[15], d[6]; bool conn, cut, aconn, acut; int loops = 0;
          for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
          for (auto& w : du) { int n = w.size(); for (int i = 0; i < n; i++) { int a2 = INV(w[i]), b2 = w[(i + 1) % n]; if (a2 == b2) { loops++; continue; } m[PIDX[a2][b2]]++; d[a2]++; d[b2]++; } }
          connectivity(m, d, conn, cut); wh_graph(Rr, m, d); connectivity(m, d, aconn, acut);
          if (wl) fprintf(wl, "%s\t%s\t%s\t%s\n", tstr(Rr).c_str(), wd.c_str(), (!acut && !cut && loops == 0) ? "WAVE_FREE" : "HAS_WAVE", tstr(du).c_str());
          if (!acut && !cut && loops == 0) { nfree++; if (first.empty()) first = tstr(Rr) + " dual " + tstr(du) + " [" + wd + "]"; } } }
      printf("%s %s levelset %zu%s embeddings %lld wave_free %lld dual_fail %lld %s\n", name.c_str(), tstr(ws).c_str(), reps.size(), ok ? "" : "+", nemb, nfree, nfail, first.c_str());
      fflush(stdout); }
    if (wl) fclose(wl);
    return 0;
  }
  if (mode == "--testfile" && argc >= 3) {
    // --testfile DUMP [--from I --to J]: thick_test (orbit level: key = minimal representative) on the states of a walk
    // dump; prints one verdict line per state and a summary
    ifstream in(argv[2]); string ln; vector<string> ks; while (getline(in, ln)) { if (ln.empty()) continue; ks.push_back(ln.substr(0, ln.find('\t'))); }
    size_t from = 0, to = ks.size(); for (int i = 3; i + 1 < argc; i++) { if (string(argv[i]) == "--from") from = atoll(argv[i + 1]); if (string(argv[i]) == "--to") to = min(ks.size(), (size_t)atoll(argv[i + 1])); }
    map<string, long long> cnt; auto t0 = chrono::steady_clock::now();
    for (size_t i = from; i < to; i++) { vector<Word> R = key_words(ks[i]); auto t1 = chrono::steady_clock::now(); Result T = thick_test(R);
      double dt = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
      string kind = !T.connected ? "SEPARABLE" : (T.cut ? "CUTVERTEX" : "DISKBUSTING");
      string v = string(T.pos ? "THICKENABLE" : (T.incomplete ? "INCOMPLETE" : "NOT")) + "/" + kind; cnt[v]++;
      printf("%zu\t%s\t%s\t%s\t%.3f\t%s\n", i, v.c_str(), stage_name(T.stage), ks[i].c_str(), dt, T.desc.c_str()); fflush(stdout); }
    fprintf(stderr, "tested %zu..%zu in %.1fs:", from, to, chrono::duration<double>(chrono::steady_clock::now() - t0).count()); for (auto& kv : cnt) fprintf(stderr, " %s=%lld", kv.first.c_str(), kv.second); fprintf(stderr, "\n");
    return 0;
  }
  if (mode == "--census" && argc >= 4) {
    // independent brute force: all cyclic words, triples of total length <= L0, minimal, det +-1, connected graph,
    // orbit key; thick_test on the key representative.  Output: sorted list "minlen key" of the thickenable orbits.
    int L0 = atoi(argv[2]); string out = argv[3];
    vector<vector<Word>> cw(L0 + 1);
    for (int n = 1; n <= L0 - 2; n++) { set<Word> S; Word w(n, 0);
      function<void(int)> rec = [&](int i) { if (i == n) { if (n >= 2 && w[n - 1] == INV(w[0])) return; Word c = canon_cyc(w); if (c == w) S.insert(w); return; }
        for (int l = 0; l < 6; l++) { if (i > 0 && l == INV(w[i - 1])) continue; w[i] = l; rec(i + 1); } };
      rec(0); cw[n].assign(S.begin(), S.end()); fprintf(stderr, "cyclic words of length %d: %zu\n", n, cw[n].size()); }
    map<string, int> thick, notthick; long long ntrip = 0, nmin = 0;
    auto expo = [](const Word& w, int g) { int s = 0; for (int l : w) if ((l >> 1) == g) s += (l & 1) ? -1 : 1; return s; };
    for (int a = 1; a <= L0 - 2; a++) for (int b = a; a + b <= L0 - 1; b++) for (int c = b; a + b + c <= L0; c++) {
      for (size_t i = 0; i < cw[a].size(); i++) { const Word& A = cw[a][i]; int ea[3] = {expo(A, 0), expo(A, 1), expo(A, 2)};
        for (size_t j = (a == b ? i : 0); j < cw[b].size(); j++) { const Word& B = cw[b][j]; int eb[3] = {expo(B, 0), expo(B, 1), expo(B, 2)};
          int cx = ea[1] * eb[2] - ea[2] * eb[1], cy = ea[2] * eb[0] - ea[0] * eb[2], cz = ea[0] * eb[1] - ea[1] * eb[0];
          if (cx == 0 && cy == 0 && cz == 0) continue;
          for (size_t k = (b == c ? j : 0); k < cw[c].size(); k++) { const Word& C = cw[c][k];
            long long dt = (long long)cx * expo(C, 0) + (long long)cy * expo(C, 1) + (long long)cz * expo(C, 2); if (dt != 1 && dt != -1) continue;
            ntrip++; vector<Word> T{A, B, C}; int m[15], d[6]; wgraph(T, m, d); if (!is_minimal_graph(m, d)) continue;
            bool conn, cut; connectivity(m, d, conn, cut); if (!conn) continue;
            nmin++; string fk = full_key(T); if (thick.count(fk) || notthick.count(fk)) continue;
            Result R = thick_test(T); if (R.pos) thick[fk] = a + b + c; else notthick[fk] = a + b + c; } } } }
    // group the thickenable minimal multiwords into orbits (keys)
    map<string, int> orbs; for (auto& kv : thick) { vector<Word> T = key_words(kv.first); orbs[orbit_key_of_min(T)] = kv.second; }
    FILE* fo = fopen(out.c_str(), "w"); for (auto& kv : orbs) fprintf(fo, "%d %s\n", kv.second, kv.first.c_str()); fclose(fo);
    printf("census L0=%d: det+-1 triples %lld, minimal connected %lld, thickenable multiwords %zu, not %zu, thickenable orbits %zu\n", L0, ntrip, nmin, thick.size(), notthick.size(), orbs.size());
    return 0;
  }
  if (mode == "--enum" && argc >= 4) {
    int LMAX = atoi(argv[2]); string pre = argv[3]; double monotl = 60; size_t monost = 300000;
    for (int i = 4; i + 1 < argc; i++) { if (string(argv[i]) == "--monotl") monotl = atof(argv[i + 1]); if (string(argv[i]) == "--monost") monost = atoll(argv[i + 1]); }
    auto t0 = chrono::steady_clock::now();
    int Emax = min(12, LMAX);
    vector<vector<PMap>> levels = gen_skeleta(Emax);
    unordered_map<string, int> mw_index; vector<vector<Word>> mws; vector<string> mwdiag; vector<int> mwlen;
    long long ntrace = 0, nthree = 0, nweights = 0, nminw = 0, nskel = 0;
    for (int E = 5; E <= Emax; E++) for (auto& M : levels[E]) {
      if (!two_connected(M)) continue; nskel++;
      vector<int> wt(E, 1);
      int D = 2 * E;
      function<void(int, int)> rec = [&](int e, int used) {
        if (e == E) {
          int d[6] = {}; for (int k = 0; k < E; k++) { d[M.ev[2 * k]] += wt[k]; d[M.ev[2 * k + 1]] += wt[k]; }
          if (d[0] != d[1] || d[2] != d[3] || d[4] != d[5]) return;
          nweights++;
          int m[15] = {}; for (int k = 0; k < E; k++) m[PIDX[M.ev[2 * k]][M.ev[2 * k + 1]]] += wt[k];
          if (!is_minimal_graph(m, d)) return;
          nminw++;
          int L = d[0] + d[2] + d[4];
          int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
          vector<int> arcH(off[6]), arcP(off[6]); vector<int> start(D, 0);
          // positions counter-clockwise: start from the smallest dart at each vertex and follow sigma
          for (int v = 0; v < 6; v++) { int d0 = -1; for (int dd = 0; dd < D; dd++) if (M.ev[dd] == v) { d0 = dd; break; } int pos = 0, a = d0; do { start[a] = pos; pos += wt[a >> 1]; a = M.sg[a]; } while (a != d0); }
          for (int k = 0; k < E; k++) { int u = M.ev[2 * k], v = M.ev[2 * k + 1], w = wt[k]; for (int j = 0; j < w; j++) { int pu = start[2 * k] + j, pv = start[2 * k + 1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
          vector<int> vis(off[6], 0); int stamp = 0;
          for (int tx = 0; tx < d[0]; tx++) for (int ty = 0; ty < d[2]; ty++) for (int tz = 0; tz < d[4]; tz++) {
            int tw[3] = {tx, ty, tz}; stamp++; ntrace++; vector<Word> cyc; bool bad = false;
            for (int h = 0; h < 6 && !bad; h++) for (int p = 0; p < d[h] && !bad; p++) { if (vis[off[h] + p] == stamp) continue; Word cw; int ch = h, cp = p;
              do { vis[off[ch] + cp] = stamp; cw.push_back(ch); if ((int)cw.size() > L - 2) { bad = true; break; } int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2; } while (!(ch == h && cp == p));
              if (bad) break; cyc.push_back(cw); if (cyc.size() > 6) bad = true; }
            if (bad || cyc.size() != 6) continue;
            vector<Word> ws; vector<Word> ks; for (auto& c : cyc) { Word k = canon_cyc(c); bool dup = false; for (auto& z : ks) if (z == k) dup = true; if (!dup) { ks.push_back(k); ws.push_back(c); } }
            if (ws.size() != 3) continue;
            nthree++;
            long long dt = det3(ws); if (dt != 1 && dt != -1) continue;
            string fk = full_key(ws);
            if (mw_index.count(fk)) continue;
            mw_index[fk] = mws.size(); mws.push_back(key_words(fk)); mwlen.push_back(L);
            char buf[64]; snprintf(buf, sizeof buf, " t=%d,%d,%d", tx, ty, tz);
            string dg = "E=" + to_string(E) + " w="; for (int k = 0; k < E; k++) dg += (k ? "." : "") + to_string(wt[k]); dg += buf; mwdiag.push_back(dg);
          }
          return;
        }
        for (int w = 1; used + w + (E - e - 1) <= LMAX; w++) { wt[e] = w; rec(e + 1, used + w); }
      };
      rec(0, 0);
    }
    double tenum = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fprintf(stderr, "traces %lld, 2-connected skeleta %lld, balanced weights %lld, minimal %lld, three-curve %lld, det+-1 minimal multiwords %zu (%.1fs)\n", ntrace, nskel, nweights, nminw, nthree, mws.size(), tenum);
    // orbits: union-find along length-preserving Whitehead moves
    size_t N = mws.size(); vector<int> par(N); iota(par.begin(), par.end(), 0); long long missing = 0;
    for (size_t i = 0; i < N; i++) { int m[15], d[6]; wgraph(mws[i], m, d);
      for (size_t a = 0; a < WHS.size(); a++) { if (wh_delta(m, d, a) != 0) continue; vector<Word> im; bool empty = false; for (auto& w : mws[i]) { im.push_back(wh_apply(WHS[a].first, WHS[a].second, w)); if (im.back().empty()) empty = true; }
        if (empty) continue; string k = full_key(im); auto it = mw_index.find(k); if (it == mw_index.end()) { missing++; continue; }
        int r1 = UF_find(par, i), r2 = UF_find(par, it->second); if (r1 != r2) par[r1] = r2; } }
    map<int, vector<int>> comps; for (size_t i = 0; i < N; i++) comps[UF_find(par, i)].push_back(i);
    vector<pair<int, string>> order; map<string, OrbRec> orbs;
    for (auto& kv : comps) { string best; int bi = -1; for (int i : kv.second) { string k = full_key(mws[i]); if (best.empty() || k < best) { best = k; bi = i; } }
      OrbRec O; O.minlen = total_len(mws[bi]); O.rep = best; O.members = kv.second.size(); O.diag = mwdiag[bi]; orbs[best] = O; order.push_back({O.minlen, best}); }
    sort(order.begin(), order.end());
    fprintf(stderr, "orbits %zu, level moves leaving the set %lld\n", orbs.size(), missing);
    // analysis
    FILE* fo = fopen((pre + ".orbits.tsv").c_str(), "w");
    fprintf(fo, "# key\tminlen\tmembers\tthick\twave\tsteps\tmonotone\tmono_states\tdiagram\n");
    map<int, map<string, long long>> stats;
    for (auto& ok : order) { OrbRec& O = orbs[ok.second]; vector<Word> R = key_words(O.rep);
      Result T = thick_test(R); int st = 0; int dsc = descend_rec(R, 0, st); size_t nst = 0; int mono = dsc ? 1 : monotone(R, monost, monotl, nst);
      auto& S = stats[O.minlen]; S["orbits"]++; S[T.pos ? "thick" : "NOT_thick"]++; S[dsc ? "wave_descends" : "wave_stuck"]++; if (!dsc) S[mono == 1 ? "monotone_yes" : (mono == 0 ? "monotone_no_closed" : "monotone_unknown")]++;
      fprintf(fo, "%s\t%d\t%d\t%s\t%d\t%d\t%d\t%zu\t%s\n", O.rep.c_str(), O.minlen, O.members, stage_name(T.stage), dsc, st, mono, nst, O.diag.c_str()); fflush(fo); }
    fclose(fo);
    FILE* fs = fopen((pre + ".summary.json").c_str(), "w");
    fprintf(fs, "{\n  \"LMAX\": %d,\n  \"traces\": %lld,\n  \"two_connected_skeleta\": %lld,\n  \"balanced_weight_vectors\": %lld,\n  \"minimal_weight_vectors\": %lld,\n  \"three_curve_systems\": %lld,\n  \"det_pm1_minimal_multiwords\": %zu,\n  \"level_moves_leaving_set\": %lld,\n  \"orbits\": %zu,\n  \"by_minlen\": {\n",
            LMAX, ntrace, nskel, nweights, nminw, nthree, N, missing, orbs.size());
    bool f1 = true; for (auto& kv : stats) { fprintf(fs, "%s    \"%d\": {", f1 ? "" : ",\n", kv.first); f1 = false; bool f2 = true; for (auto& s : kv.second) { fprintf(fs, "%s\"%s\": %lld", f2 ? "" : ", ", s.first.c_str(), s.second); f2 = false; } fprintf(fs, "}"); }
    fprintf(fs, "\n  },\n  \"seconds\": %.1f\n}\n", chrono::duration<double>(chrono::steady_clock::now() - t0).count()); fclose(fs);
    printf("done: %zu orbits\n", orbs.size()); return 0;
  }
  if (mode == "--walk" && argc >= 4) {
    // --walk "r1,r2[,r3]" SLACK [--maxstates N] [--timelimit SEC] [--zmix K] [--expcap K] [--out FILE] [--ckpt FILE] [--resume]
    vector<Word> P = parse_words(argv[2]); int slack = atoi(argv[3]); WalkOpts O;
    for (int i = 4; i < argc; i++) { string a = argv[i]; auto nx = [&]() { return string(argv[++i]); };
      if (a == "--maxstates") O.maxstates = atoll(nx().c_str()); else if (a == "--timelimit") O.tlim = atof(nx().c_str()); else if (a == "--zmix") O.zmix = atoi(nx().c_str());
      else if (a == "--expcap") O.expcap = atoi(nx().c_str()); else if (a == "--prodslack") O.prodslack = atoi(nx().c_str()); else if (a == "--dump") O.dump = nx(); else if (a == "--out") O.out = nx(); else if (a == "--ckpt") O.ckpt = nx(); else if (a == "--resume") O.resume = true; else if (a == "--notest") O.test = false; }
    vector<Word> S0 = P.size() == 3 ? P : vector<Word>{P[0], P[1], Word{4}};
    O.cap = total_len(S0) + slack;
    vector<string> pos; WalkStats W = walk(S0, O, &pos);
    printf("walk %s slack %d cap %d zmix %d prodslack %d expcap %d: states %zu expanded %zu products %lld cachehits %lld leveloverflow %lld complete %d timeout %d capped %d basis %d seconds %.1f\n  verdicts:",
           tstr(S0).c_str(), slack, O.cap, O.zmix, O.prodslack, O.expcap, W.states, W.expanded, W.products, W.cachehits, W.leveloverflow, (int)W.complete, (int)W.timeout, (int)W.capped, (int)W.basis, W.secs);
    for (auto& kv : W.verdicts) printf(" %s=%lld", kv.first.c_str(), kv.second);
    printf("\n  tested by minimal length:"); for (auto& kv : W.bylen) printf(" %d:%lld", kv.first, kv.second); printf("\n");
    return 0;
  }
  fprintf(stderr, "usage: see header\n"); return 1;
}
