// round57_thick_dm.cpp -- Round 57, track thick.  A copy of experiments/round52_thick_dm.cpp (Round 52, track thick;
// unchanged except as listed here).  --dmenum no longer visits every weight vector of a skeleton: the new helper
// balanced_weights() lists exactly the weight vectors that the Round 52 recursion keeps at its degree test
// (LMIN <= sum <= LMAX and d_x = d_X, d_y = d_Y, d_z = d_Z), by enumerating the weights off a column basis of the
// four linear conditions and solving for the rest; the list is sorted into the recursion's lexicographic order, and
// each vector then goes through the unchanged leaf code (degree test, Whitehead minimality, all twists, trace, det,
// dual class, output).  So the output files should be byte-identical to dm52's (checked: m = 23 with both changes,
// m = 25 with the first change; research/round-57-thick.md section 4); DM57_ORIGINAL=1 runs the original recursion.
// Second change: a fast path in front of the trace loop.  For each twist triple it first follows the permutation of the
// 2L hole points without building words, recording the cycle of each point and the exponent vector of each cycle.  A
// trace is rejected at once if the permutation does not have exactly 6 cycles (the original loop rejects exactly these:
// 3 closed curves, each traversed in both directions), or if it has 6 cycles whose three curves have pairwise
// non-proportional exponent vectors and determinant other than +-1 (the original loop counts these as three_curve and
// rejects them at det3).  Every other trace goes through the original code unchanged, and all counters are kept.
// Build: g++ -O2 -std=c++17 -o dm57 round57_thick_dm.cpp
//
// round52_thick_dm.cpp -- Round 52, track thick.  A copy of experiments/round51_thick_dm.cpp (Round 51, track thick;
// unchanged except as listed here): --dmenum takes two optional arguments "--from S" (start at the S-th 2-connected
// skeleton of the fixed enumeration order) and "--timelimit SEC" (stop at the first skeleton boundary after SEC
// seconds); the segment's OUT.dmsum.txt then ends with "NEXT S" (resume with --from S and a new OUT prefix) or
// "COMPLETE".  New mode "--dmmerge OUT IN1.dm.tsv IN2.dm.tsv ...": the union of segment outputs, deduplicated by
// (full key of R, full key of the dual), with the orbit file OUT.dmorb.tsv computed as in --dmenum (the column
// DM_diagrams_found then counts distinct (reading, dual) pairs, not traces).  research/round-52-thick.md section 2.
// Build: g++ -O2 -std=c++17 -o dm52 round52_thick_dm.cpp
//
// round51_thick_dm.cpp -- Round 51, track thick.  A copy of experiments/round50_thick_merid.cpp (Round 50, track thick;
// unchanged) with one new mode, --dmenum LMIN LMAX OUT (the doubly minimal diagrams of the skeleton enumeration, without
// orbit bookkeeping; research/round-51-thick.md section 2), two helper functions dual_of_trace() and dual_class(), and
// the orbit key added to the output line of --dtest ("okey KEY").  Build: g++ -O2 -std=c++17 -o dm round51_thick_dm.cpp
//
// round50_thick_merid.cpp -- Round 50, track thick.  A copy of experiments/round48_thick_g3w.cpp (Rounds 47-48, track
// thick; unchanged) with three new modes written for Round 50: --dtest (Lemma D / D3 test at every diagram of every
// Whitehead-minimal representative, research/round-49-thick.md section 3), --merid (meridian slides: breadth-first
// search over the third relator with r1, r2 fixed, every new orbit tested for geometricity) and --stest (exact
// thickenability test of the walk states not covered by the S^3-table lookup).  See the mode comments in main().  Build: g++ -O2 -std=c++17 -o merid round50_thick_merid.cpp
//
// round48_thick_g3w.cpp -- Round 48, track thick.  A copy of experiments/round47_thick_g3x.cpp (Round 47, track thick)
// extended in Round 48: analyze_embedding() reads every HOT wave and its Lemma-W type off the beta-cut sphere of each
// enumerated embedding (modes --enum, --wavewit, --wavechk, --classify); everything else is unchanged from round47_thick_g3x.cpp.
//
// (original header of round47_thick_g3x.cpp follows)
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
// ================================================================================================ round 48: waves read from the embedding
// analyze_embedding (Round 48, new): an embedding is given by the hole degrees d[] (positions counter-clockwise on each
// hole of the alpha-cut sphere S), the arcs arcH/arcP of S and the twists tw.  The curves are traced; every crossing
// point of beta with alpha_g (position p on hole 2g) gets its curve j, its index i along c_j and its direction (+1 =
// from the 2g side to the 2g+1 side).  The beta-cut sphere S' is built explicitly: its holes are the two sides (j, s)
// of the beta curves, its edges are the alpha-segments (g, p -> p+1), and the rotation at the hole (j, s) is the order
// of the crossings along c_j (increasing index for s = 1, decreasing for s = 0: the two copies of c_j bound S' from
// opposite sides).  The side of an alpha-segment at a crossing is uniform: the segment towards p+1 lies on side 1 iff the
// curve crosses from the 2g side to the 2g+1 side (the 2g side lies on one fixed side of every oriented alpha_g, since
// positions run counter-clockwise on every hole).  Faces of S' = domains (checked by Euler's formula).  A HOT wave is a
// face with two distinct corners at one hole J = (j, s) (two beta-edges of c_j, the domain on the same side).  For each
// such pair of corners the type (n', n'') of Lemma W (research/round-47-thick.md section 4.3) is read off the rotation at
// J: the corners split the alpha-arc ends at J into blocks A1 | A2; every component of (S'-graph minus J) hangs off one
// block; n' = number of holes on the side of the other copy Jbar of c_j, n'' = 5 - n'.  Type bits: 1 = (4,1)
// (pi-reduction), 2 = (2,3), 4 = (3,2), 8 = anomaly (any other split, a component hanging off both blocks, a loop with
// ends in both blocks: impossible in a correct embedding).  With WAVE_SAMPLES the new relator u (the word along the arc
// a' of c_j on the Jbar side) is returned per type: by Lemma W, (cyc u, r_k, r_l) is again a diagram, strictly shorter.
struct WaveInfo { bool ok = true; bool wave = false; int mask = 0; int anomaly = 0; int faces = 0; int ncurves = 0; string why; string sample[4]; };
static bool WAVE_SAMPLES = false;
static WaveInfo analyze_embedding(const int d[6], const int off[7], const vector<int>& arcH, const vector<int>& arcP, const int tw[3]) {
  WaveInfo W;
  int L = d[0] + d[2] + d[4];
  int cbase[4]; cbase[0] = 0; for (int g = 0; g < 3; g++) cbase[g + 1] = cbase[g] + d[2 * g];
  vector<int> cj(L, -1), ci(L, -1), cdir(L, 0), clen; vector<Word> cword;
  vector<char> vis(off[6], 0);
  for (int h = 0; h < 6; h++) for (int p = 0; p < d[h]; p++) {
    if (vis[off[h] + p]) continue;
    vector<int> cs, ds; Word w; int ch = h, cp = p; int guard = 0;
    do { vis[off[ch] + cp] = 1; int g = ch >> 1, dd = d[ch];
         int q = ((tw[g] - cp) % dd + dd) % dd;
         int c, dir; if (!(ch & 1)) { c = cbase[g] + cp; dir = 1; } else { c = cbase[g] + q; dir = -1; }
         cs.push_back(c); ds.push_back(dir); w.push_back(ch);
         int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
         if (++guard > 4 * L + 8) { W.ok = false; W.why = "trace"; return W; }
    } while (!(ch == h && cp == p));
    if (cj[cs[0]] >= 0) continue;                                 // the reverse traversal of a traced curve
    int j = clen.size();
    for (size_t i = 0; i < cs.size(); i++) { if (cj[cs[i]] >= 0) { W.ok = false; W.why = "crossing"; return W; } cj[cs[i]] = j; ci[cs[i]] = i; cdir[cs[i]] = ds[i]; }
    clen.push_back(cs.size()); cword.push_back(w);
  }
  W.ncurves = clen.size();
  if (W.ncurves != 3) { W.ok = false; W.why = "curves"; return W; }
  for (int c = 0; c < L; c++) if (cj[c] < 0) { W.ok = false; W.why = "uncovered"; return W; }
  // darts of S': arc a = crossing c -> crossing next(c) along alpha_g; dart 2a at c, dart 2a+1 at next(c)
  int D = 2 * L; vector<int> dv(D), dpos(D); vector<vector<int>> at(6);
  for (int j = 0; j < 3; j++) { at[2 * j].assign(clen[j], -1); at[2 * j + 1].assign(clen[j], -1); }
  for (int g = 0; g < 3; g++) { int dd = d[2 * g];
    for (int p = 0; p < dd; p++) { int a = cbase[g] + p; int c0 = a, c1 = cbase[g] + (p + 1) % dd;
      int s0 = cdir[c0] == 1 ? 1 : 0, s1 = cdir[c1] == 1 ? 0 : 1;
      int ends[2][2] = {{c0, s0}, {c1, s1}};
      for (int e = 0; e < 2; e++) { int c = ends[e][0], s = ends[e][1]; int j = cj[c], n = clen[j], i = ci[c];
        int v = 2 * j + s, pos = s == 1 ? i : n - 1 - i; int dart = 2 * a + e;
        if (at[v][pos] >= 0) { W.ok = false; W.why = "rotation"; return W; }
        at[v][pos] = dart; dv[dart] = v; dpos[dart] = pos; } } }
  auto sigma = [&](int e) { int v = dv[e]; int n = at[v].size(); return at[v][(dpos[e] + 1) % n]; };
  // faces
  vector<char> fseen(D, 0); vector<vector<pair<int, int>>> faces;   // corners (vertex, position of first dart)
  for (int e0 = 0; e0 < D; e0++) if (!fseen[e0]) { vector<pair<int, int>> cr; int e = e0; int guard = 0;
    do { fseen[e] = 1; int f = e ^ 1; cr.push_back({dv[f], dpos[f]}); e = sigma(f); if (++guard > D + 2) { W.ok = false; W.why = "face"; return W; } } while (e != e0);
    faces.push_back(cr); }
  W.faces = faces.size();
  if (6 - L + W.faces != 2) { W.ok = false; W.why = "euler"; return W; }
  // components of the S'-graph minus each vertex
  int comp[6][6];
  for (int v = 0; v < 6; v++) { int par[6]; for (int u = 0; u < 6; u++) par[u] = u;
    function<int(int)> fd = [&](int a) { while (par[a] != a) a = par[a]; return a; };
    for (int a = 0; a < L; a++) { int u1 = dv[2 * a], u2 = dv[2 * a + 1]; if (u1 == v || u2 == v) continue; par[fd(u1)] = fd(u2); }
    for (int u = 0; u < 6; u++) comp[v][u] = fd(u); }
  for (auto& cr : faces) {
    int nc = cr.size();
    for (int x = 0; x < nc; x++) for (int y = x + 1; y < nc; y++) {
      if (cr[x].first != cr[y].first) continue;
      int v = cr[x].first; int k1 = min(cr[x].second, cr[y].second), k2 = max(cr[x].second, cr[y].second);
      if (k1 == k2) { W.anomaly++; W.mask |= 8; continue; }
      W.wave = true;
      int n = at[v].size(); int att1 = 0, att2 = 0; bool bad = false;
      for (int k = 0; k < n; k++) { bool inA1 = (k > k1 && k <= k2); int e = at[v][k]; int o = e ^ 1; int w = dv[o];
        if (w == v) { int k3 = dpos[o]; bool inA1b = (k3 > k1 && k3 <= k2); if (inA1 != inA1b) bad = true; continue; }
        (inA1 ? att1 : att2) |= 1 << comp[v][w]; }
      if (att1 & att2) bad = true;
      int X1 = 0, X2 = 0; for (int u = 0; u < 6; u++) if (u != v) { int r = 1 << comp[v][u]; if (att1 & r) X1 |= 1 << u; else if (att2 & r) X2 |= 1 << u; else bad = true; }
      int vb = v ^ 1; int side1 = (X1 >> vb) & 1; int np = __builtin_popcount(side1 ? X1 : X2), npp = 5 - np;
      int bit = 8; if (!bad) { if (np == 4 && npp == 1) bit = 1; else if (np == 2 && npp == 3) bit = 2; else if (np == 3 && npp == 2) bit = 4; }
      if (bit == 8) W.anomaly++;
      if (WAVE_SAMPLES && bit != 8) { int ti = bit == 1 ? 0 : (bit == 2 ? 1 : 2);
        if (W.sample[ti].empty()) {   // the word along the arc of c_j whose crossings carry the darts of the Jbar-side block
          int j = v >> 1, s = v & 1; vector<char> inB(n, 0);
          for (int k = 0; k < n; k++) { bool inA1 = (k > k1 && k <= k2); int i = s == 1 ? k : n - 1 - k; inB[i] = (inA1 == (bool)side1); }
          int i0 = -1; for (int i = 0; i < n; i++) if (inB[i] && !inB[(i + n - 1) % n]) { i0 = i; break; }
          Word u; if (i0 >= 0) for (int t = 0; t < n && inB[(i0 + t) % n]; t++) u.push_back(cword[j][(i0 + t) % n]);
          vector<Word> nw = cword; nw[j] = cyc_reduce(u); W.sample[ti] = tstr(cword) + ">" + tstr(nw); } }
      W.mask |= bit;
    }
  }
  return W;
}
// ROUND 51 (track thick): the dual reading of a traced arc system, computed from the trace itself (as in
// analyze_embedding: crossing c = cbase[g] + p is the p-th point of alpha_g counted at the x-side hole 2g; the curve
// through it and the direction in which it crosses).  dual[g] = alpha_g read in the beta discs (letter 2j / 2j+1 = beta_j
// crossed positively / negatively; the beta curves are numbered in order of discovery, which is irrelevant for
// Whitehead minimality).  Returns false unless the system consists of exactly three closed curves covering every point.
static bool dual_of_trace(const int d[6], const int off[7], const vector<int>& arcH, const vector<int>& arcP, const int tw[3], vector<Word>& dual) {
  int L = d[0] + d[2] + d[4];
  int cbase[4]; cbase[0] = 0; for (int g = 0; g < 3; g++) cbase[g + 1] = cbase[g] + d[2 * g];
  static vector<int> cj, cdir; static vector<char> vis; static vector<pair<int, int>> cs;
  cj.assign(L, -1); cdir.assign(L, 0); vis.assign(off[6], 0);
  int ncur = 0;
  for (int h = 0; h < 6; h++) for (int p = 0; p < d[h]; p++) {
    if (vis[off[h] + p]) continue;
    cs.clear(); int ch = h, cp = p, guard = 0;
    do { vis[off[ch] + cp] = 1; int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd;
         int c, dir; if (!(ch & 1)) { c = cbase[g] + cp; dir = 1; } else { c = cbase[g] + q; dir = -1; }
         cs.push_back({c, dir}); int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
         if (++guard > 4 * L + 8) return false; } while (!(ch == h && cp == p));
    if (cj[cs[0].first] >= 0) continue;                      // the reverse traversal of a traced curve
    if (ncur >= 3) return false;
    for (auto& pr : cs) { if (cj[pr.first] >= 0) return false; cj[pr.first] = ncur; cdir[pr.first] = pr.second; }
    ncur++;
  }
  if (ncur != 3) return false;
  for (int c = 0; c < L; c++) if (cj[c] < 0) return false;
  dual.assign(3, Word());
  for (int g = 0; g < 3; g++) for (int p = 0; p < d[2 * g]; p++) { int c = cbase[g] + p; dual[g].push_back(2 * cj[c] + (cdir[c] == 1 ? 0 : 1)); }
  return true;
}
// classification of a dual reading as in --dtest (Round 50): 0 = doubly minimal (no loop, connected dual graph without
// cut vertex, no Whitehead automorphism with delta < 0); 1 = loop (cancelling corner: an alpha-arc of the beta-cut
// sphere with both ends on one hole, a beta-wave); 2 = cut vertex of the dual graph (a beta-wave); 3 = dual graph not
// connected; 4 = some delta < 0 (a reducing dual cut; by Lemma B also a reducing bond: a Lemma D curve).
static int dual_class(const vector<Word>& du, int* bestd = nullptr) {
  int m[15], d[6]; for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
  for (auto& w : du) { int n = w.size(); for (int i = 0; i < n; i++) { int a2 = INV(w[i]), b2 = w[(i + 1) % n]; if (a2 == b2) return 1; m[PIDX[a2][b2]]++; d[a2]++; d[b2]++; } }
  bool conn, cut; connectivity(m, d, conn, cut);
  if (!conn) return 3; if (cut) return 2;
  int best = 0; for (size_t i = 0; i < WHS.size(); i++) { int dl = wh_delta(m, d, i); if (dl < best) best = dl; }
  if (bestd) *bestd = best;
  return best < 0 ? 4 : 0;
}
// witness string in the format of thick_test (pairs=..., rot=..., t=...) for an enumerated plane map M with weights wt
// (darts relabelled so that dart 2e lies at the smaller hole of its pair; rotation lists start at the smallest
// original dart, so that the positions agree with the enumeration)
static string map_witness(const PMap& M, const vector<int>& wt, const int tw[3]) {
  int E = M.E, D = 2 * E; vector<int> relab(D);
  string ps = "pairs=";
  for (int k = 0; k < E; k++) { int u = M.ev[2 * k], v = M.ev[2 * k + 1]; int p = PIDX[u][v];
    if (u < v) { relab[2 * k] = 2 * k; relab[2 * k + 1] = 2 * k + 1; } else { relab[2 * k] = 2 * k + 1; relab[2 * k + 1] = 2 * k; }
    ps += (k ? "." : "") + to_string(p) + ":" + to_string(wt[k]); }
  string rs = " rot=";
  for (int v = 0; v < 6; v++) { int d0 = -1; for (int dd = 0; dd < D; dd++) if (M.ev[dd] == v) { d0 = dd; break; }
    rs += (v ? "|" : ""); if (d0 < 0) continue; int a = d0; bool first = true; do { rs += (first ? "" : ",") + to_string(relab[a]); first = false; a = M.sg[a]; } while (a != d0); }
  return ps + rs + " t=" + to_string(tw[0]) + "," + to_string(tw[1]) + "," + to_string(tw[2]);
}
struct MWWave { long long nemb = 0, nfree = 0, nbad = 0, anom = 0; int mask = 0; string freewit, wavewit[4], wsample[4]; };
static unordered_map<string, MWWave> MWW; static map<string, long long> BADWHY;

