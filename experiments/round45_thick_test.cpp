// round45_thick_test.cpp -- Round 45, track thick.  Written from scratch for this round.
//
// EXACT POLYNOMIAL TEST OF ORIENTABLE THICKENABILITY OF A TWO-GENERATOR PRESENTATION COMPLEX
// (equivalently: are the cyclic words r_1, ..., r_k read by disjoint simple closed curves on the boundary of the
// genus-2 handlebody, w.r.t. the standard meridian discs; Quintanilha 2017 Prop. 2.14 / report section 1, (iii)).
//
// Whitehead graph convention (as lineage W, experiments/thickening_rotations.cpp): vertices 0=x 1=X 2=y 3=Y; a
// corner "a b" of a cyclic word gives an edge from vertex inv(a) to vertex b.  Reading the letter b means: arrive
// at hole b along an arc, pass through the 1-handle of b, leave at hole inv(b).
//
// Method (report section 2).  Every admissible planar embedding of the Whitehead multigraph decomposes into BANDS of
// parallel arcs; collapsing bands gives a loopless plane multigraph with no empty digon (the SKELETON).  On four
// vertices a skeleton has at most one doubled pair (proved in the report).  An embedding is therefore described by
// (skeleton embedding up to mirror image, band weights, twists t_x in Z/d_x, t_y in Z/d_y): number the positions
// around each hole counter-clockwise, block by block; the arc at position s_u+j of a band of weight w ends at
// position s_v+w-1-j; the 1-handle of x identifies position p at hole x with position t_x-p (mod d_x) at hole X
// (orientation reversing).  Tracing the arcs and handles gives closed curves; the presentation is thickenable iff
// some description traces exactly the words {r_i, r_i^-1}.  A necessary 3-letter filter (the multiset of
// (previous, next) letters around each passage of a handle) prunes the twists.  Cost per pair:
// O(#skeletons * #splits * (d_x^2 + d_y^2 + #valid twists * L)).
//
// Positive results carry a witness: the labelled cyclic orders of the darts at x, X, y, Y in lineage W's dart
// numbering (dart 2*(offset+i) at vertex inv(w[i]), dart 2*(offset+i)+1 at vertex w[i+1]).  The witness is checked
// independently by lineage W's Python evaluator analyse_orders (experiments/round45_thick_witness_check.py).
//
// Modes:
//   --tsv                     read "w1<TAB>w2" (or "w1,w2") lines from stdin; fixed-basis test of the given words;
//                             print "STATUS stage w1 w2 [witness]"
//   --orbit-stdin             read "w1,w2" lines; test every Whitehead-minimal representative (mod signed
//                             permutations) of the Aut(F2)-orbit of the pair
//   --ckpt FILE OUTPREFIX [K] iterate over all orbits stored in a round25_c4_orbit checkpoint; test every minimal
//                             representative (mod signed permutations) of every orbit; write OUTPREFIX.summary.json,
//                             OUTPREFIX.positives.txt and OUTPREFIX.orbits.tsv; with K > 0 also every Aut-image of
//                             length <= Lmin + K (fixed-basis test; a check independent of Zieschang's theorem)
//   --selftest
// Build: g++ -O2 -std=c++17 -o r45thick round45_thick_test.cpp
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
typedef uint8_t u8;

static const char LC[4] = {'x', 'X', 'y', 'Y'};
static inline int INV(int l) { return l ^ 1; }
static int lnum(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; }
typedef vector<int> Word;
static string w2s(const Word& w) { string s; for (int l : w) s += LC[l]; return s; }
static Word s2w(const string& s) { Word w; for (char c : s) { int l = lnum(c); if (l < 0) { fprintf(stderr, "bad letter %c\n", c); exit(2); } w.push_back(l); } return w; }

