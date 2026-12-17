// Round 56, track exact (research/round-56-exact.md section 2): the pruning T_sigma generator of Round 55
// (experiments/round55_exact_tgen.cpp, copied verbatim below except for the marked SEP hooks) with PSL(2, p) separation
// (Lemma SL, experiments/round55_exact_slsep.cpp) built in: each new word is separated from u as soon as it is produced.
// For every relator W the representations rho: G_W -> PSL(2, p) (rho(x) = A = [[0, -1], [1, t]], rho(y) = B in SL(2, p),
// W(A, B) = +-I, AB != BA) are enumerated lazily, prime by prime (5 <= p <= PMAX), in slsep's order; a word v is SLSEP as soon as
// one rho has tr u != +- tr v (mod p).  Output: one line per produced word, exactly slsep's format
//   "SLSEP W u v p A B tru trv"  or  "SLUNSEP W u v pmin 5 pmax PMAX homs N"
// (so experiments/round55_exact_slcheck.py checks the SLSEP lines unchanged), then the TILE line of round55_exact_tgen.
// usage: tgensep FILE L SIGMA [K NCH]; environment as tgen (GEQ, OTILE, U3TILE) and SEPPMAX (default 61; 0 = no separation).
// (original header:) Round 55, track exact (research/round-55-exact.md section 2): a PRUNING generator of the T_sigma-tileable words.
// It enumerates exactly the set Tile_sigma(u; L) of R49's `tile gen` (every cyclic word v, |v| <= L, cyclically reduced,
// Dehn-reduced, phi(v) = +-phi(u), with a T_sigma-tiling of R49 Theorem G), with the same tiles, junctions, costs and closure rule
// (the code of R49's engine is included verbatim; only the search is new):
//   1. relaxed liveness: for each anchor shell, a memoised search over the tiling states (position, shells, cost, gap, pending
//      tile, edge choice, corner flag, anchor edge) decides whether a closing completion exists, ignoring the letters;
//   2. generation: R49's depth-first search over tiles with its letter checks (free and Dehn reduction while appending, cyclic
//      reduction, Dehn reduction and phi at closure), entering only live states.
// So every branch of step 2 ends in at least one closed tiling unless a letter check fails; R49's gen explores every partial
// tiling.  Since a T_sigma-tiling has sigma disjoint 3-site arcs (its S tiles) and <= g_max other letters, Tile_sigma(u; L) is a
// subset of the weak C_sigma candidates, and by Theorem G every v with a sigma-shell diagram lies in it.
// GEQ=1 allows 2 g_max = n for 1 <= sigma <= 3 (Theorem G=, section 1).
// usage: tgen FILE L SIGMA [K NCH]   FILE: lines "W s [mult]" or CERT3 lines (u from the line's u field), as R49's gen;
//        prints TILE lines in R49's format (+ "lnodes" = relaxed states, "nodes" = generation nodes).
#define main r49_main
#ifdef U3SRC
#include "tile_u3.cpp"   // R54 U3SITE patch of R49's engine (round54_exact_u3tile.py), active with U3TILE=1
#else
#include "round49_exact_tile.cpp"
#endif
#undef main
#ifndef U3SRC
static bool U3MODE = false; static void u3_set(const string&) {}
#endif


