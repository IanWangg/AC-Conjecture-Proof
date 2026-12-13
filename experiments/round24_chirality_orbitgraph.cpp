// round24_chirality_orbitgraph.cpp -- Round 24, chirality track.
//
// ORBIT-GRAPH (Aut-quotient) SEARCH FOR THE REALIZED STABILIZER S^(U).
//
// The AC graph on pairs of cyclic words is Aut(F2)-equivariant: if S -> S' is a composite of
// AC moves then phi(S) -> phi(S') is one for every phi in Aut(F2).  This program explores the
// quotient of the AC graph by Aut(F2): a vertex is an Aut(F2)-orbit of states, represented by
// its canonical key K_O (Whitehead-minimal, minimal Sigma-key over the level set and the 8
// signed letter permutations; same canonical form as round24_chirality_engine.cpp, part B).
// Every vertex O carries a FRAME: the matrix G_O = mu(gamma_O) of an automorphism gamma_O with
// gamma_O(K_O) ~AC U.
//
// Edges: for every representative R = rho(K_O) of O (the Whitehead level set of K_O, and,
// with --excess d, all Whitehead-ball representatives of length <= |K_O| + d), every cyclic
// product R -> S' (the same move set as the engine), with |S'| <= --prodcap, is canonicalised:
// alpha'(S') =_Sigma K'.  Then gamma_O rho^{-1} alpha'^{-1} (K') ~AC gamma_O rho^{-1}(S')
// ~AC gamma_O(K_O) ~AC U, so the candidate frame of K' is G' = G_O rho^{-1} alpha'^{-1}.
// If K' was already visited with frame G_old, then h = G' G_old^{-1} lies in S^(U):
// h(U) ~AC h gamma_old (K') = gamma'(K') ~AC U.  State stabilisers (automorphisms s with
// s(S') =_Sigma S') give phi s phi^{-1} in S^(U), phi = gamma_O rho^{-1}.
//
// Every matrix printed as a HIT is therefore an element of S^(U) (soundness does not depend
// on completeness of anything); the search region is bounded by --cap (maximal canonical
// length of an orbit that is expanded), --store (maximal canonical length stored), --prodcap
// and --maxorbits.  Coincidences can be missed, never invented.  Hits outside the reference
// group are re-checked exactly in Python (round24_chirality_orbitpath.py) by rebuilding an
// explicit AC path U -> h(U) from the parent pointers and replaying it with the strict
// verifier.
//
// Build:  g++ -O2 -std=c++17 -o orbg round24_chirality_orbitgraph.cpp
// Usage:  orbg --source w1,w2 --cap L [--store L2] [--prodcap P] [--excess d]
//              [--maxorbits N] [--ref d6|none] [--levelcap K] [--paths FILE] [--maxhits H]
//              [--explain N] [--torus] [--nostatestab]
// --nostatestab: do not record state-stabiliser matrices, so that each matrix is first found
//              by a coincidence, for which --explain prints a chain (round24_chirality_orbitpath.py).

#define main round24_engine_main_unused
#include "round24_chirality_engine.cpp"
#undef main

struct Rep { vector<u8> w[2]; Mat M; };  // R = rho(K): M = mu(rho)

// Whitehead ball of a minimal key: all pairs reachable from K by the 4 Whitehead maps with
// total length <= |K| + d (d = 0: the level set).  Representatives up to Sigma.
static void rep_ball(const u8* a, int na, const u8* b, int nb, int d, int cap, vector<Rep>& out) {
  out.clear();
  unordered_set<u64> seen;
  int L0 = na + nb;
  Rep r0; r0.w[0].assign(a, a + na); r0.w[1].assign(b, b + nb); r0.M = ID;
  out.push_back(r0); seen.insert(hkey(pair_key(a, na, b, nb)));
  for (size_t i = 0; i < out.size() && (int)out.size() < cap; i++) {
    for (int w = 0; w < 4; w++) {
      vector<u8> t0, t1;
      wh_apply_v(w, out[i].w[0], t0);
      wh_apply_v(w, out[i].w[1], t1);
      int L = (int)(t0.size() + t1.size());
      if (L > L0 + d || L < L0) continue;
      if (t0.empty() || t1.empty()) continue;
      u64 h = hkey(pair_key(t0.data(), (int)t0.size(), t1.data(), (int)t1.size()));
      if (seen.count(h)) continue;
      seen.insert(h);
      Rep r; r.w[0] = t0; r.w[1] = t1; r.M = mmul(WMAT[w], out[i].M);
      out.push_back(r);
      if ((int)out.size() >= cap) break;
    }
  }
}

