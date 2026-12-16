// Round 46 `stable` (research/round-46-stable.md, sections 2-4): a complete census of ALL-TWISTED special polyhedra with
// V vertices and V + 1 cells (chi = 1), by face pairings of V tetrahedra (the dual pseudo-triangulation T(P)).
//
// P is a special polyhedron with V vertices; T(P) has one tetrahedron per vertex, one face pairing per edge of the
// 1-skeleton G of P (a connected 4-regular multigraph, loops allowed), and one edge class per cell of P.  A cell is
// twisted (non-trivial T-bundle) iff its edge class is identified with itself reversed.  So the all-twisted P with
// chi(P) = 1 are exactly the face pairings with V + 1 edge classes, every one of them reversed.
//
// Search (per 1-skeleton G, its ends labelled once and for all): depth-first over the 2V face pairings, 6 gluing
// bijections each, with a union-find of the 6V tetrahedron edges carrying orientation parity.  Prunes (all exact):
//  (1) a class that closes without reversal (an untwisted cell) is never allowed;
//  (2) final #classes = C + #classes formed from the O open classes <= C + S + floor((O - S) / 2), where S counts the
//      open classes whose two free slots lie on the two faces of one unglued pair (only those can close alone);
//      prune if this is < V + 1;
//  (3) C <= V + 1, and C < V + 1 while open classes remain;
//  (4) lex-leader symmetry: local automorphisms of G (the flip of a loop's two face labels; the transposition of two
//      parallel edges at both ends) act on gluing vectors; a partial vector x is cut when a generator g provably gives
//      g(x) < x (first difference already assigned in both).  The lexicographic minimum of an orbit is never cut.
// Leaves are canonicalised (isomorphism signature: lexicographic minimum over all 24V starting labellings of a BFS
// relabelling; S4 includes reflections, so this is PL homeomorphism of P) and deduplicated per skeleton (the
// 1-skeleton is a homeomorphism invariant, so no deduplication across skeleta is needed).  For each class:
//  - acyclicity: |det| = 1 of the (V+1) x (V+1) exponent matrix of the cells over the non-tree edges of G;
//  - pi-corner system (Lemma 2.5 of round-45-stable): a pairing p(v) of the four ends at every vertex such that every
//    cell has a corner {a,b} at some v with {a,b} in p(v); exhaustive backtracking, every system found re-checked.
//
//   ./census skel V                         list the connected 4-regular multigraphs (loops allowed) on V vertices
//   ./census skel2 V                        the same with a refined canonical form (fast; ordered by short-cell richness)
//   ./census count V FILE [--tree]          number of covering pairing assignments per class (signature = last field);
//                                           --tree: also test for a rainbow spanning tree of the cell graph and
//                                           H_2(P; F_2) = 0, and tally the four combinations (Theorem B, section 1)
//   ./census canon V < ROWS                 refined canonical form of each adjacency matrix read from stdin
//   ./census enum V SKELFILE K OUT [--part r m] [--cells F]   enumerate on skeleton number K (1-based line of SKELFILE);
//                  --cells F: all-twisted classes with F cells instead of V + 1 (acyclicity is then not tested)
//                  (--part: only the subtrees below the second level whose choice index 6 k0 + k1 is r mod m)
// Output lines (OUT): "C <acyc 0/1> <pc 0/1> <mono> <bi> <lens> <code>" per class, then "END nodes leaves classes".
// A class line with pc = 0 is printed also to stderr ("NOPC").
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <unordered_set>
#include <algorithm>
#include <array>
#include <map>
#include <functional>
using namespace std;

static int V;
static int TF;  // target number of cells (edge classes); V + 1 unless --cells F is given
// ---------------------------------------------------------------- S4
static int S4[24][4];
static int S4inv[24];
static int S4mul[24][24];  // (a*b)(x) = a(b(x))
static int s4index(const int* p) {
  for (int k = 0; k < 24; k++)
    if (S4[k][0] == p[0] && S4[k][1] == p[1] && S4[k][2] == p[2] && S4[k][3] == p[3]) return k;
  return -1;
}
static void initS4() {
  int p[4] = {0, 1, 2, 3}, k = 0;
  do { memcpy(S4[k++], p, sizeof p); } while (next_permutation(p, p + 4));
  for (int a = 0; a < 24; a++) {
    int q[4];
    for (int x = 0; x < 4; x++) q[S4[a][x]] = x;
    S4inv[a] = s4index(q);
    for (int b = 0; b < 24; b++) {
      int r[4];
      for (int x = 0; x < 4; x++) r[x] = S4[a][S4[b][x]];
      S4mul[a][b] = s4index(r);
    }
  }
}
// tetrahedron edges {x,y}, x<y: 01 02 03 12 13 23
static int EIDX[4][4];
static int EV[6][2] = {{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}};
static int PAIRING[6] = {0, 1, 2, 2, 1, 0};  // {01|23}=0, {02|13}=1, {03|12}=2
static void initE() {
  for (int k = 0; k < 6; k++) { EIDX[EV[k][0]][EV[k][1]] = EIDX[EV[k][1]][EV[k][0]] = k; }
}