struct OrbRec { int minlen = 0; string rep; int members = 0; string diag; vector<int> idx; };
static int UF_find(vector<int>& p, int a) { while (p[a] != a) { p[a] = p[p[a]]; a = p[a]; } return a; }


// ROUND 57 (track thick): balanced weight vectors of a skeleton without visiting every weight vector.  A weight vector
// w (w_k >= 1) is kept by --dmenum's recursion iff LMIN <= sum w <= LMAX and d_x = d_X, d_y = d_Y, d_z = d_Z.  These
// are the linear conditions A w = (0, 0, 0, s): rows 0-2 are the imbalances (an edge {a, b} contributes
// sgn(a) e_{a/2} + sgn(b) e_{b/2}, sgn = +1 on x, y, z and -1 on X, Y, Z), row 3 the sum.  With r = rank A and r
// independent columns B (chosen from the last columns) and rows R, the weights off B are enumerated (each >= 1, sum
// <= LMAX - r) and w_B is solved from the rows R (integer adjugate); every row is then re-checked.  The result is
// sorted lexicographically, which is the order in which the recursion visits these vectors.
static bool FAST_OFF = false;
static vector<vector<int>> balanced_weights(const PMap& M, int E, int LMIN, int LMAX) {
  vector<array<long long, 4>> col(E);
  for (int k = 0; k < E; k++) { array<long long, 4> c = {0, 0, 0, 1}; for (int s = 0; s < 2; s++) { int h = M.ev[2 * k + s]; c[h >> 1] += (h & 1) ? -1 : 1; } col[k] = c; }
  // greedy column basis from the last column backwards (exact rational elimination with long double is enough here:
  // entries are in {-2..2}; use integer fraction-free elimination instead to be exact)
  vector<int> B; vector<array<long long, 4>> red;   // reduced basis vectors with pivot rows
  vector<int> piv;
  for (int k = E - 1; k >= 0 && (int)B.size() < 4; k--) {
    array<long long, 4> v = col[k];
    for (size_t i = 0; i < red.size(); i++) { int p = piv[i]; if (v[p] == 0) continue; long long a = red[i][p], b = v[p]; for (int t = 0; t < 4; t++) v[t] = v[t] * a - red[i][t] * b; }
    int p = -1; for (int t = 0; t < 4; t++) if (v[t] != 0) { p = t; break; }
    if (p < 0) continue;
    B.push_back(k); red.push_back(v); piv.push_back(p);
  }
  int r = B.size();
  vector<int> R = piv;   // rows: the pivot rows are independent for the chosen columns
  sort(R.begin(), R.end());
  // r x r matrix S = A[R][B]; its determinant and adjugate (r <= 4)
  vector<vector<long long>> S(r, vector<long long>(r));
  for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) S[i][j] = col[B[j]][R[i]];
  function<long long(const vector<vector<long long>>&)> detf = [&](const vector<vector<long long>>& X) -> long long {
    int n = X.size(); if (n == 0) return 1; if (n == 1) return X[0][0];
    long long s = 0; for (int j = 0; j < n; j++) { vector<vector<long long>> Y; for (int i = 1; i < n; i++) { vector<long long> row; for (int t = 0; t < n; t++) if (t != j) row.push_back(X[i][t]); Y.push_back(row); } s += ((j & 1) ? -1 : 1) * X[0][j] * detf(Y); }
    return s; };
  long long det = detf(S);
  if (det == 0) { fprintf(stderr, "balanced_weights: singular basis\n"); exit(3); }
  vector<vector<long long>> adj(r, vector<long long>(r));   // adj[j][i] = (-1)^{i+j} minor(i, j)
  for (int i = 0; i < r; i++) for (int j = 0; j < r; j++) { vector<vector<long long>> Y; for (int a = 0; a < r; a++) if (a != i) { vector<long long> row; for (int b = 0; b < r; b++) if (b != j) row.push_back(S[a][b]); Y.push_back(row); } adj[j][i] = (((i + j) & 1) ? -1 : 1) * detf(Y); }
  vector<int> isB(E, 0); for (int k : B) isB[k] = 1;
  vector<int> N; for (int k = 0; k < E; k++) if (!isB[k]) N.push_back(k);
  vector<vector<int>> out; vector<int> w(E, 1);
  array<long long, 4> partial = {0, 0, 0, 0};
  function<void(size_t, int)> rec = [&](size_t i, int used) {
    if (i == N.size()) {
      for (int s = max(LMIN, used + r); s <= LMAX; s++) {
        long long rhs[4]; for (int t = 0; t < 4; t++) rhs[t] = (t == 3 ? s : 0) - partial[t];
        long long wb[4]; bool ok = true;
        for (int j = 0; j < r && ok; j++) { long long num = 0; for (int ii = 0; ii < r; ii++) num += adj[j][ii] * rhs[R[ii]]; if (num % det != 0) ok = false; else { wb[j] = num / det; if (wb[j] < 1) ok = false; } }
        if (!ok) continue;
        for (int j = 0; j < r; j++) w[B[j]] = (int)wb[j];
        // re-check every row and the bounds exactly
        long long tot[4] = {0, 0, 0, 0}; for (int k = 0; k < E; k++) for (int t = 0; t < 4; t++) tot[t] += col[k][t] * w[k];
        if (tot[0] != 0 || tot[1] != 0 || tot[2] != 0 || tot[3] != s) continue;
        out.push_back(w);
      }
      return;
    }
    int k = N[i];
    for (int x = 1; used + x + (int)(N.size() - i - 1) + r <= LMAX; x++) {
      w[k] = x; for (int t = 0; t < 4; t++) partial[t] += col[k][t] * x;
      rec(i + 1, used + x);
      for (int t = 0; t < 4; t++) partial[t] -= col[k][t] * x;
    }
    w[k] = 1;
  };
  rec(0, 0);
  sort(out.begin(), out.end());
  out.erase(unique(out.begin(), out.end()), out.end());
  return out;
}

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
  if (mode == "--wavewit") {
    // round 48: stdin lines "triple<TAB>witness[<TAB>...]" (witness in thick_test format); rebuild the embedding and print
    // "triple<TAB>WAVE_FREE|HAS_WAVE|BAD:why<TAB>mask<TAB>anomalies<TAB>faces" (cf. round47_thick_wavecheck.py)
    string line; WAVE_SAMPLES = false;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      vector<string> f; { stringstream ss(line); string t; while (getline(ss, t, '\t')) f.push_back(t); } if (f.size() < 2) continue;
      vector<Word> ws = parse_words(f[0]); const string& desc = f[1];
      size_t a = desc.find("pairs="), b = desc.find(" rot="), c = desc.find(" t=");
      if (a == string::npos || b == string::npos || c == string::npos) { printf("%s\tBAD:witness\n", f[0].c_str()); continue; }
      string ps = desc.substr(a + 6, b - a - 6), rs = desc.substr(b + 5, c - b - 5), ts = desc.substr(c + 3);
      vector<int> ep, wt; { stringstream ss(ps); string tok; while (getline(ss, tok, '.')) { size_t k = tok.find(':'); ep.push_back(stoi(tok.substr(0, k))); wt.push_back(stoi(tok.substr(k + 1))); } }
      array<vector<int>, 6> rot; { stringstream ss(rs); string tok; int v = 0; while (getline(ss, tok, '|')) { stringstream s2(tok); string t2; while (getline(s2, t2, ',')) if (!t2.empty()) rot[v].push_back(stoi(t2)); v++; } }
      int tw[3]; sscanf(ts.c_str(), "%d,%d,%d", &tw[0], &tw[1], &tw[2]);
      int m[15], d[6]; wh_graph(ws, m, d); int E = ep.size();
      int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
      vector<int> arcH(off[6]), arcP(off[6]); vector<array<int, 2>> start(E); bool okp = true;
      for (int v = 0; v < 6; v++) { int pos = 0; for (int de : rot[v]) { start[de >> 1][de & 1] = pos; pos += wt[de >> 1]; } if (pos != d[v]) okp = false; }
      if (!okp) { printf("%s\tBAD:degrees\n", f[0].c_str()); continue; }
      for (int e = 0; e < E; e++) { int u = PU[ep[e]], v = PV[ep[e]], w = wt[e]; for (int j = 0; j < w; j++) { int pu = start[e][0] + j, pv = start[e][1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
      WaveInfo WI = analyze_embedding(d, off, arcH, arcP, tw);
      printf("%s\t%s\t%d\t%d\t%d\n", f[0].c_str(), !WI.ok ? ("BAD:" + WI.why).c_str() : (WI.wave ? "HAS_WAVE" : "WAVE_FREE"), WI.mask, WI.anomaly, WI.faces); }
    return 0;
  }
  if (mode == "--wavechk") {
    // round 48: stdin = OUT.wave_samples.tsv lines "key<TAB>m<TAB>typebit<TAB>triple<TAB>witness<TAB>old>new"; checks that
    // the wave-moved triple is shorter, has det +-1, is geometric (thick_test), and for type (4,1) is a pi-reduction
    string line; map<string, long long> cnt;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      vector<string> f; { stringstream ss(line); string t; while (getline(ss, t, '\t')) f.push_back(t); } if (f.size() < 6) continue;
      int bit = atoi(f[2].c_str()); size_t gt = f[5].find('>'); if (gt == string::npos) { cnt["nosample"]++; continue; }
      vector<Word> o = parse_words(f[5].substr(0, gt)), n = parse_words(f[5].substr(gt + 1));
      bool shorter = total_len(n) < total_len(o); long long dt = det3(n); bool emptyrel = false; for (auto& w : n) if (w.empty()) emptyrel = true;
      bool geo = !emptyrel && thick_test(n).pos;
      bool pi = true; if (bit == 1) { pi = false; vector<vector<Word>> nx; pi_reductions(o, nx); string kn = full_key(n); for (auto& N : nx) if (full_key(N) == kn) { pi = true; break; } }
      string tag = string("type") + to_string(bit) + (shorter ? "" : "_NOTSHORTER") + ((dt == 1 || dt == -1) ? "" : "_DET") + (geo ? "" : "_NOTGEOMETRIC") + (pi ? "" : "_NOTPI");
      cnt[tag]++; if (tag.find('_') != string::npos) printf("FAIL %s %s\n", tag.c_str(), line.c_str()); }
    for (auto& kv : cnt) printf("%s %lld\n", kv.first.c_str(), kv.second);
    return 0;
  }
  if (mode == "--classify" && argc >= 5) {
    // round 48: --classify ORBITS.tsv SAMPLES.tsv NONTRIVIAL_KEYS.txt [TRIVIAL_KEYS.txt] : the 3-manifold class of every enumerated orbit,
    // by wave descent.  By Lemma W (research/round-47-thick.md section 4.3; Lemma R needs only that H_beta is a
    // handlebody) a wave move gives a strictly shorter diagram OF THE SAME MANIFOLD.  Orbits are processed by increasing
    // m: S3 if pi-descending (descend_rec) or if a wave move lands on the basis / on an S3 orbit / on a separable triple
    // that pi-descends; NONS3 if a wave move lands on a NONS3 orbit, or if all its diagrams are wave-free and its key has
    // a checked non-triviality certificate (NONTRIVIAL_KEYS.txt); otherwise UNKNOWN.  Every sample of an orbit is
    // followed and the verdicts must agree (inconsistencies are counted).  Output: one line per orbit + a summary.
    // optional 5th argument TRIVIAL_KEYS.txt: keys whose presentation has a checked AC-trivialisation (trivial group,
    // hence S3 by the Poincare conjecture); such an orbit is S3 even when all its diagrams are wave-free.
    ifstream fo(argv[2]), fsm(argv[3]), fnt(argv[4]); string ln;
    unordered_set<string> trivk; if (argc >= 6) { ifstream ftv(argv[5]); while (getline(ftv, ln)) if (!ln.empty()) trivk.insert(ln.substr(0, ln.find('\t'))); }
    struct ORow { string key; int m; int pid; long long nfree, nemb; int mask; int memw; };
    vector<ORow> rows; unordered_map<string, int> rix;
    while (getline(fo, ln)) { if (ln.empty() || ln[0] == '#') continue; vector<string> f; { stringstream ss(ln); string t; while (getline(ss, t, '\t')) f.push_back(t); }
      ORow r; r.key = f[0]; r.m = atoi(f[1].c_str()); r.pid = atoi(f[4].c_str()); r.nemb = atoll(f[8].c_str()); r.nfree = atoll(f[9].c_str()); r.mask = atoi(f[12].c_str()); r.memw = atoi(f[13].c_str());
      rix[r.key] = rows.size(); rows.push_back(r); }
    unordered_map<string, vector<string>> samples;   // key -> list of "new triple"
    while (getline(fsm, ln)) { vector<string> f; { stringstream ss(ln); string t; while (getline(ss, t, '\t')) f.push_back(t); } if (f.size() < 6) continue;
      size_t gt = f[5].find('>'); if (gt == string::npos) continue; samples[f[0]].push_back(f[5].substr(gt + 1)); }
    unordered_set<string> nontriv; while (getline(fnt, ln)) if (!ln.empty()) nontriv.insert(ln);
    vector<int> order(rows.size()); iota(order.begin(), order.end(), 0); stable_sort(order.begin(), order.end(), [&](int a, int b) { return rows[a].m < rows[b].m; });
    vector<int> st(rows.size(), 0);   // 1 = S3, 2 = NONS3, 3 = UNKNOWN
    vector<string> why(rows.size());
    map<int, map<string, long long>> stats; long long incons = 0, notfound = 0;
    for (int oi : order) { ORow& R = rows[oi]; int s = 0; string w;
      if (R.pid) { s = 1; w = "pi-descent"; }
      for (auto& nt : samples[R.key]) {
        vector<Word> N = wh_minimise(parse_words(nt)); int t = 0; string tw;
        bool emp = false; for (auto& x : N) if (x.empty()) emp = true;
        if (emp) { t = 0; }
        else if (total_len(N) == 3) { t = 1; tw = "wave->basis"; }
        else { string k = orbit_key_of_min(N); auto it = rix.find(k);
          if (it != rix.end()) { int q = it->second; if (rows[q].m >= R.m) { t = 0; } else { t = st[q]; tw = "wave->" + k; } }
          else { int dd = 0; int mm[15], d6[6]; wgraph(N, mm, d6); bool conn, cut; connectivity(mm, d6, conn, cut);
            if (!conn) { int sd; dd = descend_rec(N, 0, sd); if (dd) { t = 1; tw = "wave->separable pi-descending"; } else { t = 2; tw = "wave->separable, no pi-descent: genus-2 part not S3 by R46 Theorem M"; } }
            else { notfound++; t = 3; tw = "wave->not in table: " + k; } } }
        if (t == 0 || t == 3) continue;
        if (s && s != t && s != 3) { incons++; fprintf(stderr, "INCONSISTENT %s (%d vs %d via %s)\n", R.key.c_str(), s, t, tw.c_str()); }
        if (!s || s == 3) { s = t; w = tw; } }
      if ((!s || s == 3) && nontriv.count(R.key)) { s = 2; w = R.memw == 0 ? "wave-free, certified non-trivial group" : "certified non-trivial group"; }
      if (trivk.count(R.key)) { if (s == 2) { incons++; fprintf(stderr, "INCONSISTENT %s (trivial-group key classified NONS3)\n", R.key.c_str()); }
        if (!s || s == 3) { s = 1; w = R.memw == 0 ? "wave-free, AC-trivial (checked certificate)" : "AC-trivial (checked certificate)"; } }
      if (s == 1 && nontriv.count(R.key)) { incons++; fprintf(stderr, "INCONSISTENT %s (S3 orbit with a non-triviality certificate)\n", R.key.c_str()); }
      if (!s) { s = 3; w = R.memw == 0 ? "wave-free, no certificate" : "waves, no verdict"; }
      st[oi] = s; why[oi] = w;
      auto& S = stats[R.m]; S["orbits"]++; S[s == 1 ? "S3" : (s == 2 ? "NONS3" : "UNKNOWN")]++;
      if (s == 1) { if (R.memw == 0) S["S3_ONLY_WAVE_FREE"]++; if (R.mask & 1) S["S3_with_type41"]++; else if (R.mask & 2) S["S3_no41_with_23"]++; else if (R.mask & 4) S["S3_only_32"]++;
                    if (!R.pid) S["S3_pi_stuck"]++; if (R.nfree) S["S3_with_a_wave_free_diagram"]++; }
      if (s == 2) { if (R.memw == 0) S["NONS3_wave_free_only"]++; else S["NONS3_with_waves"]++; }
      printf("%s\t%d\t%s\t%s\n", R.key.c_str(), R.m, s == 1 ? "S3" : (s == 2 ? "NONS3" : "UNKNOWN"), w.c_str()); }
    fprintf(stderr, "inconsistent %lld, wave targets not in table %lld\n", incons, notfound);
    for (auto& kv : stats) { fprintf(stderr, "m=%d", kv.first); for (auto& s2 : kv.second) fprintf(stderr, " %s=%lld", s2.first.c_str(), s2.second); fprintf(stderr, "\n"); }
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
  if (mode == "--dmenum" && argc >= 5) {
    // ROUND 51 (track thick): DOUBLY MINIMAL DIAGRAMS ONLY.  "--dmenum LMIN LMAX OUT": the skeleton / weight / twist
    // enumeration of --enum (every genus-3 arc system whose alpha-side Whitehead graph is a 2-connected plane skeleton on
    // the six holes with Whitehead-minimal band weights; Rounds 47-50), restricted to total length LMIN <= |R| <= LMAX.
    // A traced system is kept iff it consists of three curves with exponent determinant +-1 and its dual reading is
    // doubly minimal in the sense of --dtest (dual_class == 0).  No orbit bookkeeping during the trace (this is what
    // makes it cheaper than --enum).  Outputs:
    //   OUT.dm.tsv    one line per distinct (full key of R, full key of the dual): fullkey, |R|, triple, witness, dual,
    //                 HOT wave flag of analyze_embedding (a second wave test; must be 0)
    //   OUT.dmorb.tsv one line per Aut(F_3)-orbit met: orbit key, m, level-set size (+ = overflow), DM diagrams found,
    //                 distinct DM readings, first triple
    //   OUT.dmsum.txt counts per length: traces, three-curve, det +-1, dual classes 0..4.
    int LMIN = atoi(argv[2]), LMAX = atoi(argv[3]); string pre = argv[4];
    long long SFROM = 0; double STL = 1e18;   // ROUND 52: segment start (2-connected skeleton index) and time limit
    for (int i = 5; i + 1 < argc; i++) { if (string(argv[i]) == "--from") SFROM = atoll(argv[i + 1]); if (string(argv[i]) == "--timelimit") STL = atof(argv[i + 1]); }
    long long SNEXT = -1;
    auto t0 = chrono::steady_clock::now();
    int Emax = min(12, LMAX);
    vector<vector<PMap>> levels = gen_skeleta(Emax);
    FAST_OFF = getenv("DM57_ORIGINAL") != nullptr;
    map<int, array<long long, 9>> cnt;   // per L: traces, three-curve, det+-1, class0..4, hotwave among class 0
    unordered_set<string> seen; map<string, pair<string, int>> dmread;   // full key of R -> (first triple, number of DM diagrams)
    FILE* fo = fopen((pre + ".dm.tsv").c_str(), "w");
    fprintf(fo, "# fullkey\tlen\ttriple\twitness\tdual\thotwave\n");
    long long nskel = 0, ntr = 0;
    long long sidx = -1; auto t1 = chrono::steady_clock::now();   // time limit counted from the end of gen_skeleta
    for (int E = 5; E <= Emax && SNEXT < 0; E++) for (auto& M : levels[E]) {
      if (!two_connected(M)) continue; sidx++;
      if (sidx < SFROM) continue;
      if (chrono::duration<double>(chrono::steady_clock::now() - t1).count() > STL) { SNEXT = sidx; break; }
      if (sidx % 50 == 0) { fprintf(stderr, "skeleton %lld (E=%d) at %.1fs, traces %lld, DM %zu\n", sidx, E, chrono::duration<double>(chrono::steady_clock::now() - t1).count(), ntr, seen.size()); fflush(fo); }
      nskel++;
      vector<int> wt(E, 1);
      int D = 2 * E;
      // ROUND 57: the balanced weight vectors of this skeleton, in the lexicographic order of the original recursion
      vector<vector<int>> BW = balanced_weights(M, E, LMIN, LMAX);
      function<void(int, int)> rec = [&](int e, int used) {
        if (e == E) {
          if (used < LMIN) return;
          int d[6] = {}; for (int k = 0; k < E; k++) { d[M.ev[2 * k]] += wt[k]; d[M.ev[2 * k + 1]] += wt[k]; }
          if (d[0] != d[1] || d[2] != d[3] || d[4] != d[5]) return;
          int m[15] = {}; for (int k = 0; k < E; k++) m[PIDX[M.ev[2 * k]][M.ev[2 * k + 1]]] += wt[k];
          if (!is_minimal_graph(m, d)) return;
          int L = d[0] + d[2] + d[4]; auto& C = cnt[L];
          int off[7]; off[0] = 0; for (int v = 0; v < 6; v++) off[v + 1] = off[v] + d[v];
          vector<int> arcH(off[6]), arcP(off[6]); vector<int> start(D, 0);
          for (int v = 0; v < 6; v++) { int d0 = -1; for (int dd = 0; dd < D; dd++) if (M.ev[dd] == v) { d0 = dd; break; } int pos = 0, a = d0; do { start[a] = pos; pos += wt[a >> 1]; a = M.sg[a]; } while (a != d0); }
          for (int k = 0; k < E; k++) { int u = M.ev[2 * k], v = M.ev[2 * k + 1], w = wt[k]; for (int j = 0; j < w; j++) { int pu = start[2 * k] + j, pv = start[2 * k + 1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
          vector<int> vis(off[6], 0); int stamp = 0;
          vector<int> fvis(off[6], 0), fcid(off[6], 0); int fstamp = 0;   // ROUND 57 fast path (see header)
          for (int tx = 0; tx < d[0]; tx++) for (int ty = 0; ty < d[2]; ty++) for (int tz = 0; tz < d[4]; tz++) {
            int tw[3] = {tx, ty, tz};
            if (!FAST_OFF) {  // ROUND 57 fast path: cycles of the point permutation without building words
              fstamp++; int nc = 0; bool many = false; long long ev[6][3]; int fh[6], fp[6];
              for (int h = 0; h < 6 && !many; h++) for (int p = 0; p < d[h]; p++) {
                int id0 = off[h] + p; if (fvis[id0] == fstamp) continue;
                if (nc == 6) { many = true; break; }
                long long e3[3] = {0, 0, 0}; int ch = h, cp = p;
                do { int id = off[ch] + cp; fvis[id] = fstamp; fcid[id] = nc;
                     int g = ch >> 1; e3[g] += (ch & 1) ? -1 : 1;
                     int dd = d[ch]; int q = tw[g] - cp; if (q < 0) q += dd; int h1 = ch ^ 1;
                     int o1 = off[h1] + q; ch = arcH[o1]; cp = arcP[o1];
                } while (!(ch == h && cp == p));
                ev[nc][0] = e3[0]; ev[nc][1] = e3[1]; ev[nc][2] = e3[2]; fh[nc] = h; fp[nc] = p; nc++;
              }
              if (many || nc != 6) { stamp++; C[0]++; ntr++; continue; }   // the original loop rejects exactly these traces
              // reverse pairs: the reverse of the cycle through entry point (h, p) contains the exit point (h^1, q)
              int rev[6]; for (int c = 0; c < 6; c++) { int h = fh[c], p = fp[c], dd = d[h]; int q = tw[h >> 1] - p; if (q < 0) q += dd; rev[c] = fcid[off[h ^ 1] + q]; }
              int c0 = 0, c1 = -1, c2 = -1; for (int c = 1; c < 6; c++) if (c != rev[c0]) { c1 = c; break; }
              if (c1 > 0) for (int c = 1; c < 6; c++) if (c != rev[c0] && c != c1 && c != rev[c1]) { c2 = c; break; }
              bool consistent = (c1 > 0 && c2 > 0 && rev[c0] != c0 && rev[c1] != c1 && rev[c2] != c2 && rev[rev[c0]] == c0 && rev[rev[c1]] == c1 && rev[rev[c2]] == c2);
              if (consistent) {
                auto peq = [&](int a, int b) { bool eq = true, ne = true; for (int i = 0; i < 3; i++) { if (ev[a][i] != ev[b][i]) eq = false; if (ev[a][i] != -ev[b][i]) ne = false; } return eq || ne; };
                bool maybe_dup = peq(c0, c1) || peq(c0, c2) || peq(c1, c2);
                int a = c0, b = c1, c = c2;
                long long dt = ev[a][0] * (ev[b][1] * ev[c][2] - ev[b][2] * ev[c][1]) - ev[a][1] * (ev[b][0] * ev[c][2] - ev[b][2] * ev[c][0]) + ev[a][2] * (ev[b][0] * ev[c][1] - ev[b][1] * ev[c][0]);
                if (!maybe_dup && dt != 1 && dt != -1) { stamp++; C[0]++; ntr++; C[1]++; continue; }   // three distinct curves, det not +-1
              }
              // otherwise (det +-1, a possible duplicate curve, or an unexpected pairing): the original code below decides
            }
            stamp++; C[0]++; ntr++; vector<Word> cyc; bool bad = false;
            for (int h = 0; h < 6 && !bad; h++) for (int p = 0; p < d[h] && !bad; p++) { if (vis[off[h] + p] == stamp) continue; Word cw; int ch = h, cp = p;
              do { vis[off[ch] + cp] = stamp; cw.push_back(ch); if ((int)cw.size() > L - 2) { bad = true; break; } int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2; } while (!(ch == h && cp == p));
              if (bad) break; cyc.push_back(cw); if (cyc.size() > 6) bad = true; }
            if (bad || cyc.size() != 6) continue;
            vector<Word> ws; vector<Word> ks; for (auto& c : cyc) { Word k = canon_cyc(c); bool dup = false; for (auto& z : ks) if (z == k) dup = true; if (!dup) { ks.push_back(k); ws.push_back(c); } }
            if (ws.size() != 3) continue;
            C[1]++;
            long long dt = det3(ws); if (dt != 1 && dt != -1) continue;
            C[2]++;
            vector<Word> du; if (!dual_of_trace(d, off, arcH, arcP, tw, du)) { fprintf(stderr, "dual_of_trace failed on %s\n", tstr(ws).c_str()); continue; }
            int cl = dual_class(du); C[3 + cl]++;
            if (cl != 0) continue;
            WaveInfo WI = analyze_embedding(d, off, arcH, arcP, tw); if (WI.wave || !WI.ok) C[8]++;
            string fk = full_key(ws), dk = full_key(du);
            if (!seen.insert(fk + "|" + dk).second) { dmread[fk].second++; continue; }
            auto it = dmread.find(fk); if (it == dmread.end()) dmread[fk] = {tstr(ws), 1}; else it->second.second++;
            fprintf(fo, "%s\t%d\t%s\t%s\t%s\t%d\n", fk.c_str(), L, tstr(ws).c_str(), map_witness(M, wt, tw).c_str(), tstr(du).c_str(), (int)(WI.wave || !WI.ok));
          }
          return;
        }
        for (int w = 1; used + w + (E - e - 1) <= LMAX; w++) { wt[e] = w; rec(e + 1, used + w); }
      };
      if (getenv("DM57_ORIGINAL")) rec(0, 0);   // (with DM57_ORIGINAL the trace fast path is off as well)   // the Round 52 recursion over all weight vectors (for comparison)
      else for (auto& v : BW) { wt = v; int used = 0; for (int k = 0; k < E; k++) used += v[k]; rec(E, used); }
    }
    fclose(fo);
    double tenum = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    fprintf(stderr, "dmenum %d..%d: skeleta %lld traces %lld distinct DM diagrams %zu DM readings %zu (%.1fs)\n", LMIN, LMAX, nskel, ntr, seen.size(), dmread.size(), tenum);
    // orbits of the DM readings
    map<string, array<long long, 4>> orb; map<string, string> orbfirst;   // okey -> (m, levelset size, overflow, DM readings)
    map<string, long long> orbdiag;
    for (auto& kv : dmread) { vector<Word> R = key_words(kv.first); bool of = false; int ls = 0; string ok = orbit_key_of_min(R, &of, &ls);
      auto& O = orb[ok]; O[0] = total_len(R); O[1] = ls; O[2] |= of; O[3]++; orbdiag[ok] += kv.second.second; if (!orbfirst.count(ok)) orbfirst[ok] = kv.second.first; }
    FILE* fb = fopen((pre + ".dmorb.tsv").c_str(), "w");
    fprintf(fb, "# orbitkey\tm\tlevelset\tDM_diagrams_found\tDM_readings\tfirst_triple\n");
    map<int, long long> orbbylen;
    for (auto& kv : orb) { fprintf(fb, "%s\t%lld\t%lld%s\t%lld\t%lld\t%s\n", kv.first.c_str(), kv.second[0], kv.second[1], kv.second[2] ? "+" : "", orbdiag[kv.first], kv.second[3], orbfirst[kv.first].c_str()); orbbylen[kv.second[0]]++; }
    fclose(fb);
    FILE* fs = fopen((pre + ".dmsum.txt").c_str(), "w");
    fprintf(fs, "# dmenum LMIN %d LMAX %d: skeleta %lld, traces %lld, %.1f s\n# L traces three_curve det_pm1 DM loop cutvertex disconnected reducing_cut DM_with_HOT_wave orbits_with_DM\n", LMIN, LMAX, nskel, ntr, chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    for (auto& kv : cnt) { fprintf(fs, "%d", kv.first); for (int i = 0; i < 9; i++) fprintf(fs, " %lld", kv.second[i]); fprintf(fs, " %lld\n", orbbylen[kv.first]); }
    if (SNEXT >= 0) fprintf(fs, "NEXT %lld\n", SNEXT); else fprintf(fs, "COMPLETE from %lld to %lld\n", SFROM, sidx + 1);
    fclose(fs);
    if (SNEXT >= 0) printf("NEXT %lld\n", SNEXT); else printf("COMPLETE from %lld to %lld\n", SFROM, sidx + 1);
    printf("done: %zu DM diagrams, %zu DM readings, %zu orbits\n", seen.size(), dmread.size(), orb.size()); return 0;
  }
  if (mode == "--dmmerge" && argc >= 4) {
    // ROUND 52 (track thick): "--dmmerge OUT IN1.dm.tsv [IN2.dm.tsv ...]": union of --dmenum segment outputs,
    // deduplicated by (full key of R, full key of the dual); OUT.dm.tsv and OUT.dmorb.tsv as in --dmenum.
    string pre = argv[2]; unordered_set<string> seen; map<string, pair<string, int>> dmread;
    FILE* fo = fopen((pre + ".dm.tsv").c_str(), "w"); fprintf(fo, "# fullkey\tlen\ttriple\twitness\tdual\thotwave\n");
    long long nin = 0;
    for (int a = 3; a < argc; a++) { ifstream in(argv[a]); string ln;
      while (getline(in, ln)) { if (ln.empty() || ln[0] == '#') continue; nin++;
        vector<string> f; { string cur; for (char c : ln) { if (c == '\t') { f.push_back(cur); cur.clear(); } else cur += c; } f.push_back(cur); }
        if (f.size() < 6) { fprintf(stderr, "bad line in %s\n", argv[a]); return 3; }
        string fk = f[0], dk = full_key(parse_words(f[4]));
        if (!seen.insert(fk + "|" + dk).second) continue;
        auto it = dmread.find(fk); if (it == dmread.end()) dmread[fk] = {f[2], 1}; else it->second.second++;
        fprintf(fo, "%s\n", ln.c_str()); } }
    fclose(fo);
    map<string, array<long long, 4>> orb; map<string, string> orbfirst; map<string, long long> orbdiag;
    for (auto& kv : dmread) { vector<Word> R = key_words(kv.first); bool of = false; int ls = 0; string ok = orbit_key_of_min(R, &of, &ls);
      auto& O = orb[ok]; O[0] = total_len(R); O[1] = ls; O[2] |= of; O[3]++; orbdiag[ok] += kv.second.second; if (!orbfirst.count(ok)) orbfirst[ok] = kv.second.first; }
    FILE* fb = fopen((pre + ".dmorb.tsv").c_str(), "w");
    fprintf(fb, "# orbitkey\tm\tlevelset\tDM_diagrams_distinct\tDM_readings\tfirst_triple\n");
    for (auto& kv : orb) fprintf(fb, "%s\t%lld\t%lld%s\t%lld\t%lld\t%s\n", kv.first.c_str(), kv.second[0], kv.second[1], kv.second[2] ? "+" : "", orbdiag[kv.first], kv.second[3], orbfirst[kv.first].c_str());
    fclose(fb);
    printf("dmmerge: %lld input lines, %zu distinct DM diagrams, %zu DM readings, %zu orbits\n", nin, seen.size(), dmread.size(), orb.size()); return 0;
  }
  if (mode == "--dmfilter" && argc >= 4) {
    // ROUND 51 (track thick): "--dmfilter OUT.dm.tsv OUT.dmorb.tsv": for every orbit of --dmenum, the Whitehead level
    // set of its key; an orbit can be doubly-minimal-only (D_FAIL) only if EVERY member's full key is a DM reading of
    // OUT.dm.tsv (a member without a DM diagram has a diagram -- every minimal representative of a geometric orbit is
    // geometric, Zieschang -- and all its diagrams were traced by --dmenum when LMIN <= m <= LMAX, so one of them has a
    // wave or a reducing dual cut).  Output per orbit: key, m, level-set size, members that are DM readings, CAND or
    // PRE_D_OK.  The CAND orbits go to --dtest.
    unordered_set<string> dmk; { ifstream in(argv[2]); string ln; while (getline(in, ln)) { if (ln.empty() || ln[0] == '#') continue; dmk.insert(ln.substr(0, ln.find('\t'))); } }
    ifstream in(argv[3]); string ln; long long ncand = 0, npre = 0, novf = 0;
    while (getline(in, ln)) { if (ln.empty() || ln[0] == '#') continue; string ok = ln.substr(0, ln.find('\t'));
      vector<Word> R = key_words(ok); vector<vector<Word>> reps; vector<string> keys; bool okk = level_set(R, reps, keys, LEVELCAP);
      long long in_dm = 0; for (auto& k : keys) if (dmk.count(k)) in_dm++;
      bool cand = okk && in_dm == (long long)keys.size(); if (!okk) novf++;
      if (cand) ncand++; else npre++;
      printf("%s\t%d\t%zu%s\t%lld\t%s\n", ok.c_str(), total_len(R), keys.size(), okk ? "" : "+", in_dm, cand ? "CAND" : (okk ? "PRE_D_OK" : "OVERFLOW")); }
    fprintf(stderr, "dmfilter: %lld candidates, %lld pre-D_OK, %lld level-set overflows (treated as candidates? no: reported)\n", ncand, npre, novf);
    return 0;
  }
  if (mode == "--enum" && argc >= 4) {
    int LMAX = atoi(argv[2]); string pre = argv[3]; double monotl = 60; size_t monost = 300000;
    for (int i = 4; i + 1 < argc; i++) { if (string(argv[i]) == "--monotl") monotl = atof(argv[i + 1]); if (string(argv[i]) == "--monost") monost = atoll(argv[i + 1]); }
    auto t0 = chrono::steady_clock::now();
    int Emax = min(12, LMAX);
    vector<vector<PMap>> levels = gen_skeleta(Emax);
    unordered_map<string, int> mw_index; vector<vector<Word>> mws; vector<string> mwdiag; vector<int> mwlen; vector<string> mwkey;
    WAVE_SAMPLES = true; bool dothick = false; for (int i = 4; i < argc; i++) if (string(argv[i]) == "--thick") dothick = true;
    if (monotl == 60) monotl = 0;   // round 48: no monotone search unless --monotl is given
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
            { // round 48: the waves of this embedding, read off the beta-cut sphere
              WaveInfo WI = analyze_embedding(d, off, arcH, arcP, tw); MWWave& MR = MWW[fk]; MR.nemb++;
              if (!WI.ok) { MR.nbad++; BADWHY[WI.why]++; }
              else { MR.anom += WI.anomaly; MR.mask |= WI.mask;
                if (!WI.wave) { MR.nfree++; if (MR.freewit.empty()) MR.freewit = tstr(ws) + "\t" + map_witness(M, wt, tw); }
                else for (int b = 0; b < 4; b++) if ((WI.mask >> b & 1) && MR.wavewit[b].empty()) { MR.wavewit[b] = tstr(ws) + "\t" + map_witness(M, wt, tw); MR.wsample[b] = b < 3 ? WI.sample[b] : string("-"); } } }
            if (mw_index.count(fk)) continue;
            mw_index[fk] = mws.size(); mws.push_back(key_words(fk)); mwlen.push_back(L); mwkey.push_back(fk);
            mwdiag.push_back(tstr(ws) + "\t" + map_witness(M, wt, tw));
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
      OrbRec O; O.minlen = total_len(mws[bi]); O.rep = best; O.members = kv.second.size(); O.diag = mwdiag[bi]; O.idx = kv.second; orbs[best] = O; order.push_back({O.minlen, best}); }
    sort(order.begin(), order.end());
    fprintf(stderr, "orbits %zu, level moves leaving the set %lld\n", orbs.size(), missing);
    // analysis
    FILE* fo = fopen((pre + ".orbits.tsv").c_str(), "w");
    fprintf(fo, "# key\tminlen\tmembers\tthick\tpi_descends\tsteps\tmonotone\tmono_states\tembeddings\twave_free_embeddings\tbad\tanomalies\ttype_mask(1=(4,1),2=(2,3),4=(3,2),8=anomaly)\tmembers_with_wave\tdiagram(triple,witness)\n");
    FILE* fw = fopen((pre + ".wavefree_orbits.tsv").c_str(), "w");     // orbits all of whose embeddings are wave-free
    FILE* fx = fopen((pre + ".wave_samples.tsv").c_str(), "w");        // one wave per (orbit, type): triple, witness, type, new triple
    map<int, map<string, long long>> stats;
    for (auto& ok : order) { OrbRec& O = orbs[ok.second]; vector<Word> R = key_words(O.rep);
      Result T; if (dothick) T = thick_test(R); int st = 0; int dsc = descend_rec(R, 0, st); size_t nst = 0; int mono = dsc ? 1 : (monotl > 0 ? monotone(R, monost, monotl, nst) : -2);
      long long nemb = 0, nfree = 0, nbad = 0, anom = 0; int mask = 0, memw = 0; string freewit; string ww[4], wsm[4];
      for (int i : O.idx) { auto it = MWW.find(mwkey[i]); if (it == MWW.end()) continue; MWWave& MR = it->second;
        nemb += MR.nemb; nfree += MR.nfree; nbad += MR.nbad; anom += MR.anom; mask |= MR.mask; if (MR.nemb > MR.nfree + MR.nbad) memw++;
        if (freewit.empty()) freewit = MR.freewit; for (int b = 0; b < 4; b++) if (ww[b].empty() && !MR.wavewit[b].empty()) { ww[b] = MR.wavewit[b]; wsm[b] = MR.wsample[b]; } }
      bool wfonly = (memw == 0);
      auto& S = stats[O.minlen]; S["orbits"]++; if (dothick) S[T.pos ? "thick" : "NOT_thick"]++; S[dsc ? "pi_descends" : "pi_stuck"]++;
      if (!dsc && monotl > 0) S[mono == 1 ? "monotone_yes" : (mono == 0 ? "monotone_no_closed" : "monotone_unknown")]++;
      S["embeddings"] += nemb; S["wave_free_embeddings"] += nfree; if (nbad) S["orbits_with_bad_embeddings"]++; if (anom) S["orbits_with_anomalies"]++;
      if (nfree) S["orbits_with_a_wave_free_embedding"]++; if (wfonly) S["orbits_ONLY_wave_free"]++;
      if (mask & 1) S["type41_some"]++; else if (mask & 6) S["no_type41_but_23_or_32"]++;
      if ((mask & 7) == 4) S["only_type32"]++; if ((mask & 7) == 2) S["only_type23"]++;
      if (!dsc && (mask & 1)) S["pi_stuck_with_type41"]++;
      fprintf(fo, "%s\t%d\t%d\t%s\t%d\t%d\t%d\t%zu\t%lld\t%lld\t%lld\t%lld\t%d\t%d\t%s\n", O.rep.c_str(), O.minlen, O.members, dothick ? stage_name(T.stage) : "-", dsc, st, mono, nst,
              nemb, nfree, nbad, anom, mask, memw, O.diag.c_str()); fflush(fo);
      if (wfonly) { fprintf(fw, "%s\t%d\t%d\t%lld\t%d\t%s\n", O.rep.c_str(), O.minlen, O.members, nemb, dsc, freewit.c_str()); fflush(fw); }
      for (int b = 0; b < 4; b++) if (!ww[b].empty()) fprintf(fx, "%s\t%d\t%d\t%s\t%s\n", O.rep.c_str(), O.minlen, 1 << b, ww[b].c_str(), wsm[b].c_str()); }
    fclose(fo); fclose(fw); fclose(fx);
    for (auto& kv : BADWHY) fprintf(stderr, "bad embeddings (%s): %lld\n", kv.first.c_str(), kv.second);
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
  if (mode == "--dtest") {
    // ROUND 50 (track thick): Lemma D test (research/round-49-thick.md section 3) at EVERY diagram of EVERY member of the
    // Whitehead level set.  stdin "[name] w1,w2,w3".  For each embedding (all skeleta, weights, twists; the enumerator of
    // --wavefree): the dual reading (alpha curves read in the beta discs); WAVE if the alpha Whitehead graph has a cut
    // vertex or the dual graph has a loop or a cut vertex (HOT wave); otherwise BOND if some Whitehead automorphism
    // (A, a) of the dual reading has delta = cut(S) - deg(a) < 0 with S = inv(A u {a}) and both S and its complement
    // inducing connected subgraphs of the dual graph (bond criterion: a Lemma D curve), DUALMIN if no delta < 0, NONBOND
    // otherwise.  Orbit verdict D_OK iff some diagram is WAVE or BOND (D3 at this orbit), D_FAIL iff there are
    // diagrams but none is WAVE or BOND, NO_EMB if there is no diagram.  STAB = number of level-set members with a
    // generator occurring exactly once in some relator (a visible destabilising pair (alpha_g, beta_j)).
    // Optional "--list FILE": per diagram "name<TAB>triple<TAB>witness<TAB>verdict<TAB>bestbond<TAB>bestany<TAB>dual".
    FILE* wl = nullptr; for (int i = 2; i + 1 < argc; i++) if (string(argv[i]) == "--list") wl = fopen(argv[i + 1], "w");
    auto induced_conn = [](const int m[15], int S) { int st = -1; for (int v = 0; v < 6; v++) if (S >> v & 1) { st = v; break; } if (st < 0) return true;
      int vis = 1 << st; vector<int> q{st};
      while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 6; v++) if ((S >> v & 1) && !(vis >> v & 1) && u != v && m[PIDX[u][v]]) { vis |= 1 << v; q.push_back(v); } }
      return (vis & S) == S; };
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      if (pr.find('\t') != string::npos) pr = pr.substr(0, pr.find('\t'));
      vector<Word> ws = wh_minimise(parse_words(pr)); vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(ws, reps, keys, 4000);
      long long nemb = 0, nwave = 0, nbond = 0, nmin = 0, nnb = 0, nfail = 0; int stab = 0; string firstfail, firstbond;
      for (auto& Rr : reps) {
        bool st1 = false; for (auto& w : Rr) { int c[3] = {}; for (int l : w) c[l >> 1]++; for (int g = 0; g < 3; g++) if (c[g] == 1) st1 = true; } if (st1) stab++;
        COLLECT_ALL = true; WITNESSES.clear(); thick_test(Rr); COLLECT_ALL = false;
        for (auto& wd : WITNESSES) { nemb++; vector<Word> du; if (!dual_reading(Rr, wd, du)) { nfail++; continue; }
          int m[15], d[6]; bool conn, cut, aconn, acut; int loops = 0;
          for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
          for (auto& w : du) { int n = w.size(); for (int i = 0; i < n; i++) { int a2 = INV(w[i]), b2 = w[(i + 1) % n]; if (a2 == b2) { loops++; continue; } m[PIDX[a2][b2]]++; d[a2]++; d[b2]++; } }
          connectivity(m, d, conn, cut); int ma[15], da[6]; wh_graph(Rr, ma, da); connectivity(ma, da, aconn, acut);
          bool wave = acut || cut || loops > 0;
          int bestbond = 0, bestany = 0;
          if (loops == 0) for (size_t i = 0; i < WHS.size(); i++) { int dl = wh_delta(m, d, i); if (dl >= 0) continue; bestany = min(bestany, dl);
            int S = WHCUT[i]; if (induced_conn(m, S) && induced_conn(m, 63 & ~S)) bestbond = min(bestbond, dl); }
          string v = wave ? "WAVE" : (bestbond < 0 ? "BOND" : (bestany < 0 ? "NONBOND" : "DUALMIN"));
          if (wave) nwave++; else if (bestbond < 0) { nbond++; if (firstbond.empty()) firstbond = tstr(Rr) + " dual " + tstr(du); } else if (bestany < 0) nnb++; else { nmin++; if (firstfail.empty()) firstfail = tstr(Rr) + " dual " + tstr(du); }
          if (wl) fprintf(wl, "%s\t%s\t%s\t%s\t%d\t%d\t%s\n", name.c_str(), tstr(Rr).c_str(), wd.c_str(), v.c_str(), bestbond, bestany, tstr(du).c_str()); } }
      const char* verdict = nemb == 0 ? "NO_EMB" : ((nwave + nbond) > 0 ? "D_OK" : "D_FAIL");
      printf("%s %s m %d levelset %zu%s okey %s stab %d embeddings %lld wave %lld bond %lld dualmin %lld nonbond %lld dual_fail %lld %s%s%s%s%s\n", name.c_str(), tstr(ws).c_str(), total_len(ws), reps.size(), ok ? "" : "+", (*min_element(keys.begin(), keys.end())).c_str(), stab, nemb, nwave, nbond, nmin, nnb, nfail, verdict,
             firstbond.empty() ? "" : " | bondex ", firstbond.c_str(), firstfail.empty() ? "" : " | dualminex ", firstfail.c_str());
      fflush(stdout); }
    if (wl) fclose(wl);
    return 0;
  }
  if (mode == "--merid") {
    // ROUND 50 (track thick): MERIDIAN SLIDES.  stdin "name r1,r2,r3".  Breadth-first search over third relators r3'
    // (cyclic words up to inversion) with r1, r2 FIXED: r3' <- cyc(rot(r3') rot(r_j)^{+-1}), j = 1, 2 (all rotations), the
    // algebraic form of sliding beta_3 over beta_1, beta_2 (research/round-49-thick.md section 4.2: for fixed beta_1,
    // beta_2 the S^3 completions differ only in the meridian word).  Kept if |r3'| <= CAP.  Every state is minimised
    // (Whitehead), keyed (orbit key, cached by full key); for every NEW orbit key thick_test decides geometricity at
    // the minimal representative (THICKENABLE = reading of a Heegaard diagram; trivial group, so S^3 by Perelman).
    // Args: --cap C  --maxstates N  --out FILE (one line per new orbit: key, m, geometric, depth, r3', state index).
    // --geoonly: expand only states whose orbit is geometric (the meridian completions of a fixed pair beta_1, beta_2
    // are connected by geometric slides, so non-geometric products are dead ends of the family).
    int CAP = 16; size_t MAXST = 200000; string outf; bool GEOONLY = false; double TL = 1e18;
    for (int i = 2; i + 1 < argc; i++) { if (string(argv[i]) == "--cap") CAP = atoi(argv[i + 1]); if (string(argv[i]) == "--maxstates") MAXST = atoll(argv[i + 1]); if (string(argv[i]) == "--out") outf = argv[i + 1]; if (string(argv[i]) == "--timelimit") TL = atof(argv[i + 1]); }
    for (int i = 2; i < argc; i++) if (string(argv[i]) == "--geoonly") GEOONLY = true;
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> P = parse_words(pr); if (P.size() != 3) continue;
      FILE* fo = outf.empty() ? nullptr : fopen(outf.c_str(), "a");
      auto t0 = chrono::steady_clock::now();
      vector<Word> Q; vector<int> dep; unordered_set<string> seen; size_t qh = 0;
      auto canon = [&](const Word& w) { return w2s(canon_cyc(w)); };
      Q.push_back(P[2]); dep.push_back(0); seen.insert(canon(P[2]));
      unordered_map<string, int> keym; map<pair<int, int>, long long> bym; long long prods = 0; bool capped = false;
      unordered_map<string, string> fk2ok;
      while (qh < Q.size()) { Word r3 = Q[qh]; int dd = dep[qh]; size_t idx = qh; qh++;
        vector<Word> T = {P[0], P[1], r3}; vector<Word> mn = wh_minimise(T); bool empty = false; for (auto& w : mn) if (w.empty()) empty = true;
        int gst = 0;
        if (!empty) { string fk = full_key(mn); string ok2; auto it = fk2ok.find(fk); if (it != fk2ok.end()) ok2 = it->second; else { ok2 = orbit_key_of_min(mn); fk2ok[fk] = ok2; }
          if (!keym.count(ok2)) { Result R = thick_test(key_words(ok2)); int g = R.pos ? 1 : (R.incomplete ? 2 : 0); keym[ok2] = g; int mm = total_len(mn); bym[{mm, g}]++;
            if (fo) { fprintf(fo, "%s\t%s\t%d\t%s\t%d\t%s\t%zu\n", name.c_str(), ok2.c_str(), mm, g == 1 ? "GEO" : (g == 2 ? "INCOMPLETE" : "NOTGEO"), dd, w2s(r3).c_str(), idx); fflush(fo); } }
          gst = keym[ok2]; }
        if (capped) continue;
        if (GEOONLY && gst != 1) continue;
        if (chrono::duration<double>(chrono::steady_clock::now() - t0).count() > TL) { capped = true; continue; }
        int n = r3.size();
        for (int j = 0; j < 2 && !capped; j++) for (int sg = 0; sg < 2 && !capped; sg++) { Word B = sg ? inverse(P[j]) : P[j]; int k = B.size();
          for (int a = 0; a < n && !capped; a++) for (int b = 0; b < k; b++) { Word w; w.reserve(n + k); for (int t = 0; t < n; t++) w.push_back(r3[(a + t) % n]); for (int t = 0; t < k; t++) w.push_back(B[(b + t) % k]);
            w = cyc_reduce(w); prods++; if (w.empty() || (int)w.size() > CAP) continue; string c = canon(w); if (!seen.insert(c).second) continue;
            Q.push_back(w); dep.push_back(dd + 1); if (Q.size() >= MAXST) { capped = true; break; } } } }
      double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
      printf("MERID %s cap %d states %zu products %lld capped %d orbits %zu seconds %.1f\n  by (m, geo):", name.c_str(), CAP, Q.size(), prods, (int)capped, keym.size(), sec);
      for (auto& kv : bym) printf(" %d/%s:%lld", kv.first.first, kv.first.second == 1 ? "G" : (kv.first.second == 2 ? "I" : "N"), kv.second); printf("\n"); fflush(stdout);
      if (fo) fclose(fo); }
    return 0;
  }
  if (mode == "--stest" && argc >= 3) {
    // ROUND 50 (track thick): exact thickenability test (Round 46's thick_test, as in the Round 47/48 walks) on the
    // states of a walk checkpoint (lines "key<TAB>parent<TAB>how" after a header line) that the S^3-table lookup of
    // round49_thick_walkhits.py does not cover: states whose Whitehead graph is disconnected (SEPARABLE), has a cut
    // vertex (CUTVERTEX), or that have a one-letter relator (ONELETTER).  Options --from I --to J (state indices),
    // --all (test every state).  Output: every THICKENABLE / INCOMPLETE state with its index and parent, and counts.
    ifstream in(argv[2]); string ln; size_t from = 0, to = SIZE_MAX; bool all = false;
    for (int i = 3; i + 1 < argc; i++) { if (string(argv[i]) == "--from") from = atoll(argv[i + 1]); if (string(argv[i]) == "--to") to = atoll(argv[i + 1]); }
    for (int i = 3; i < argc; i++) if (string(argv[i]) == "--all") all = true;
    // --every K: test only every K-th ONELETTER state (a sample; ONELETTER states with a 2-connected graph are covered
    // by the table lookup when m <= the table's range)
    long long every = 1; for (int i = 3; i + 1 < argc; i++) if (string(argv[i]) == "--every") every = atoll(argv[i + 1]); long long onecount = 0;
    getline(in, ln); size_t idx = 0; map<string, long long> cnt; auto t0 = chrono::steady_clock::now();
    while (getline(in, ln)) { size_t me = idx++; if (me < from || me >= to) continue; if (ln.empty()) continue;
      string key = ln.substr(0, ln.find('\t')); vector<Word> R = parse_words(key);
      bool one = false; for (auto& w : R) if (w.size() == 1) one = true;
      int m[15], d[6]; wgraph(R, m, d); bool conn, cut; connectivity(m, d, conn, cut);
      string cls = !conn ? "SEPARABLE" : (cut ? "CUTVERTEX" : (one ? "ONELETTER" : "TWOCONN"));
      if (!all && cls == "TWOCONN") { cnt["skipped_TWOCONN"]++; continue; }
      if (!all && cls == "ONELETTER" && (onecount++ % every) != 0) { cnt["skipped_ONELETTER_sample"]++; continue; }
      if (one && !conn) cls = "SEPARABLE+ONELETTER";
      Result T = thick_test(R); string v = T.pos ? "THICKENABLE" : (T.incomplete ? "INCOMPLETE" : "NOT");
      cnt[cls + "/" + v]++;
      if (T.pos || T.incomplete) { printf("%s\t%zu\t%s\t%s\t%s\n", v.c_str(), me, cls.c_str(), ln.c_str(), T.desc.c_str()); fflush(stdout); } }
    printf("# stest %s: states read %zu, %.1fs\n", argv[2], idx, chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    for (auto& kv : cnt) printf("# %s %lld\n", kv.first.c_str(), kv.second);
    return 0;
  }
  fprintf(stderr, "usage: see header\n"); return 1;
}
