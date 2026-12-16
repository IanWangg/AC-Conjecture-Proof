// Round 53 `stable` (research/round-53-stable.md, section 2): random walks in the graph of special polyhedra of a
// 3-deformation class, to sample classes far above the explored V <= V0 + 2 components for the Q_{S5} test.
//
// The move engine is Round 35's mm35 (experiments/round35_stable_mm.cpp, included verbatim in namespace m35; nothing
// of it is changed): moves T, N, L and their inverses, canonical form canon().  A walk starts at the named spine and
// at each step chooses a move KIND uniformly among the six kinds that have at least one move keeping V <= CAP (and,
// with --minV, V >= MINV), then a move of that kind uniformly among all its applications; so up- and down-moves are
// chosen with comparable frequency and the walk covers V0 ... CAP instead of sticking to the cap.  Every move is a
// 3-deformation (T, N, L and inverses; Rounds 32-36), so every visited polyhedron lies in the 3-deformation class of
// the start.  Each visited class is printed (every --every steps) as a class-list line "tw V code" (the format of
// Round 51's .lt files, read by qfix51 / qfix52 / walk49 / cdeg51), with the step number and walk number on stderr
// optional.  Classes with tw = 0 or V < --stopV are reported at once (they would need certification: Round 33's
// verifier, Round 31's certifier).
//
// With --mu m > 0 the walk is a Metropolis walk towards few twisted cells: the proposed move (kind, then move, as
// above) is accepted with probability min(1, exp(-m * (tw(Q) - tw(P)))), otherwise the walk stays at P for that step
// (the low-tw classes are the ones nearest to B^3-like behaviour; Round 51's 15 non-A5 classes have tw = 3).
//
// With --target CODEFILE --path OUT (CODEFILE: one class-list line "tw V code"), the same walks are replayed and
// stopped when the current class has the target's canonical code; the walk from the start to it is loop-erased (a
// repeated class cuts the cycle back to its first occurrence: consecutive entries stay related by one move, up to
// isomorphism) and written in slot encoding (names stepK_KIND), to be checked by Round 33's verifier
// (round33_stable_pathverify.py: every step in both directions; Round 31's certifier on both ends).
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o walk53 experiments/round53_stable_walk.cpp
// Usage: walk53 FILE NAME CAP [--steps N] [--walks W] [--every K] [--seed S] [--minV M] [--stopV V] [--mu m]
//               [--out OUT]
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;
using m35::Poly;

int main(int argc, char** argv) {
    m35::init_perms();
    if (argc < 4) { fprintf(stderr, "usage: see header\n"); return 1; }
    string file = argv[1], name = argv[2];
    int CAP = atoi(argv[3]);
    map<string, string> opt;
    for (int i = 4; i + 1 < argc; i += 2) opt[argv[i]] = argv[i + 1];
    long steps = opt.count("--steps") ? atol(opt["--steps"].c_str()) : 1000;
    int walks = opt.count("--walks") ? atoi(opt["--walks"].c_str()) : 1;
    int every = opt.count("--every") ? atoi(opt["--every"].c_str()) : 1;
    unsigned seed = opt.count("--seed") ? (unsigned)atol(opt["--seed"].c_str()) : 53;
    int minV = opt.count("--minV") ? atoi(opt["--minV"].c_str()) : 0;
    int stopV = opt.count("--stopV") ? atoi(opt["--stopV"].c_str()) : 0;
    double mu = opt.count("--mu") ? atof(opt["--mu"].c_str()) : 0.0;
    uniform_real_distribution<double> unif(0.0, 1.0);
    auto polys = m35::read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : stdout;
    mt19937_64 rng(seed);
    string target;
    if (opt.count("--target")) {
        ifstream tf(opt["--target"]);
        int ttw, tV, x;
        tf >> ttw >> tV;
        for (int j = 0; j < 13 + 20 * tV && tf >> x; j++) target.push_back((char)x);
    }
    long lines = 0;
    map<int, long> visV;
    for (int w = 0; w < walks; w++) {
        Poly P = polys[name];
        int twP = 0;
        string cP = m35::canon(P, &twP);
        vector<pair<string, pair<Poly, int>>> trail = {{cP, {P, -1}}};  // loop-erased path (with --target)
        long accepted = 0;
        for (long s = 1; s <= steps; s++) {
            // collect the moves of each kind within the bounds
            vector<vector<Poly>> byk(6);
            for (int k = 0; k < 6; k++) {
                int nv = P.V + m35::KGROW[k];
                if (nv > CAP || nv < max(minV, 1)) continue;
                m35::for_moves(P, k, [&](const Poly& Q, int) { byk[k].push_back(Q); });
            }
            vector<int> ks;
            for (int k = 0; k < 6; k++) if (!byk[k].empty()) ks.push_back(k);
            if (ks.empty()) { fprintf(stderr, "walk %d: no move at step %ld\n", w, s); break; }
            int k = ks[rng() % ks.size()];
            const Poly& Q = byk[k][rng() % byk[k].size()];
            int twQ = 0;
            m35::canon(Q, &twQ);
            if (mu > 0 && twQ > twP && unif(rng) >= exp(-mu * (twQ - twP))) continue;  // rejected: stay at P
            P = Q;
            twP = twQ;
            accepted++;
            if (!target.empty()) {
                string cQ = m35::canon(P);
                size_t pos = trail.size();
                for (size_t i = 0; i < trail.size(); i++) if (trail[i].first == cQ) { pos = i; break; }
                if (pos < trail.size()) trail.resize(pos + 1);
                else trail.push_back({cQ, {P, k}});
                if (cQ == target) {
                    FILE* pf = fopen(opt["--path"].c_str(), "w");
                    for (size_t i = 0; i < trail.size(); i++) {
                        int kk = trail[i].second.second;
                        m35::write_poly(pf, "step" + to_string(i) + "_" + (kk < 0 ? string("start") : string(m35::KNAME[kk])),
                                        trail[i].second.first);
                    }
                    fclose(pf);
                    fprintf(stderr, "target reached: walk %d step %ld, loop-erased path of %zu moves\n", w, s, trail.size() - 1);
                    return 0;
                }
            }
            visV[P.V]++;
            if (s % every == 0 || (stopV && P.V < stopV)) {
                int tw;
                string c = m35::canon(P, &tw);
                fprintf(out, "%d %d %s\n", tw, P.V, m35::code_str(c).c_str());
                lines++;
                if (tw == 0 || (stopV && P.V < stopV)) {
                    fprintf(stderr, "ALERT walk %d step %ld: V=%d tw=%d\n", w, s, P.V, tw);
                    m35::write_poly(stderr, "alert", P);
                }
            }
        }
    }
    if (out != stdout) fclose(out);
    fprintf(stderr, "lines %ld; steps by V:", lines);
    for (auto& kv : visV) fprintf(stderr, " %d:%ld", kv.first, kv.second);
    fprintf(stderr, "\n");
    return 0;
}