// ---------------------------------------------------------------- skeleta
static vector<vector<int>> skel_all;
static int A[12][12];
static bool connected_adj(int n, int M[12][12]) {
  int seen[12] = {0}, st[12], sp = 0;
  seen[0] = 1; st[sp++] = 0;
  int cnt = 1;
  while (sp) {
    int v = st[--sp];
    for (int w = 0; w < n; w++)
      if (w != v && M[v][w] && !seen[w]) { seen[w] = 1; cnt++; st[sp++] = w; }
  }
  return cnt == n;
}
// canonical form: lexicographically MAXIMAL row-by-row digit string over all vertex orders (FQW's D(A) convention)
static string canon_adj(int n, int M[12][12]) {
  vector<int> perm(n);
  for (int i = 0; i < n; i++) perm[i] = i;
  string best;
  do {
    string s;
    s.reserve(n * n);
    bool worse = false, better = best.empty();
    for (int i = 0; i < n && !worse; i++)
      for (int j = 0; j < n; j++) {
        char c = (char)('0' + M[perm[i]][perm[j]]);
        s.push_back(c);
        if (!better) {
          size_t k = s.size() - 1;
          if (c < best[k]) { worse = true; break; }
          if (c > best[k]) better = true;
        }
      }
    if (!worse && (better || s > best)) best = s;
  } while (next_permutation(perm.begin(), perm.end()));
  return best;
}
static unordered_set<string> skelset;
// a faster canonical form for V >= 8: vertices are first ranked by an iterated invariant (loops, multiplicities, and
// the ranks of the neighbours), then the lexicographically maximal row-by-row string is taken over the vertex orders
// that list the rank classes in increasing rank (all permutations inside each class).  This is a complete invariant
// (isomorphic graphs get equal strings and the string determines the graph), but its ordering is not FQW's D(A).
static string canon_adj_refined(int n, int M[12][12]) {
  vector<long long> rk(n, 0);
  for (int v = 0; v < n; v++) rk[v] = M[v][v];
  for (int it = 0; it < n; it++) {
    vector<pair<vector<long long>, int>> sig(n);
    for (int v = 0; v < n; v++) {
      vector<long long> x;
      x.push_back(rk[v]);
      vector<long long> nb;
      for (int w = 0; w < n; w++) if (w != v && M[v][w]) nb.push_back(M[v][w] * 1000003LL + rk[w]);
      sort(nb.begin(), nb.end());
      x.insert(x.end(), nb.begin(), nb.end());
      sig[v] = {x, v};
    }
    vector<vector<long long>> keys;
    for (auto& q : sig) keys.push_back(q.first);
    sort(keys.begin(), keys.end());
    keys.erase(unique(keys.begin(), keys.end()), keys.end());
    vector<long long> nr(n);
    for (int v = 0; v < n; v++) nr[v] = lower_bound(keys.begin(), keys.end(), sig[v].first) - keys.begin();
    bool same = true;
    for (int v = 0; v < n; v++) if (nr[v] != rk[v]) same = false;
    rk = nr;
    if (same && it > 0) break;
  }
  // classes in increasing rank; permute within classes (backtracking over positions)
  vector<int> byrank(n);
  for (int i = 0; i < n; i++) byrank[i] = i;
  sort(byrank.begin(), byrank.end(), [&](int a, int b) { return rk[a] < rk[b] || (rk[a] == rk[b] && a < b); });
  vector<int> cls(n);
  for (int i = 0; i < n; i++) cls[i] = (int)rk[byrank[i]];
  string best;
  vector<int> perm(n, -1), used(n, 0);
  string cur;
  // recursive search with prefix pruning
  function<void(int)> rec = [&](int pos) {
    if (pos == n) {
      if (best.empty() || cur > best) best = cur;
      return;
    }
    for (int v = 0; v < n; v++) {
      if (used[v] || rk[v] != cls[pos]) continue;
      perm[pos] = v; used[v] = 1;
      size_t old = cur.size();
      // append row pos (all columns 0..pos) entries M[perm[pos]][perm[j]] for j <= pos, and column entries
      for (int j = 0; j <= pos; j++) cur.push_back((char)('0' + M[v][perm[j]]));
      bool prune = false;
      if (!best.empty()) {
        int c = cur.compare(0, cur.size(), best, 0, cur.size());
        if (c < 0) prune = true;
      }
      if (!prune) rec(pos + 1);
      cur.resize(old);
      used[v] = 0;
    }
  };
  rec(0);
  string r;
  for (int i = 0; i < n; i++) r.push_back((char)('a' + cls[i]));
  return r + "|" + best;
}
static int deg[12];
static bool refined = false;
static void gen_skel(int n, int i, int j) {
  // fill A[i][j] for j >= i (row-major upper triangle; diagonal = 2 * loops)
  if (i == n) {
    if (connected_adj(n, A)) {
      string c = refined ? canon_adj_refined(n, A) : canon_adj(n, A);
      skelset.insert(c);
    }
    return;
  }
  if (j == n) {
    if (deg[i] != 4) return;
    gen_skel(n, i + 1, i + 1);
    return;
  }
  if (j == i) {
    for (int l = 0; 2 * l + deg[i] <= 4; l++) {
      A[i][i] = 2 * l; deg[i] += 2 * l;
      gen_skel(n, i, j + 1);
      deg[i] -= 2 * l; A[i][i] = 0;
    }
    return;
  }
  for (int m = 0; m + deg[i] <= 4 && m + deg[j] <= 4; m++) {
    A[i][j] = A[j][i] = m; deg[i] += m; deg[j] += m;
    gen_skel(n, i, j + 1);
    deg[i] -= m; deg[j] -= m; A[i][j] = A[j][i] = 0;
  }
}

