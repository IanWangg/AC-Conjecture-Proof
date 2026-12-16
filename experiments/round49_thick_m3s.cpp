// round49_thick_m3s.cpp -- Round 49, track thick.  Written for this round.
//
// M3 SHORTENING STEPS AT A GENUS-3 ORBIT.  For a balanced presentation <x,y,z | r1,r2,r3> (letters x X y Y z Z,
// capitals = inverses) with Whitehead-minimal total length m, the program lists every
//   * one-conjugate step   r_i <- cyc( rot(r_i) . rot(r_j)^{+-1} )                         (j != i), and every
//   * two-conjugate step   r_i <- cyc( rot(w) . rot(r_l)^{+-1} ),  w = cyc(rot(r_i) . rot(r_j)^{+-1})   (j, l != i,
//                          j == l allowed; w of any length)
// taken at EVERY member of the Whitehead level set of the orbit, whose result has Whitehead-minimal length m' < m
// (the product is minimised by Whitehead automorphisms).  These are exactly the step types of Round 47's M3 (R47
// section 4.4, `--twostep`), except that the decrease is measured after minimisation (R47 asked |new r_i| < |r_i|).
// Each target is reduced to its orbit key (minimum of the signed-permutation key over the Whitehead level set, the key
// of experiments/round48_thick_g3w.cpp) and looked up in classification tables (output of `g3w --classify`:
// key<TAB>m<TAB>S3|NONS3|UNKNOWN<TAB>reason).  Targets: BASIS (length 3), S3 / NONS3 / UNKNOWN (table), SEP (Whitehead
// graph not connected: stabilised genus-2 triple; then pi-descent is tried: SEP+ = descends to the basis, SEP- = not),
// OUT (connected, not in the tables: not a minimal genus-3 Heegaard reading, or beyond the tables' range).
//
// The primitives (cyclic words, Whitehead automorphisms with the cut formula, level sets, full and orbit keys,
// pi-reductions) are copied from experiments/round48_thick_g3w.cpp (Round 48, track thick; itself a copy of
// experiments/round47_thick_g3x.cpp), so the orbit keys are identical to those of the Round 48 tables.
//
// Usage: m3s --steps TABLE1[,TABLE2...] [--one] [--levelcap N] [--show K] < IN
//   IN: lines "[name] r1,r2,r3" (or "key<TAB>m..." rows; only the first field containing commas is used).
//   --one: one-conjugate steps only.  --show K: print up to K explicit steps per target class (default 3).
//   Output: a summary line per input ("ORBIT name key m=.. members=.. one: S3=.. NONS3=.. ... two: ...") and lines
//   "STEP name kind class target_key m' : member  ->  new triple  (i, j, sign, rotations)".
// Build: g++ -O2 -std=c++17 -o m3s round49_thick_m3s.cpp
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
static vector<pair<int, int>> WHS;
static void init_wh() {
  for (int a = 0; a < 6; a++) {
    vector<int> others; for (int l = 0; l < 6; l++) if ((l >> 1) != (a >> 1)) others.push_back(l);
    for (int s = 1; s < 15; s++) { int A = 0; for (int k = 0; k < 4; k++) if (s >> k & 1) A |= 1 << others[k]; WHS.push_back({a, A}); }
  }
}
static int PU[15], PV[15], PIDX[6][6];
static void init_pairs() { int k = 0; for (int a = 0; a < 6; a++) for (int b = a + 1; b < 6; b++) { PU[k] = a; PV[k] = b; PIDX[a][b] = PIDX[b][a] = k; k++; } }
static vector<int> WHCUT;
static void init_whcut() { for (auto& wa : WHS) { int S = 0; int A2 = wa.second | (1 << wa.first); for (int l = 0; l < 6; l++) if (A2 >> l & 1) S |= 1 << INV(l); WHCUT.push_back(S); } }
static void add_graph(const Word& w, int m[15], int d[6], int sg) {
  int n = w.size(); for (int i = 0; i < n; i++) { int a = INV(w[i]), b = w[(i + 1) % n]; if (a == b) continue; m[PIDX[a][b]] += sg; d[a] += sg; d[b] += sg; }
}
static void wgraph(const vector<Word>& ws, int m[15], int d[6]) {
  for (int p = 0; p < 15; p++) m[p] = 0; for (int v = 0; v < 6; v++) d[v] = 0;
  for (auto& w : ws) add_graph(w, m, d, 1);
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
static bool graph_connected_all(const int m[15], const int d[6]) {   // all six vertices present and connected
  for (int v = 0; v < 6; v++) if (!d[v]) return false;
  int vis[6] = {}; vector<int> q{0}; vis[0] = 1;
  while (!q.empty()) { int u = q.back(); q.pop_back(); for (int v = 0; v < 6; v++) if (u != v && m[PIDX[u][v]] && !vis[v]) { vis[v] = 1; q.push_back(v); } }
  for (int v = 0; v < 6; v++) if (!vis[v]) return false; return true;
}
// pi-reductions and descent (copied from round48_thick_g3w.cpp, without the GENPI/TWOSTEP options)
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
  for (auto& Rr : reps) { vector<vector<Word>> nx; pi_reductions(Rr, nx);
    for (auto& N : nx) if (descend_rec(N, depth + 1)) { res = 1; break; }
    if (res) break; }
  DESC_MEMO[k] = res; return res;
}

