// Round 36 `orbifold`: the orbifold criterion inside the stable searches.
//
// The move engine (moves T, N, L and inverses, canonical form) is Round 35's round35_stable_mm.cpp, included
// verbatim below (its main() is renamed), so codes and neighbourhoods are identical to Rounds 33-35.
//
// Criterion (round-35-stable, Theorem 1.3 / Corollary 1.4): a special polyhedron P with tw(P) = k is stably
// trivial (if contractible) when Gamma(P) = < edges mod tree | untwisted boundaries, squared twisted
// boundaries > is (Z/2)^{*k}.  Necessary conditions used here as a cascade (each an exact count):
//     |Hom(Gamma, S3)| = 4^k, |Hom(Gamma, D5)| = 6^k,  |Hom(Gamma, S4)| = 10^k,  |Hom(Gamma, A5)| = 16^k (k <= KA5).
// A class passing all three is a PASS and is written out for a GAP certificate (round36_orbifold_gap.g).
// Any count different from the free value proves Gamma(P) != (Z/2)^{*k}.
//
// Modes (FILE NAME as in round35_stable_mm):
//   orbsearch FILE NAME CAP MOVES [--maxtw T] [--orbtw K] [--timelimit S] [--maxstates N] [--out OUT]
//             [--stoppass 1] [--hist OUT]     BFS (optionally pruned to tw <= T, non-exhaustive), cascade on
//             every new class with tw <= K; histogram of (tw, |Hom(Gamma,S3)|) on stdout.
//   orbanneal FILE NAME CAP MOVES [--temp t --lam l --seed s --timelimit S --orbtw K --out OUT --stoppass 1]
//             Metropolis walk on E = tw + l*max(0, V - V0) below CAP (as round35 anneal); cascade on every
//             distinct visited class with tw <= K.
//   orbtest   LTFILE [--orbtw K]              cascade on lines "tw V code" (e.g. --dumptw output).
//   nstudy    FILE NAME [--depth D] [--formula S3|S3D5|none] [--negctl 1]
//                                             for every N move (v, rep) and L move: per-cell twistedness
//             before/after and the number of corners of the cell at v; checks the rule of Prop 2.1 of
//             research/round-36-orbifold.md:  tw'(f) = tw(f) + #corners(f, v)  (mod 2), new bigon twisted;
//             for L: tw'(f) = tw(f) for every old cell, the two new cells both twisted or both untwisted.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o orbmm experiments/round36_orbifold_mm.cpp
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main

// ------------------------------------------------------------------------------------------------
// finite groups (permutation groups, multiplication table)
struct FGroup {
    string name;
    int n = 0, ninv = 0;
    vector<vector<int>> mul;
    vector<int> inv;
    vector<char> sq1;  // x^2 = 1
};
static FGroup make_fgroup(const string& name, const vector<vector<int>>& gens) {
    int d = gens[0].size();
    vector<vector<int>> els;
    map<vector<int>, int> idx;
    vector<int> e(d);
    iota(e.begin(), e.end(), 0);
    els.push_back(e);
    idx[e] = 0;
    for (size_t i = 0; i < els.size(); i++)
        for (auto& g : gens) {
            vector<int> p(d);
            for (int x = 0; x < d; x++) p[x] = g[els[i][x]];
            if (!idx.count(p)) { idx[p] = els.size(); els.push_back(p); }
        }
    FGroup G;
    G.name = name;
    G.n = els.size();
    G.mul.assign(G.n, vector<int>(G.n));
    G.inv.assign(G.n, 0);
    for (int a = 0; a < G.n; a++)
        for (int b = 0; b < G.n; b++) {
            vector<int> p(d);
            for (int x = 0; x < d; x++) p[x] = els[b][els[a][x]];
            G.mul[a][b] = idx[p];
        }
    for (int a = 0; a < G.n; a++)
        for (int b = 0; b < G.n; b++)
            if (G.mul[a][b] == 0) G.inv[a] = b;
    G.sq1.assign(G.n, 0);
    for (int a = 0; a < G.n; a++) {
        G.sq1[a] = G.mul[a][a] == 0;
        if (G.sq1[a] && a) G.ninv++;
    }
    return G;
}