// ---------------------------------------------------------------- the face-pairing search
struct GEdge { int v, i, w, j; };
static vector<GEdge> ged;       // 2V face pairings
static int pv[32][6];           // the 6 bijections for each pairing: S4 index with phi(i) = j
static int npv[64];
static int partnerOf[12][4][2]; // (tet, face) -> (gedge index, side)
// classes of tetrahedron edges with orientation parity: explicit member lists (find is O(1); merges move the smaller
// class and are undone in reverse order)
static int croot[96], cpar[96];
static int memb[96][96], msz[96];
static int K, C;
struct Undo { int kind, a, b, q; };  // kind 0: class a (old root) appended to class b with parity flip q; kind 1: closure
static vector<Undo> undo;
static inline int findp(int x, int& p) { p = cpar[x]; return croot[x]; }
static int order_[32];
int choice[32];
static long long nodes = 0, leaves = 0;
static unordered_set<string> seen;
static FILE* out;
static int partR = -1, partM = 1;
static vector<int> treeEdge;  // 1 if gedge is in the spanning tree
static int ntree_col[32];

static inline void undo_one() {
  Undo u = undo.back(); undo.pop_back();
  if (u.kind == 0) {
    int ra = u.b, rb = u.a, cnt = msz[rb];
    for (int t = 0; t < cnt; t++) { int y = memb[rb][t]; croot[y] = rb; cpar[y] ^= u.q; }
    msz[ra] -= cnt;
    K++;
  } else C--;
}
static bool glue(int m, int k, size_t& mark) {
  // apply bijection k of pairing m; returns false (after rollback) if a class closes untwisted
  mark = undo.size();
  const GEdge& g = ged[m];
  const int* ph = S4[pv[m][k]];
  for (int e = 0; e < 6; e++) {
    int x = EV[e][0], y = EV[e][1];
    if (x == g.i || y == g.i) continue;
    int fx = ph[x], fy = ph[y];
    int a = 6 * g.v + e, b = 6 * g.w + EIDX[fx][fy];
    int p = fx > fy ? 1 : 0;
    int pa, pb;
    int ra = findp(a, pa), rb = findp(b, pb);
    if (ra != rb) {
      if (msz[ra] < msz[rb]) { swap(ra, rb); }
      int q = pa ^ pb ^ p;
      int cnt = msz[rb];
      for (int t = 0; t < cnt; t++) { int z = memb[rb][t]; croot[z] = ra; cpar[z] ^= q; memb[ra][msz[ra]++] = z; }
      undo.push_back({0, rb, ra, q});
      K--;
    } else {
      if ((pa ^ pb ^ p) == 0) {  // untwisted closure
        while (undo.size() > mark) undo_one();
        return false;
      }
      C++;
      undo.push_back({1, 0, 0, 0});
    }
  }
  return true;
}
static void unglue(size_t mark) {
  while (undo.size() > mark) undo_one();
}
// ---- local symmetries of the labelled skeleton (loop flips, transpositions of parallel edges): lex-leader pruning.
// For a generator g (per-tetrahedron relabellings alpha_v), g maps edge m to gedge_[g][m] and choice k of m to
// gmap_[g][m][k].  Requiring x <= g(x) (lexicographically, in search order) for every generator is sound: the
// lexicographic minimum of every orbit of the automorphism group passes.  Classes are still deduplicated by the
// canonical code, so the generators need not generate the whole group.
static int ngen = 0;
static int gedge_[64][32], gmap_[64][32][6], ginv_[64][32];
static int posof[32];
static int depth_now;
static bool lex_ok(int depth) {
  for (int gi = 0; gi < ngen; gi++) {
    for (int d = 0; d < 2 * V; d++) {
      int m = order_[d];
      int mp = ginv_[gi][m];
      if (d >= depth || posof[mp] >= depth) break;
      extern int choice[32];
      int gx = gmap_[gi][mp][choice[mp]];
      if (choice[m] < gx) break;
      if (choice[m] > gx) return false;
    }
  }
  return true;
}
static bool bound_ok(int depth) {
  int O = K - C;
  if (C > TF) return false;
  if (O > 0 && C >= TF) return false;
  if (O == 0) return K == TF;
  if (C + O < TF) return false;
  if (C + O / 2 >= TF) return true;  // S + floor((O - S) / 2) >= floor(O / 2) for every S
  // S: open classes with one free slot on each face of an unglued pair
  int S = 0;
  for (int d = depth; d < 2 * V; d++) {
    const GEdge& g = ged[order_[d]];
    int ra[3], rb[3], na = 0, nb = 0;
    for (int e = 0; e < 6; e++) {
      int x = EV[e][0], y = EV[e][1], p;
      if (x != g.i && y != g.i) ra[na++] = findp(6 * g.v + e, p);
      if (x != g.j && y != g.j) rb[nb++] = findp(6 * g.w + e, p);
    }
    for (int s = 0; s < 3; s++) {
      int ca = 0, cb = 0;
      bool first = true;
      for (int t = 0; t < s; t++) if (ra[t] == ra[s]) first = false;
      if (!first) continue;
      for (int t = 0; t < 3; t++) { if (ra[t] == ra[s]) ca++; if (rb[t] == ra[s]) cb++; }
      if (ca == 1 && cb == 1) S++;
    }
  }
  if (C + S + (O - S) / 2 < TF) return false;
  return true;
}