// ---- SEP: PSL(2, p) separation (Lemma SL), representations enumerated lazily per prime, in slsep's order
typedef array<long long, 4> SM2;
struct SepRep { long long p; SM2 A, B; long long tru; };
struct Sep {
  string W, u; int pmax; int pnext = 5; vector<SepRep> reps; long long P = 0;
  Sep(const string& W_, const string& u_, int pmax_) : W(W_), u(u_), pmax(pmax_) {}
  SM2 mul(const SM2& a, const SM2& b) const { return {(a[0] * b[0] + a[1] * b[2]) % P, (a[0] * b[1] + a[1] * b[3]) % P, (a[2] * b[0] + a[3] * b[2]) % P, (a[2] * b[1] + a[3] * b[3]) % P}; }
  SM2 inv(const SM2& a) const { return {a[3], (P - a[1]) % P, (P - a[2]) % P, a[0]}; }
  SM2 evalw(const string& w, const SM2& A, const SM2& B, const SM2& Ai, const SM2& Bi) const { SM2 r = {1, 0, 0, 1}; for (char c : w) r = mul(r, c == 'x' ? A : c == 'X' ? Ai : c == 'y' ? B : Bi); return r; }
  long long pw(long long a, long long e) const { long long r = 1; a %= P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
  bool addprime() {   // the representations for the next prime; false when pmax is passed
    for (;;) {
      if (pnext > pmax) return false;
      int p = pnext++; bool prime = true; for (int q = 2; q * q <= p; q++) if (p % q == 0) prime = false;
      if (!prime) continue;
      P = p;
      for (long long t = 0; t < P; t++) {
        SM2 A = {0, P - 1, 1, t}; SM2 Ai = inv(A);
        for (long long a = 0; a < P; a++) for (long long b = 0; b < P; b++) for (long long c = 0; c < P; c++) {
          long long d;
          if (a) d = (1 + b * c) % P * pw(a, P - 2) % P;
          else { if ((b * c) % P != P - 1) continue; d = -1; }
          for (long long dd = (a ? d : 0); dd < (a ? d + 1 : P); dd++) {
            SM2 B = {a, b, c, dd}; SM2 Bi = inv(B);
            SM2 r = evalw(W, A, B, Ai, Bi);
            bool pmI = (r[1] == 0 && r[2] == 0 && ((r[0] == 1 && r[3] == 1) || (r[0] == P - 1 && r[3] == P - 1)));
            if (!pmI) continue;
            if (mul(A, B) == mul(B, A)) continue;
            SM2 U = evalw(u, A, B, Ai, Bi);
            reps.push_back({P, A, B, (U[0] + U[3]) % P});
          }
        }
      }
      return true;
    }
  }
  // returns the line for v (SLSEP or SLUNSEP)
  string test(const string& v) {
    size_t k = 0; long long homs = 0;
    for (;;) {
      for (; k < reps.size(); k++) {
        const SepRep& r = reps[k]; P = r.p; homs++;
        SM2 Ai = inv(r.A), Bi = inv(r.B); SM2 V = evalw(v, r.A, r.B, Ai, Bi);
        long long tv = (V[0] + V[3]) % P;
        if (tv != r.tru && r.tru != (P - tv) % P) {
          char buf[1024];
          snprintf(buf, sizeof buf, "SLSEP W %s u %s v %s p %lld A %lld,%lld,%lld,%lld B %lld,%lld,%lld,%lld tru %lld trv %lld", W.c_str(), u.c_str(), v.c_str(), P,
                   r.A[0], r.A[1], r.A[2], r.A[3], r.B[0], r.B[1], r.B[2], r.B[3], r.tru, tv);
          return buf;
        }
      }
      if (!addprime()) break;
    }
    char buf[1024]; snprintf(buf, sizeof buf, "SLUNSEP W %s u %s v %s pmin 5 pmax %d homs %lld", W.c_str(), u.c_str(), v.c_str(), pmax, homs);
    return buf;
  }
};
static int SEPPMAX = 61;
static bool OTILES = false;   // OTILE=1: one-region beads as O tiles (sigma <= 2 filter, section 4)
static bool applicable55(const Rl& T, int sig) {
  if (OTILES && sig >= 1 && sig <= 2) return true;   // Lemma NP at sigma <= 2 by curvature; one-region beads are O tiles
  if (OTILES && sig == 3 && T.gmax < T.n - T.Pk[2]) return true;   // Theorem G^O: NP (i), (iii) need only g_max < n - P2
  // GOM=1 (Round 56, Theorem G^O' of research/round-56-exact.md section 4): Lemma NP (i) and (ii) hold at sigma <= 3 with no length
  // condition (descent), NP (iii) needs only g_max < n - m (the corner region of a hanging disc has >= n - m non-shell letters).
  { const char* e = getenv("GOM"); if (OTILES && e && e[0] == '1' && sig >= 1 && sig <= 3 && T.gmax < T.n - T.m) return true; }
  if (sig >= 4 && T.n - (sig - 2) * T.m <= T.gmax) return false;
  if (2 * T.gmax > T.n) return false;
  if (2 * T.gmax == T.n) { const char* g = getenv("GEQ"); if (!(g && g[0] == '1' && sig >= 1 && sig <= 3)) return false; }
  return true;
}

struct LGen {
  Rl& T; int sigma, budget, gmax, L, maxt, phiu; string W;
  set<string> cyc_u; vector<string> copies; vector<int> copylens; set<string> out;
  vector<pair<int,int>> alltiles;
  int typ0 = S_, i0 = 0, l0 = 0;
  string cur; long long nodes = 0, lnodes = 0, NODELIM = 2000000000LL; bool hitlim = false;
  unordered_map<unsigned long long, char> memo; vector<char> ocomp;
  Sep* sep = nullptr; string ucanon; long long nsep = 0, nunsep = 0;   // SEP
  LGen(Rl& T_, int sig, int L_, const string& u) : T(T_), sigma(sig), L(L_) {
    if (U3MODE) u3_set(u);
    budget = 2 * sig + (U3MODE ? 2 : 0); gmax = T.gmax; maxt = T.n / 2; W = T.W; phiu = phi_of(T.W, u);
    for (const string& w : {u, winv(u)}) { string ww = w + w; for (int p = 0; p < (int)w.size(); p++) for (int l = 1; l <= (int)w.size(); l++) cyc_u.insert(ww.substr(p, l)); }
    set<int> cl;
    for (auto& s : cyc_u) if ((int)s.size() <= gmax) { copies.push_back(s); cl.insert(s.size()); }
    copylens.assign(cl.begin(), cl.end());
    int K = T.rot.size();
    for (int l = 1; l <= maxt; l++) for (int i = 0; i < K; i++) alltiles.push_back({l, i});
    ocomp.assign(K, 0);   // O tile r_i[0, n/2): its complement r_i[n/2, n) is the bead's u-side, a cyclic subword of u^{+-1}
    if (OTILES && T.n % 2 == 0) for (int i = 0; i < K; i++) ocomp[i] = cyc_u.count(T.rot[i].substr(T.n / 2)) > 0;
  }
  bool pockets() const { return sigma >= 4; }
  bool shell(int i, int l) const { return T.pc(i, l, T.n) <= 3; }
  int fin(int typ, int i, int l, int lL, int lR) { if (lL == NONE) return 0; return T.cost(typ, i, l, lL, lR); }
  bool closure(const Pend& pd, int cost, bool cs, int eA) {   // = R49 Search::closure, as a predicate
    if (pd.typ < 0) {
      if (typ0 == DL_) return cost + T.cost(DL_, i0, l0, CORNER, eA) <= budget;
      return cost + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget;
    }
    if (typ0 == DL_ || pd.typ == DR_ || pd.typ == DRs_ || pd.lL == NONE) return false;
    if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 4 <= budget) return true;
    int em = T.common(pd.i, pd.l, i0);
    for (int e = 1; e <= em; e++) if (cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, e) + T.cost(typ0, i0, l0, e, eA) <= budget) return true;
    if (cs && cost + T.cost(pd.typ, pd.i, pd.l, pd.lL, FREE) + T.cost(typ0, i0, l0, FREE, eA) + 6 <= budget) return true;
    return false;
  }
  static unsigned long long key(int o, int nS, int cost, int gap, const Pend& pd, bool cs, int eA) {
    unsigned long long k = (unsigned long long)o;
    k = k * 8 + nS; k = k * 32 + cost; k = k * 64 + gap; k = k * 16 + (pd.typ + 3); k = k * 128 + pd.i;
    k = k * 64 + pd.l; k = k * 64 + (pd.lL + 3); k = k * 2 + (cs ? 1 : 0); k = k * 64 + (eA + 3);
    return k;
  }
  bool prune(int o, int nS, int cost, int gap) const {
    return cost > budget || gap > gmax || nS > sigma || o + (sigma - nS) * (T.n - T.P3) > L;
  }
  // the transitions of R49 Search::rec (gen mode), in the same order; R = relaxed (no letters).  Each child is passed to f(o', nS',
  // cost', gap', pd', cs', eA', tile i, tile l, copy pointer); f returns true to stop (relaxed: a live child was found).
  template <class F> bool children(int o, int nS, int cost, int gap, const Pend& pd, bool cs, int eA, bool relaxed, F f) {
    if (pd.typ < 0) {
      for (auto [l, i] : alltiles) {
        if (o + l > L) continue;
        if (f(o + l, nS, cost, gap + l, Pend{DL_, i, l, CORNER}, cs, eA, i, l, nullptr)) return true;
        if (pockets() && f(o + l, nS, cost, gap + l, Pend{DLs_, i, l, CORNER}, cs, eA, i, l, nullptr)) return true;
        for (int ty : {S_, B_, C_, P_}) {
          if (ty == P_ && !pockets()) continue;
          if (ty == S_) { if (shell(i, l) && f(o + l, nS + 1, cost + 6, gap, Pend{S_, i, l, FREE}, cs, eA, i, l, nullptr)) return true; }
          else if (f(o + l, nS, cost + 6, gap + l, Pend{ty, i, l, FREE}, cs, eA, i, l, nullptr)) return true;
        }
      }
      if (OTILES && T.n % 2 == 0 && o + T.n / 2 <= L) for (int i = 0; i < (int)ocomp.size(); i++)   // one-region bead: corner, O, corner
        if (ocomp[i] && f(o + T.n / 2, nS, cost, gap + T.n / 2, Pend{-1, 0, 0, 0}, true, eA, i, T.n / 2, nullptr)) return true;
      if (pd.typ == -1) {
        if (relaxed) { for (int cl : copylens) if (o + cl <= L && f(o + cl, nS, cost, gap + cl, Pend{-2, 0, 0, 0}, true, eA, -1, cl, nullptr)) return true; }
        else for (auto& c : copies) if (o + (int)c.size() <= L && f(o + c.size(), nS, cost, gap + c.size(), Pend{-2, 0, 0, 0}, true, eA, -1, c.size(), &c)) return true;
      }
      return false;
    }
    bool isA = (pd.lL == NONE);
    if (pd.typ == DR_ || pd.typ == DRs_) {
      if (isA) return false;
      int c = pd.typ == DR_ ? T.cost(DR_, pd.i, pd.l, pd.lL, CORNER) : 3;
      return f(o, nS, cost + c, gap, Pend{-1, 0, 0, 0}, true, eA, -2, 0, nullptr);
    }
    int cfree = fin(pd.typ, pd.i, pd.l, pd.lL, FREE);
    if (f(o, nS, cost + cfree + 6, gap, Pend{-1, 0, 0, 0}, true, isA ? FREE : eA, -2, 0, nullptr)) return true;
    for (auto [l, i] : alltiles) {
      if (o + l > L) continue;
      int em = T.common(pd.i, pd.l, i);
      bool any = em >= 1 || cost + cfree + 4 <= budget;
      if (!any) continue;
      bool sh = shell(i, l);
      for (int e = 1; e <= em; e++) {
        int c = fin(pd.typ, pd.i, pd.l, pd.lL, e); if (cost + c > budget) continue;
        int ne = isA ? e : eA;
        if (sh && f(o + l, nS + 1, cost + c, gap, Pend{S_, i, l, e}, cs, ne, i, l, nullptr)) return true;
        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; if (f(o + l, nS, cost + c, gap + l, Pend{ty, i, l, e}, cs, ne, i, l, nullptr)) return true; }
      }
      if (cost + cfree + 4 <= budget) {
        int ne = isA ? FREE : eA;
        if (sh && f(o + l, nS + 1, cost + cfree + 4, gap, Pend{S_, i, l, FREE}, cs, ne, i, l, nullptr)) return true;
        for (int ty : {B_, C_, P_, DR_, DRs_}) { if ((ty == P_ || ty == DRs_) && !pockets()) continue; if (f(o + l, nS, cost + cfree + 4, gap + l, Pend{ty, i, l, FREE}, cs, ne, i, l, nullptr)) return true; }
      }
    }
    return false;
  }
  bool live(int o, int nS, int cost, int gap, Pend pd, bool cs, int eA) {
    if (prune(o, nS, cost, gap)) return false;
    unsigned long long k = key(o, nS, cost, gap, pd, cs, eA);
    auto it = memo.find(k); if (it != memo.end()) return it->second;
    lnodes++;
    bool res = (nS == sigma && closure(pd, cost, cs, eA));
    if (!res) res = children(o, nS, cost, gap, pd, cs, eA, true,
      [&](int o2, int n2, int c2, int g2, Pend p2, bool cs2, int e2, int, int, const string*) { return live(o2, n2, c2, g2, p2, cs2, e2); });
    memo[k] = res; return res;
  }
  void accept() {
    const string& z = cur; int Z = z.size();
    if (Z < 2 || z[0] == cinv(z[Z - 1])) return;
    if (!T.dehn_cyc(z)) return;
    int f = phi_of(W, z); if (f != phiu && f != -phiu) return;
    string cz = canon(z);
    if (out.insert(cz).second && sep && cz != ucanon) {   // SEP: a new word, separated at once
      string r = sep->test(cz); if (r[2] == 'S') nsep++; else nunsep++;
      printf("%s\n", r.c_str()); fflush(stdout);
    }
  }
  void gen(int o, int nS, int cost, int gap, Pend pd, bool cs, int eA) {   // precondition: live(state)
    if (++nodes > NODELIM) { hitlim = true; return; }
    if (hitlim) return;
    if (nS == sigma && closure(pd, cost, cs, eA)) accept();
    children(o, nS, cost, gap, pd, cs, eA, false,
      [&](int o2, int n2, int c2, int g2, Pend p2, bool cs2, int e2, int ti, int tl, const string* cp) {
        if (!live(o2, n2, c2, g2, p2, cs2, e2)) return false;
        size_t old = cur.size();
        if (ti >= 0) {   // a tile r_ti[0, tl)
          if (!cur.empty() && cur.back() == cinv(T.rot[ti][0])) return false;
          cur += T.rot[ti].substr(0, tl);
          if (!T.dehn_lin(cur, old)) { cur.resize(old); return false; }
        } else if (ti == -1) {   // a copy segment
          const string& c = *cp;
          if (!cur.empty() && cur.back() == cinv(c[0])) return false;
          cur += c;
          if (!T.dehn_lin(cur, old)) { cur.resize(old); return false; }
        }
        gen(o2, n2, c2, g2, p2, cs2, e2);
        cur.resize(old);
        return hitlim;
      });
  }
  void run() {
    int K = T.rot.size();
    for (int l = 1; l <= maxt; l++) for (int i = 0; i < K; i++) {
      if (!shell(i, l)) continue;
      if (l + (sigma - 1) * (T.n - T.P3) > L) continue;
      typ0 = S_; i0 = i; l0 = l; cur = T.rot[i].substr(0, l);
      if (!T.dehn_lin(cur, 0)) continue;
      memo.clear();   // liveness depends on the anchor (closure)
      Pend a{S_, i, l, NONE};
      if (!live(l, 1, 0, 0, a, false, NONE)) continue;
      gen(l, 1, 0, 0, a, false, NONE);
      if (hitlim) return;
    }
  }
};