// faces with edge words (edge index, sign) and twistedness, from the slot encoding
struct OFace { vector<pair<int, int>> bd; vector<int> verts, cin, cout; bool tw; };
static vector<OFace> oface_list(const Poly& P, int& E) {
    int V = P.V;
    vector<int> eoh(4 * V, -1);
    E = 0;
    for (int h = 0; h < 4 * V; h++)
        if (h < P.partner[h]) { eoh[h] = E; eoh[P.partner[h]] = E; E++; }
    vector<char> used(16 * V, 0);
    vector<OFace> out;
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b || used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                OFace F;
                int cv = v, ci = a, co = b;
                int lab0 = 0;
                while (lab0 == a || lab0 == b) lab0++;
                int lab = lab0;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    int h = 4 * cv + co, h2 = P.partner[h];
                    F.verts.push_back(cv);
                    F.cin.push_back(ci);
                    F.cout.push_back(co);
                    F.bd.push_back({eoh[h], h < h2 ? +1 : -1});
                    lab = P.perm[h][lab];
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                F.tw = lab != lab0;
                out.push_back(F);
            }
    return out;
}

// |Hom(Gamma(P), G)| by backtracking over the labels of the non-tree edges (tree gauge-fixed to 1).
// If cap >= 0 the search stops as soon as the count exceeds cap (returns cap+1).  Returns -1 if maxnodes hit.
static long long HOM_MAXNODES = 200000000LL;  // node limit of one hom count (--maxnodes); exceeded -> -1
struct HomCounter {
    const FGroup* G;
    vector<OFace> F;
    int E;
    vector<int> order, lab, forced;
    vector<vector<int>> check_at;
    vector<char> rule;  // 1: hol^2 = 1 (twisted), 0: hol = 1
    long long count = 0, cap = -1, nodes = 0, maxnodes = HOM_MAXNODES;
    bool stop = false, aborted = false;
    int hol(const OFace& f) const {
        int h = 0;
        for (auto& [e, s] : f.bd) h = G->mul[h][s > 0 ? lab[e] : G->inv[lab[e]]];
        return h;
    }
    bool ok_face(int fi) const {
        int h = hol(F[fi]);
        return rule[fi] ? G->sq1[h] : h == 0;
    }
    void rec(size_t i) {
        if (stop) return;
        if (++nodes > maxnodes) { aborted = stop = true; return; }
        if (i == order.size()) {
            count++;
            if (cap >= 0 && count > cap) stop = true;
            return;
        }
        int e = order[i];
        if (forced[i] >= 0) {
            const OFace& f = F[forced[i]];
            int A = 0, B = 0, s = 0;
            bool after = false;
            for (auto& [e2, s2] : f.bd) {
                if (e2 == e) { s = s2; after = true; continue; }
                int y = s2 > 0 ? lab[e2] : G->inv[lab[e2]];
                if (!after) A = G->mul[A][y]; else B = G->mul[B][y];
            }
            int xs = G->mul[G->inv[A]][G->inv[B]];
            lab[e] = s > 0 ? xs : G->inv[xs];
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
            lab[e] = -1;
            return;
        }
        for (int x = 0; x < G->n && !stop; x++) {
            lab[e] = x;
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
        }
        lab[e] = -1;
    }
};