// ------------------------------------------------------------------------------------------------ the step search
static unordered_map<string, pair<int, string>> TABLE;   // orbit key -> (m, class)
static unordered_map<string, string> TCACHE;              // full key of a minimised target -> "class\tkey\tm'"
static string classify_target(const vector<Word>& Nm) {
  string fk = full_key(Nm); auto it = TCACHE.find(fk); if (it != TCACHE.end()) return it->second;
  string res; int L = total_len(Nm);
  if (L == 3) res = "BASIS\t" + fk + "\t3";
  else {
    int m[15], d[6]; wgraph(Nm, m, d);
    if (!graph_connected_all(m, d)) { int ds = descend_rec(Nm, 0); res = string(ds ? "SEP+" : "SEP-") + "\t" + fk + "\t" + to_string(L); }
    else { bool of = false; string k = orbit_key_of_min(Nm, &of); auto t = TABLE.find(k);
      if (t != TABLE.end()) res = t->second.second + "\t" + k + "\t" + to_string(L);
      else res = string(of ? "OUT(levelcap)" : "OUT") + "\t" + k + "\t" + to_string(L); }
  }
  TCACHE[fk] = res; return res;
}
static Word rotw(const Word& w, int a) { int n = w.size(); Word o(n); for (int q = 0; q < n; q++) o[q] = w[(a + q) % n]; return o; }
static Word cat(const Word& a, const Word& b) { Word o(a); o.insert(o.end(), b.begin(), b.end()); return o; }

