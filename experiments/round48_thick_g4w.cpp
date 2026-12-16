// round48_thick_g4w.cpp -- Round 48, track thick.  Written for this round.
//
// GENUS-G FORWARD ENUMERATION OF HEEGAARD DIAGRAMS WITH WHITEHEAD-MINIMAL, NON-SEPARABLE READING, AND THE WAVES OF
// EVERY ENUMERATED DIAGRAM (W_G; research/round-48-thick.md).  G is a compile-time constant (-DGG=3 or -DGG=4).
//
// Letters 0..2G-1 = x X y Y z Z w W (capitals = inverses).  Holes of the alpha-cut sphere S: 2g (side "+") and 2g+1.
// Whitehead graph: a cyclic corner "a b" gives the edge inv(a) -- b (convention of experiments/round47_thick_g3x.cpp).
//
// Method (the genus-3 method of experiments/round47_thick_g3x.cpp, written for any G):
//   * skeleta: all 2-connected loopless plane multigraphs on the 2G holes without empty digon faces and with at most
//     EMAX edges, generated from cycles by ears (a path through new vertices, or a chord, inside a face; every
//     2-connected plane graph has such an ear decomposition starting from any of its cycles), deduplicated at every
//     level by a canonical code over the G! 2^G signed permutations of the holes and mirror image;
//   * band weights (total = |alpha cap beta| <= LMAX), degree balance d(2g) = d(2g+1), Whitehead minimality by the cut
//     formula, every twist; trace; keep systems of exactly G curves with exponent-sum determinant +-1;
//   * every traced diagram gets the wave analysis of the beta-cut sphere S' (as analyze_embedding in
//     experiments/round48_thick_g3w.cpp): faces of S' = domains (Euler checked); a HOT wave = a face with two corners at
//     one hole J; its Lemma-W type is n' = number of holes on the side of the other copy of J (n' + n'' = 2G - 1); a
//     wave of type n' multiplies a relator by min(n' - 1, n'') <= G - 1 conjugates; n' = 2G - 2 (n'' = 1) is a
//     pi-reduction;
//   * orbits: union-find of the length-preserving Whitehead moves inside the set of found minimal multiwords (moves
//     leaving the set are counted: by Zieschang there must be none);
//   * per orbit: embeddings, wave-free embeddings, the set of wave types, pi-descent (recursive pi-reductions at the
//     level-set members, memoised), and the list of orbits all of whose diagrams are wave-free.
// Validation: with -DGG=3 the program must reproduce experiments/round48_thick_g3w.cpp --enum (orbit keys, counts,
// wave-free-only orbits, type masks).
// Build: g++ -O2 -std=c++17 -DGG=4 -o g4w round48_thick_g4w.cpp
// Usage: g4w --skeleta EMAX            (count skeleta)
//        g4w --enum LMAX OUT [--emax E] (OUT.orbits.tsv, OUT.wavefree_orbits.tsv, OUT.wave_samples.tsv, OUT.summary.json)
//        g4w --orbit < lines "name w1,w2,...,wG"   (minimal length, orbit key, level set, pi-descent)
#include <bits/stdc++.h>
using namespace std;
#ifndef GG
#define GG 4
#endif
static const int G = GG, NH = 2 * GG, NP = NH * (NH - 1) / 2;
typedef vector<int> Word;
static const char LC[8] = {'x', 'X', 'y', 'Y', 'z', 'Z', 'w', 'W'};
static inline int INV(int l) { return l ^ 1; }
static int lnum(char c) { for (int i = 0; i < NH; i++) if (LC[i] == c) return i; return -1; }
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
static vector<Word> parse_words(string line) { for (char& c : line) if (c == '\t' || c == ',') c = ' '; stringstream ss(line); string a; vector<Word> ws; while (ss >> a) ws.push_back(cyc_reduce(s2w(a))); return ws; }
static vector<array<int, NH>> SPs;   // signed permutations of the generators (letter maps)
static void init_sp() {
  vector<int> perm(G); iota(perm.begin(), perm.end(), 0);
  do { for (int s = 0; s < (1 << G); s++) { array<int, NH> m; for (int g = 0; g < G; g++) { int im = 2 * perm[g] ^ ((s >> g) & 1); m[2 * g] = im; m[2 * g + 1] = INV(im); } SPs.push_back(m); } } while (next_permutation(perm.begin(), perm.end()));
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
// Whitehead automorphisms (a, A): b -> (a^-1 if b^-1 in A) b (a if b in A); A a proper non-empty subset of the letters
// other than a, a^-1 (the full set gives conjugation)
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
static vector<pair<int, int>> WHS; static vector<int> WHCUT;
static int PU[NP], PV[NP], PIDX[NH][NH];
static void init_all() {
  init_sp();
  int k = 0; for (int a = 0; a < NH; a++) for (int b = a + 1; b < NH; b++) { PU[k] = a; PV[k] = b; PIDX[a][b] = PIDX[b][a] = k; k++; }
  for (int a = 0; a < NH; a++) { vector<int> others; for (int l = 0; l < NH; l++) if ((l >> 1) != (a >> 1)) others.push_back(l);
    int no = others.size(); for (int s = 1; s < (1 << no) - 1; s++) { int A = 0; for (int q = 0; q < no; q++) if (s >> q & 1) A |= 1 << others[q]; WHS.push_back({a, A}); } }
  for (auto& wa : WHS) { int S = 0; int A2 = wa.second | (1 << wa.first); for (int l = 0; l < NH; l++) if (A2 >> l & 1) S |= 1 << INV(l); WHCUT.push_back(S); }
}
static void wgraph(const vector<Word>& ws, int m[NP], int d[NH]) {
  for (int p = 0; p < NP; p++) m[p] = 0; for (int v = 0; v < NH; v++) d[v] = 0;
  for (auto& w : ws) { int n = w.size(); for (int i = 0; i < n; i++) { int a = INV(w[i]), b = w[(i + 1) % n]; if (a == b) continue; m[PIDX[a][b]]++; d[a]++; d[b]++; } }
}
static inline int cutval(const int m[NP], int S) { int c = 0; for (int p = 0; p < NP; p++) if (((S >> PU[p]) ^ (S >> PV[p])) & 1) c += m[p]; return c; }
static inline int wh_delta(const int m[NP], const int d[NH], int i) { return cutval(m, WHCUT[i]) - d[WHS[i].first]; }
static bool is_minimal_graph(const int m[NP], const int d[NH]) { for (size_t i = 0; i < WHS.size(); i++) if (wh_delta(m, d, i) < 0) return false; return true; }
static vector<Word> wh_minimise(vector<Word> ws) {
  for (;;) {
    for (auto& w : ws) if (w.empty()) return ws;
    int m[NP], d[NH]; wgraph(ws, m, d);
    int best = 0, bi = -1; for (size_t i = 0; i < WHS.size(); i++) { int dl = wh_delta(m, d, i); if (dl < best) { best = dl; bi = i; } }
    if (bi < 0) return ws;
    int L0 = total_len(ws);
    for (auto& w : ws) w = wh_apply(WHS[bi].first, WHS[bi].second, w);
    if (total_len(ws) != L0 + best) { fprintf(stderr, "cut formula mismatch\n"); exit(3); }
  }
}
static bool level_set(const vector<Word>& start, vector<vector<Word>>& out, vector<string>& keys, int cap) {
  out.clear(); keys.clear(); unordered_set<string> seen; string k0 = full_key(start); seen.insert(k0); out.push_back(start); keys.push_back(k0);
  for (size_t q = 0; q < out.size(); q++) {
    int m[NP], d[NH]; wgraph(out[q], m, d);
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
static long long detG(const vector<Word>& ws) {     // Bareiss fraction-free determinant of the exponent matrix
  long long M[8][8] = {}; int n = G; for (int i = 0; i < n; i++) for (int l : ws[i]) M[i][l >> 1] += (l & 1) ? -1 : 1;
  long long sign = 1, prev = 1;
  for (int k = 0; k < n - 1; k++) {
    if (M[k][k] == 0) { int r = -1; for (int i = k + 1; i < n; i++) if (M[i][k] != 0) { r = i; break; } if (r < 0) return 0; for (int j = 0; j < n; j++) swap(M[k][j], M[r][j]); sign = -sign; }
    for (int i = k + 1; i < n; i++) for (int j = k + 1; j < n; j++) M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev;
    prev = M[k][k];
  }
  return sign * M[n - 1][n - 1];
}

// ================================================================================================ pi-descent
static void pi_reductions(const vector<Word>& R, vector<vector<Word>>& out) {
  out.clear(); int n = R.size();
  for (int j = 0; j < n; j++) for (int k = 0; k < n; k++) if (j != k) {
    const Word& A = R[j]; int m = A.size(), nk = R[k].size(); if (nk >= m) continue;
    for (int sg = 0; sg < 2; sg++) { Word B = sg ? inverse(R[k]) : R[k];
      for (int s0 = 0; s0 < m; s0++) for (int r = 0; r < nk; r++) { bool ok = true; for (int q = 0; q < nk && ok; q++) if (A[(s0 + q) % m] != B[(r + q) % nk]) ok = false; if (!ok) continue;
        Word v; for (int q = nk; q < m; q++) v.push_back(A[(s0 + q) % m]); v = cyc_reduce(v); if (v.empty()) continue;
        vector<Word> N = R; N[j] = v; out.push_back(N); } }
  }
}
static unordered_map<string, int> DESC_MEMO;
static int descend_rec(const vector<Word>& P, int depth) {
  vector<Word> R = wh_minimise(P); for (auto& w : R) if (w.empty()) return 0;
  if (total_len(R) == (int)R.size()) return 1;
  string k = full_key(R); auto it = DESC_MEMO.find(k); if (it != DESC_MEMO.end()) return it->second;
  if (depth > 200) return 0;
  vector<vector<Word>> reps; vector<string> keys; level_set(R, reps, keys, 64);
  int res = 0;
  for (auto& Rr : reps) { vector<vector<Word>> nx; pi_reductions(Rr, nx); for (auto& N : nx) if (descend_rec(N, depth + 1)) { res = 1; break; } if (res) break; }
  DESC_MEMO[k] = res; return res;
}

// ================================================================================================ plane maps
struct PMap { int E = 0; vector<int> ev, sg; };   // ev[d] = vertex of dart d, sg[d] = counter-clockwise successor at it
static vector<array<int, NH>> HOLEPERM;
static void faces_of(const PMap& M, vector<vector<int>>& F) {
  int D = 2 * M.E; vector<char> seen(D, 0); F.clear();
  for (int d = 0; d < D; d++) if (!seen[d]) { vector<int> f; int a = d; do { seen[a] = 1; f.push_back(a); a = M.sg[a ^ 1]; } while (a != d); F.push_back(f); }
}
static vector<int> best_code_buf;
static vector<int> map_code(const PMap& M, const array<int, NH>& lab, bool mirror, const vector<int>& sgi, const vector<int>& bound) {
  int D = 2 * M.E; int v0 = -1, lv0 = 1 << 20;
  for (int d = 0; d < D; d++) { int l = lab[M.ev[d]]; if (l < lv0) { lv0 = l; v0 = M.ev[d]; } }
  vector<int> best = bound; bool have = !best.empty();
  vector<int> num(D), order(D), code; code.reserve(3 * D);
  for (int s = 0; s < D; s++) if (M.ev[s] == v0) {
    fill(num.begin(), num.end(), -1); int cnt = 0; num[s] = cnt; order[cnt++] = s; code.clear(); bool worse = false, better = !have;
    for (int i = 0; i < D; i++) {
      int d = order[i]; int a = mirror ? sgi[d] : M.sg[d]; int b = d ^ 1;
      if (num[a] < 0) { num[a] = cnt; order[cnt++] = a; } if (num[b] < 0) { num[b] = cnt; order[cnt++] = b; }
      int c3[3] = {lab[M.ev[d]], num[a], num[b]};
      for (int t = 0; t < 3; t++) { code.push_back(c3[t]); if (!better) { size_t p = code.size() - 1; if (code[p] < best[p]) better = true; else if (code[p] > best[p]) { worse = true; break; } } }
      if (worse) break;
    }
    if (!worse && better) { best = code; have = true; }
  }
  return best;
}
static string map_canon(const PMap& M) {
  int D = 2 * M.E; vector<int> sgi(D); for (int d = 0; d < D; d++) sgi[M.sg[d]] = d;
  vector<int> best;
  for (auto& lab : HOLEPERM) for (int mir = 0; mir < 2; mir++) best = map_code(M, lab, mir, sgi, best);
  string s; s.reserve(best.size() + 1); s += char(M.E); for (int v : best) s += char(v + 1); return s;
}
// unlabelled canonical code (vertex names ignored): minimum over all start darts and both orientations
static string ucanon(const PMap& M) {
  int D = 2 * M.E; vector<int> sgi(D); for (int d = 0; d < D; d++) sgi[M.sg[d]] = d;
  vector<int> best, num(D), order(D), code; code.reserve(2 * D); bool have = false;
  for (int mir = 0; mir < 2; mir++) for (int s = 0; s < D; s++) {
    fill(num.begin(), num.end(), -1); int cnt = 0; num[s] = cnt; order[cnt++] = s; code.clear(); bool worse = false, better = !have;
    for (int i = 0; i < D; i++) { int d = order[i]; int a = mir ? sgi[d] : M.sg[d]; int b = d ^ 1;
      if (num[a] < 0) { num[a] = cnt; order[cnt++] = a; } if (num[b] < 0) { num[b] = cnt; order[cnt++] = b; }
      int c2[2] = {num[a], num[b]};
      for (int t = 0; t < 2; t++) { code.push_back(c2[t]); if (!better) { size_t p = code.size() - 1; if (code[p] < best[p]) better = true; else if (code[p] > best[p]) { worse = true; break; } } }
      if (worse) break; }
    if (!worse && better) { best = code; have = true; } }
  string r; r += char(M.E); for (int v : best) r += char(v + 1); return r;
}
static int nverts(const PMap& M) { int mx = -1; for (int d = 0; d < 2 * M.E; d++) mx = max(mx, M.ev[d]); return mx + 1; }
// all 2-connected plane maps on all NH holes with E <= EMAX, no loops, no empty digon faces, up to signed permutations
// of the holes and mirror image.  Step 1: unlabelled maps (vertices 0..k-1) from cycles by ears, deduplicated by the
// unlabelled code; step 2: hole labels = one labelling per perfect matching of the NH vertices into G pairs (the orbits
// of labellings under the signed permutations are exactly the perfect matchings), deduplicated by the labelled code.
static bool NODEDUP = false;
static vector<PMap> gen_skeleta(int EMAX) {
  vector<PMap> ufinals; unordered_set<string> ufseen;
  int maxears = EMAX - NH; vector<PMap> finals; if (maxears < 0) return finals;
  vector<vector<PMap>> lev(maxears + 2);
  for (int k = 2; k <= NH; k++) { PMap M; M.E = k; M.ev.assign(2 * k, 0); M.sg.assign(2 * k, 0);
    for (int e = 0; e < k; e++) { M.ev[2 * e] = e; M.ev[2 * e + 1] = (e + 1) % k; }
    for (int e = 0; e < k; e++) { int a = 2 * e, b = 2 * ((e + k - 1) % k) + 1; M.sg[a] = b; M.sg[b] = a; }
    lev[0].push_back(M); }
  for (int le = 0; le <= maxears; le++) {
    unordered_set<string> nseen;
    for (auto& M : lev[le]) {
      int nv = nverts(M);
      vector<vector<int>> F; faces_of(M, F);
      if (nv == NH) { bool dig = false; for (auto& f : F) if (f.size() == 2) dig = true;
        if (!dig && M.E <= EMAX) { string c = ucanon(M); if (ufseen.insert(c).second) ufinals.push_back(M); } }
      if (le == maxears) continue;
      int remv = NH - nv;
      for (auto& f : F) { int n = f.size();
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
          int ci = M.ev[f[(i + 1) % n]], cj = M.ev[f[(j + 1) % n]]; if (ci == cj) continue;
          for (int kk = 0; kk <= remv; kk++) {
            if (le + 1 == maxears && remv - kk > 0) continue;
            if (M.E + kk + 1 > EMAX) continue;
            PMap N = M; int E0 = M.E; N.E = E0 + kk + 1; N.ev.resize(2 * N.E); N.sg.resize(2 * N.E);
            vector<int> verts; verts.push_back(ci); for (int x = 0; x < kk; x++) verts.push_back(nv + x); verts.push_back(cj);
            for (int e = 0; e <= kk; e++) { N.ev[2 * (E0 + e)] = verts[e]; N.ev[2 * (E0 + e) + 1] = verts[e + 1]; }
            for (int e = 0; e < kk; e++) { int a = 2 * (E0 + e) + 1, b = 2 * (E0 + e + 1); N.sg[a] = b; N.sg[b] = a; }
            int p = 2 * E0, q = 2 * (E0 + kk) + 1; int di = f[i] ^ 1, dj = f[j] ^ 1;
            N.sg[p] = M.sg[di]; N.sg[di] = p; N.sg[q] = M.sg[dj]; N.sg[dj] = q;
            string c = ucanon(N); if (nseen.insert(c).second) lev[le + 1].push_back(N); } } }
    }
    fprintf(stderr, "ear level %d: %zu unlabelled maps; unlabelled finals so far %zu\n", le + 1, lev[le + 1].size(), ufinals.size());
  }
  // labellings by perfect matchings
  vector<vector<pair<int, int>>> matchings; { vector<pair<int, int>> cur; function<void(int)> rec = [&](int used) {
      if (used == (1 << NH) - 1) { matchings.push_back(cur); return; }
      int a = __builtin_ctz(~used); for (int b = a + 1; b < NH; b++) if (!(used >> b & 1)) { cur.push_back({a, b}); rec(used | 1 << a | 1 << b); cur.pop_back(); } };
    rec(0); }
  unordered_set<string> fseen;
  for (auto& U : ufinals) for (auto& mt : matchings) {
    int lab[NH]; for (int g = 0; g < G; g++) { lab[mt[g].first] = 2 * g; lab[mt[g].second] = 2 * g + 1; }
    PMap M = U; for (auto& v : M.ev) v = lab[v];
    if (NODEDUP) { finals.push_back(M); continue; }      // --nodedup: keep every labelling (duplicates only repeat traces)
    string c = map_canon(M); if (fseen.insert(c).second) finals.push_back(M); }
  fprintf(stderr, "unlabelled skeleta %zu, labelled skeleta %zu (matchings %zu)\n", ufinals.size(), finals.size(), matchings.size());
  return finals;
}

// ================================================================================================ waves of a diagram
struct WaveInfo { bool ok = true; bool wave = false; int mask = 0; int anomaly = 0; int faces = 0; string why; string sample[NH]; };
static WaveInfo analyze_embedding(const int d[NH], const int off[NH + 1], const vector<int>& arcH, const vector<int>& arcP, const int tw[G], bool samples) {
  WaveInfo W;
  int L = 0; for (int g = 0; g < G; g++) L += d[2 * g];
  int cbase[G + 1]; cbase[0] = 0; for (int g = 0; g < G; g++) cbase[g + 1] = cbase[g] + d[2 * g];
  vector<int> cj(L, -1), ci(L, -1), cdir(L, 0), clen; vector<Word> cword;
  vector<char> vis(off[NH], 0);
  for (int h = 0; h < NH; h++) for (int p = 0; p < d[h]; p++) {
    if (vis[off[h] + p]) continue;
    vector<int> cs, ds; Word w; int ch = h, cp = p; int guard = 0;
    do { vis[off[ch] + cp] = 1; int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd;
         int c, dir; if (!(ch & 1)) { c = cbase[g] + cp; dir = 1; } else { c = cbase[g] + q; dir = -1; }
         cs.push_back(c); ds.push_back(dir); w.push_back(ch);
         int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2;
         if (++guard > 4 * L + 8) { W.ok = false; W.why = "trace"; return W; }
    } while (!(ch == h && cp == p));
    if (cj[cs[0]] >= 0) continue;
    int j = clen.size();
    for (size_t i = 0; i < cs.size(); i++) { if (cj[cs[i]] >= 0) { W.ok = false; W.why = "crossing"; return W; } cj[cs[i]] = j; ci[cs[i]] = i; cdir[cs[i]] = ds[i]; }
    clen.push_back(cs.size()); cword.push_back(w);
  }
  if ((int)clen.size() != G) { W.ok = false; W.why = "curves"; return W; }
  int D = 2 * L; vector<int> dv(D), dpos(D); vector<vector<int>> at(NH);
  for (int j = 0; j < G; j++) { at[2 * j].assign(clen[j], -1); at[2 * j + 1].assign(clen[j], -1); }
  for (int g = 0; g < G; g++) { int dd = d[2 * g];
    for (int p = 0; p < dd; p++) { int a = cbase[g] + p; int c0 = a, c1 = cbase[g] + (p + 1) % dd;
      int s0 = cdir[c0] == 1 ? 1 : 0, s1 = cdir[c1] == 1 ? 0 : 1; int ends[2][2] = {{c0, s0}, {c1, s1}};
      for (int e = 0; e < 2; e++) { int c = ends[e][0], s = ends[e][1]; int j = cj[c], n = clen[j], i = ci[c];
        int v = 2 * j + s, pos = s == 1 ? i : n - 1 - i; int dart = 2 * a + e;
        if (at[v][pos] >= 0) { W.ok = false; W.why = "rotation"; return W; }
        at[v][pos] = dart; dv[dart] = v; dpos[dart] = pos; } } }
  auto sigma = [&](int e) { int v = dv[e]; int n = at[v].size(); return at[v][(dpos[e] + 1) % n]; };
  vector<char> fseen(D, 0); vector<vector<pair<int, int>>> faces;
  for (int e0 = 0; e0 < D; e0++) if (!fseen[e0]) { vector<pair<int, int>> cr; int e = e0; int guard = 0;
    do { fseen[e] = 1; int f = e ^ 1; cr.push_back({dv[f], dpos[f]}); e = sigma(f); if (++guard > D + 2) { W.ok = false; W.why = "face"; return W; } } while (e != e0);
    faces.push_back(cr); }
  W.faces = faces.size();
  if (NH - L + W.faces != 2) { W.ok = false; W.why = "euler"; return W; }
  vector<array<int, NH>> comp(NH);
  for (int v = 0; v < NH; v++) { int par[NH]; for (int u = 0; u < NH; u++) par[u] = u;
    auto fd = [&](int a) { while (par[a] != a) a = par[a]; return a; };
    for (int a = 0; a < L; a++) { int u1 = dv[2 * a], u2 = dv[2 * a + 1]; if (u1 == v || u2 == v) continue; par[fd(u1)] = fd(u2); }
    for (int u = 0; u < NH; u++) comp[v][u] = fd(u); }
  for (auto& cr : faces) { int nc = cr.size();
    for (int x = 0; x < nc; x++) for (int y = x + 1; y < nc; y++) {
      if (cr[x].first != cr[y].first) continue;
      int v = cr[x].first; int k1 = min(cr[x].second, cr[y].second), k2 = max(cr[x].second, cr[y].second);
      if (k1 == k2) { W.anomaly++; W.mask |= 1; continue; }
      W.wave = true;
      int n = at[v].size(); int att1 = 0, att2 = 0; bool bad = false;
      for (int k = 0; k < n; k++) { bool inA1 = (k > k1 && k <= k2); int e = at[v][k]; int o = e ^ 1; int w = dv[o];
        if (w == v) { int k3 = dpos[o]; bool inA1b = (k3 > k1 && k3 <= k2); if (inA1 != inA1b) bad = true; continue; }
        (inA1 ? att1 : att2) |= 1 << comp[v][w]; }
      if (att1 & att2) bad = true;
      int X1 = 0, X2 = 0; for (int u = 0; u < NH; u++) if (u != v) { int r = 1 << comp[v][u]; if (att1 & r) X1 |= 1 << u; else if (att2 & r) X2 |= 1 << u; else bad = true; }
      int vb = v ^ 1; int side1 = (X1 >> vb) & 1; int np = __builtin_popcount(side1 ? X1 : X2), npp = NH - 1 - np;
      int bit = 0; if (!bad && np >= 2 && npp >= 1) bit = np;
      if (bit == 0) W.anomaly++;
      W.mask |= 1 << bit;
      if (samples && bit && W.sample[bit].empty()) {
        int j = v >> 1, s = v & 1; vector<char> inB(n, 0);
        for (int k = 0; k < n; k++) { bool inA1 = (k > k1 && k <= k2); int i = s == 1 ? k : n - 1 - k; inB[i] = (inA1 == (bool)side1); }
        int i0 = -1; for (int i = 0; i < n; i++) if (inB[i] && !inB[(i + n - 1) % n]) { i0 = i; break; }
        Word u; if (i0 >= 0) for (int t = 0; t < n && inB[(i0 + t) % n]; t++) u.push_back(cword[j][(i0 + t) % n]);
        vector<Word> nw = cword; nw[j] = cyc_reduce(u); W.sample[bit] = tstr(cword) + ">" + tstr(nw); }
    } }
  return W;
}
static string map_witness(const PMap& M, const vector<int>& wt, const int tw[G]) {
  int E = M.E, D = 2 * E; vector<int> relab(D); string ps = "pairs=";
  for (int k = 0; k < E; k++) { int u = M.ev[2 * k], v = M.ev[2 * k + 1]; int p = PIDX[u][v];
    if (u < v) { relab[2 * k] = 2 * k; relab[2 * k + 1] = 2 * k + 1; } else { relab[2 * k] = 2 * k + 1; relab[2 * k + 1] = 2 * k; }
    ps += (k ? "." : "") + to_string(p) + ":" + to_string(wt[k]); }
  string rs = " rot=";
  for (int v = 0; v < NH; v++) { int d0 = -1; for (int dd = 0; dd < D; dd++) if (M.ev[dd] == v) { d0 = dd; break; }
    rs += (v ? "|" : ""); if (d0 < 0) continue; int a = d0; bool first = true; do { rs += (first ? "" : ",") + to_string(relab[a]); first = false; a = M.sg[a]; } while (a != d0); }
  string ts = " t="; for (int g = 0; g < G; g++) ts += (g ? "," : "") + to_string(tw[g]);
  return ps + rs + ts;
}
static bool two_connected(const PMap& M) {
  int adj[NH][NH] = {}; for (int e = 0; e < M.E; e++) { int u = M.ev[2 * e], v = M.ev[2 * e + 1]; adj[u][v] = adj[v][u] = 1; }
  for (int skip = -1; skip < NH; skip++) { int st = skip == 0 ? 1 : 0; int vis[NH] = {}; vis[st] = 1; vector<int> q{st};
    while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < NH; v++) if (v != skip && adj[u][v] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
    for (int v = 0; v < NH; v++) if (v != skip && !vis[v]) return false; }
  return true;
}
struct MWWave { long long nemb = 0, nfree = 0, nbad = 0, anom = 0; int mask = 0; string freewit, wavewit[NH], wsample[NH]; };
static int UF_find(vector<int>& p, int a) { while (p[a] != a) { p[a] = p[p[a]]; a = p[a]; } return a; }

int main(int argc, char** argv) {
  init_all();
  for (auto& P : SPs) { array<int, NH> lab; for (int h = 0; h < NH; h++) lab[h] = P[h]; HOLEPERM.push_back(lab); }
  string mode = argc >= 2 ? argv[1] : "";
  for (int i = 1; i < argc; i++) if (string(argv[i]) == "--nodedup") NODEDUP = true;
  if (mode == "--skeleta" && argc >= 3) {
    int EMAX = atoi(argv[2]); auto t0 = chrono::steady_clock::now(); vector<PMap> S = gen_skeleta(EMAX);
    map<int, int> byE; int nc = 0; for (auto& M : S) { byE[M.E]++; if (!two_connected(M)) nc++; }
    printf("G=%d EMAX=%d skeleta %zu (not 2-connected: %d) by E:", G, EMAX, S.size(), nc); for (auto& kv : byE) printf(" %d:%d", kv.first, kv.second);
    printf(" (%.1fs)\n", chrono::duration<double>(chrono::steady_clock::now() - t0).count()); return 0;
  }
  if (mode == "--orbit") {
    string line;
    while (getline(cin, line)) { if (line.empty() || line[0] == '#') continue;
      string name = "-", pr = line; if (line.find(' ') != string::npos) { name = line.substr(0, line.find(' ')); pr = line.substr(line.find(' ') + 1); }
      vector<Word> ws = parse_words(pr); vector<Word> mn = wh_minimise(ws); vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(mn, reps, keys, 4000);
      string key = *min_element(keys.begin(), keys.end()); int dsc = descend_rec(mn, 0);
      printf("%s start_len %d minlen %d key %s levelset %zu%s det %lld pi_descent %s\n", name.c_str(), total_len(ws), total_len(mn), key.c_str(), reps.size(), ok ? "" : "+", detG(mn), dsc ? "DESCENDS" : "STUCK"); fflush(stdout); }
    return 0;
  }
  if (mode == "--enum" && argc >= 4) {
    int LMAX = atoi(argv[2]); string pre = argv[3]; int EMAX = min(LMAX, 3 * NH - 6);
    for (int i = 4; i + 1 < argc; i++) if (string(argv[i]) == "--emax") EMAX = min(EMAX, atoi(argv[i + 1]));
    auto t0 = chrono::steady_clock::now();
    vector<PMap> SK = gen_skeleta(EMAX);
    fprintf(stderr, "skeleta: %zu (%.1fs)\n", SK.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    unordered_map<string, int> mw_index; vector<vector<Word>> mws; vector<string> mwdiag, mwkey; unordered_map<string, MWWave> MWW; map<string, long long> BADWHY;
    long long ntrace = 0, nsys = 0, nweights = 0, nminw = 0, nskel = 0;
    for (auto& M : SK) {
      if (!two_connected(M)) continue; nskel++;
      int E = M.E, D = 2 * E; vector<int> wt(E, 1);
      function<void(int, int)> rec = [&](int e, int used) {
        if (e == E) {
          int d[NH] = {}; for (int k = 0; k < E; k++) { d[M.ev[2 * k]] += wt[k]; d[M.ev[2 * k + 1]] += wt[k]; }
          for (int g = 0; g < G; g++) if (d[2 * g] != d[2 * g + 1]) return;
          nweights++;
          int m[NP] = {}; for (int k = 0; k < E; k++) m[PIDX[M.ev[2 * k]][M.ev[2 * k + 1]]] += wt[k];
          if (!is_minimal_graph(m, d)) return;
          nminw++;
          int L = 0; for (int g = 0; g < G; g++) L += d[2 * g];
          int off[NH + 1]; off[0] = 0; for (int v = 0; v < NH; v++) off[v + 1] = off[v] + d[v];
          vector<int> arcH(off[NH]), arcP(off[NH]), start(D, 0);
          for (int v = 0; v < NH; v++) { int d0 = -1; for (int dd = 0; dd < D; dd++) if (M.ev[dd] == v) { d0 = dd; break; } int pos = 0, a = d0; do { start[a] = pos; pos += wt[a >> 1]; a = M.sg[a]; } while (a != d0); }
          for (int k = 0; k < E; k++) { int u = M.ev[2 * k], v = M.ev[2 * k + 1], w = wt[k]; for (int j = 0; j < w; j++) { int pu = start[2 * k] + j, pv = start[2 * k + 1] + (w - 1 - j); arcH[off[u] + pu] = v; arcP[off[u] + pu] = pv; arcH[off[v] + pv] = u; arcP[off[v] + pv] = pu; } }
          vector<int> vis(off[NH], 0); int stamp = 0; int tw[G] = {};
          for (;;) {
            stamp++; ntrace++; vector<Word> cyc; bool bad = false;
            for (int h = 0; h < NH && !bad; h++) for (int p = 0; p < d[h] && !bad; p++) { if (vis[off[h] + p] == stamp) continue; Word cw; int ch = h, cp = p;
              do { vis[off[ch] + cp] = stamp; cw.push_back(ch); if ((int)cw.size() > L - (G - 1)) { bad = true; break; } int g = ch >> 1, dd = d[ch]; int q = ((tw[g] - cp) % dd + dd) % dd; int h1 = ch ^ 1; int h2 = arcH[off[h1] + q], p2 = arcP[off[h1] + q]; ch = h2; cp = p2; } while (!(ch == h && cp == p));
              if (bad) break; cyc.push_back(cw); if ((int)cyc.size() > 2 * G) bad = true; }
            if (!bad && (int)cyc.size() == 2 * G) {
              vector<Word> ws, ks; for (auto& c : cyc) { Word k = canon_cyc(c); bool dup = false; for (auto& z : ks) if (z == k) dup = true; if (!dup) { ks.push_back(k); ws.push_back(c); } }
              if ((int)ws.size() == G) { nsys++;
                long long dt = detG(ws);
                if (dt == 1 || dt == -1) {
                  string fk = full_key(ws);
                  WaveInfo WI = analyze_embedding(d, off, arcH, arcP, tw, true); MWWave& MR = MWW[fk]; MR.nemb++;
                  if (!WI.ok) { MR.nbad++; BADWHY[WI.why]++; }
                  else { MR.anom += WI.anomaly; MR.mask |= WI.mask;
                    if (!WI.wave) { MR.nfree++; if (MR.freewit.empty()) MR.freewit = tstr(ws) + "\t" + map_witness(M, wt, tw); }
                    else for (int b = 0; b < NH; b++) if ((WI.mask >> b & 1) && MR.wavewit[b].empty()) { MR.wavewit[b] = tstr(ws) + "\t" + map_witness(M, wt, tw); MR.wsample[b] = WI.sample[b].empty() ? "-" : WI.sample[b]; } }
                  if (!mw_index.count(fk)) { mw_index[fk] = mws.size(); mws.push_back(parse_words(fk)); mwkey.push_back(fk); mwdiag.push_back(tstr(ws) + "\t" + map_witness(M, wt, tw)); }
                } } }
            int g = 0; while (g < G) { tw[g]++; if (tw[g] < d[2 * g]) break; tw[g] = 0; g++; } if (g == G) break;
          }
          return;
        }
        for (int w = 1; used + w + (E - e - 1) <= LMAX; w++) { wt[e] = w; rec(e + 1, used + w); }
      };
      rec(0, 0);
    }
    fprintf(stderr, "traces %lld, 2-connected skeleta %lld, balanced weights %lld, minimal %lld, %d-curve systems %lld, det+-1 minimal multiwords %zu (%.1fs)\n", ntrace, nskel, nweights, nminw, G, nsys, mws.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
    size_t N = mws.size(); vector<int> par(N); iota(par.begin(), par.end(), 0); long long missing = 0;
    for (size_t i = 0; i < N; i++) { int m[NP], d[NH]; wgraph(mws[i], m, d);
      for (size_t a = 0; a < WHS.size(); a++) { if (wh_delta(m, d, a) != 0) continue; vector<Word> im; bool empty = false; for (auto& w : mws[i]) { im.push_back(wh_apply(WHS[a].first, WHS[a].second, w)); if (im.back().empty()) empty = true; }
        if (empty) continue; string k = full_key(im); auto it = mw_index.find(k); if (it == mw_index.end()) { missing++; continue; }
        int r1 = UF_find(par, i), r2 = UF_find(par, it->second); if (r1 != r2) par[r1] = r2; } }
    map<int, vector<int>> comps; for (size_t i = 0; i < N; i++) comps[UF_find(par, i)].push_back(i);
    vector<tuple<int, string, vector<int>>> orbs;
    for (auto& kv : comps) { string best; int bi = -1; for (int i : kv.second) if (best.empty() || mwkey[i] < best) { best = mwkey[i]; bi = i; } orbs.push_back({total_len(mws[bi]), best, kv.second}); }
    sort(orbs.begin(), orbs.end());
    fprintf(stderr, "orbits %zu, level moves leaving the set %lld\n", orbs.size(), missing);
    FILE* fo = fopen((pre + ".orbits.tsv").c_str(), "w");
    fprintf(fo, "# key\tminlen\tmembers\tpi_descends\tembeddings\twave_free_embeddings\tbad\tanomalies\ttype_mask(bit n' = a wave of type (n', 2G-1-n'); bit 0 = anomaly)\tmembers_with_wave\tdiagram(tuple,witness)\n");
    FILE* fw = fopen((pre + ".wavefree_orbits.tsv").c_str(), "w"); FILE* fx = fopen((pre + ".wave_samples.tsv").c_str(), "w");
    map<int, map<string, long long>> stats;
    for (auto& O : orbs) { int mlen = get<0>(O); const string& key = get<1>(O); const vector<int>& idx = get<2>(O);
      int dsc = descend_rec(parse_words(key), 0);
      long long nemb = 0, nfree = 0, nbad = 0, anom = 0; int mask = 0, memw = 0; string freewit, ww[NH], wsm[NH];
      for (int i : idx) { auto it = MWW.find(mwkey[i]); if (it == MWW.end()) continue; MWWave& MR = it->second;
        nemb += MR.nemb; nfree += MR.nfree; nbad += MR.nbad; anom += MR.anom; mask |= MR.mask; if (MR.nemb > MR.nfree + MR.nbad) memw++;
        if (freewit.empty()) freewit = MR.freewit; for (int b = 0; b < NH; b++) if (ww[b].empty() && !MR.wavewit[b].empty()) { ww[b] = MR.wavewit[b]; wsm[b] = MR.wsample[b]; } }
      auto& S = stats[mlen]; S["orbits"]++; S[dsc ? "pi_descends" : "pi_stuck"]++; S["embeddings"] += nemb; S["wave_free_embeddings"] += nfree;
      if (nbad) S["orbits_with_bad_embeddings"]++; if (anom) S["orbits_with_anomalies"]++; if (nfree) S["orbits_with_a_wave_free_embedding"]++;
      if (memw == 0) S["orbits_ONLY_wave_free"]++;
      int pib = 1 << (2 * G - 2); if (mask & pib) S["has_pi_type"]++; else if (mask & ~1) S["waves_but_no_pi_type"]++;
      int mc = 0; for (int b = 2; b <= 2 * G - 2; b++) if (mask >> b & 1) { int c = min(b - 1, 2 * G - 1 - b); if (mc == 0 || c < mc) mc = c; }
      if (mc) S["min_conjugates_" + to_string(mc)]++;
      fprintf(fo, "%s\t%d\t%zu\t%d\t%lld\t%lld\t%lld\t%lld\t%d\t%d\t%s\n", key.c_str(), mlen, idx.size(), dsc, nemb, nfree, nbad, anom, mask, memw, mwdiag[idx[0]].c_str());
      if (memw == 0) fprintf(fw, "%s\t%d\t%zu\t%lld\t%d\t%s\n", key.c_str(), mlen, idx.size(), nemb, dsc, freewit.c_str());
      for (int b = 0; b < NH; b++) if (!ww[b].empty()) fprintf(fx, "%s\t%d\t%d\t%s\t%s\n", key.c_str(), mlen, b, ww[b].c_str(), wsm[b].c_str()); }
    fclose(fo); fclose(fw); fclose(fx);
    for (auto& kv : BADWHY) fprintf(stderr, "bad embeddings (%s): %lld\n", kv.first.c_str(), kv.second);
    FILE* fs = fopen((pre + ".summary.json").c_str(), "w");
    fprintf(fs, "{\n  \"G\": %d,\n  \"LMAX\": %d,\n  \"EMAX\": %d,\n  \"skeleta\": %zu,\n  \"traces\": %lld,\n  \"balanced_weight_vectors\": %lld,\n  \"minimal_weight_vectors\": %lld,\n  \"curve_systems\": %lld,\n  \"det_pm1_minimal_multiwords\": %zu,\n  \"level_moves_leaving_set\": %lld,\n  \"orbits\": %zu,\n  \"by_minlen\": {\n",
            G, LMAX, EMAX, SK.size(), ntrace, nweights, nminw, nsys, N, missing, orbs.size());
    bool f1 = true; for (auto& kv : stats) { fprintf(fs, "%s    \"%d\": {", f1 ? "" : ",\n", kv.first); f1 = false; bool f2 = true; for (auto& s : kv.second) { fprintf(fs, "%s\"%s\": %lld", f2 ? "" : ", ", s.first.c_str(), s.second); f2 = false; } fprintf(fs, "}"); }
    fprintf(fs, "\n  },\n  \"seconds\": %.1f\n}\n", chrono::duration<double>(chrono::steady_clock::now() - t0).count()); fclose(fs);
    printf("done: %zu orbits\n", orbs.size()); return 0;
  }
  fprintf(stderr, "usage: see header\n"); return 1;
}