static long long count_gamma_homs(const FGroup& G, const Poly& P, long long cap, bool orbifold = true) {
    int V = P.V, E;
    HomCounter C;
    C.F = oface_list(P, E);
    C.G = &G;
    C.E = E;
    vector<int> eoh(4 * V, -1);
    {
        int k = 0;
        for (int h = 0; h < 4 * V; h++)
            if (h < P.partner[h]) { eoh[h] = k; eoh[P.partner[h]] = k; k++; }
    }
    vector<char> tree(E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[eoh[h]] = 1; q.push_back(u); }
        }
    }
    C.lab.assign(E, -1);
    vector<int> freee;
    for (int e = 0; e < E; e++) { if (tree[e]) C.lab[e] = 0; else freee.push_back(e); }
    C.rule.assign(C.F.size(), 0);
    for (size_t i = 0; i < C.F.size(); i++) C.rule[i] = orbifold && C.F[i].tw;
    vector<char> placed(E, 0);
    for (int e = 0; e < E; e++) placed[e] = tree[e];
    while (C.order.size() < freee.size()) {
        vector<long> score(E, LONG_MIN);
        for (int e : freee) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < C.F.size(); i++) {
            map<int, int> un;
            for (auto& [e, s] : C.F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                if (un.size() == 1) {
                    score[kv.first] += 100;
                    if (!C.rule[i] && kv.second == 1) score[kv.first] += 100000;
                }
                score[kv.first] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : freee) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    vector<int> pos(E, -1);
    for (size_t i = 0; i < C.order.size(); i++) pos[C.order[i]] = i;
    C.check_at.assign(C.order.size(), {});
    C.forced.assign(C.order.size(), -1);
    for (size_t fi = 0; fi < C.F.size(); fi++) {
        int last = -1;
        for (auto& [e, s] : C.F[fi].bd) last = max(last, pos[e]);
        if (last < 0) { if (!C.ok_face(fi)) return 0; continue; }
        C.check_at[last].push_back(fi);
        if (!C.rule[fi] && C.forced[last] < 0) {
            int occ = 0;
            for (auto& [e, s] : C.F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced[last] = fi;
        }
    }
    C.cap = cap;
    C.rec(0);
    if (C.aborted) return -1;
    return C.count;
}

// |Hom(<x_0..x_{n-1} | words>, G)| where words[i] is a list of (generator, sign) and sq[i] = 1 asks for
// word^2 = 1 instead of word = 1 (all generators free; same backtracking as count_gamma_homs).
static long long count_presentation_homs(const FGroup& G, int n, const vector<vector<pair<int, int>>>& words,
                                         const vector<char>& sq) {
    HomCounter C;
    C.G = &G;
    C.E = n;
    C.F.resize(words.size());
    for (size_t i = 0; i < words.size(); i++) { C.F[i].bd = words[i]; C.F[i].tw = sq[i]; }
    C.rule.assign(words.size(), 0);
    for (size_t i = 0; i < words.size(); i++) C.rule[i] = sq[i];
    C.lab.assign(n, -1);
    vector<char> placed(n, 0);
    vector<int> freee(n);
    iota(freee.begin(), freee.end(), 0);
    while ((int)C.order.size() < n) {
        vector<long> score(n, LONG_MIN);
        for (int e : freee) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < C.F.size(); i++) {
            map<int, int> un;
            for (auto& [e, sg] : C.F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                if (un.size() == 1) { score[kv.first] += 100; if (!C.rule[i] && kv.second == 1) score[kv.first] += 100000; }
                score[kv.first] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : freee) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    vector<int> pos(n, -1);
    for (int i = 0; i < n; i++) pos[C.order[i]] = i;
    C.check_at.assign(n, {});
    C.forced.assign(n, -1);
    for (size_t fi = 0; fi < C.F.size(); fi++) {
        int last = -1;
        for (auto& [e, sg] : C.F[fi].bd) last = max(last, pos[e]);
        if (last < 0) { if (!C.ok_face(fi)) return 0; continue; }
        C.check_at[last].push_back(fi);
        if (!C.rule[fi] && C.forced[last] < 0) {
            int occ = 0;
            for (auto& [e, sg] : C.F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced[last] = fi;
        }
    }
    C.rec(0);
    return C.aborted ? -1 : C.count;
}

static FGroup GS3, GD5, GS4, GA5;
static int KA5 = 3;  // apply the A5 stage for tw <= KA5
static void init_groups() {
    GS3 = make_fgroup("S3", {{1, 0, 2}, {1, 2, 0}});
    GD5 = make_fgroup("D5", {{1, 2, 3, 4, 0}, {0, 4, 3, 2, 1}});
    GS4 = make_fgroup("S4", {{1, 0, 2, 3}, {1, 2, 3, 0}});
    GA5 = make_fgroup("A5", {{1, 2, 0, 3, 4}, {0, 1, 3, 4, 2}, {1, 0, 3, 2, 4}});
}
static long long ipow(long long b, int e) { long long r = 1; while (e--) r *= b; return r; }

// stage: -1 fail S3, 0 fail D5, 1 fail S4, 2 fail A5, 3 pass.  Counts: exact for S3 (histogram); D5, S4, A5 stop
// as soon as the count exceeds the free value (then free value + 1 is reported).
struct Verdict { int stage; long long s3, d5, s4, a5; };
static Verdict cascade(const Poly& P, int tw) {
    Verdict R{-1, -2, -2, -2, -2};
    long long f3 = ipow(1 + GS3.ninv, tw), f5 = ipow(1 + GD5.ninv, tw), f4 = ipow(1 + GS4.ninv, tw),
              fa = ipow(1 + GA5.ninv, tw);
    // a count of -1 means the node limit was hit: the class is UNDECIDED (stage 4) and is written out with the passes
    R.s3 = count_gamma_homs(GS3, P, -1);
    if (R.s3 == -1) { R.stage = 4; return R; }
    if (R.s3 != f3) return R;
    R.stage = 0;
    R.d5 = count_gamma_homs(GD5, P, f5);
    if (R.d5 == -1) { R.stage = 4; return R; }
    if (R.d5 != f5) return R;
    R.stage = 1;
    R.s4 = count_gamma_homs(GS4, P, f4);
    if (R.s4 == -1) { R.stage = 4; return R; }
    if (R.s4 != f4) return R;
    R.stage = 2;
    if (tw <= KA5) {
        R.a5 = count_gamma_homs(GA5, P, fa);
        if (R.a5 == -1) { R.stage = 4; return R; }
        if (R.a5 != fa) return R;
    }
    R.stage = 3;
    return R;
}

struct OrbStats {
    map<pair<int, long long>, long> d5hist;  // (tw, |Hom(Gamma,S3)|)
    map<pair<int, int>, long> stagehist;     // (tw, stage)
    long tested = 0, passes = 0;
    FILE* passf = nullptr;
    bool stoppass = false;
    void record(const Poly& P, int tw, const string& code, const char* tag) {
        Verdict R = cascade(P, tw);
        tested++;
        d5hist[{tw, R.s3}]++;
        stagehist[{tw, R.stage}]++;
        if (R.stage == 3 || R.stage == 4) {
            passes++;
            if (passf) { fprintf(passf, "%d %d %s\n", tw, P.V, code_str(code).c_str()); fflush(passf); }
            fprintf(stderr, "   %s (%s): tw=%d V=%d S3=%lld D5=%lld S4=%lld A5=%lld\n", R.stage == 3 ? "PASS" : "UNDECIDED",
                    tag, tw, P.V, R.s3, R.d5, R.s4, R.a5);
        }
    }
    void print() const {
        printf("orbifold cascade: tested=%ld passes+undecided=%ld\n  stages (tw,stage[-1=S3 fail,0=D5 fail,1=S4 fail,2=A5 fail,3=pass,4=undecided]): ", tested, passes);
        for (auto& kv : stagehist) printf("(%d,%d):%ld ", kv.first.first, kv.first.second, kv.second);
        printf("\n  S3 counts (tw,count; free value 4^tw): ");
        for (auto& kv : d5hist) printf("(%d,%lld):%ld ", kv.first.first, kv.first.second, kv.second);
        printf("\n");
        fflush(stdout);
    }
};

// BFS with cascade
static void orbsearch(const Poly& P0, int cap, const vector<int>& kinds, int maxtw, int orbtw, long maxstates,
                      double timelimit, OrbStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    unordered_map<string, int> index;
    index.reserve(1 << 20);
    vector<const string*> codes;
    map<pair<int, int>, long> byVtw;
    int tw0;
    string c0 = canon(P0, &tw0);
    auto it0 = index.emplace(c0, 0).first;
    codes.push_back(&it0->first);
    byVtw[{P0.V, tw0}]++;
    if (tw0 <= orbtw) S.record(P0, tw0, c0, "start");
    string status = "exhausted";
    size_t head = 0;
    long expanded = 0;
    bool done = S.stoppass && S.passes > 0;
    while (!done && head < codes.size()) {
        if ((long)codes.size() > maxstates) { status = "maxstates"; break; }
        if ((expanded & 255) == 0 && elapsed() > timelimit) { status = "timelimit"; break; }
        Poly P = decode(*codes[head++]);
        expanded++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                if (done) return;
                int twq;
                if (maxtw < (1 << 29)) {
                    vector<int> vin0;
                    faces_info(Q, vin0, nullptr, &twq);
                    if (twq > maxtw) return;
                }
                string cq = canon(Q, &twq);
                if (twq > maxtw) return;
                auto ins = index.emplace(std::move(cq), (int)codes.size());
                if (!ins.second) return;
                codes.push_back(&ins.first->first);
                byVtw[{Q.V, twq}]++;
                if (twq <= orbtw) {
                    S.record(Q, twq, ins.first->first, "bfs");
                    if (S.stoppass && S.passes > 0) done = true;
                }
            });
            if (done) break;
        }
        if ((expanded % 200000) == 0)
            fprintf(stderr, "   expanded %ld states %zu tested %ld (%.0fs)\n", expanded, codes.size(), S.tested, elapsed());
    }
    if (done) status = "pass";
    printf("status=%s states=%zu expanded=%ld secs=%.1f\n  (V,tw)={", status.c_str(), codes.size(), expanded, elapsed());
    bool first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n");
    S.print();
}

