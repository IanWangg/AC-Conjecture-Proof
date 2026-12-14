// Round 38 `stable`: low-twist searches with the index-3 score (research/round-38-stable.md, section 2).
//
// Energy E(P) = S2(P) + S3(P) [+ SV4(P) + S5(P)] + mu * tw(P) + lam * max(0, V - V0), with
//   S2  = sum_{phi != 0} sum_{p in SCOREP} h_J(p)             (index 2, round-36-orbifold Proposition 5.2),
//   S3  = sum_{rho} sum_{p in P3} h_rho(p),  rho over the transitive Gamma -> S_3 up to conjugacy (computed for
//         k <= S3MAXK only; above, S3 is not computed and counts as 0, and such classes are not battery-tested),
//   SV4 = the same over the regular V_4-actions (optional, --sv4 1),
//   S5  = the same over the transitive degree-5 actions through A_5 (optional, k <= --s5max),
// where h_rho(p) = dim_{F_p} H_1(Stab rho; F_p) - (r + [p = 2] a) >= 0 is the deviation from the Kurosh prediction
// (round-37-stable Lemma 1.1, Proposition 1.4).  All scores vanish on free classes, so E is a valid search energy for
// the cover criterion Gamma(P) = (Z/2)^{*tw}.  Every class with S2 = S3 = 0 (and SV4 = 0 if used) goes through the
// full battery of round37_stable_exact (raised limits); a class passing it is written to the flag file.
// Every class visited with tw <= DUMPTW is written to the dump file (line "tw V code"; one line per class).
//
//   low anneal FILE NAME CAP MOVES [--temp t --lam l --mu m --seed s --timelimit S --twmax T --s3max K --sv4 1
//                                    --p3 2,3,5,7,11 --scorep 3,5,7 --dumptw D --dump OUT --flag OUT --cert OUT
//                                    --start LTFILE (start from the classes of an lt file, round robin restarts)
//                                    --restart N (restart from a start class every N accepted steps)]
//   low score LTFILE [--p3 ...]                     S2, S3, SV4 of every line
//
// Build (two steps: Round 37's engine is included with its main() renamed; the earlier file is not modified):
//   sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' \
//       experiments/round37_stable_exact.cpp > $S/round37_exact_lib.cpp
//   g++ -O2 -march=native -std=c++17 -I $S -I experiments -o low38 experiments/round38_stable_low.cpp
#include "round37_exact_lib.cpp"

static vector<ll> P3 = {2, 3, 5, 7, 11};
static int S3MAXK = 6;      // S3 only for k <= S3MAXK (else +inf)
static bool USE_V4 = false;
static const int BIG = 1000;

static int hsum_rho(const GPres& G, int n, const vector<array<int8_t, 8>>& img, const vector<ll>& primes) {
    auto [r, a] = predict(G, n, img);
    int s = 0;
    for (ll p : primes) {
        int got = h1dim_perm(G, n, img, p);
        int want = r + (p == 2 ? a : 0);
        if (got < want) { fprintf(stderr, "Proposition 1.4 violated (n=%d p=%lld got %d want %d)\n", n, p, got, want); exit(3); }
        s += got - want;
    }
    return s;
}

