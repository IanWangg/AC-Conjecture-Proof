// Round 41 `stable` (research/round-41-stable.md, section 1): shortest move paths from given special polyhedra to a
// member that is 3-deformable to a point for a known reason, with path files for the independent Python checker.
//
// For every input class X (lt line "tw V code") a breadth-first search over isomorphism classes (moves of the
// Round 33/35 engine, polyhedra with at most CAP vertices) runs until it meets a class Y that is
//   * untwisted (tw(Y) = 0): then Y is contractible (moves are 3-deformations, X is contractible), its thickening is a
//     contractible 3-manifold, a ball (Perelman), so Y /^ B^3 \_ pt; or
//   * free by the greedy residual of Round 39 (residual(Y) = 0, round39_stable_resid.cpp): then
//     Gamma(Y) = (Z/2)^{*tw}, and by Theorem 1.3' of round-36-orbifold Y /^ O(Y) \_ pt.  The residual is only a
//     search criterion here: the certificate for Y is produced by the Python prover round38_stable_freeproof.py and
//     re-checked by round38_stable_freecheck.py.
// T, N (and L~) moves and their inverses are 3-deformations, so X 3-deforms to a point.  The path X -> Y is written
// in slot encoding (stepK_KIND, as round35_stable_mm search --path) for round33_stable_pathverify.py --nocert, which
// confirms every step in both directions with the Round 25/32 Python code.
//
//   reach LTFILE CAP MOVES [--maxstates N] [--out OUT] [--pathdir DIR] [--first I] [--last I]
//        OUT lines: "idx tw V status len end_tw end_V end_resid end_code" (status FOUND / NOTFOUND states=...)
//   comp  LTFILE CAP MOVES [--maxstates N] [--out OUT]
//        connected components (at cap CAP) of the input classes: BFS from the first unassigned input class, every
//        input class met is assigned to it; OUT lines "idx comp"; per component: size, input classes, (V, tw) table,
//        number of untwisted and residual-0 classes.
//   neigh LTFILE CAP MOVES [--out OUT]
//        every neighbour class of every input class (moves MOVES, at most CAP vertices), deduplicated per input
//        class: OUT lines "idx KIND tw V code" (an lt line after dropping the first two fields).
//
// Build (Round 37's and Round 39's engines are included with their main() renamed):
//   sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' \
//       experiments/round37_stable_exact.cpp > $S/round37_exact_lib.cpp
//   sed 's/^int main(int argc, char\*\* argv) {/int round39_main(int argc, char** argv) {/' \
//       experiments/round39_stable_resid.cpp > $S/round39_resid_lib.cpp
//   g++ -O2 -march=native -std=c++17 -I $S -I experiments -o reach41 experiments/round41_stable_reach.cpp
#include "round39_resid_lib.cpp"

struct Found { string code; int tw = 0, resid = 0; };