static void orbanneal(const Poly& P0, int cap, const vector<int>& kinds, double temp, double lam, unsigned seed,
                      double timelimit, int orbtw, OrbStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U01(0, 1);
    Poly P = P0;
    vector<int> vin;
    int tw;
    faces_info(P, vin, nullptr, &tw);
    int V0 = P0.V;
    auto energy = [&](int V, int t) { return t + lam * max(0, V - V0); };
    double E = energy(P.V, tw);
    unordered_set<string> seen;
    long acc = 0, steps = 0;
    map<int, long> visits;
    vector<Poly> cand;
    while (true) {
        if ((steps & 1023) == 0 && elapsed() > timelimit) break;
        steps++;
        int k = kinds[rng() % kinds.size()];
        if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
        cand.clear();
        for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
        if (cand.empty()) continue;
        const Poly& Q = cand[rng() % cand.size()];
        int twq;
        faces_info(Q, vin, nullptr, &twq);
        double Eq = energy(Q.V, twq);
        if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
            P = Q; E = Eq; tw = twq; acc++;
            visits[tw]++;
            if (tw <= orbtw) {
                string c = canon(P);
                if (seen.insert(c).second) {
                    S.record(P, tw, c, "anneal");
                    if (S.stoppass && S.passes > 0) break;
                }
            }
        }
    }
    printf("anneal: steps=%ld accepted=%ld distinct low-tw classes=%zu secs=%.0f visits by tw={", steps, acc, seen.size(), elapsed());
    for (auto& kv : visits) printf("%d: %ld, ", kv.first, kv.second);
    printf("}\n");
    S.print();
}