static bool small_enough(const Mat& m) {
  const i64 B = (i64)1 << 40;
  return llabs(m.a) < B && llabs(m.b) < B && llabs(m.c) < B && llabs(m.d) < B;
}

struct KeyHash { size_t operator()(const Key& k) const { return (size_t)hkey(k); } };

struct Orb {
  Key key; Mat G; int len;
  int parent; int rep; int t, i, j, sg;  // edge used to reach it (rep index in parent's ball)
  int depth;
};

int main(int argc, char** argv) {
  init_perms();
  string source; int cap = 24, store = -1, prodcap = -1, excess = 0, levelcap = 20000, maxhits = 50;
  size_t maxorbits = 2000000; string ref = "d6"; string paths = ""; int repcap = 400; int explain = 0; bool do_torus = false; bool nostatestab = false;
  for (int i = 1; i < argc; i++) {
    string a = argv[i];
    auto nxt = [&]() { if (i + 1 >= argc) { fprintf(stderr, "missing value\n"); exit(1); } return string(argv[++i]); };
    if (a == "--source") source = nxt();
    else if (a == "--cap") cap = stoi(nxt());
    else if (a == "--store") store = stoi(nxt());
    else if (a == "--prodcap") prodcap = stoi(nxt());
    else if (a == "--excess") excess = stoi(nxt());
    else if (a == "--maxorbits") maxorbits = stoull(nxt());
    else if (a == "--ref") ref = nxt();
    else if (a == "--levelcap") levelcap = stoi(nxt());
    else if (a == "--paths") paths = nxt();
    else if (a == "--maxhits") maxhits = stoi(nxt());
    else if (a == "--repcap") repcap = stoi(nxt());
    else if (a == "--explain") explain = stoi(nxt());
    else if (a == "--torus") do_torus = true;
    else if (a == "--nostatestab") nostatestab = true;
    else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
  }
  if (store < 0) store = cap + 4;
  if (prodcap < 0) prodcap = store + 8;
  if (prodcap > MAXTOT) prodcap = MAXTOT;
  if (store > MAXTOT) store = MAXTOT;
  if (ref == "d6") REF = closure({{-1, 0, 0, -1}, {-1, 0, -1, 1}, {-1, 3, 0, 1}}, 100);
  else REF = {ID};
  printf("# round24_chirality_orbitgraph source=%s cap=%d store=%d prodcap=%d excess=%d ref=%s |ref|=%zu\n",
         source.c_str(), cap, store, prodcap, excess, ref.c_str(), REF.size());
  // source
  u8 sa[128], sb[128]; int na = 0, nb = 0;
  {
    size_t c = source.find(',');
    string w1 = source.substr(0, c), w2 = source.substr(c + 1);
    for (char ch : w1) sa[na++] = (u8)letter_of(ch);
    for (char ch : w2) sb[nb++] = (u8)letter_of(ch);
    na = reduce_cyc(sa, na); nb = reduce_cyc(sb, nb);
  }
  OrbitResult o0; aut_canon(sa, na, sb, nb, levelcap, o0);
  if (o0.overflow) { fprintf(stderr, "source level set overflow\n"); return 1; }
  vector<Orb> orbs; unordered_map<Key, int, KeyHash> idx;
  vector<vector<int>> buckets(MAXTOT + 1);
  {
    Orb o; o.key = o0.key; o.G = minv(o0.M); o.len = o0.minlen; o.parent = -1; o.rep = -1; o.t = o.i = o.j = o.sg = -1; o.depth = 0;
    orbs.push_back(o); idx[o.key] = 0; buckets[o.len].push_back(0);
  }
  set<string> foundmats; vector<Mat> found;
  vector<string> hitlines;
  struct HitEdge { Mat h; int oid, ri, t, i, j, sg, target; };
  vector<HitEdge> hitedges;
  size_t coinc = 0, coinc_out = 0, edges = 0, overflow = 0, bigframes = 0, stabcount = 0;
  auto note = [&](const Mat& h, const string& how) {
    if (in_ref(h)) return;
    coinc_out++;
    string ms = mstr(h);
    if (foundmats.count(ms)) return;
    foundmats.insert(ms); found.push_back(h);
    if ((int)hitlines.size() < maxhits) hitlines.push_back("HIT " + ms + " " + how);
  };
  // stabiliser of the source state itself
  for (const Mat& s : o0.stab) { stabcount++; if (!nostatestab) note(s, "source-state-stabiliser"); }
  // (C) torus-frozen identification across the orbit graph: for every new orbit O' with frame G',
  // every torus-type relator r = theta(x^P y^Q) of K_{O'} gives T = mu(theta^{-1}) G'^{-1} (the
  // torus frame in U's coordinates) and the exact partner key; two orbits with the same key give
  // inv(T_new) T_old in S^(U) up to multiplication by -I and by hidden reflections (one frozen-
  // relator move with an unbounded conjugator, research-g Lemma G0); for Q = 2 the hidden
  // reflection G' theta beta theta^{-1} G'^{-1} lies in S^(U) exactly (research-th02 Thm 1).
  unordered_map<u64, pair<Mat, int>> ttab;
  size_t tcoinc = 0, thidden = 0, tprim = 0, tbs = 0; map<pair<int,int>, size_t> ttypes;
  set<string> torus_only;  // matrices obtained only up to sign (reported separately with --ref none)
  set<string> hidden_all;
  auto torus_hook = [&](const Key& K, const Mat& G, int oid2) {
    u8 a[64], b[64]; int na2, nb2; decode2(K, a, na2, b, nb2);
    for (int rel = 0; rel < 2; rel++) {
      const u8* r = rel ? b : a; int nr = rel ? nb2 : na2;
      const u8* sp = rel ? a : b; int nsp = rel ? na2 : nb2;
      TorusResult tr; torus_analyze(r, nr, sp, nsp, 5000, 20000, tr);
      if (tr.kind == 3) { tprim++; continue; }
      if (tr.kind == 2) { tbs++; continue; }
      if (tr.kind != 1) continue;
      ttypes[{tr.P, tr.Q}]++;
      Mat TU = mmul(tr.Mthinv, minv(G));
      if (!small_enough(TU)) continue;
      if (tr.Q == 2) {
        Mat beta = {1, -(i64)tr.P, 0, -1};
        Mat hr = mmul(mmul(minv(TU), beta), TU);
        thidden++;
        hidden_all.insert(mstr(hr));
        char how[160]; snprintf(how, sizeof how, "hidden reflection of a T(2,%d) relator of orbit %d", tr.P, oid2);
        note(hr, how);
      }
      auto it = ttab.find(tr.h);
      if (it == ttab.end()) ttab[tr.h] = {TU, oid2};
      else {
        tcoinc++;
        Mat R = mmul(minv(TU), it->second.first);
        if (ref == "d6") {
          char how[160]; snprintf(how, sizeof how, "torus-frozen coincidence T(%d,%d) orbits %d and %d (up to sign)", tr.P, tr.Q, it->second.second, oid2);
          note(R, how);
        } else if (!in_ref(R)) torus_only.insert(mstr(R));
      }
    }
  };
  if (do_torus) torus_hook(orbs[0].key, orbs[0].G, 0);
  auto t0 = chrono::steady_clock::now();
  bool budget = false;
  vector<Rep> reps;
  for (int L = 0; L <= cap && !budget; L++) {
    for (size_t q = 0; q < buckets[L].size() && !budget; q++) {
      int oid = buckets[L][q];
      Orb O = orbs[oid];
      u8 ka[64], kb[64]; int nka, nkb; decode2(O.key, ka, nka, kb, nkb);
      rep_ball(ka, nka, kb, nkb, excess, repcap, reps);
      for (int ri = 0; ri < (int)reps.size() && !budget; ri++) {
        const Rep& R = reps[ri];
        Mat phi = mmul(O.G, minv(R.M));  // gamma_O rho^{-1}
        unordered_set<u64> local;
        for (int t = 0; t < 2 && !budget; t++) {
          const vector<u8>& A = R.w[t]; const vector<u8>& B = R.w[1 - t];
          int m = (int)A.size(), nn = (int)B.size();
          u8 A2[256], B2[2][256];
          for (int i = 0; i < 2 * m; i++) A2[i] = A[i % m];
          for (int i = 0; i < 2 * nn; i++) { B2[0][i] = B[i % nn]; B2[1][i] = INV(B[nn - 1 - (i % nn)]); }
          for (int sg = 0; sg < 2 && !budget; sg++) for (int i = 0; i < m && !budget; i++) for (int j = 0; j < nn && !budget; j++) {
            u8 out[256];
            for (int qq = 0; qq < m; qq++) out[qq] = A2[i + qq];
            for (int qq = 0; qq < nn; qq++) out[m + qq] = B2[sg][j + qq];
            int Lp = reduce_cyc(out, m + nn);
            if (Lp == 0 || Lp + nn > prodcap) continue;
            u64 hk = hkey(pair_key(out, Lp, B.data(), nn));
            if (local.count(hk)) continue;
            local.insert(hk);
            OrbitResult o2; aut_canon(out, Lp, B.data(), nn, levelcap, o2);
            if (o2.overflow) { overflow++; continue; }
            edges++;
            if (o2.minlen > store) continue;
            Mat Gp = mmul(phi, minv(o2.M));
            if (!small_enough(Gp)) { bigframes++; continue; }
            for (const Mat& s : o2.stab) {  // phi s phi^{-1}
              stabcount++;
              Mat h = mmul(mmul(phi, s), minv(phi));
              char how[256]; snprintf(how, sizeof how, "state-stabiliser at product of orbit %d rep %d move %d,%d,%d,%d", oid, ri, t, i, j, sg);
              if (!nostatestab) note(h, how);
            }
            auto it = idx.find(o2.key);
            if (it == idx.end()) {
              if (orbs.size() >= maxorbits) { budget = true; break; }
              Orb o; o.key = o2.key; o.G = Gp; o.len = o2.minlen; o.parent = oid; o.rep = ri; o.t = t; o.i = i; o.j = j; o.sg = sg; o.depth = O.depth + 1;
              idx[o.key] = (int)orbs.size(); buckets[o.len].push_back((int)orbs.size()); orbs.push_back(o);
              if (do_torus) torus_hook(o.key, o.G, (int)orbs.size() - 1);
            } else {
              coinc++;
              Mat h = mmul(Gp, minv(orbs[it->second].G));
              char how[256]; snprintf(how, sizeof how, "coincidence orbit %d (via orbit %d rep %d move %d,%d,%d,%d) with stored frame", it->second, oid, ri, t, i, j, sg);
              size_t before = found.size();
              note(h, how);
              if (found.size() > before) hitedges.push_back({h, oid, ri, t, i, j, sg, it->second});
            }
          }
        }
      }
    }
    double tt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    size_t cum = 0; for (int b = 0; b <= L; b++) cum += buckets[b].size();
    fprintf(stderr, "level %d done: orbits stored %zu (expanded through len %d: %zu), edges %zu, distinct new matrices %zu, %.1fs\n",
            L, orbs.size(), L, cum, edges, found.size(), tt);
    fflush(stderr);
  }
  double tt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("orbits stored: %zu  budget_hit=%d  edges: %zu  coincidences: %zu  outside ref: %zu  distinct matrices outside ref: %zu  level overflow: %zu  frame overflow: %zu  stab elements: %zu  time %.1fs\n",
         orbs.size(), (int)budget, edges, coinc, coinc_out, found.size(), overflow, bigframes, stabcount, tt);
  if (do_torus) {
    printf("torus: types");
    for (auto& kv : ttypes) printf(" T(%d,%d):%zu", kv.first.first, kv.first.second, kv.second);
    printf("; partner keys %zu, torus coincidences %zu, hidden reflections %zu (distinct %zu), primitive %zu, BS-type %zu\n",
           ttab.size(), tcoinc, thidden, hidden_all.size(), tprim, tbs);
    printf("distinct hidden reflections:"); for (auto& h : hidden_all) printf(" %s", h.c_str()); printf("\n");
    for (auto& m : torus_only) printf("TORUSMAT %s (up to sign)\n", m.c_str());
  }
  printf("orbits by canonical length:");
  for (int b = 0; b <= MAXTOT; b++) if (!buckets[b].empty()) printf(" %d:%zu", b, buckets[b].size());
  printf("\n");
  {
    vector<Mat> gens = REF; for (auto& m : found) gens.push_back(m);
    vector<Mat> cl = closure(gens, 24);
    printf("group generated by ref and recovered matrices: %s (closure size %zu%s)\n",
           cl.size() > 12 ? "INFINITE (exceeds 12)" : "finite", cl.size(), cl.size() > 24 ? "+" : "");
  }
  for (auto& h : hitlines) printf("%s\n", h.c_str());
  for (auto& m : found) printf("MAT %s\n", mstr(m).c_str());
  // explicit chains for the first `explain` coincidence hits (for round24_chirality_orbitpath.py)
  auto print_edge = [&](int p, int ri, int t, int i, int j, int sg, int child) {
    u8 ka[64], kb[64]; int nka, nkb; decode2(orbs[p].key, ka, nka, kb, nkb);
    vector<Rep> rr; rep_ball(ka, nka, kb, nkb, excess, repcap, rr);
    const Rep& R = rr[ri];
    const vector<u8>& A = R.w[t]; const vector<u8>& B = R.w[1 - t];
    int m = (int)A.size(), nn = (int)B.size();
    u8 out[256];
    for (int q = 0; q < m; q++) out[q] = A[(i + q) % m];
    for (int q = 0; q < nn; q++) out[m + q] = sg == 0 ? B[(j + q) % nn] : INV(B[nn - 1 - ((j + q) % nn)]);
    int Lp = reduce_cyc(out, m + nn);
    u8 ca[64], cb[64]; int nca, ncb; decode2(orbs[child].key, ca, nca, cb, ncb);
    printf("EDGE %s %s | %s %s | %d %d %d %d | %s %s | %s %s\n", wstr(ka, nka).c_str(), wstr(kb, nkb).c_str(),
           vstr(R.w[0]).c_str(), vstr(R.w[1]).c_str(), t, i, j, sg, wstr(out, Lp).c_str(), vstr(B).c_str(),
           wstr(ca, nca).c_str(), wstr(cb, ncb).c_str());
  };
  auto print_tree_path = [&](int o) {
    vector<int> chain; for (int c = o; c != 0; c = orbs[c].parent) chain.push_back(c);
    reverse(chain.begin(), chain.end());
    for (int c : chain) print_edge(orbs[c].parent, orbs[c].rep, orbs[c].t, orbs[c].i, orbs[c].j, orbs[c].sg, c);
  };
  for (int k = 0; k < explain && k < (int)hitedges.size(); k++) {
    const HitEdge& he = hitedges[k];
    printf("CHAINHIT %s\nPATH1\n", mstr(he.h).c_str());
    print_tree_path(he.oid);
    print_edge(he.oid, he.ri, he.t, he.i, he.j, he.sg, he.target);
    printf("PATH2\n");
    print_tree_path(he.target);
    printf("ENDCHAIN\n");
  }
  if (!paths.empty()) {  // orbit tree for path reconstruction
    FILE* f = fopen(paths.c_str(), "w");
    for (size_t i = 0; i < orbs.size(); i++) {
      u8 a[64], b[64]; int n1, n2; decode2(orbs[i].key, a, n1, b, n2);
      fprintf(f, "%zu %s %s %d %d %d %d %d %d %s\n", i, wstr(a, n1).c_str(), wstr(b, n2).c_str(), orbs[i].parent, orbs[i].rep,
              orbs[i].t, orbs[i].i, orbs[i].j, orbs[i].sg, mstr(orbs[i].G).c_str());
    }
    fclose(f);
  }
  return 0;
}