// S3: sum over transitive rho: Gamma -> S_3 up to conjugacy; returns BIG if k > S3MAXK or the hom count explodes
static int score3(const GPres& G, long* nact = nullptr) {
    if (G.k == 0) return 0;
    if (G.k > S3MAXK) return -1;  // not computed above S3MAXK (the twist penalty drives the walk down)
    HomEnum H;
    H.G = &G; H.S = &S3T;
    H.setup();
    H.cap = ipow(4, G.k) * 64;  // more than 64 times the free count: give up (score BIG)
    unordered_set<string> seen;
    int S = 0;
    long na = 0;
    H.cb = [&](const vector<int>& im) {
        vector<array<int8_t, 8>> img(G.g);
        for (int i = 0; i < G.g; i++) img[i] = S3T.el[im[i]];
        if (!transitive(G, 3, img)) return true;
        string best;
        for (int s = 0; s < S3T.N; s++) {
            string c(G.g, 0);
            int si = S3T.inv[s];
            for (int i = 0; i < G.g; i++) c[i] = (char)S3T.mul[S3T.mul[si * S3T.N + im[i]] * S3T.N + s];
            if (best.empty() || c < best) best = c;
        }
        if (!seen.insert(best).second) return true;
        na++;
        S += hsum_rho(G, 3, img, P3);
        return S < BIG;
    };
    H.rec(0);
    if (nact) *nact = na;
    if (H.count > H.cap) return BIG;
    // count deviation (Lemma 1.2): |Hom(Gamma, S3)| - 4^k (>= 0 by Prop 5.2 for the D_3 = S_3 count)
    return min(S, BIG);
}
// S5: the same over the transitive degree-5 actions through A_5 (k <= S5MAXK; 0 if not computed)
static int S5MAXK = 0;
static int score5(const GPres& G) {
    if (G.k == 0 || G.k > S5MAXK) return 0;
    HomEnum H;
    H.G = &G; H.S = &A5T;
    H.setup();
    H.cap = ipow(16, G.k) * 64;
    unordered_set<string> seen;
    int S = 0;
    H.cb = [&](const vector<int>& im) {
        vector<array<int8_t, 8>> img(G.g);
        for (int i = 0; i < G.g; i++) img[i] = A5T.el[im[i]];
        if (!transitive(G, 5, img)) return true;
        string best;
        for (int s = 0; s < A5T.N; s++) {
            string c(G.g, 0);
            int si = A5T.inv[s];
            for (int i = 0; i < G.g; i++) c[i] = (char)A5T.mul[A5T.mul[si * A5T.N + im[i]] * A5T.N + s];
            if (best.empty() || c < best) best = c;
        }
        if (!seen.insert(best).second) return true;
        S += hsum_rho(G, 5, img, P3);
        return S < BIG;
    };
    H.rec(0);
    if (H.count > H.cap) return BIG;
    return min(S, BIG);
}
static int scoreV4(const GPres& G) {
    if (G.k < 2) return 0;
    auto phis = all_phis(G);
    int m = phis.size(), S = 0;
    for (int a = 0; a < m; a++)
        for (int b = a + 1; b < m; b++) {
            int c = ((a + 1) ^ (b + 1)) - 1;
            if (c < b) continue;
            vector<array<int8_t, 8>> img(G.g);
            for (int i = 0; i < G.g; i++) {
                int t = (phis[a] >> i & 1) | ((phis[b] >> i & 1) << 1);
                for (int d = 0; d < 4; d++) img[i][d] = d ^ t;
            }
            S += hsum_rho(G, 4, img, P3);
            if (S >= BIG) return BIG;
        }
    return S;
}