// ------------------------------------------------------------------------------------------------
// nstudy: per-cell twistedness change under N and L moves (Prop 2.1 of the report)
// SUBSET_OK[kind][S]: the rule "flip(f) = #(corners of f at v lying on a sheet in S) mod 2" holds on every move
// seen so far; sheets in King's order a,b,c,f,e,d = letter pairs {A,B},{A,C},{B,C},{C,D},{B,D},{A,D}.
static bool SUBSET_OK[6][64];
static bool FORMULA_CHECK = true, FORMULA_D5 = false;
static int FORMULA_SET[2] = {2, 5};  // sheets carrying y in the formula (c, d); --negctl uses (a, f)
static long FORMULA_TESTS = 0, FORMULA_FAIL = 0, FORMULA_ABORT = 0;
static bool FORMULA_VERBOSE = true;
static map<int, long> NEWTW[6];  // number of twisted cells among the created cells
static int sheet_of_letters(int X, int Y) {
    if (X > Y) swap(X, Y);
    if (X == 0 && Y == 1) return 0;
    if (X == 0 && Y == 2) return 1;
    if (X == 1 && Y == 2) return 2;
    if (X == 2 && Y == 3) return 3;
    if (X == 1 && Y == 3) return 4;
    return 5;  // {0,3}
}
static void nstudy(const Poly& P, long& nmoves, long& nviol, map<int, long>& dtw, int kind) {
    int E;
    auto F = oface_list(P, E);
    // corner (v, slot pair) -> face index; corners of the face at the moved vertex
    map<array<int, 3>, int> corner_face;
    {
        // re-trace faces with corners
        int V = P.V;
        vector<char> used(16 * V, 0);
        int fi = 0;
        for (int v = 0; v < V; v++)
            for (int a = 0; a < 4; a++)
                for (int b = 0; b < 4; b++) {
                    if (a == b || used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                    int cv = v, ci = a, co = b;
                    while (true) {
                        used[(cv * 4 + ci) * 4 + co] = 1;
                        corner_face[{cv, min(ci, co), max(ci, co)}] = fi;
                        int h = 4 * cv + co, h2 = P.partner[h];
                        int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                        if (nv == v && ns == a && no == b) break;
                        cv = nv; ci = ns; co = no;
                    }
                    fi++;
                }
    }
    int nr = kind == K_N ? NREPS_N : NREPS_L;
    const ReplPlan& pl = kind == K_N ? PLAN_N : PLAN_L;
    for (int v = 0; v < P.V; v++)
        for (int r = 0; r < nr; r++) {
            int lab[1][4];
            for (int X = 0; X < 4; X++) lab[0][X] = kind == K_N ? REPS_N[r][X] : REPS_L[r][X];
            int embv[1] = {v};
            Poly Q;
            if (!replace_conf(P, pl, embv, lab, Q)) continue;
            nmoves++;
            int E2;
            auto F2 = oface_list(Q, E2);
            // map old faces to new faces through a corner at a vertex u != v (vertex ids shift: u -> u - [u > v])
            map<array<int, 3>, int> cf2;
            {
                int V = Q.V;
                vector<char> used(16 * V, 0);
                int fi = 0;
                for (int u = 0; u < V; u++)
                    for (int a = 0; a < 4; a++)
                        for (int b = 0; b < 4; b++) {
                            if (a == b || used[(u * 4 + a) * 4 + b] || used[(u * 4 + b) * 4 + a]) continue;
                            int cv = u, ci = a, co = b;
                            while (true) {
                                used[(cv * 4 + ci) * 4 + co] = 1;
                                cf2[{cv, min(ci, co), max(ci, co)}] = fi;
                                int h = 4 * cv + co, h2 = Q.partner[h];
                                int nv = h2 >> 2, ns = h2 & 3, no = Q.perm[h][ci];
                                if (nv == u && ns == a && no == b) break;
                                cv = nv; ci = ns; co = no;
                            }
                            fi++;
                        }
            }
            if (kind == K_N && FORMULA_CHECK) {
                // Gamma(N_v P) from P alone (Prop 2.1(c)): generators = non-tree edges of P (BFS tree) and y;
                // relators: y^2, and for every cell f of P its boundary word with y inserted at each corner at v
                // on the sheets c = {B,C}, d = {A,D}, squared iff tw(f) + #corners(f, v) is odd.
                int V = P.V;
                vector<int> eoh(4 * V, -1);
                int Ecount = 0;
                for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) { eoh[h] = Ecount; eoh[P.partner[h]] = Ecount; Ecount++; }
                vector<char> tree(Ecount, 0);
                vector<int> par(V, -2);
                par[0] = -1;
                deque<int> qq = {0};
                while (!qq.empty()) {
                    int u = qq.front(); qq.pop_front();
                    for (int sl = 0; sl < 4; sl++) {
                        int h = 4 * u + sl, u2 = P.partner[h] >> 2;
                        if (par[u2] == -2) { par[u2] = u; tree[eoh[h]] = 1; qq.push_back(u2); }
                    }
                }
                vector<int> gen(Ecount, -1);
                int ng = 0;
                for (int e = 0; e < Ecount; e++) if (!tree[e]) gen[e] = ng++;
                int ygen = ng++;
                int los[4];
                for (int X = 0; X < 4; X++) los[lab[0][X]] = X;
                vector<vector<pair<int, int>>> words;
                vector<char> sq;
                words.push_back({{ygen, 1}});
                sq.push_back(1);
                for (auto& f : F) {
                    vector<pair<int, int>> wd;
                    int nc = 0;
                    for (size_t k = 0; k < f.bd.size(); k++) {
                        if (f.verts[k] == v) {
                            nc++;
                            int sh = sheet_of_letters(los[f.cin[k]], los[f.cout[k]]);
                            if (sh == FORMULA_SET[0] || sh == FORMULA_SET[1]) wd.push_back({ygen, 1});  // c={B,C}, d={A,D}
                        }
                        int e = f.bd[k].first;
                        if (gen[e] >= 0) wd.push_back({gen[e], f.bd[k].second});
                    }
                    words.push_back(wd);
                    sq.push_back((f.tw + nc) & 1);
                }
                vector<const FGroup*> FG = {&GS3};
                if (FORMULA_D5) FG.push_back(&GD5);
                for (const FGroup* G : FG) {
                    long long a = count_presentation_homs(*G, ng, words, sq), b = count_gamma_homs(*G, Q, -1);
                    FORMULA_TESTS++;
                    if (a < 0 || b < 0) FORMULA_ABORT++;
                    else if (a != b) {
                        FORMULA_FAIL++;
                        if (FORMULA_VERBOSE)
                            fprintf(stderr, "formula mismatch: G=%s v=%d rep=%d formula=%lld direct=%lld V=%d\n",
                                    G == &GS3 ? "S3" : "D5", v, r, a, b, P.V);
                    }
                }
            }
            vector<int> newof(F.size(), -1), ncorner(F.size(), 0), sheetmask(F.size(), 0);
            int letter_of_slot[4];
            for (int X = 0; X < 4; X++) letter_of_slot[lab[0][X]] = X;
            for (auto& [c, fi] : corner_face) {
                if (c[0] == v) {
                    ncorner[fi]++;
                    sheetmask[fi] ^= 1 << sheet_of_letters(letter_of_slot[c[1]], letter_of_slot[c[2]]);
                    continue;
                }
                int u2 = c[0] - (c[0] > v ? 1 : 0);
                int g = cf2.at({u2, c[1], c[2]});
                if (newof[fi] >= 0 && newof[fi] != g) { fprintf(stderr, "face map inconsistent\n"); exit(3); }
                newof[fi] = g;
            }
            int twold = 0, twnew = 0;
            for (auto& f : F) twold += f.tw;
            for (auto& f : F2) twnew += f.tw;
            dtw[twnew - twold]++;
            set<int> hit;
            for (size_t fi = 0; fi < F.size(); fi++) {
                if (newof[fi] < 0) continue;  // face with all corners at v: not mapped (counted below)
                hit.insert(newof[fi]);
                // N: flip iff #corners at v is odd (Prop 2.1a); L: flip iff the cell runs through corner c (2.1b)
                int pred = kind == K_N ? (F[fi].tw + ncorner[fi]) & 1 : ((int)F[fi].tw ^ ((sheetmask[fi] >> 2) & 1));
                if (pred != (int)F2[newof[fi]].tw) nviol++;
                int flip = (int)F[fi].tw ^ (int)F2[newof[fi]].tw;
                for (int S = 0; S < 64; S++)
                    if ((__builtin_popcount(S & sheetmask[fi]) & 1) != flip) SUBSET_OK[kind][S] = false;
            }
            // unmatched new faces: the created cells (bigon for N; for L the created cells) and old faces with
            // all corners at v
            int unmatched = 0, unmatched_tw = 0;
            for (size_t g = 0; g < F2.size(); g++)
                if (!hit.count(g)) { unmatched++; unmatched_tw += F2[g].tw; }
            int oldall = 0;
            for (size_t fi = 0; fi < F.size(); fi++) if (newof[fi] < 0) oldall++;
            if (oldall == 0) NEWTW[kind][unmatched * 10 + unmatched_tw]++;
            if (kind == K_N && oldall == 0 && !(unmatched == 1 && unmatched_tw == 1)) nviol++;
            // L: two created cells, exactly one of them twisted (Prop 2.1b)
            if (kind == K_L && oldall == 0 && !(unmatched == 2 && unmatched_tw == 1)) nviol++;
        }
}