int main(int argc, char** argv) {
  if (argc < 4) { fprintf(stderr, "usage: tgen FILE L SIGMA [K NCH]\n"); return 1; }
  string fn = argv[1]; int L = atoi(argv[2]), sig = atoi(argv[3]); int K = 0, NCH = 1; if (argc > 5) { K = atoi(argv[4]); NCH = atoi(argv[5]); }
  ifstream in(fn); string line; long long ix = -1;
  { const char* e = getenv("OTILE"); OTILES = e && e[0] == '1'; }
  { const char* e = getenv("SEPPMAX"); if (e) SEPPMAX = atoi(e); }
#ifdef U3SRC
  { const char* e = getenv("U3TILE"); U3MODE = e && string(e) == "1"; }
#endif
  printf("# round56_exact_tgensep %s L %d sigma %d chunk %d/%d GEQ %s OTILE %d U3TILE %d SEPPMAX %d\n", fn.c_str(), L, sig, K, NCH, getenv("GEQ") ? getenv("GEQ") : "0", (int)OTILES, (int)U3MODE, SEPPMAX);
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
    if (T.gmax < 0) { printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d NONE\n", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax); fflush(stdout); continue; }
    if (!applicable55(T, sig)) { printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d HANG\n", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax); fflush(stdout); continue; }
    auto t0 = chrono::steady_clock::now();
    LGen G(T, sig, L, u);
    Sep S(T.W, u, SEPPMAX); if (SEPPMAX >= 5) { G.sep = &S; G.ucanon = canon(cycred(u)); }   // SEP
    G.run();
    double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    string cu = canon(cycred(u));
    vector<string> ws; for (auto& w : G.out) if (w != cu) ws.push_back(w);
    printf("TILE W %s s %s L %d sigma %d u %s lines %d gmax %d nodes %lld lnodes %lld secs %.1f%s sep %lld unsep %lld reps %zu words %zu", W.c_str(), s.c_str(), L, sig, u.c_str(), ml, T.gmax, G.nodes, G.lnodes, secs, G.hitlim ? " LIMIT" : "", G.nsep, G.nunsep, S.reps.size(), ws.size());
    for (auto& w : ws) printf(" %s", w.c_str());
    printf("\n"); fflush(stdout);
  }
  return 0;
}