struct Sc { int s2 = 0, s3 = 0, sv4 = 0, s5 = 0; };  // s3 = -1: not computed (k > S3MAXK), counts as 0 in the energy
static Sc full_score(const GPres& G) {
    Sc s;
    s.s2 = score_of(G);
    s.s3 = score3(G);
    if (USE_V4 && G.k <= S3MAXK) s.sv4 = scoreV4(G);
    s.s5 = score5(G);
    return s;
}

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    vector<string> pos;
    map<string, string> opt;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    auto plist = [](const string& s) { vector<ll> v; stringstream ss(s); string t; while (getline(ss, t, ',')) v.push_back(atoll(t.c_str())); return v; };
    if (opt.count("--p3")) P3 = plist(opt["--p3"]);
    if (opt.count("--scorep")) SCOREP = plist(opt["--scorep"]);
    if (opt.count("--s3max")) S3MAXK = atoi(opt["--s3max"].c_str());
    if (opt.count("--sv4")) USE_V4 = atoi(opt["--sv4"].c_str()) != 0;
    if (opt.count("--s5max")) S5MAXK = atoi(opt["--s5max"].c_str());
    // battery limits for the exact test of score-0 classes (raised defaults)
    K3 = opt.count("--k3") ? atoi(opt["--k3"].c_str()) : 9;
    KV4 = opt.count("--kv4") ? atoi(opt["--kv4"].c_str()) : 8;
    KS4 = opt.count("--ks4") ? atoi(opt["--ks4"].c_str()) : 5;
    KA5 = opt.count("--ka5") ? atoi(opt["--ka5"].c_str()) : 5;
    if (opt.count("--cert")) CERTF = fopen(opt["--cert"].c_str(), "w");
    FILE* flagf = opt.count("--flag") ? fopen(opt["--flag"].c_str(), "w") : nullptr;
    if (mode == "score") {
        vector<Poly> polys;
        auto items = read_lt(pos.at(0), polys);
        for (size_t i = 0; i < items.size(); i++) {
            GPres G = make_pres(polys[i]);
            long na = 0;
            int s2 = score_of(G), s3 = score3(G, &na), sv = USE_V4 ? scoreV4(G) : -1, s5 = score5(G);
            printf("%d %d S2=%d S3=%d SV4=%d S5=%d nact3=%ld\n", items[i].first, polys[i].V, s2, s3, sv, s5, na);
            fflush(stdout);
        }
        return 0;
    }
    if (mode != "anneal") { fprintf(stderr, "unknown mode\n"); return 1; }
    string file = pos.at(0), name = pos.at(1);
    int cap = atoi(pos.at(2).c_str());
    auto kinds = parse_kinds(pos.at(3));
    double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 1.0;
    double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.5;
    double mu = opt.count("--mu") ? atof(opt["--mu"].c_str()) : 1.0;
    unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 38;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 600;
    int twmax = opt.count("--twmax") ? atoi(opt["--twmax"].c_str()) : 6;
    int dumptw = opt.count("--dumptw") ? atoi(opt["--dumptw"].c_str()) : -1;
    long restart = opt.count("--restart") ? atol(opt["--restart"].c_str()) : 0;
    FILE* dumpf = opt.count("--dump") ? fopen(opt["--dump"].c_str(), "w") : nullptr;
    vector<Poly> starts;
    if (opt.count("--start")) {
        vector<Poly> ps;
        read_lt(opt["--start"], ps);
        starts = ps;
    } else {
        auto polys = read_polys(file);
        if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
        starts.push_back(polys[name]);
    }
    int V0 = starts[0].V;
    if (opt.count("--v0")) V0 = atoi(opt["--v0"].c_str());
    printf("%s: anneal cap=%d moves=%s temp=%.2f lam=%.2f mu=%.2f seed=%u twmax=%d s3max=%d sv4=%d starts=%zu V0=%d p3=",
           name.c_str(), cap, pos.at(3).c_str(), temp, lam, mu, seed, twmax, S3MAXK, (int)USE_V4, starts.size(), V0);
    for (ll p : P3) printf("%lld,", p);
    printf(" scorep=");
    for (ll p : SCOREP) printf("%lld,", p);
    printf("\n");
    fflush(stdout);

    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U01(0, 1);
    struct Rec { Sc s; int tw, V; string verdict; };
    unordered_map<string, Rec> cache;
    map<pair<int, int>, long> zero_by_twV;           // classes with S2 = S3 (= SV4) = 0 by (tw, V)
    map<int, int> min_s23_by_tw;                     // min S2 + S3 by tw
    map<int, long> classes_by_tw;
    map<pair<int, string>, long> verdicts;           // battery verdicts on zero-score classes
    long flagged = 0;
    auto evaluate = [&](const Poly& Q, int twq) -> Rec& {
        string c = canon(Q);
        auto it = cache.find(c);
        if (it != cache.end()) return it->second;
        GPres G = make_pres(Q);
        Rec R;
        R.tw = twq; R.V = Q.V;
        R.s = full_score(G);
        classes_by_tw[twq]++;
        int s23 = R.s.s2 + max(0, R.s.s3);
        if (!min_s23_by_tw.count(twq) || s23 < min_s23_by_tw[twq]) min_s23_by_tw[twq] = s23;
        if (dumpf && twq <= dumptw) { fprintf(dumpf, "%d %d %s\n", twq, Q.V, code_str(c).c_str()); fflush(dumpf); }
        if (R.s.s2 == 0 && R.s.s3 == 0 && R.s.sv4 == 0 && R.s.s5 == 0) {  // (classes with k > S3MAXK are not tested)
            zero_by_twV[{twq, Q.V}]++;
            Poly Pc = decode(c);
            Verdict Vd = exact_test(Pc, c);
            R.verdict = Vd.kind;
            verdicts[{twq, Vd.kind}]++;
            if (!Vd.cert) {
                flagged++;
                fprintf(stderr, "   FLAGGED tw=%d V=%d stages=%d (%.0fs)\n", twq, Q.V, Vd.stages, elapsed());
                if (flagf) { fprintf(flagf, "%d %d %s\n", twq, Q.V, code_str(c).c_str()); fflush(flagf); }
            }
        }
        return cache.emplace(c, R).first->second;
    };
    auto energy = [&](const Rec& R) { return R.s.s2 + max(0, R.s.s3) + R.s.sv4 + R.s.s5 + mu * R.tw + lam * max(0, R.V - V0); };
    size_t si = 0;
    Poly P = starts[0];
    vector<int> vin;
    int tw;
    faces_info(P, vin, nullptr, &tw);
    double E = energy(evaluate(P, tw));
    long steps = 0, acc = 0, last_acc = 0;
    double bestE = E;
    vector<Poly> cand;
    map<int, long> visits;
    while (true) {
        if ((steps & 31) == 0 && elapsed() > tl) break;
        steps++;
        // restart from the next start class every RESTART accepted steps, or after 100,000 proposals without an
        // accepted step (a class at the cap whose moves all leave the twist window; Round 38 r137 run)
        if (restart > 0 && starts.size() > 1 && ((acc > 0 && acc % restart == 0) || steps - last_acc > 100000)) {
            last_acc = steps;
            si = (si + 1) % starts.size();
            P = starts[si];
            faces_info(P, vin, nullptr, &tw);
            E = energy(evaluate(P, tw));
            acc++;
        }
        int k = kinds[rng() % kinds.size()];
        if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
        cand.clear();
        for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
        if (cand.empty()) continue;
        const Poly& Q = cand[rng() % cand.size()];
        int twq;
        faces_info(Q, vin, nullptr, &twq);
        if (twq == 0) { printf("UNTWISTED class met: V=%d code=%s\n", Q.V, code_str(canon(Q)).c_str()); fflush(stdout); continue; }
        if (twq > twmax) continue;
        Rec& R = evaluate(Q, twq);
        double Eq = energy(R);
        if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
            P = Q; E = Eq; tw = twq; acc++; last_acc = steps;
            visits[tw]++;
            if (E < bestE) { bestE = E; fprintf(stderr, "   new best E=%.1f (S2=%d S3=%d tw=%d V=%d) (%.0fs)\n", E, R.s.s2, R.s.s3, R.tw, R.V, elapsed()); }
        }
    }
    printf("anneal: steps=%ld accepted=%ld classes=%zu secs=%.0f flagged=%ld best E=%.1f\n", steps, acc, cache.size(), elapsed(), flagged, bestE);
    printf("  classes by tw: ");
    for (auto& kv : classes_by_tw) printf("%d:%ld ", kv.first, kv.second);
    printf("\n  accepted visits by tw: ");
    for (auto& kv : visits) printf("%d:%ld ", kv.first, kv.second);
    printf("\n  min S2+S3 by tw: ");
    for (auto& kv : min_s23_by_tw) printf("%d:%d ", kv.first, kv.second);
    printf("\n  zero-score classes by (tw,V): ");
    for (auto& kv : zero_by_twV) printf("(%d,%d):%ld ", kv.first.first, kv.first.second, kv.second);
    printf("\n  battery verdicts on zero-score classes (tw, kind): ");
    for (auto& kv : verdicts) printf("(%d,%s):%ld ", kv.first.first, kv.first.second.c_str(), kv.second);
    printf("\n");
    if (CERTF) fclose(CERTF);
    if (flagf) fclose(flagf);
    if (dumpf) fclose(dumpf);
    return 0;
}