int main(int argc, char** argv) {
    init_perms();
    init_groups();
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    map<string, string> opt;
    vector<string> pos;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i]; else pos.push_back(a);
    }
    int orbtw = opt.count("--orbtw") ? atoi(opt["--orbtw"].c_str()) : 4;
    if (opt.count("--ka5")) KA5 = atoi(opt["--ka5"].c_str());
    if (opt.count("--maxnodes")) HOM_MAXNODES = atoll(opt["--maxnodes"].c_str());
    OrbStats S;
    if (opt.count("--out")) S.passf = fopen(opt["--out"].c_str(), "w");
    S.stoppass = opt.count("--stoppass") && opt["--stoppass"] == "1";
    if (mode == "orbtest") {
        ifstream in(pos.at(0));
        string line;
        while (getline(in, line)) {
            stringstream ss(line);
            vector<int> c;
            int x;
            while (ss >> x) c.push_back(x);
            if (c.size() < 3) continue;
            string code;
            for (size_t k = 2; k < c.size(); k++) code.push_back((char)c[k]);
            Poly P = decode(code);
            int tw;
            vector<int> vin;
            faces_info(P, vin, nullptr, &tw);
            if (tw != c[0]) { fprintf(stderr, "tw mismatch\n"); return 2; }
            if (tw > orbtw) continue;
            Verdict R = cascade(P, tw);
            printf("%d %d %lld %lld %lld %lld %d\n", tw, P.V, R.s3, R.d5, R.s4, R.a5, R.stage);
            S.d5hist[{tw, R.s3}]++;
            S.stagehist[{tw, R.stage}]++;
            S.tested++;
            if (R.stage >= 3) S.passes++;
        }
        fflush(stdout);
        fprintf(stderr, "tested %ld passes %ld\n", S.tested, S.passes);
        for (auto& kv : S.stagehist) fprintf(stderr, "  tw=%d stage=%d: %ld\n", kv.first.first, kv.first.second, kv.second);
        return 0;
    }
    string file = pos.at(0), name = pos.at(1);
    auto polys = read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    Poly P0 = polys[name];
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    if (mode == "orbsearch") {
        int cap = atoi(pos.at(2).c_str());
        auto kinds = parse_kinds(pos.at(3));
        int maxtw = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : 1 << 30;
        long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 400000000L;
        printf("%s: V=%d orbsearch cap=%d moves=%s maxtw=%d orbtw=%d\n", name.c_str(), P0.V, cap, pos.at(3).c_str(), maxtw, orbtw);
        fflush(stdout);
        orbsearch(P0, cap, kinds, maxtw, orbtw, maxstates, tl, S);
    } else if (mode == "orbanneal") {
        int cap = atoi(pos.at(2).c_str());
        auto kinds = parse_kinds(pos.at(3));
        double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 0.8;
        double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.5;
        unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 36;
        printf("%s: V=%d orbanneal cap=%d temp=%.2f lam=%.2f seed=%u orbtw=%d\n", name.c_str(), P0.V, cap, temp, lam, seed, orbtw);
        fflush(stdout);
        orbanneal(P0, cap, kinds, temp, lam, seed, tl, orbtw, S);
    } else if (mode == "nstudy") {
        // the polyhedron and all its T/N neighbours (so that the sample is not only the start)
        long nm = 0, nv = 0, lm = 0, lv = 0;
        map<int, long> dN, dL;
        vector<Poly> sample = {P0};
        int depth = opt.count("--depth") ? atoi(opt["--depth"].c_str()) : 1;
        if (opt.count("--formula")) {
            FORMULA_CHECK = opt["--formula"] != "none";
            FORMULA_D5 = opt["--formula"] == "S3D5";
        }
        // --negctl 1: y on the sheets a, f (the same group: tree T u {e2}, y = e1); --negctl 2: y on a, b (wrong)
        if (opt.count("--negctl") && opt["--negctl"] == "1") { FORMULA_SET[0] = 0; FORMULA_SET[1] = 3; }
        if (opt.count("--negctl") && opt["--negctl"] == "2") { FORMULA_SET[0] = 0; FORMULA_SET[1] = 1; }
        set<string> seenc = {canon(P0)};
        for (int d = 0; d < depth; d++) {
            vector<Poly> nxt;
            for (auto& P : sample)
                for (int k : {K_T, K_N, K_TINV, K_NINV})
                    for_moves(P, k, [&](const Poly& Q, int) { if (seenc.insert(canon(Q)).second) nxt.push_back(Q); });
            for (auto& Q : nxt) sample.push_back(Q);
        }
        for (int k = 0; k < 6; k++) for (int S2 = 0; S2 < 64; S2++) SUBSET_OK[k][S2] = true;
        for (auto& P : sample) { nstudy(P, nm, nv, dN, K_N); nstudy(P, lm, lv, dL, K_L); }
        const char* SH = "abcfed";
        for (int k : {K_N, K_L}) {
            printf("  %s: sheet sets S with flip(f) = #(corners on S) mod 2 on every move: ", KNAME[k]);
            for (int S2 = 0; S2 < 64; S2++) if (SUBSET_OK[k][S2]) {
                printf("{");
                for (int i = 0; i < 6; i++) if (S2 >> i & 1) printf("%c", SH[i]);
                printf("} ");
            }
            printf("\n     created cells (10*#created + #twisted among them): ");
            for (auto& kv : NEWTW[k]) printf("%d: %ld, ", kv.first, kv.second);
            printf("\n");
        }
        printf("%s: sample %zu polyhedra; N moves %ld, rule violations %ld; L moves %ld, rule violations %ld\n",
               name.c_str(), sample.size(), nm, nv, lm, lv);
        printf("  Gamma(N_v P) formula (Prop 2.1a) against Gamma computed from N_v P: %ld hom-count comparisons "
               "(%s), %ld mismatches, %ld aborted%s\n", FORMULA_TESTS, FORMULA_D5 ? "S3, D5" : "S3", FORMULA_FAIL,
               FORMULA_ABORT,
               FORMULA_SET[0] != 0 ? "" : FORMULA_SET[1] == 3 ? " [variant: y on sheets a, f = other tree]" :
               " [NEGATIVE CONTROL: y on sheets a, b]");
        printf("  N: delta tw histogram {");
        for (auto& kv : dN) printf("%d: %ld, ", kv.first, kv.second);
        printf("}\n  L: delta tw histogram {");
        for (auto& kv : dL) printf("%d: %ld, ", kv.first, kv.second);
        printf("}\n");
    } else {
        fprintf(stderr, "unknown mode\n");
        return 1;
    }
    if (S.passf) fclose(S.passf);
    return 0;
}