// full gluing table for canonical form: for tet t, face f: partner tet, S4 index of phi (phi(f) = partner face)
static int gtet[12][4], gperm[12][4];
static void build_table() {
  for (int m = 0; m < 2 * V; m++) {
    const GEdge& g = ged[m];
    int k = pv[m][choice[m]];
    gtet[g.v][g.i] = g.w; gperm[g.v][g.i] = k;
    gtet[g.w][g.j] = g.v; gperm[g.w][g.j] = S4inv[k];
  }
}
static string canon_code() {
  string best;
  int newidx[12], sig[12], ord[12];
  for (int s = 0; s < V; s++)
    for (int pi = 0; pi < 24; pi++) {
      for (int t = 0; t < V; t++) newidx[t] = -1;
      newidx[s] = 0; sig[s] = pi; ord[0] = s;
      int nn = 1;
      string code;
      code.reserve(4 * V);
      bool worse = false, better = best.empty();
      for (int q = 0; q < V && !worse; q++) {
        int t = ord[q];
        int siginv = S4inv[sig[t]];
        for (int fn = 0; fn < 4; fn++) {
          int f = S4[siginv][fn];
          int w = gtet[t][f], ph = gperm[t][f];
          if (newidx[w] < 0) {
            newidx[w] = nn; ord[nn++] = w;
            sig[w] = S4mul[sig[t]][S4inv[ph]];
          }
          int psi = S4mul[S4mul[sig[w]][ph]][siginv];
          unsigned char c = (unsigned char)(newidx[w] * 24 + psi);
          code.push_back((char)c);
          if (!better) {
            unsigned char bc = (unsigned char)best[code.size() - 1];
            if (c > bc) { worse = true; break; }
            if (c < bc) better = true;
          }
        }
      }
      if (!worse && (better || code < best)) best = code;
    }
  return best;
}
// cells: trace edge classes as cycles of (tet, tet-edge) incidences
static vector<vector<pair<int, int>>> cells;      // (tet, tet-edge index)
static vector<vector<pair<int, int>>> cellsteps;  // (gedge, sign)
static void trace_cells() {
  cells.clear(); cellsteps.clear();
  static int used[12][6];
  memset(used, 0, sizeof used);
  for (int t0 = 0; t0 < V; t0++)
    for (int e0 = 0; e0 < 6; e0++) {
      if (used[t0][e0]) continue;
      vector<pair<int, int>> cyc, steps;
      int t = t0, e = e0;
      // the two faces containing e: labels not in e
      int x = EV[e][0], y = EV[e][1];
      int fa = -1;
      for (int f = 0; f < 4; f++) if (f != x && f != y) { fa = f; break; }
      int exitf = fa;
      while (true) {
        used[t][e] = 1;
        cyc.push_back({t, e});
        // exit through face exitf of tet t
        int w = gtet[t][exitf], ph = gperm[t][exitf];
        int jf = S4[ph][exitf];
        // which gedge, and sign
        int m = partnerOf[t][exitf][0], side = partnerOf[t][exitf][1];
        steps.push_back({m, side == 0 ? +1 : -1});
        int nx = S4[ph][EV[e][0]], ny = S4[ph][EV[e][1]];
        int ne = EIDX[nx][ny];
        // other face of w containing ne
        int nf = -1;
        for (int f = 0; f < 4; f++) if (f != nx && f != ny && f != jf) { nf = f; break; }
        t = w; e = ne; exitf = nf;
        if (t == t0 && e == e0) break;
      }
      cells.push_back(cyc);
      cellsteps.push_back(steps);
    }
}
static int det_abs_is_one() {
  int n = (int)cells.size();
  int ncol = 0;
  for (int m = 0; m < 2 * V; m++) if (!treeEdge[m]) ncol++;
  if (ncol != n) return 0;
  __int128 M[16][16];
  for (int r = 0; r < n; r++) for (int c = 0; c < n; c++) M[r][c] = 0;
  for (int r = 0; r < n; r++)
    for (auto& st : cellsteps[r]) if (!treeEdge[st.first]) M[r][ntree_col[st.first]] += st.second;
  // Bareiss
  __int128 prev = 1;
  int sign = 1;
  for (int k = 0; k < n - 1; k++) {
    if (M[k][k] == 0) {
      int r = k + 1;
      while (r < n && M[r][k] == 0) r++;
      if (r == n) return 0;
      for (int c = 0; c < n; c++) swap(M[k][c], M[r][c]);
      sign = -sign;
    }
    for (int i = k + 1; i < n; i++)
      for (int j = k + 1; j < n; j++) M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) / prev;
    prev = M[k][k];
  }
  __int128 d = M[n - 1][n - 1];
  return (d == 1 || d == -1) ? 1 : 0;
}
// pi-corner system: choose pairing per vertex; every cell must contain (v, e) with PAIRING[e] = pair(v)
static int pcv[12];
static vector<vector<pair<int, int>>> opts;  // per cell: distinct (v, pairing)
static bool pc_dfs() {
  // pick the uncovered cell with the fewest live options
  int bestc = -1, bestn = 99;
  for (size_t c = 0; c < opts.size(); c++) {
    bool cov = false;
    int live = 0;
    for (auto& o : opts[c]) {
      if (pcv[o.first] == o.second) { cov = true; break; }
      if (pcv[o.first] < 0) live++;
    }
    if (cov) continue;
    if (live == 0) return false;
    if (live < bestn) { bestn = live; bestc = (int)c; }
  }
  if (bestc < 0) return true;
  for (auto& o : opts[bestc]) {
    if (pcv[o.first] >= 0) continue;
    pcv[o.first] = o.second;
    if (pc_dfs()) return true;
    pcv[o.first] = -1;
  }
  return false;
}
static int has_pc() {
  opts.clear();
  for (auto& cyc : cells) {
    vector<pair<int, int>> o;
    for (auto& ie : cyc) o.push_back({ie.first, PAIRING[ie.second]});
    sort(o.begin(), o.end());
    o.erase(unique(o.begin(), o.end()), o.end());
    opts.push_back(o);
  }
  for (int v = 0; v < V; v++) pcv[v] = -1;
  if (!pc_dfs()) return 0;
  // re-check: one corner per cell at a chosen pairing => at most 2 chosen corners per vertex, opposite
  for (auto& cyc : cells) {
    bool ok = false;
    for (auto& ie : cyc) if (pcv[ie.first] == PAIRING[ie.second]) ok = true;
    if (!ok) { fprintf(stderr, "PC RECHECK FAILED\n"); exit(3); }
  }
  return 1;
}
static long long nclass = 0, nacyc = 0, nacyc_nopc = 0, nall_nopc = 0;
static void leaf() {
  leaves++;
  build_table();
  string code = canon_code();
  if (seen.count(code)) return;
  seen.insert(code);
  nclass++;
  trace_cells();
  if ((int)cells.size() != TF) { fprintf(stderr, "CELL COUNT MISMATCH\n"); exit(4); }
  int acyc = (TF == V + 1) ? det_abs_is_one() : 0;
  int pc = has_pc();
  int mono = 0, bi = 0;
  vector<int> lens;
  for (auto& c : cells) { lens.push_back((int)c.size()); if (c.size() == 1) mono++; if (c.size() == 2) bi++; }
  sort(lens.begin(), lens.end());
  if (acyc) nacyc++;
  if (!pc) { nall_nopc++; if (acyc) nacyc_nopc++; }
  fprintf(out, "C %d %d %d %d ", acyc, pc, mono, bi);
  for (size_t k = 0; k < lens.size(); k++) fprintf(out, "%s%d", k ? "," : "", lens[k]);
  fprintf(out, " ");
  for (unsigned char ch : code) fprintf(out, "%d.", (int)ch);
  fprintf(out, "\n");
  if (!pc) {
    fprintf(stderr, "NOPC acyc=%d mono=%d bi=%d code=", acyc, mono, bi);
    for (unsigned char ch : code) fprintf(stderr, "%d.", (int)ch);
    fprintf(stderr, "\n");
  }
}
static void dfs(int depth) {
  nodes++;
  if (depth == 2 * V) {
    if (K == TF && C == TF) leaf();
    return;
  }
  int m = order_[depth];
  for (int k = 0; k < 6; k++) {
    if (depth == 1 && partR >= 0 && ((choice[order_[0]] * 6 + k) % partM) != partR) continue;
    size_t mark;
    if (!glue(m, k, mark)) continue;
    choice[m] = k;
    if (lex_ok(depth + 1) && bound_ok(depth + 1)) dfs(depth + 1);
    unglue(mark);
  }
}

