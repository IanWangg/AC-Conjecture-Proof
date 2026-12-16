// round46_thick_g3.cpp -- Round 46, track thick.  Written for this round (the skeleton/weight/twist method of
// experiments/round45_thick_test.cpp, generalised from 4 to 6 holes; no code shared with lineage W).
//
// EXACT TEST OF ORIENTABLE THICKENABILITY FOR PRESENTATIONS ON THREE GENERATORS x, y, z (GENUS-3 HANDLEBODY)
//
// Letters 0..5 = x X y Y z Z.  Whitehead graph: vertices the six holes; a cyclic corner "a b" gives an edge
// inv(a) -- b.  A multiword is GEOMETRIC (read by disjoint simple closed curves on the boundary of the genus-3
// handlebody w.r.t. the standard meridian discs) iff its Whitehead graph has an ADMISSIBLE PLANAR EMBEDDING
// (Quintanilha 2017, Proposition 2.14, external): an embedding in the 6-holed sphere such that for every generator g
// the bijection between darts at hole g and darts at hole G (one pair per occurrence of g^{+-1}) reverses the cyclic
// orders.  Every such embedding decomposes into bands of parallel arcs; collapsing them gives a loopless plane
// multigraph without empty digon faces (the SKELETON), so E(skeleton) <= 3*6 - 6 = 12 for a connected graph.  An
// embedding is (skeleton up to mirror image, band weights, twists t_g in Z/d_g): positions around a hole are numbered
// counter-clockwise block by block; the arc at position s_u + j of a band of weight w ends at position s_v + w-1-j;
// the 1-handle of g identifies position p at hole g with position t_g - p (mod d_g) at hole G.  Tracing gives the
// curves; the multiword is geometric iff some description traces exactly the given cyclic words.  A necessary
// three-letter filter (multiset of (previous, next) letters around the passages of each handle) prunes twists.
//
// ORBIT LEVEL.  Whitehead minimisation (all type-2 Whitehead automorphisms of F_3).  At a minimal representative the
// Whitehead graph has no cut vertex (length formula; round-45-thick.md section 2.4, valid in every rank) and its
// components are closed under inversion.  If it is connected (disk-busting multiword), Zieschang's theorem
// (Quintanilha Theorem 2.31, genus-free, external) says: some Aut(F_3)-image (any semigroup realisation, by the
// reducedness lemma (iv) of round 45, whose proof is genus-free) is thickenable iff the minimal representative passes
// the fixed-basis test.  If it is disconnected the multiword is separable; the fixed-basis test is still exact for
// that representative and the verdict is labelled SEPARABLE.
//
// Modes:
//   --tsv              stdin lines "w1 w2 w3" (or with commas): fixed-basis test, print verdict and witness data
//   --orbit-stdin      stdin lines "[name] w1,w2,w3": minimise, test the minimal representative (orbit verdict) and
//                      up to --reps K further minimal representatives (consistency with Zieschang's theorem)
//   --selftest
//   --stab-walk "r1,r2" SLACK [--maxstates N] [--timelimit SEC] [--out FILE]
//                      breadth-first walk from the stabilisation (r1, r2, z): moves r_i <- cyc(rot(r_i) rot(r_j)^{+-1})
//                      at the greedily minimised representative, total length <= initial + SLACK; every state is
//                      tested at orbit level; THICKENABLE / INCOMPLETE states and BASIS states go to FILE
//   --forward N SEED MAXL MAXW   random planar rotation systems on the six holes, random band weights <= MAXW and
//                      twists, traced; prints the 3-curve systems of total length <= MAXL with determinant +-1
//   --descend          stdin triples: depth-first search for strictly length-decreasing wave-type steps
//                      (r_i contains a rotation of r_j^{+-1} as a cyclic subword; up to 64 minimal representatives)
//                      -> DESCENDS (reaches total length 3) or STUCK
// Output per line: VERDICT stage support minlen ... ; stages NO_SKELETON (no planar skeleton for the support pattern,
// in particular a non-planar support), NO_TWIST (some generator has no twist passing the filter), TRACE, THICKENABLE.
// Build: g++ -O2 -std=c++17 -o r46g3 round46_thick_g3.cpp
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
// signed permutations of the three generators (48)
static vector<array<int, 6>> SPs;
static void init_sp() {
  int perm[3] = {0, 1, 2};
  do { for (int s = 0; s < 8; s++) { array<int, 6> m; for (int g = 0; g < 3; g++) { int im = 2 * perm[g] ^ ((s >> g) & 1); m[2 * g] = im; m[2 * g + 1] = INV(im); } SPs.push_back(m); } } while (next_permutation(perm, perm + 3));
}
static string full_key(const vector<Word>& ws) {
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
// Whitehead automorphism (A, a): A a subset (bitmask over letters) of the letters other than a, a^-1.
static Word wh_apply(int a, int A, const Word& w) {
  Word o; o.reserve(w.size() * 3);
  for (int l : w) {
    if ((l >> 1) == (a >> 1)) { o.push_back(l); continue; }
    // image of letter l: for a generator b, b -> (a^-1 if b^-1 in A) b (a if b in A); letter l = b^-1 maps to the inverse
    int b = l & ~1; bool inB = A >> b & 1, inBi = A >> (b + 1) & 1;
    if (!(l & 1)) { if (inBi) o.push_back(INV(a)); o.push_back(l); if (inB) o.push_back(a); }
    else { if (inB) o.push_back(INV(a)); o.push_back(l); if (inBi) o.push_back(a); }
  }
  return cyc_reduce(o);
}
static vector<pair<int, int>> WHS;   // non-trivial, non-inner Whitehead automorphisms
static void init_wh() {
  for (int a = 0; a < 6; a++) {
    vector<int> others; for (int l = 0; l < 6; l++) if ((l >> 1) != (a >> 1)) others.push_back(l);
    for (int s = 1; s < 15; s++) { int A = 0; for (int k = 0; k < 4; k++) if (s >> k & 1) A |= 1 << others[k]; WHS.push_back({a, A}); }
  }
}
static vector<Word> wh_minimise(vector<Word> ws) {
  for (;;) {
    int L = total_len(ws), bl = L; int bi = -1;
    for (size_t i = 0; i < WHS.size(); i++) { int l = 0; for (auto& w : ws) l += wh_apply(WHS[i].first, WHS[i].second, w).size(); if (l < bl) { bl = l; bi = i; } }
    if (bi < 0) return ws;
    for (auto& w : ws) w = wh_apply(WHS[bi].first, WHS[bi].second, w);
  }
}
static bool level_reps(const vector<Word>& start, vector<vector<Word>>& out, int cap) {
  out.clear(); int L = total_len(start); set<string> seen; seen.insert(full_key(start)); out.push_back(start);
  for (size_t q = 0; q < out.size(); q++) for (auto& wa : WHS) {
    vector<Word> im; bool empty = false; for (auto& w : out[q]) { im.push_back(wh_apply(wa.first, wa.second, w)); if (im.back().empty()) empty = true; }
    if (empty || total_len(im) != L) continue;
    if (!seen.insert(full_key(im)).second) continue;
    if ((int)out.size() >= cap) return false;
    out.push_back(im);
  }
  return true;
}

// ------------------------------------------------------------------------------------------------ skeletons
static int PU[15], PV[15], PIDX[6][6];
static void init_pairs() { int k = 0; for (int a = 0; a < 6; a++) for (int b = a + 1; b < 6; b++) { PU[k] = a; PV[k] = b; PIDX[a][b] = PIDX[b][a] = k; k++; } }
struct Skel { vector<int> epair; array<vector<int>, 6> rot; };
static map<string, vector<Skel>> skelcache;
static long long SKEL_ROT_BUDGET = 20000000;   // rotation systems examined per pattern (exceeding it marks the result INCOMPLETE)
static string rot_canon(const array<vector<int>, 6>& rot, const vector<int>& ep, bool mirror) {
  // canonical string invariant under relabelling edges within the same pair: use (pair, other end) labels is not
  // enough for multi-bands, so canonicalise only up to mirror image with edge ids as given (sound: possible
  // duplicates only cost time)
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
static const vector<Skel>& skeletons(const vector<int>& ep) {     // ep: pair index of each skeleton edge (sorted)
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

// ------------------------------------------------------------------------------------------------ the fixed-basis test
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
static Result thick_test(const vector<Word>& ws) {
  Result R;
  int m[15], d[6]; wh_graph(ws, m, d);
  connectivity(m, d, R.connected, R.cut);
  int L = 0; for (int v = 0; v < 6; v += 2) L += d[v];
  vector<int> sup; for (int p = 0; p < 15; p++) if (m[p]) { sup.push_back(p); R.support |= 1 << p; }
  R.npairs = sup.size();
  // three-letter targets per generator hole
  vector<array<int, 36>> tgt(6); for (auto& t : tgt) t.fill(0);
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) { int c = w[i], pr = w[(i + n - 1) % n], nx = w[(i + 1) % n];
    if (!(c & 1)) tgt[c][pr * 6 + nx]++; else tgt[c ^ 1][INV(nx) * 6 + INV(pr)]++; } }
  multiset<Word> target; size_t maxlen = 0; set<size_t> lens;
  for (auto& w : ws) { target.insert(least_rot(w)); target.insert(least_rot(inverse(w))); maxlen = max(maxlen, w.size()); lens.insert(w.size()); }
  int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
  int ND = off[6];
  vector<int> arcH(ND), arcP(ND), visited(ND, 0); int stamp = 0;
  // band-count vectors: k_p in [1, min(m_p, 4)], total <= 12 (connected) -- or <= 3V-6 per component; use 12 as bound
  // Euler bound per component of the support: a connected loopless plane multigraph without empty digon faces on
  // V_i >= 3 vertices has at most 3 V_i - 6 edges; on 2 vertices at most 1 band.  (Components of a disconnected
  // graph can be moved out of any face, so a digon containing another component may be assumed empty.)
  int comp[6]; for (int v = 0; v < 6; v++) comp[v] = v;
  function<int(int)> fc = [&](int a) { while (comp[a] != a) a = comp[a]; return a; };
  for (int p : sup) comp[fc(PU[p])] = fc(PV[p]);
  map<int, int> cv; for (int v = 0; v < 6; v++) if (d[v]) cv[fc(v)]++;
  map<int, int> cbound, cused, cneed; for (auto& kv : cv) cbound[kv.first] = kv.second >= 3 ? 3 * kv.second - 6 : 1;
  for (int p : sup) cneed[fc(PU[p])]++;
  for (auto& kv : cneed) if (kv.second > cbound[kv.first]) { return R; }   // too many pairs: non-planar support
  vector<int> kp(sup.size(), 1);
  vector<int> remneed(sup.size() + 1, 0);
  bool found = false;
  function<void(size_t, int)> recK = [&](size_t i, int tot) {
    if (found) return;
    if (i == sup.size()) {
      vector<int> ep; for (size_t q = 0; q < sup.size(); q++) for (int r = 0; r < kp[q]; r++) ep.push_back(sup[q]);
      bool inc0 = skel_incomplete; skel_incomplete = false;
      const vector<Skel>& SK = skeletons(ep);
      if (skel_incomplete) R.incomplete = true; skel_incomplete = inc0 || skel_incomplete;
      if (!SK.empty()) R.stage = max(R.stage, 1);
      int E = ep.size();
      for (auto& S : SK) {
        // band weights: compositions of m_p into k_p parts, over the pairs with k_p >= 2
        vector<int> wt(E, 0);
        vector<vector<int>> groups(15); for (int e = 0; e < E; e++) groups[ep[e]].push_back(e);
        vector<int> multi; for (int p = 0; p < 15; p++) if (groups[p].size() >= 2) multi.push_back(p); else if (groups[p].size() == 1) wt[groups[p][0]] = m[p];
        function<void(size_t)> recW = [&](size_t gi) {
          if (found) return;
          if (gi < multi.size()) {
            int p = multi[gi]; auto& g = groups[p]; int k = g.size();
            // compositions of m[p] into k positive parts
            vector<int> parts(k, 1);
            function<void(int, int)> comp = [&](int j, int rem) {
              if (found) return;
              if (j == k - 1) { parts[j] = rem; if (rem >= 1) { for (int q = 0; q < k; q++) wt[g[q]] = parts[q]; recW(gi + 1); } return; }
              for (int a = 1; a <= rem - (k - 1 - j); a++) { parts[j] = a; comp(j + 1, rem - a); }
            };
            comp(0, m[p]);
            return;
          }
          // layout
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
            found = true; R.pos = true; R.stage = 4;
            string ds = "pairs="; for (int e = 0; e < E; e++) ds += (e ? "." : "") + to_string(S.epair[e]) + ":" + to_string(wt[e]);
            ds += " rot="; for (int v = 0; v < 6; v++) { ds += (v ? "|" : ""); for (size_t j = 0; j < S.rot[v].size(); j++) ds += (j ? "," : "") + to_string(S.rot[v][j]); }
            ds += " t=" + to_string(tx) + "," + to_string(ty) + "," + to_string(tz);
            R.desc = ds; return;
          }
        };
        recW(0);
        if (found) return;
      }
      return;
    }
    int p = sup[i]; int c = fc(PU[p]);
    // pairs of this component not yet assigned need at least one band each
    int later = 0; for (size_t q = i + 1; q < sup.size(); q++) if (fc(PU[sup[q]]) == c) later++;
    for (int k = 1; k <= min(m[p], 4) && cused[c] + k + later <= cbound[c]; k++) { kp[i] = k; cused[c] += k; recK(i + 1, tot + k); cused[c] -= k; if (found) return; }
    kp[i] = 1;
  };
  recK(0, 0);
  return R;
}