static int twist_of(const Poly& P) {
    vector<int> vin;
    int tw;
    faces_info(P, vin, nullptr, &tw);
    return tw;
}

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 5) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    vector<string> pos;
    map<string, string> opt;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    vector<Poly> polys;
    auto items = read_lt(pos.at(0), polys);
    int cap = atoi(pos.at(1).c_str());
    auto kinds = parse_kinds(pos.at(2));
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 2000000L;
    FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : stdout;
    string pathdir = opt.count("--pathdir") ? opt["--pathdir"] : "";
    size_t first = opt.count("--first") ? atol(opt["--first"].c_str()) : 0;
    size_t last = opt.count("--last") ? atol(opt["--last"].c_str()) : items.size();
    auto t0 = chrono::steady_clock::now();
    if (mode == "reach") {
        long nfound = 0, nnot = 0;
        for (size_t i = first; i < items.size() && i < last; i++) {
            string c0 = canon(polys[i]);
            unordered_map<string, pair<string, int>> par;  // class -> (parent, move kind)
            deque<string> q;
            par[c0] = {"", -1};
            q.push_back(c0);
            string hit;
            int hit_tw = -1, hit_res = -1;
            long nexp = 0;
            while (!q.empty() && hit.empty()) {
                string c = q.front();
                q.pop_front();
                Poly P = decode(c);
                int tw = twist_of(P);
                int res = 0;
                if (tw > 0) res = residual_of(P).resid;
                if (tw == 0 || res == 0) { hit = c; hit_tw = tw; hit_res = res; break; }
                if (++nexp >= maxstates) break;
                for (int k : kinds) {
                    if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
                    for_moves(P, k, [&](const Poly& Q, int) {
                        string cq = canon(Q);
                        if (!par.count(cq)) { par[cq] = {c, k}; q.push_back(cq); }
                    });
                }
            }
            Poly P0 = decode(c0);
            int tw0 = twist_of(P0);
            if (hit.empty()) {
                nnot++;
                fprintf(out, "%zu %d %d NOTFOUND states=%zu expanded=%ld\n", i, tw0, P0.V, par.size(), nexp);
                fflush(out);
                continue;
            }
            vector<string> path;
            vector<int> pk;
            for (string c = hit; !c.empty(); c = par[c].first) { path.push_back(c); pk.push_back(par[c].second); }
            reverse(path.begin(), path.end());
            reverse(pk.begin(), pk.end());
            Poly PE = decode(hit);
            nfound++;
            fprintf(out, "%zu %d %d FOUND %zu %d %d %d %s\n", i, tw0, P0.V, path.size() - 1, hit_tw, PE.V, hit_res,
                    code_str(hit).c_str());
            fflush(out);
            if (!pathdir.empty() && path.size() > 1) {
                FILE* f = fopen((pathdir + "/path_" + to_string(i) + ".txt").c_str(), "w");
                for (size_t s = 0; s < path.size(); s++)
                    write_poly(f, "step" + to_string(s) + "_" + (pk[s] < 0 ? string("start") : string(KNAME[pk[s]])), decode(path[s]));
                fclose(f);
            }
        }
        fprintf(stderr, "reach cap=%d: found %ld, not found %ld, %.1fs, WH %ld, mismatches %ld\n", cap, nfound, nnot,
                chrono::duration<double>(chrono::steady_clock::now() - t0).count(), WH_APPLIED, FORMULA_MISMATCH);
        return 0;
    }
    if (mode == "neigh") {
        for (size_t i = first; i < items.size() && i < last; i++) {
            for (int k : kinds) {
                if (KGROW[k] > 0 && polys[i].V + KGROW[k] > cap) continue;
                set<string> cs;
                for_moves(polys[i], k, [&](const Poly& Q, int) { cs.insert(canon(Q)); });
                for (auto& c : cs) {
                    Poly Q = decode(c);
                    fprintf(out, "%zu %s %d %d %s\n", i, KNAME[k], twist_of(Q), Q.V, code_str(c).c_str());
                }
            }
        }
        return 0;
    }
    if (mode == "comp") {
        unordered_map<string, int> idx;
        for (size_t i = 0; i < items.size(); i++) idx[canon(polys[i])] = (int)i;
        vector<int> comp(items.size(), -1);
        int nc = 0;
        for (size_t i = 0; i < items.size(); i++) {
            if (comp[i] >= 0) continue;
            int cid = nc++;
            unordered_set<string> seen;
            deque<string> q;
            string c0 = canon(polys[i]);
            seen.insert(c0);
            q.push_back(c0);
            map<pair<int, int>, long> tab;
            long nunt = 0, nzero = 0, nin = 0;
            bool trunc = false;
            while (!q.empty()) {
                string c = q.front();
                q.pop_front();
                auto it = idx.find(c);
                if (it != idx.end() && comp[it->second] < 0) { comp[it->second] = cid; nin++; }
                Poly P = decode(c);
                int tw = twist_of(P);
                tab[{P.V, tw}]++;
                if (tw == 0) nunt++;
                else if (residual_of(P).resid == 0) nzero++;
                if ((long)seen.size() >= maxstates) { trunc = true; continue; }
                for (int k : kinds) {
                    if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
                    for_moves(P, k, [&](const Poly& Q, int) {
                        string cq = canon(Q);
                        if ((long)seen.size() < maxstates && seen.insert(cq).second) q.push_back(cq);
                    });
                }
            }
            fprintf(out, "COMP %d start=%zu classes=%zu%s inputs=%ld untwisted=%ld resid0=%ld table:", cid, i, seen.size(),
                    trunc ? "(truncated)" : "", nin, nunt, nzero);
            for (auto& [k, n] : tab) fprintf(out, " (%d,%d):%ld", k.first, k.second, n);
            fprintf(out, "\n");
            fflush(out);
        }
        for (size_t i = 0; i < items.size(); i++) fprintf(out, "IDX %zu %d\n", i, comp[i]);
        fprintf(stderr, "comp cap=%d: %d components, %.1fs\n", cap, nc,
                chrono::duration<double>(chrono::steady_clock::now() - t0).count());
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 1;
}