static void setup_skeleton(const string& adj) {
  int n = V;
  int M[12][12];
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) M[i][j] = adj[i * n + j] - '0';
  ged.clear();
  int nextend[12] = {0};
  for (int i = 0; i < n; i++)
    for (int j = i; j < n; j++) {
      int mult = (i == j) ? M[i][i] / 2 : M[i][j];
      for (int r = 0; r < mult; r++) {
        GEdge g;
        g.v = i; g.i = nextend[i]++;
        g.w = j; g.j = nextend[j]++;
        ged.push_back(g);
      }
    }
  for (int i = 0; i < n; i++) if (nextend[i] != 4) { fprintf(stderr, "bad degree\n"); exit(2); }
  if ((int)ged.size() != 2 * n) { fprintf(stderr, "bad edge count\n"); exit(2); }
  for (int m = 0; m < 2 * n; m++) {
    const GEdge& g = ged[m];
    partnerOf[g.v][g.i][0] = m; partnerOf[g.v][g.i][1] = 0;
    partnerOf[g.w][g.j][0] = m; partnerOf[g.w][g.j][1] = 1;
    int c = 0;
    for (int k = 0; k < 24; k++) if (S4[k][g.i] == g.j) pv[m][c++] = k;
    npv[m] = c;
  }
  // spanning tree (BFS from vertex 0), columns for non-tree edges
  treeEdge.assign(2 * n, 0);
  {
    int pr[12];
    for (int i = 0; i < n; i++) pr[i] = i;
    auto f = [&](int x) { while (pr[x] != x) x = pr[x]; return x; };
    for (int m = 0; m < 2 * n; m++) {
      int a = f(ged[m].v), b = f(ged[m].w);
      if (a != b) { pr[a] = b; treeEdge[m] = 1; }
    }
    int col = 0;
    for (int m = 0; m < 2 * n; m++) if (!treeEdge[m]) ntree_col[m] = col++;
  }
  // search order: greedily take the pairing touching the most already-touched tetrahedra (loops first)
  vector<int> used(2 * n, 0), touched(n, 0);
  for (int d = 0; d < 2 * n; d++) {
    int best = -1, bs = -1;
    for (int m = 0; m < 2 * n; m++) {
      if (used[m]) continue;
      int s = touched[ged[m].v] + touched[ged[m].w] + (ged[m].v == ged[m].w ? 3 : 0);
      if (d == 0) s = (ged[m].v == 0 ? 10 : 0) + (ged[m].v == ged[m].w ? 3 : 0);
      if (s > bs) { bs = s; best = m; }
    }
    used[best] = 1; order_[d] = best;
    touched[ged[best].v] = 1; touched[ged[best].w] = 1;
  }
  for (int x = 0; x < 6 * n; x++) { croot[x] = x; cpar[x] = 0; memb[x][0] = x; msz[x] = 1; }
  K = 6 * n; C = 0;
  undo.clear();
  for (int d = 0; d < 2 * n; d++) posof[order_[d]] = d;
  // generators
  ngen = 0;
  auto add_gen = [&](vector<int> alpha) {  // alpha[v] = S4 index (new label = alpha(old label))
    int gi = ngen;
    for (int m = 0; m < 2 * n; m++) {
      const GEdge& g = ged[m];
      int av = alpha[g.v], aw = alpha[g.w];
      int ni = S4[av][g.i], nj = S4[aw][g.j];
      // find the stored edge with ends (g.v, ni) and (g.w, nj)
      int mp = -1, rev = 0;
      for (int m2 = 0; m2 < 2 * n; m2++) {
        const GEdge& h = ged[m2];
        if (h.v == g.v && h.i == ni && h.w == g.w && h.j == nj) { mp = m2; rev = 0; break; }
        if (h.v == g.w && h.i == nj && h.w == g.v && h.j == ni) { mp = m2; rev = 1; break; }
      }
      if (mp < 0) { fprintf(stderr, "generator does not preserve the face pairing\n"); exit(5); }
      gedge_[gi][m] = mp;
      ginv_[gi][mp] = m;
      for (int k = 0; k < 6; k++) {
        int ph = pv[m][k];
        int psi = S4mul[S4mul[aw][ph]][S4inv[av]];
        if (rev) psi = S4inv[psi];
        int kk = -1;
        for (int t = 0; t < 6; t++) if (pv[mp][t] == psi) kk = t;
        if (kk < 0) { fprintf(stderr, "generator maps a gluing outside the pairing\n"); exit(5); }
        gmap_[gi][m][k] = kk;
      }
    }
    ngen++;
  };
  auto transp = [&](int a, int b) { int q[4] = {0, 1, 2, 3}; q[a] = b; q[b] = a; return s4index(q); };
  for (int m = 0; m < 2 * n; m++) {
    const GEdge& g = ged[m];
    if (g.v == g.w) {  // loop flip
      vector<int> alpha(n, 0);
      alpha[g.v] = transp(g.i, g.j);
      add_gen(alpha);
    }
    for (int m2 = m + 1; m2 < 2 * n; m2++) {
      const GEdge& h = ged[m2];
      if (g.v != g.w && h.v == g.v && h.w == g.w) {  // parallel edges: transpose them
        vector<int> alpha(n, 0);
        alpha[g.v] = transp(g.i, h.i);
        alpha[g.w] = transp(g.j, h.j);
        add_gen(alpha);
      }
    }
  }
}