struct Found { string cls, key; int mp; string desc; };
int main(int argc, char** argv) {
  init_sp(); init_wh(); init_pairs(); init_whcut();
  if (argc < 3 || string(argv[1]) != "--steps") { fprintf(stderr, "usage: m3s --steps TABLE1[,TABLE2] [--one] [--levelcap N] [--show K] < IN\n"); return 1; }
  bool two = true; int show = 3;
  for (int i = 3; i < argc; i++) { string a = argv[i]; if (a == "--one") two = false; else if (a == "--levelcap" && i + 1 < argc) LEVELCAP = atoi(argv[++i]); else if (a == "--show" && i + 1 < argc) show = atoi(argv[++i]); }
  { string tl = argv[2]; stringstream ss(tl); string fn;
    while (getline(ss, fn, ',')) { ifstream f(fn); string ln; long long n = 0;
      while (getline(f, ln)) { if (ln.empty() || ln[0] == '#') continue; vector<string> F; { stringstream s2(ln); string t; while (getline(s2, t, '\t')) F.push_back(t); }
        if (F.size() < 3) continue; TABLE[F[0]] = {atoi(F[1].c_str()), F[2]}; n++; }
      fprintf(stderr, "table %s: %lld rows\n", fn.c_str(), n); } }
  string ln; int lineno = 0;
  while (getline(cin, ln)) {
    if (ln.empty() || ln[0] == '#') continue; lineno++;
    string name = "t" + to_string(lineno), tr;
    { vector<string> F; stringstream s2(ln); string t; while (s2 >> t) F.push_back(t);
      for (auto& f : F) if (f.find(',') != string::npos) { tr = f; break; }
      if (!F.empty() && F[0].find(',') == string::npos) name = F[0]; }
    if (tr.empty()) continue;
    auto t0 = chrono::steady_clock::now();
    vector<Word> R0 = wh_minimise(parse_words(tr)); int m = total_len(R0);
    vector<vector<Word>> reps; vector<string> keys; bool ok = level_set(R0, reps, keys, LEVELCAP);
    string okey = *min_element(keys.begin(), keys.end());
    map<string, set<string>> one_t, two_t;   // class -> distinct target keys
    map<string, int> shown;
    vector<string> lines;
    long long ncand1 = 0, ncand2 = 0, nmin1 = 0, nmin2 = 0;
    auto record = [&](const string& kind, const vector<Word>& Rr, const vector<Word>& N, const string& how) {
      vector<Word> Nm = wh_minimise(N); for (auto& w : Nm) if (w.empty()) return;
      int mp = total_len(Nm); if (mp >= m) return;
      string c = classify_target(Nm); string cls = c.substr(0, c.find('\t'));
      string rest = c.substr(c.find('\t') + 1); string tkey = rest.substr(0, rest.find('\t'));
      auto& S = (kind == "one" ? one_t : two_t)[cls]; bool fresh = S.insert(tkey).second;
      if (fresh && shown[kind + cls]++ < show)
        lines.push_back("STEP\t" + name + "\t" + kind + "\t" + cls + "\t" + tkey + "\t" + to_string(mp) + "\t" + tstr(Rr) + "\t->\t" + tstr(N) + "\t" + how);
    };
    for (size_t r = 0; r < reps.size(); r++) {
      const vector<Word>& Rr = reps[r];
      for (int i = 0; i < 3; i++) {
        int mo[15], dO[6]; for (int p = 0; p < 15; p++) mo[p] = 0; for (int v = 0; v < 6; v++) dO[v] = 0;
        for (int q = 0; q < 3; q++) if (q != i) add_graph(Rr[q], mo, dO, 1);
        int restlen = m - (int)Rr[i].size();
        unordered_set<string> seen1, seen2;
        vector<pair<Word, string>> W1;
        for (int j = 0; j < 3; j++) if (j != i) for (int s1 = 0; s1 < 2; s1++) {
          Word B = s1 ? inverse(Rr[j]) : Rr[j]; const Word& A = Rr[i];
          for (int a = 0; a < (int)A.size(); a++) for (int b = 0; b < (int)B.size(); b++) {
            Word w = cyc_reduce(cat(rotw(A, a), rotw(B, b))); if (w.empty()) continue;
            string cw = w2s(canon_cyc(w)); if (!seen1.insert(cw).second) continue;
            string how = "r" + to_string(i + 1) + "<-rot" + to_string(a) + "(r" + to_string(i + 1) + ")*rot" + to_string(b) + "(r" + to_string(j + 1) + (s1 ? "^-1" : "") + ")";
            W1.push_back({w, how}); ncand1++;
            // quick test: the new graph; minimal and not shorter -> no step
            int mm[15], dd[6]; memcpy(mm, mo, sizeof mm); memcpy(dd, dO, sizeof dd); add_graph(w, mm, dd, 1);
            if (restlen + (int)w.size() >= m && is_minimal_graph(mm, dd)) continue;
            nmin1++;
            vector<Word> N = Rr; N[i] = w; record("one", Rr, N, how);
          }
        }
        if (!two) continue;
        for (auto& WP : W1) { const Word& w = WP.first;
          for (int l = 0; l < 3; l++) if (l != i) for (int s2 = 0; s2 < 2; s2++) {
            Word C = s2 ? inverse(Rr[l]) : Rr[l];
            for (int a2 = 0; a2 < (int)w.size(); a2++) for (int c = 0; c < (int)C.size(); c++) {
              Word v = cyc_reduce(cat(rotw(w, a2), rotw(C, c))); if (v.empty()) continue;
              string cv = w2s(canon_cyc(v)); if (!seen2.insert(cv).second) continue;
              if (seen1.count(cv)) continue;   // already a one-conjugate product
              ncand2++;
              int mm[15], dd[6]; memcpy(mm, mo, sizeof mm); memcpy(dd, dO, sizeof dd); add_graph(v, mm, dd, 1);
              if (restlen + (int)v.size() >= m && is_minimal_graph(mm, dd)) continue;
              nmin2++;
              vector<Word> N = Rr; N[i] = v;
              record("two", Rr, N, WP.second + ";then rot" + to_string(a2) + "*rot" + to_string(c) + "(r" + to_string(l + 1) + (s2 ? "^-1" : "") + ")");
            }
          }
        }
      }
    }
    double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    auto fmt = [&](map<string, set<string>>& T) { string s; for (auto& kv : T) s += " " + kv.first + "=" + to_string(kv.second.size()); return s.empty() ? string(" none") : s; };
    bool m3 = false; for (auto* T : {&one_t, &two_t}) for (auto& kv : *T) if (kv.first == "S3" || kv.first == "BASIS" || kv.first == "SEP+") m3 = true;
    printf("ORBIT\t%s\t%s\tm=%d\tmembers=%zu%s\tone:%s\ttwo:%s\tM3STEP=%s\tcand1=%lld/%lld cand2=%lld/%lld\t%.1fs\n", name.c_str(), okey.c_str(), m, reps.size(), ok ? "" : "(levelcap)",
           fmt(one_t).c_str(), two ? fmt(two_t).c_str() : " (not run)", m3 ? "yes" : "no", nmin1, ncand1, nmin2, ncand2, secs);
    for (auto& s : lines) printf("%s\n", s.c_str());
    fflush(stdout);
  }
  return 0;
}
