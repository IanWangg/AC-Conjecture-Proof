// Round 53 `stable` (research/round-53-stable.md, section 3): a search of the low-tw part of a 3-deformation class for
// classes whose least dihedral defect sits at a large prime (candidates for a large least certificate degree d(P)).
//
// Walk49's engine (experiments/round49_stable_walk.cpp, included verbatim in namespace w49: Round 35's moves and
// canonical form, Round 36's face tracer, the dihedral defects Delta_p by Gaussian elimination mod p) is used
// unchanged.  Breadth-first search of the component of the start in the graph of special polyhedra with V <= CAP and
// tw <= MAXTW (all six moves; classes with more twisted cells are discarded, as walk49's dsearch: a pruned,
// non-exhaustive search of the class).  Every class with tw = TWTEST (default 2) is classified:
//   THMC   (Round 47 Theorem C: non-free, d in {3, 4}),
//   least prime p in 3, 5, 7, 11, 13, ..., 41 with Delta_p > 0 (a split dihedral D_p quotient: a certificate on p
//          points; Round 48 Corollary D.2, Round 49 Proposition 4.1),
//   SURV   none of these.
// Classes with THMC false, Delta_3 = Delta_5 = Delta_7 = 0 and some Delta_p > 0 at p >= 11 are written to --out as
// "tw V code  D11 D13 ... D41" (candidates for d >= 8: their least certificate degree is decided afterwards by
// cdeg51 and GAP's low-index subgroups, experiments/round53_stable_lowidx.py).
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o dsearch53 experiments/round53_stable_dsearch.cpp
// Usage: dsearch53 FILE NAME CAP [--maxtw 2] [--twtest 2] [--maxstates N] [--timelimit S] [--out FILE]
//        NAME = -lt: FILE is a class list ("tw V code" lines) and the search starts from all its classes at once.
#include <bits/stdc++.h>
namespace w49 {
#define main round49_walk_main
#include "round49_stable_walk.cpp"
#undef main
}  // namespace w49
using namespace std;

int main(int argc, char** argv) {
    w49::r36::init_perms();
    if (argc < 4) { fprintf(stderr, "usage: see header\n"); return 1; }
    string file = argv[1], name = argv[2];
    int cap = atoi(argv[3]);
    map<string, string> opt;
    for (int i = 4; i + 1 < argc; i += 2) opt[argv[i]] = argv[i + 1];
    int maxtw = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : 2;
    int twtest = opt.count("--twtest") ? atoi(opt["--twtest"].c_str()) : 2;
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 20000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : nullptr;
    vector<w49::r36::Poly> starts;
    if (name == "-lt") {
        ifstream in(file);
        string line;
        while (getline(in, line)) {
            stringstream ss(line);
            int tw, V;
            if (!(ss >> tw >> V)) continue;
            string c;
            int x;
            for (int j = 0; j < 13 + 20 * V && ss >> x; j++) c.push_back((char)x);
            if ((int)c.size() != 13 + 20 * V) { fprintf(stderr, "bad code line\n"); return 1; }
            starts.push_back(w49::r36::decode(c));
        }
    } else {
        auto polys = w49::r36::read_polys(file);
        if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
        starts.push_back(polys[name]);
    }
    vector<int> kinds = w49::r36::parse_kinds("T,Tinv,N,Ninv,L,Linv");
    const vector<vector<int>> PSETS = {{3, 5, 7}, {11, 13, 17}, {19, 23, 29}, {31, 37, 41}};
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    unordered_map<string, int> index;
    index.reserve(1 << 22);
    vector<const string*> codes;
    map<pair<int, int>, long> byVtw;
    map<pair<int, string>, long> verd;  // (V, verdict) for tw = twtest
    long nout = 0;
    auto classify = [&](const w49::r36::Poly& Q, const string& code, int tw) {
        if (tw != twtest) return;
        string v = "SURV";
        vector<int> deltas;
        bool stop = false;
        for (size_t s = 0; s < PSETS.size() && !stop; s++) {
            w49::PRIMES = PSETS[s];
            w49::DInfo D = w49::dclassify(Q);
            if (D.bad) { v = "BAD"; stop = true; break; }
            if (s == 0 && D.thmC) { v = "THMC"; stop = true; break; }
            for (int i = 0; i < 3; i++) {
                deltas.push_back(D.delta[i]);
                if (D.delta[i] > 0 && v == "SURV") v = "D" + to_string(PSETS[s][i]);
            }
            if (s == 0 && v != "SURV") stop = true;  // a dihedral defect at 3, 5 or 7: d <= 7
        }
        verd[{Q.V, v}]++;
        if (out && v != "SURV" && v != "THMC" && v != "BAD" && v != "D3" && v != "D5" && v != "D7") {
            fprintf(out, "%d %d %s ", tw, Q.V, w49::r36::code_str(code).c_str());
            fprintf(out, " #");
            for (size_t i = 3; i < deltas.size(); i++) fprintf(out, " %d", deltas[i]);
            fprintf(out, "\n");
            fflush(out);
            nout++;
        }
    };
    for (auto& P0 : starts) {
        int tw0;
        string c0 = w49::r36::canon(P0, &tw0);
        auto it0 = index.emplace(c0, (int)codes.size());
        if (!it0.second) continue;
        codes.push_back(&it0.first->first);
        byVtw[{P0.V, tw0}]++;
        classify(P0, it0.first->first, tw0);
    }
    string status = "exhausted";
    size_t head = 0;
    long expanded = 0;
    while (head < codes.size()) {
        if ((long)codes.size() > maxstates) { status = "maxstates"; break; }
        if ((expanded & 255) == 0 && elapsed() > tl) { status = "timelimit"; break; }
        w49::r36::Poly P = w49::r36::decode(*codes[head++]);
        expanded++;
        for (int k : kinds) {
            if (w49::r36::KGROW[k] > 0 && P.V + w49::r36::KGROW[k] > cap) continue;
            w49::r36::for_moves(P, k, [&](const w49::r36::Poly& Q, int) {
                int twq;
                vector<int> vin0;
                w49::r36::faces_info(Q, vin0, nullptr, &twq);
                if (twq > maxtw) return;
                string cq = w49::r36::canon(Q, &twq);
                auto ins = index.emplace(std::move(cq), (int)codes.size());
                if (!ins.second) return;
                codes.push_back(&ins.first->first);
                byVtw[{Q.V, twq}]++;
                classify(Q, ins.first->first, twq);
            });
        }
        if ((expanded % 200000) == 0)
            fprintf(stderr, "   expanded %ld states %zu out %ld (%.0fs)\n", expanded, codes.size(), nout, elapsed());
    }
    printf("%s: cap=%d maxtw=%d twtest=%d status=%s states=%zu expanded=%ld secs=%.1f out=%ld\n  (V,tw)={", name.c_str(),
           cap, maxtw, twtest, status.c_str(), codes.size(), expanded, elapsed(), nout);
    bool first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n  verdicts (V, least defect prime) for tw=%d: ", twtest);
    for (auto& kv : verd) printf(" (%d,%s): %ld", kv.first.first, kv.first.second.c_str(), kv.second);
    printf("\n");
    if (out) fclose(out);
    return 0;
}