int main(int argc, char** argv) {
  initS4(); initE();
  if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
  string mode = argv[1];
  V = atoi(argv[2]);
  if (mode == "skel2") {
    // V >= 8: refined canonical form; prints the adjacency matrices (rows separated by spaces), one per skeleton,
    // sorted by decreasing (number of loops, multi-edge excess) and then by the canonical string
    refined = true;
    memset(A, 0, sizeof A); memset(deg, 0, sizeof deg);
    gen_skel(V, 0, 0);
    vector<pair<pair<int, int>, string>> v;
    for (auto& s2 : skelset) {
      string body = s2.substr(s2.find('|') + 1);
      // rebuild the matrix from the lower-triangular row strings: row i has i+1 entries M[i][0..i]
      int M[12][12];
      int p = 0;
      for (int i = 0; i < V; i++) for (int j = 0; j <= i; j++) { M[i][j] = M[j][i] = body[p++] - '0'; }
      int loops = 0, excess = 0;
      for (int i = 0; i < V; i++) { loops += M[i][i] / 2; for (int j = i + 1; j < V; j++) if (M[i][j] > 1) excess += M[i][j] - 1; }
      string mat;
      for (int i = 0; i < V; i++) { if (i) mat += " "; for (int j = 0; j < V; j++) mat.push_back((char)('0' + M[i][j])); }
      v.push_back({{-(loops + excess), -loops}, mat});
    }
    sort(v.begin(), v.end());
    for (auto& x : v) printf("%s\n", x.second.c_str());
    fprintf(stderr, "V=%d: %zu skeleta\n", V, v.size());
    return 0;
  }
  if (mode == "canon") {
    // canon V: reads adjacency matrices (V rows of V digits, separated by spaces, one matrix per line) from stdin and
    // prints each in the refined canonical form, in the format of skel2 (used to locate a skeleton in census/skel8.txt)
    refined = true;
    char buf[4096];
    while (fgets(buf, sizeof buf, stdin)) {
      int M[12][12];
      memset(M, 0, sizeof M);
      int i = 0, j = 0;
      for (char* q = buf; *q && i < V; q++) {
        if (*q >= '0' && *q <= '9') { M[i][j] = *q - '0'; if (++j == V) { j = 0; i++; } }
      }
      if (i < V) continue;
      string s2 = canon_adj_refined(V, M);
      string body = s2.substr(s2.find('|') + 1);
      int C[12][12];
      int p = 0;
      for (int a = 0; a < V; a++) for (int b = 0; b <= a; b++) { C[a][b] = C[b][a] = body[p++] - '0'; }
      for (int a = 0; a < V; a++) { if (a) printf(" "); for (int b = 0; b < V; b++) printf("%d", C[a][b]); }
      printf("\n");
    }
    return 0;
  }
  if (mode == "skel") {
    memset(A, 0, sizeof A); memset(deg, 0, sizeof deg);
    gen_skel(V, 0, 0);
    vector<string> v(skelset.begin(), skelset.end());
    sort(v.begin(), v.end(), greater<string>());
    for (auto& s : v) {
      for (int i = 0; i < V; i++) { if (i) printf(" "); printf("%s", s.substr(i * V, V).c_str()); }
      printf("\n");
    }
    fprintf(stderr, "V=%d: %zu skeleta\n", V, v.size());
    return 0;
  }
  if (mode == "count") {
    // count V ACYCFILE: for every class (signature in the last field of each line), the exact number of pairing
    // assignments (3^V) covering every cell; prints a histogram and the classes with the fewest
    FILE* f = fopen(argv[3], "r");
    static char line[4096];
    map<long long, long long> hist;
    long long minc = -1, ncl = 0, notree = 0, tally[4] = {0, 0, 0, 0};
    bool treecount = (argc > 4 && !strcmp(argv[4], "--tree"));
    vector<string> tight;
    while (fgets(line, sizeof line, f)) {
      char* last = nullptr;
      for (char* tok = strtok(line, " \n"); tok; tok = strtok(nullptr, " \n")) last = tok;
      if (!last) continue;
      vector<int> e;
      int cur = 0;
      bool any = false;
      for (char* q = last; *q; q++) {
        if (*q == '.') { e.push_back(cur); cur = 0; any = false; }
        else { cur = cur * 10 + (*q - '0'); any = true; }
      }
      if (any) e.push_back(cur);
      if ((int)e.size() != 4 * V) { fprintf(stderr, "bad signature\n"); return 2; }
      for (int t = 0; t < V; t++)
        for (int fc = 0; fc < 4; fc++) { gtet[t][fc] = e[4 * t + fc] / 24; gperm[t][fc] = e[4 * t + fc] % 24; }
      int m = 0;
      for (int t = 0; t < V; t++)
        for (int fc = 0; fc < 4; fc++) {
          int w = gtet[t][fc], jf = S4[gperm[t][fc]][fc];
          if (make_pair(t, fc) < make_pair(w, jf)) {
            partnerOf[t][fc][0] = m; partnerOf[t][fc][1] = 0;
            partnerOf[w][jf][0] = m; partnerOf[w][jf][1] = 1;
            m++;
          }
        }
      trace_cells();
      // F_2-acyclicity: rank over F_2 of the cell boundaries on the non-tree edges (H_2(P;F_2) = 0 iff full rank)
      int f2acyc = 0;
      {
        int ne = 2 * V, pr2[12];
        for (int t = 0; t < V; t++) pr2[t] = t;
        auto fd2 = [&](int x) { while (pr2[x] != x) x = pr2[x]; return x; };
        vector<int> intree(ne, 0), col(ne, -1);
        // endpoints of gedge index q: recover from partnerOf
        vector<int> ea(ne, -1), eb(ne, -1);
        for (int t = 0; t < V; t++) for (int fc = 0; fc < 4; fc++) {
          int q = partnerOf[t][fc][0];
          if (partnerOf[t][fc][1] == 0) ea[q] = t; else eb[q] = t;
        }
        int nc = 0;
        for (int q = 0; q < ne; q++) { int x = fd2(ea[q]), y = fd2(eb[q]); if (x != y) { pr2[x] = y; intree[q] = 1; } else col[q] = nc++; }
        vector<unsigned> rows;
        for (auto& st : cellsteps) {
          unsigned r = 0;
          for (auto& x : st) if (!intree[x.first]) r ^= 1u << col[x.first];
          rows.push_back(r);
        }
        int rk = 0;
        for (int bit = 0; bit < nc; bit++) {
          int piv = -1;
          for (int i = rk; i < (int)rows.size(); i++) if (rows[i] >> bit & 1) { piv = i; break; }
          if (piv < 0) continue;
          swap(rows[rk], rows[piv]);
          for (int i = 0; i < (int)rows.size(); i++) if (i != rk && (rows[i] >> bit & 1)) rows[i] ^= rows[rk];
          rk++;
        }
        f2acyc = (nc == (int)cells.size() && rk == nc) ? 1 : 0;
      }
      // options per cell as bitmasks over (v, pairing)
      vector<vector<pair<int, int>>> op;
      for (auto& cyc : cells) {
        vector<pair<int, int>> o;
        for (auto& ie : cyc) o.push_back({ie.first, PAIRING[ie.second]});
        op.push_back(o);
      }
      long long cnt = 0, tcnt = 0;
      int a[12];
      int tot = 1;
      for (int v = 0; v < V; v++) tot *= 3;
      for (int code = 0; code < tot; code++) {
        int c = code;
        for (int v = 0; v < V; v++) { a[v] = c % 3; c /= 3; }
        bool ok = true;
        for (auto& o : op) {
          bool cov = false;
          for (auto& x : o) if (a[x.first] == x.second) { cov = true; break; }
          if (!cov) { ok = false; break; }
        }
        cnt += ok;
        if (ok && treecount) {
          // do the chosen opposite pairs connect all cells (a rainbow spanning tree of the cell graph)?
          int pr[16];
          int nc = (int)cells.size();
          for (int q = 0; q < nc; q++) pr[q] = q;
          auto fd = [&](int x) { while (pr[x] != x) x = pr[x]; return x; };
          int comps = nc;
          for (int v = 0; v < V; v++) {
            int ca = -1, cb = -1;
            for (int q = 0; q < nc; q++)
              for (auto& ie : cells[q])
                if (ie.first == v && PAIRING[ie.second] == a[v]) { if (ca < 0) ca = q; else cb = q; }
            if (ca >= 0 && cb >= 0) { int x = fd(ca), y = fd(cb); if (x != y) { pr[x] = y; comps--; } }
          }
          if (comps == 1) tcnt++;
        }
      }
      hist[cnt]++;
      if (treecount) { if (tcnt == 0) notree++; tally[f2acyc * 2 + (tcnt > 0 ? 1 : 0)]++; }
      ncl++;
      if (minc < 0 || cnt < minc) { minc = cnt; tight.clear(); }
      if (cnt == minc && tight.size() < 50) tight.push_back(string(last));
    }
    printf("# %lld classes; histogram of the number of covering pairing assignments (of 3^%d):\n", ncl, V);
    for (auto& h : hist) printf("%lld %lld\n", h.first, h.second);
    if (treecount) {
      printf("# classes without a rainbow spanning tree (one pairing per vertex whose opposite pairs connect all cells): %lld\n", notree);
      printf("# F2-acyclic with tree %lld, F2-acyclic without tree %lld, not F2-acyclic with tree %lld, not F2-acyclic without tree %lld\n",
             tally[3], tally[2], tally[1], tally[0]);
    }
    printf("# fewest: %lld, e.g.\n", minc);
    for (auto& t : tight) printf("TIGHT %s\n", t.c_str());
    return 0;
  }
  if (mode == "enum") {
    const char* skf = argv[3];
    int K1 = atoi(argv[4]);
    const char* outfn = argv[5];
    for (int a = 6; a < argc; a++)
      if (!strcmp(argv[a], "--part")) { partR = atoi(argv[a + 1]); partM = atoi(argv[a + 2]); }
    TF = V + 1;
    for (int a = 6; a < argc; a++)
      if (!strcmp(argv[a], "--cells")) TF = atoi(argv[a + 1]);
    FILE* f = fopen(skf, "r");
    char line[512];
    int ln = 0;
    string adj;
    while (fgets(line, sizeof line, f)) {
      ln++;
      if (ln == K1) {
        for (char* p = line; *p; p++) if (*p >= '0' && *p <= '9') adj.push_back(*p);
        break;
      }
    }
    fclose(f);
    if ((int)adj.size() != V * V) { fprintf(stderr, "skeleton %d not found\n", K1); return 2; }
    setup_skeleton(adj);
    out = fopen(outfn, "w");
    dfs(0);
    fprintf(out, "END nodes=%lld leaves=%lld classes=%lld acyclic=%lld nopc=%lld acyclic_nopc=%lld gens=%d\n", nodes, leaves,
            nclass, nacyc, nall_nopc, nacyc_nopc, ngen);
    fclose(out);
    fprintf(stderr, "skel %d: nodes=%lld leaves=%lld classes=%lld acyclic=%lld nopc=%lld acyclic_nopc=%lld\n", K1, nodes,
            leaves, nclass, nacyc, nall_nopc, nacyc_nopc);
    return 0;
  }
  return 1;
}