static vector<Word> parse_words(string line) {
  for (char& c : line) if (c == '\t' || c == ',') c = ' ';
  stringstream ss(line); string a; vector<Word> ws; while (ss >> a) ws.push_back(cyc_reduce(s2w(a))); return ws;
}

static void selftest() {
  auto chk = [](const char* s, bool expect) {
    vector<Word> ws = parse_words(s); Result R = thick_test(ws);
    printf("%-40s -> %s %s %s\n", s, stage_name(R.stage), R.incomplete ? "INCOMPLETE" : "", R.desc.c_str());
    if (R.pos != expect) { printf("SELFTEST FAILED\n"); exit(1); }
  };
  chk("x y z", true);
  chk("xxYYY xxxYYYY z", true);       // genus-2 S^3 diagram plus a trivial handle
  chk("xxxYYYY xyxYXY z", false);     // AK(3) plus a trivial handle (AK(3) not thickenable, round 45)
  chk("xxxxyXy xyyyxYY z", false);    // C4 initial plus a trivial handle
  chk("xyxYY x z", true);
  printf("selftest OK\n");
}

int main(int argc, char** argv) {
  init_sp(); init_wh(); init_pairs();
  if (argc >= 2 && string(argv[1]) == "--selftest") { selftest(); return 0; }
  int nreps = 0;
  for (int i = 2; i + 1 < argc; i++) if (string(argv[i]) == "--reps") nreps = atoi(argv[i + 1]);
  for (int i = 2; i + 1 < argc; i++) if (string(argv[i]) == "--rotbudget") SKEL_ROT_BUDGET = atoll(argv[i + 1]);
  if (argc >= 4 && string(argv[1]) == "--stab-walk") {
    // --stab-walk "r1,r2" SLACK [--maxstates N] [--timelimit SEC] [--out FILE]
    // breadth-first search over rank-3 states from the once-stabilised state (r1, r2, z): every state is
    // Whitehead-minimised in F_3; edges are the cyclic products r_i <- cyc(rot(r_i) * rot(r_j)^{+-1}) (i != j) taken
    // at the minimised representative, kept if the new total length is <= |r1| + |r2| + 1 + SLACK.  Every state is
    // AC-equivalent (stably) to (r1, r2); every state's Aut(F_3)-orbit is tested (minimal representative).
    vector<Word> P = parse_words(argv[2]); int slack = atoi(argv[3]);
    size_t maxstates = 100000; double tlim = 600; string outf;
    for (int i = 4; i + 1 < argc; i++) { if (string(argv[i]) == "--maxstates") maxstates = atoll(argv[i + 1]); if (string(argv[i]) == "--timelimit") tlim = atof(argv[i + 1]); if (string(argv[i]) == "--out") outf = argv[i + 1]; }
    vector<Word> S0 = P.size() == 3 ? P : vector<Word>{P[0], P[1], Word{4}};
    int cap = total_len(S0) + slack;
    auto t0 = chrono::steady_clock::now();
    unordered_map<string, int> seen; vector<vector<Word>> Q; vector<int> parent; vector<string> how;
    vector<Word> m0 = wh_minimise(S0); seen[full_key(m0)] = 0; Q.push_back(m0); parent.push_back(-1); how.push_back("start");
    map<string, long long> verdicts; map<int, long long> bylen; long long ntested = 0, nprod = 0; bool timeout = false;
    FILE* fo = outf.empty() ? nullptr : fopen(outf.c_str(), "w");
    for (size_t q = 0; q < Q.size(); q++) {
      double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      if (el > tlim) { timeout = true; break; }
      vector<Word> R = Q[q];
      if (total_len(R) == 3) { verdicts["BASIS_REACHED"]++; if (fo) { fprintf(fo, "BASIS\t%s,%s,%s\tparent %d\n", w2s(R[0]).c_str(), w2s(R[1]).c_str(), w2s(R[2]).c_str(), parent[q]); fflush(fo); } }
      Result T = thick_test(R); ntested++;
      string kind = !T.connected ? "SEPARABLE" : (T.cut ? "CUTVERTEX" : "DISKBUSTING");
      string v = string(T.pos ? "THICKENABLE" : (T.incomplete ? "INCOMPLETE" : "NOT")) + "/" + kind;
      verdicts[v]++; bylen[total_len(R)]++;
      if (fo && (T.pos || T.incomplete)) { fprintf(fo, "%s\t%s,%s,%s\t%d\tparent %d\t%s\t%s\n", v.c_str(), w2s(R[0]).c_str(), w2s(R[1]).c_str(), w2s(R[2]).c_str(), total_len(R), parent[q], how[q].c_str(), T.desc.c_str()); fflush(fo); }
      if (Q.size() >= maxstates) continue;
      for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) for (int sg = 0; sg < 2; sg++) {
        const Word& A = R[i]; Word B = sg ? inverse(R[j]) : R[j]; int m = A.size(), n = B.size();
        int rest = 0; for (int k = 0; k < 3; k++) if (k != i) rest += R[k].size();
        for (int a = 0; a < m; a++) for (int b = 0; b < n; b++) {
          Word w; w.reserve(m + n); for (int k = 0; k < m; k++) w.push_back(A[(a + k) % m]); for (int k = 0; k < n; k++) w.push_back(B[(b + k) % n]);
          w = cyc_reduce(w); nprod++;
          if (w.empty() || (int)w.size() + rest > cap) continue;
          vector<Word> N = R; N[i] = w;
          vector<Word> Nm = wh_minimise(N);
          bool empty = false; for (auto& x : Nm) if (x.empty()) empty = true; if (empty) continue;
          string k = full_key(Nm);
          if (seen.count(k)) continue;
          seen[k] = Q.size(); Q.push_back(Nm); parent.push_back(q);
          how.push_back("r" + to_string(i) + "<-rot" + to_string(a) + "(r" + to_string(i) + ")*rot" + to_string(b) + "(r" + to_string(j) + ")^" + (sg ? "-1" : "+1"));
          if (Q.size() >= maxstates) break;
        }
      }
    }
    if (fo) fclose(fo);
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("stab-walk %s,%s slack %d cap %d: states %zu tested %lld products %lld timeout %d seconds %.1f\n  verdicts:", w2s(P[0]).c_str(), w2s(P[1]).c_str(), slack, cap, Q.size(), ntested, nprod, (int)timeout, el);
    for (auto& kv : verdicts) printf(" %s=%lld", kv.first.c_str(), kv.second);
    printf("\n  tested by minimal length:"); for (auto& kv : bylen) printf(" %d:%lld", kv.first, kv.second); printf("\n");
    return 0;
  }
  if (argc >= 6 && string(argv[1]) == "--forward") {
    // --forward N SEED MAXL MAXW : random genus-3 curve systems (random planar rotation systems of random loopless
    // multigraphs on the six holes, random weights 1..MAXW with d_g = d_G, random twists), traced; prints the
    // three-curve systems with exponent-sum determinant +-1 (candidates for Heegaard diagrams of S^3).
    long long N = atoll(argv[2]); mt19937_64 rng(atoll(argv[3])); int MAXL = atoi(argv[4]), MAXW = atoi(argv[5]);
    set<string> out; long long tries = 0;
    while ((long long)out.size() < N && tries < 400000000LL) {
      tries++;
      int E = 4 + rng() % 6; vector<int> ep;
      for (int e = 0; e < E; e++) { int a = rng() % 6, b = rng() % 5; if (b >= a) b++; ep.push_back(PIDX[a][b]); }
      array<vector<int>, 6> ends; for (int e = 0; e < E; e++) { ends[PU[ep[e]]].push_back(2 * e); ends[PV[ep[e]]].push_back(2 * e + 1); }
      bool miss = false; for (int v = 0; v < 6; v++) if (ends[v].empty()) miss = true; if (miss) continue;
      for (int v = 0; v < 6; v++) shuffle(ends[v].begin(), ends[v].end(), rng);
      vector<int> sigma(2 * E); for (int v = 0; v < 6; v++) for (size_t j = 0; j < ends[v].size(); j++) sigma[ends[v][j]] = ends[v][(j + 1) % ends[v].size()];
      int root[6]; for (int v = 0; v < 6; v++) root[v] = v; function<int(int)> fr = [&](int a) { while (root[a] != a) a = root[a]; return a; };
      for (int e = 0; e < E; e++) root[fr(PU[ep[e]])] = fr(PV[ep[e]]);
      set<int> cs; for (int v = 0; v < 6; v++) cs.insert(fr(v));
      vector<int> sf(2 * E, 0); int F = 0; for (int d0 = 0; d0 < 2 * E; d0++) if (!sf[d0]) { F++; int a = d0; do { sf[a] = 1; a = sigma[a ^ 1]; } while (a != d0); }
      if (2 * (int)cs.size() - 6 + E - F != 0) continue;
      vector<int> wt(E); int d[6] = {}; for (int e = 0; e < E; e++) { wt[e] = 1 + rng() % MAXW; d[PU[ep[e]]] += wt[e]; d[PV[ep[e]]] += wt[e]; }
      if (d[0] != d[1] || d[2] != d[3] || d[4] != d[5] || d[0] + d[2] + d[4] > MAXL) continue;
      int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
      vector<int> arcH(off[6]), arcP(off[6]); vector<array<int, 2>> start(E);
      for (int v = 0; v < 6; v++) { int pos = 0; for (int de : ends[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } }
      for (int e = 0; e < E; e++) { int u = PU[ep[e]], v = PV[ep[e]], w = wt[e]; for (int j = 0; j < w; j++) { int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
      int tw[3]; for (int g = 0; g < 3; g++) tw[g] = rng() % d[2 * g];
      vector<int> vis(off[6], 0); vector<Word> cyc;
      for (int h = 0; h < 6 && cyc.size() <= 6; h++) for (int p = 0; p < d[h] && cyc.size() <= 6; p++) { if (vis[off[h] + p]) continue; Word cw; int ch = h, cp = p;
        do { vis[off[ch] + cp] = 1; cw.push_back(ch); int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2; } while (!(ch == h && cp == p));
        cyc.push_back(cw); }
      if (cyc.size() != 6) continue;
      vector<Word> ws; vector<Word> keys; for (auto& c : cyc) { Word k = canon_cyc(c); bool dup = false; for (auto& z : keys) if (z == k) dup = true; if (!dup) { keys.push_back(k); ws.push_back(c); } }
      if (ws.size() != 3) continue;
      long long M[3][3] = {}; for (int i = 0; i < 3; i++) for (int l : ws[i]) M[i][l >> 1] += (l & 1) ? -1 : 1;
      long long det = M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
      if (llabs(det) != 1) continue;
      string ln = w2s(ws[0]) + "," + w2s(ws[1]) + "," + w2s(ws[2]);
      if (out.insert(ln).second) { printf("%s\n", ln.c_str()); fflush(stdout); }
    }
    fprintf(stderr, "forward: %zu systems, %lld tries\n", out.size(), tries);
    return 0;
  }
  if (argc >= 2 && string(argv[1]) == "--descend") {
    // stdin "w1,w2,w3": Whitehead-minimise; repeatedly replace r_j = cyc(rho v) (rho a rotation of r_k^{+-1}, k != j)
    // by cyc(v) and minimise again (depth-first with memo), until total length 3 (a basis) or no such step exists at
    // any of up to 64 minimal representatives.  Prints DESCENDS (with the number of steps) or STUCK and the stuck state.
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      vector<Word> ws = parse_words(line);
      unordered_set<string> dead; int steps = 0; string stuckat;
      function<bool(vector<Word>, int)> go = [&](vector<Word> P, int depth) -> bool {
        vector<Word> R = wh_minimise(P); if (total_len(R) == (int)R.size()) { steps = depth; return true; }
        string k = full_key(R); if (dead.count(k)) return false;
        vector<vector<Word>> reps; level_reps(R, reps, 64);
        for (auto& Rr : reps) for (int j = 0; j < (int)Rr.size(); j++) for (int kk = 0; kk < (int)Rr.size(); kk++) if (j != kk) {
          const Word& A = Rr[j]; int m = A.size(), n = Rr[kk].size(); if (n >= m) continue;
          for (int sg = 0; sg < 2; sg++) { Word Bt = sg ? inverse(Rr[kk]) : Rr[kk];
            for (int s0 = 0; s0 < m; s0++) for (int r = 0; r < n; r++) { bool ok = true; for (int q = 0; q < n && ok; q++) if (A[(s0 + q) % m] != Bt[(r + q) % n]) ok = false; if (!ok) continue;
              Word v; for (int q = n; q < m; q++) v.push_back(A[(s0 + q) % m]); v = cyc_reduce(v); if (v.empty()) continue;
              vector<Word> N = Rr; N[j] = v; if (go(N, depth + 1)) return true; } } }
        if (stuckat.empty()) { for (size_t i = 0; i < R.size(); i++) stuckat += (i ? "," : "") + w2s(R[i]); }
        dead.insert(k); return false;
      };
      bool ok = go(ws, 0);
      vector<Word> mn = wh_minimise(ws);
      printf("%s %s minlen %d %s\n", ok ? "DESCENDS" : "STUCK", line.c_str(), total_len(mn), ok ? ("steps " + to_string(steps)).c_str() : ("first_stuck " + stuckat).c_str());
      fflush(stdout);
    }
    return 0;
  }
  if (argc >= 2 && string(argv[1]) == "--tsv") {
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      vector<Word> ws = parse_words(line); Result R = thick_test(ws);
      printf("%s %s pairs %d conn %d cut %d%s %s\n", stage_name(R.stage), line.c_str(), R.npairs, (int)R.connected, (int)R.cut, R.incomplete ? " INCOMPLETE" : "", R.desc.c_str()); fflush(stdout); }
    return 0;
  }
  if (argc >= 2 && string(argv[1]) == "--orbit-stdin") {
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = parse_words(pr);
      bool bad = false; for (auto& w : ws) if (w.empty()) bad = true;
      if (bad) { printf("%s %s EMPTY_WORD\n", name.c_str(), pr.c_str()); continue; }
      vector<Word> mn = wh_minimise(ws);
      Result R = thick_test(mn);
      string verdict = R.pos ? "THICKENABLE" : (R.incomplete ? "INCOMPLETE" : "NOT_THICKENABLE");
      string kind = !R.connected ? "SEPARABLE" : (R.cut ? "CUTVERTEX" : "DISKBUSTING");
      int agree = 1, tested = 1;
      if (nreps > 0) { vector<vector<Word>> reps; level_reps(mn, reps, nreps + 1);
        for (size_t i = 1; i < reps.size(); i++) { Result Q = thick_test(reps[i]); tested++; if (Q.pos != R.pos) agree = 0; } }
      string mstr; for (size_t i = 0; i < mn.size(); i++) mstr += (i ? "," : "") + w2s(mn[i]);
      printf("%s %s minlen %d min %s %s %s stage %s pairs %d reps_tested %d agree %d %s\n", name.c_str(), verdict.c_str(), total_len(mn), mstr.c_str(), kind.c_str(),
             R.incomplete ? "INCOMPLETE" : "complete", stage_name(R.stage), R.npairs, tested, agree, R.desc.c_str());
      fflush(stdout);
    }
    return 0;
  }
  fprintf(stderr, "usage: see header\n"); return 1;
}