// ------------------------------------------------------------------------------------------------ words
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
static Word least_rot(const Word& s) {   // least rotation (Booth-like two pointer)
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
// signed permutations of the letters: images of x and y (as letters); 8 of them
static int SP[8][4];
static void init_sp() {
  int k = 0;
  for (int sw = 0; sw < 2; sw++) for (int ex = 0; ex < 2; ex++) for (int ey = 0; ey < 2; ey++) {
    int ix = (sw ? 2 : 0) ^ ex, iy = (sw ? 0 : 2) ^ ey;
    SP[k][0] = ix; SP[k][1] = INV(ix); SP[k][2] = iy; SP[k][3] = INV(iy); k++;
  }
}
// full canonical form of a multiword: rotations, inversions, order of words, signed letter permutations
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
// the 8 non-inner Whitehead automorphisms of F2 (transvections): t in 0..7
//  0: y->y x  1: y->X y  2: y->y X  3: y->x y  4: x->x y  5: x->Y x  6: x->x Y  7: x->y x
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
// Whitehead minimisation (greedy; by Whitehead's peak reduction a pair is minimal iff no Whitehead automorphism
// reduces its length, and in rank 2 the type-2 Whitehead automorphisms are the 8 transvections and 4 inner ones)
static vector<Word> wh_minimise(vector<Word> ws) {
  for (;;) {
    int L = total_len(ws), best = -1, bl = L;
    for (int t = 0; t < 8; t++) { int l = 0; for (auto& w : ws) l += wh_apply(t, w).size(); if (l < bl) { bl = l; best = t; } }
    if (best < 0) return ws;
    for (auto& w : ws) w = wh_apply(best, w);
  }
}
// minimal level set modulo signed permutations (BFS over full keys with the 8 transvections)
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

// all Aut(F2)-images (mod signed permutations, rotations, inversions) of total length <= Lmin + K.  Complete by
// peak reduction: every representative of length <= Lmin+K is joined to the minimal level set by Whitehead moves
// through representatives of length <= its own length.
static bool ext_classes(const vector<Word>& minpair, int K, vector<vector<Word>>& out, int cap = 200000) {
  out.clear();
  int L = total_len(minpair);
  set<string> seen; seen.insert(full_key(minpair)); out.push_back(minpair);
  for (size_t q = 0; q < out.size(); q++) {
    for (int t = 0; t < 8; t++) {
      vector<Word> im; for (auto& w : out[q]) im.push_back(wh_apply(t, w));
      if (total_len(im) > L + K) continue;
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

// ------------------------------------------------------------------------------------------------ skeletons
static const int PU[6] = {0, 0, 0, 1, 1, 2}, PV[6] = {1, 2, 3, 2, 3, 3};
static int pair_index(int a, int b) { if (a > b) swap(a, b); for (int p = 0; p < 6; p++) if (PU[p] == a && PV[p] == b) return p; return -1; }
struct Skel {
  vector<int> epair;                     // pair index of each skeleton edge
  int dbl = -1, de1 = -1, de2 = -1;      // doubled pair and its two edges
  array<vector<int>, 4> rot;             // rotation at each vertex: list of edge-ends (2*e + end), end 0 at PU, 1 at PV
  string desc;
};
static map<int, vector<Skel>> skelcache;
static string rot_string(const array<vector<int>, 4>& rot, const vector<int>& relabel, bool mirror) {
  string s;
  for (int v = 0; v < 4; v++) {
    vector<int> r; for (int d : rot[v]) r.push_back(2 * relabel[d >> 1] + (d & 1));
    if (mirror) reverse(r.begin(), r.end());
    // least rotation of r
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
    // enumerate cyclic orders at each vertex (first element fixed)
    array<vector<vector<int>>, 4> orders;
    for (int v = 0; v < 4; v++) {
      vector<int> r = ends[v];
      if (r.size() <= 1) { orders[v].push_back(r); continue; }
      vector<int> tail(r.begin() + 1, r.end()); sort(tail.begin(), tail.end());
      do { vector<int> o; o.push_back(r[0]); for (int t : tail) o.push_back(t); orders[v].push_back(o); } while (next_permutation(tail.begin(), tail.end()));
    }
    // components / vertices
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
        if (face.size() == 2 && (face[0] >> 1) != (face[1] >> 1)) digon = true;   // empty digon: two distinct parallel edges
      }
      int twice = 2 * C - V + E - F;
      if (twice != 0 || digon) continue;
      // dedupe up to mirror image and interchange of the two doubled edges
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

// ------------------------------------------------------------------------------------------------ the test
struct Result {
  bool pos = false;
  int stage = 0;           // 0 no skeleton, 1 skeleton but no valid t_x, 2 t_x but no t_y, 3 twists pass filters but trace fails, 4 positive
  int support = 0;         // support mask
  bool cutvertex = false, connected = true;
  string witness;          // JSON orders (W numbering)
  string wdesc;            // skeleton/split/twist description
};
static bool whitehead_connected_cut(const vector<Word>& ws, bool& cut) {
  int adj[4][4] = {};
  bool present[4] = {};
  for (auto& w : ws) for (size_t i = 0; i < w.size(); i++) { int a = INV(w[i]), b = w[(i + 1) % w.size()]; adj[a][b] = adj[b][a] = 1; present[a] = present[b] = true; }
  auto conn = [&](int skip) {
    int st = -1; for (int v = 0; v < 4; v++) if (v != skip && present[v]) { st = v; break; }
    if (st < 0) return true;
    int vis[4] = {}; vector<int> q{st}; vis[st] = 1;
    while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 4; v++) if (v != skip && present[v] && adj[u][v] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
    for (int v = 0; v < 4; v++) if (v != skip && present[v] && !vis[v]) return false;
    return true;
  };
  bool c = conn(-1); cut = false;
  if (c) for (int v = 0; v < 4; v++) if (present[v] && !conn(v)) cut = true;
  return c;
}

static Result thick_test(const vector<Word>& ws, bool want_witness) {
  Result R;
  for (auto& w : ws) if (!is_cyc_reduced(w)) { fprintf(stderr, "word not cyclically reduced: %s\n", w2s(w).c_str()); exit(2); }
  R.connected = whitehead_connected_cut(ws, R.cutvertex);
  // corners
  int m[6] = {}; int d[4] = {};
  int L = 0;
  for (auto& w : ws) for (size_t i = 0; i < w.size(); i++) {
    int a = INV(w[i]), b = w[(i + 1) % w.size()];
    if (a == b) { fprintf(stderr, "loop\n"); exit(2); }
    m[pair_index(a, b)]++; d[a]++; d[b]++; L++;
  }
  int mask = 0; for (int p = 0; p < 6; p++) if (m[p]) mask |= 1 << p;
  R.support = mask;
  // target 3-letter counts around x (hole 0) and y (hole 2)
  int tgt[4][16] = {};
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) {
    int c = w[i], pr = w[(i + n - 1) % n], nx = w[(i + 1) % n];
    if (c == 0 || c == 2) tgt[c][pr * 4 + nx]++;
    else tgt[c ^ 1][INV(nx) * 4 + INV(pr)]++;
  } }
  // target canonical cyclic words (least rotations of r and r^-1)
  multiset<Word> target; size_t maxlen = 0; set<size_t> lens;
  for (auto& w : ws) { target.insert(least_rot(w)); target.insert(least_rot(inverse(w))); maxlen = max(maxlen, w.size()); lens.insert(w.size()); }
  const vector<Skel>& SK = skeletons(mask);
  if (!SK.empty()) R.stage = 1;
  int off[5] = {0, d[0], d[0] + d[1], d[0] + d[1] + d[2], 2 * L};
  vector<int> arcH(2 * L), arcP(2 * L);   // arc partner of dart (h,p) at index off[h]+p
  vector<int> visited(2 * L);
  int stamp = 0;
  vector<int> wt;
  for (size_t si = 0; si < SK.size(); si++) {
    const Skel& S = SK[si];
    int E = S.epair.size();
    int nsplit = 1;
    if (S.dbl >= 0) { if (m[S.dbl] < 2) continue; nsplit = m[S.dbl] - 1; }
    for (int sp = 0; sp < nsplit; sp++) {
      wt.assign(E, 0);
      for (int e = 0; e < E; e++) wt[e] = m[S.epair[e]];
      if (S.dbl >= 0) { wt[S.de1] = sp + 1; wt[S.de2] = m[S.dbl] - (sp + 1); }
      // block starts
      vector<array<int, 2>> start(E);
      for (int v = 0; v < 4; v++) { int pos = 0; for (int de : S.rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } if (pos != d[v]) { fprintf(stderr, "degree mismatch\n"); exit(3); } }
      for (int e = 0; e < E; e++) {
        int u = PU[S.epair[e]], v = PV[S.epair[e]], w = wt[e];
        for (int j = 0; j < w; j++) {
          int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j);
          arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv;
          arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu;
        }
      }
      // valid twists by the 3-letter filter
      vector<int> valid[2];
      for (int g = 0; g < 2; g++) {
        int h = 2 * g, dd = d[h];
        if (dd == 0) { valid[g].push_back(0); continue; }
        for (int t = 0; t < dd; t++) {
          int cnt[16] = {};
          for (int p = 0; p < dd; p++) {
            int prev = INV(arcH[off[h] + p]);
            int q = ((t - p) % dd + dd) % dd;
            int next = arcH[off[h + 1] + q];
            cnt[prev * 4 + next]++;
          }
          bool ok = true; for (int k = 0; k < 16; k++) if (cnt[k] != tgt[h][k]) { ok = false; break; }
          if (ok) valid[g].push_back(t);
        }
      }
      if (valid[0].empty()) continue;
      R.stage = max(R.stage, 2);
      if (valid[1].empty()) continue;
      R.stage = max(R.stage, 3);
      for (int tx : valid[0]) for (int ty : valid[1]) {
        int tw[2] = {tx, ty};
        auto succ = [&](int h, int p, int& h2, int& p2) {
          int g = h >> 1, dd = d[h];
          int q = ((tw[g] - p) % dd + dd) % dd;
          int h1 = h ^ 1;
          h2 = arcH[off[h1] + q]; p2 = arcP[off[h1] + q];
        };
        stamp++;
        multiset<Word> got; bool fail = false;
        for (int h = 0; h < 4 && !fail; h++) for (int p = 0; p < d[h] && !fail; p++) {
          if (visited[off[h] + p] == stamp) continue;
          Word cw; int ch = h, cp = p;
          do {
            visited[off[ch] + cp] = stamp; cw.push_back(ch);
            if (cw.size() > maxlen) { fail = true; break; }
            int h2, p2; succ(ch, cp, h2, p2); ch = h2; cp = p2;
          } while (!(ch == h && cp == p));
          if (fail) break;
          if (!lens.count(cw.size())) { fail = true; break; }
          got.insert(least_rot(cw));
        }
        if (fail || got != target) continue;
        // positive
        R.pos = true; R.stage = 4;
        char buf[256]; snprintf(buf, sizeof buf, "skel=%s split=%d tx=%d ty=%d", S.desc.c_str(), sp, tx, ty); R.wdesc = buf;
        if (want_witness) {
          // label darts with lineage W's numbering
          vector<vector<int>> orders(4);
          for (int h = 0; h < 4; h++) orders[h].assign(d[h], -1);
          vector<int> used(2 * L, 0);
          int offw = 0; bool okw = true;
          for (auto& w : ws) {
            int n = w.size(); bool found = false;
            for (int h = 0; h < 4 && !found; h++) for (int p = 0; p < d[h] && !found; p++) {
              if (used[off[h] + p]) continue;
              // trace cycle from (h,p) and compare with some rotation of w
              vector<pair<int, int>> cyc; Word cw; int ch = h, cp = p;
              do { cyc.push_back({ch, cp}); cw.push_back(ch); int h2, p2; succ(ch, cp, h2, p2); ch = h2; cp = p2; } while (!(ch == h && cp == p) && (int)cw.size() <= n);
              if ((int)cw.size() != n) continue;
              for (int s = 0; s < n && !found; s++) {
                bool eq = true; for (int j = 0; j < n; j++) if (cw[j] != w[(s + j) % n]) { eq = false; break; }
                if (!eq) continue;
                found = true;
                for (int j = 0; j < n; j++) {
                  int ci = (s + j - 1 + n) % n;           // corner from w[ci] to w[ci+1] arrives at cyc[j]
                  int hj = cyc[j].first, pj = cyc[j].second;
                  int hp = cyc[(j - 1 + n) % n].first, pp = cyc[(j - 1 + n) % n].second;
                  int g = hp >> 1, dd = d[hp];
                  int qx = ((tw[g] - pp) % dd + dd) % dd;   // exit position at hole inv(hp)
                  orders[hj][pj] = 2 * (offw + ci) + 1;
                  orders[hp ^ 1][qx] = 2 * (offw + ci);
                }
                for (auto& c : cyc) used[off[c.first] + c.second] = 1;
              }
            }
            if (!found) okw = false;
            offw += n;
          }
          string js = "[";
          for (int h = 0; h < 4; h++) { if (h) js += ","; js += "["; for (int p = 0; p < d[h]; p++) { if (p) js += ","; js += to_string(orders[h][p]); if (orders[h][p] < 0) okw = false; } js += "]"; }
          js += "]";
          R.witness = okw ? js : string("WITNESS_FAILED");
        }
        return R;
      }
    }
  }
  return R;
}

static vector<Word> parse_pair(string line) {
  for (char& c : line) if (c == '\t' || c == ',') c = ' ';
  stringstream ss(line); string a; vector<Word> ws;
  while (ss >> a) ws.push_back(s2w(a));
  return ws;
}
static const char* stage_name(int s) { static const char* N[5] = {"NO_SKELETON", "NO_TX", "NO_TY", "TRACE", "THICKENABLE"}; return N[s]; }
static string support_type(int mask) {
  int ne = __builtin_popcount(mask);
  int deg[4] = {};
  for (int p = 0; p < 6; p++) if (mask >> p & 1) { deg[PU[p]]++; deg[PV[p]]++; }
  vector<int> ds(deg, deg + 4); sort(ds.begin(), ds.end());
  char b[64]; snprintf(b, sizeof b, "E%d[%d%d%d%d]", ne, ds[0], ds[1], ds[2], ds[3]);
  string s = b;
  if (ne == 6) s += "K4"; else if (ne == 5) s += "diamond"; else if (ne == 4 && ds[0] == 2 && ds[3] == 2) s += "C4"; else if (ne == 4) s += "paw";
  return s;
}

// ------------------------------------------------------------------------------------------------ checkpoints
struct Key { u64 hi, lo; };
static void unpack2(const Key& k, Word& w1, Word& w2) {
  int n1 = (int)(k.hi >> 58), n2 = (int)((k.hi >> 52) & 63);
  w1.clear(); w2.clear();
  for (int i = 0; i < n1 + n2; i++) {
    int l = (i < 26) ? (int)((k.hi >> (50 - 2 * i)) & 3) : (int)((k.lo >> (62 - 2 * (i - 26))) & 3);
    if (i < n1) w1.push_back(l); else w2.push_back(l);
  }
}

struct OrbitOut {
  int nreps = 0, npos = 0, nmin = 0, nposmin = 0, nlong = 0, nposlong = 0, ncutlong = 0; int beststage = 0;
  bool overflow = false, disagree = false; string firstpos, firstwit, firstdesc; int support0 = 0; bool cut0 = false;
};
static int EXTK = 0;   // also test all Aut-images of length <= Lmin + EXTK (fixed-basis test on each)
static OrbitOut test_orbit(const vector<Word>& pair_min, bool want_witness) {
  OrbitOut O;
  vector<vector<Word>> reps;
  if (!level_classes(pair_min, reps)) { O.overflow = true; return O; }
  O.nmin = reps.size();
  int L = total_len(pair_min);
  if (EXTK > 0) {
    vector<vector<Word>> ext;
    if (!ext_classes(pair_min, EXTK, ext)) { O.overflow = true; return O; }
    set<string> mk; for (auto& r : reps) mk.insert(full_key(r));
    for (auto& r : ext) if (!mk.count(full_key(r))) reps.push_back(r);
  }
  O.nreps = reps.size();
  for (size_t i = 0; i < reps.size(); i++) {
    Result R = thick_test(reps[i], want_witness);
    bool ismin = total_len(reps[i]) == L;
    if (i == 0) { O.support0 = R.support; O.cut0 = R.cutvertex; }
    if (ismin) O.beststage = max(O.beststage, R.stage);
    else { O.nlong++; if (R.cutvertex) O.ncutlong++; }
    if (R.pos) {
      O.npos++; if (ismin) O.nposmin++; else O.nposlong++;
      if (O.firstpos.empty()) { O.firstpos = w2s(reps[i][0]) + "," + w2s(reps[i][1]); O.firstwit = R.witness; O.firstdesc = R.wdesc; }
    }
  }
  // consistency with Zieschang's theorem (disk-busting orbits): all minimal representatives agree, and a thickenable
  // longer representative forces thickenable minimal ones
  O.disagree = (O.nposmin > 0 && O.nposmin < O.nmin) || (O.nposlong > 0 && O.nposmin == 0);
  return O;
}

static void selftest() {
  init_sp();
  auto chk = [](const char* a, const char* b, bool expect) {
    Result R = thick_test({s2w(a), s2w(b)}, true);
    printf("%s,%s -> %s (%s) %s\n", a, b, stage_name(R.stage), R.wdesc.c_str(), R.witness.c_str());
    if (R.pos != expect) { printf("SELFTEST FAILED\n"); exit(1); }
  };
  chk("x", "y", true);
  chk("xxYYY", "xxxYYYY", true);     // lineage W's nonprimitive positive control
  chk("xxxYYYY", "xyxYXY", false);   // AK(3), not thickenable (W)
  chk("xxxxyXy", "xyyyxYY", false);  // C4 initial, not thickenable (R44)
  printf("selftest OK\n");
}

int main(int argc, char** argv) {
  init_sp();
  if (argc >= 2 && string(argv[1]) == "--selftest") { selftest(); return 0; }
  if (argc >= 2 && string(argv[1]) == "--tsv") {
    string line;
    while (getline(cin, line)) {
      if (line.empty() || line[0] == '#') continue;
      vector<Word> ws = parse_pair(line);
      Result R = thick_test(ws, true);
      printf("%s %d %s %s %s %s\n", R.pos ? "PLANAR_COMPATIBLE" : "NO_PLANAR_COMPATIBLE", R.stage, w2s(ws[0]).c_str(), ws.size() > 1 ? w2s(ws[1]).c_str() : "-",
             R.pos ? R.witness.c_str() : stage_name(R.stage), R.wdesc.c_str());
    }
    return 0;
  }
  if (argc >= 2 && string(argv[1]) == "--orbit-stdin") {
    string line;
    while (getline(cin, line)) {
      if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line;
      if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = parse_pair(pr);
      for (auto& w : ws) w = cyc_reduce(w);
      vector<Word> mn = wh_minimise(ws);
      OrbitOut O = test_orbit(mn, true);
      printf("%s %s minlen %d reps %d positive %d beststage %s support %s cut %d disagree %d%s%s %s\n", name.c_str(), pr.c_str(), total_len(mn), O.nreps, O.npos,
             stage_name(O.beststage), support_type(O.support0).c_str(), (int)O.cut0, (int)O.disagree, O.overflow ? " OVERFLOW" : "",
             O.npos ? (" rep " + O.firstpos + " " + O.firstdesc).c_str() : "", O.npos ? O.firstwit.c_str() : "");
      fflush(stdout);
    }
    return 0;
  }
  if (argc >= 4 && string(argv[1]) == "--ckpt") {
    string ck = argv[2], pre = argv[3];
    if (argc >= 5) EXTK = atoi(argv[4]);
    FILE* f = fopen(ck.c_str(), "rb"); if (!f) { perror("ckpt"); return 1; }
    u64 n; if (fread(&n, 8, 1, f) != 1) return 1;
    // stats struct of round25_c4_orbit: 10 u64 + 1 double
    unsigned char st[88]; if (fread(st, 88, 1, f) != 1) return 1;
    vector<Key> keys(n); if (fread(keys.data(), sizeof(Key), n, f) != n) return 1;
    vector<int> fr(4 * n); if (fread(fr.data(), 4, 4 * n, f) != 4 * n) return 1;
    vector<uint32_t> par(n), edge(n); if (fread(par.data(), 4, n, f) != n || fread(edge.data(), 4, n, f) != n) return 1;
    vector<uint8_t> len(n), flag(n); if (fread(len.data(), 1, n, f) != n || fread(flag.data(), 1, n, f) != n) return 1;
    fclose(f);
    FILE* fo = fopen((pre + ".orbits.tsv").c_str(), "w");
    FILE* fp = fopen((pre + ".positives.txt").c_str(), "w");
    fprintf(fo, "# id\tkey\tlen\texpanded\treps\tpositive\tbeststage\tsupport\tcut\n");
    map<string, u64> bystage, bysupport, bylen, poslen; u64 nrep = 0, npos = 0, nover = 0, ndis = 0, ncut = 0, nconn = 0;
    map<int, u64> repdist; u64 nlong = 0, nposlong = 0, ncutlong = 0, nonlylong = 0;
    auto t0 = chrono::steady_clock::now();
    for (u64 i = 0; i < n; i++) {
      Word a, b; unpack2(keys[i], a, b);
      if ((int)(a.size() + b.size()) != (int)len[i]) { fprintf(stderr, "length mismatch at %llu\n", (unsigned long long)i); return 3; }
      vector<Word> ws{a, b};
      // sanity: keys are Whitehead-minimal
      vector<Word> mn = wh_minimise(ws);
      if (total_len(mn) != total_len(ws)) { fprintf(stderr, "key not minimal at %llu\n", (unsigned long long)i); return 3; }
      OrbitOut O = test_orbit(ws, true);
      if (O.overflow) { nover++; fprintf(fo, "%llu\t%s,%s\t%d\t%d\tOVERFLOW\n", (unsigned long long)i, w2s(a).c_str(), w2s(b).c_str(), (int)len[i], (int)(flag[i] & 1)); continue; }
      nrep += O.nreps; repdist[min(O.nmin, 20)]++; nlong += O.nlong; nposlong += O.nposlong; ncutlong += O.ncutlong;
      if (O.nposlong > 0 && O.nposmin == 0) nonlylong++;
      if (O.npos) { npos++; poslen[to_string(len[i])]++; fprintf(fp, "%llu %s,%s len %d reps %d positive %d rep %s %s witness %s\n", (unsigned long long)i, w2s(a).c_str(), w2s(b).c_str(), (int)len[i], O.nreps, O.npos, O.firstpos.c_str(), O.firstdesc.c_str(), O.firstwit.c_str()); }
      if (O.disagree) ndis++;
      if (O.cut0) ncut++;
      bystage[stage_name(O.beststage)]++; bysupport[support_type(O.support0)]++; bylen[to_string(len[i])]++;
      fprintf(fo, "%llu\t%s,%s\t%d\t%d\t%d\t%d\t%s\t%s\t%d\n", (unsigned long long)i, w2s(a).c_str(), w2s(b).c_str(), (int)len[i], (int)(flag[i] & 1), O.nreps, O.npos,
              stage_name(O.beststage), support_type(O.support0).c_str(), (int)O.cut0);
      if ((i + 1) % 50000 == 0) { double s = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); fprintf(stderr, "%llu/%llu orbits, %.1fs, positives %llu\n", (unsigned long long)(i + 1), (unsigned long long)n, s, (unsigned long long)npos); }
    }
    fclose(fo); fclose(fp);
    double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    FILE* fs = fopen((pre + ".summary.json").c_str(), "w");
    auto dump = [&](const char* name, map<string, u64>& M) { fprintf(fs, "  \"%s\": {", name); bool first = true; for (auto& kv : M) { fprintf(fs, "%s\"%s\": %llu", first ? "" : ", ", kv.first.c_str(), (unsigned long long)kv.second); first = false; } fprintf(fs, "},\n"); };
    fprintf(fs, "{\n  \"checkpoint\": \"%s\",\n  \"orbits\": %llu,\n  \"representatives_tested\": %llu,\n  \"positive_orbits\": %llu,\n  \"level_overflow\": %llu,\n  \"zieschang_disagreements\": %llu,\n  \"orbits_with_cut_vertex\": %llu,\n",
            ck.c_str(), (unsigned long long)n, (unsigned long long)nrep, (unsigned long long)npos, (unsigned long long)nover, (unsigned long long)ndis, (unsigned long long)ncut);
    dump("best_stage", bystage); dump("support_type", bysupport); dump("orbits_by_length", bylen); dump("positive_orbits_by_length", poslen);
    fprintf(fs, "  \"reps_per_orbit_hist\": {"); bool first = true; for (auto& kv : repdist) { fprintf(fs, "%s\"%d\": %llu", first ? "" : ", ", kv.first, (unsigned long long)kv.second); first = false; } fprintf(fs, "},\n");
    fprintf(fs, "  \"ext_K\": %d,\n  \"longer_reps_tested\": %llu,\n  \"longer_reps_positive\": %llu,\n  \"longer_reps_with_cut_vertex\": %llu,\n  \"orbits_positive_only_via_longer_reps\": %llu,\n",
            EXTK, (unsigned long long)nlong, (unsigned long long)nposlong, (unsigned long long)ncutlong, (unsigned long long)nonlylong);
    fprintf(fs, "  \"seconds\": %.1f\n}\n", secs);
    fclose(fs);
    printf("%s: ext %d orbits %llu reps %llu positive %llu overflow %llu disagree %llu cut %llu longer %llu longer_pos %llu longer_cut %llu seconds %.1f\n", ck.c_str(), EXTK, (unsigned long long)n, (unsigned long long)nrep, (unsigned long long)npos,
           (unsigned long long)nover, (unsigned long long)ndis, (unsigned long long)ncut, (unsigned long long)nlong, (unsigned long long)nposlong, (unsigned long long)ncutlong, secs);
    (void)nconn;
    return 0;
  }
  fprintf(stderr, "usage: see header\n");
  return 1;
}
