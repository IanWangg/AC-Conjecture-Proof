// Round 44 `stable` (research/round-44-stable.md): twist-banded closures with bridge detection, and best-first
// searches with the escape test, around the stable candidates C4 and R107.
//
// Moves T^{+-1}, N^{+-1}, L~^{+-1} are 3-deformations (Round 25/32/33 move engine, round35_stable_mm.cpp, unchanged,
// included through round43_stable_meet.cpp).  An ESCAPE is a class that is untwisted (a special spine of B^3,
// Perelman) or has greedy residual 0 (Gamma free, so P 3-deforms to a point by round-36-orbifold Theorem 1.3');
// a MEETING is a class of a target set (e.g. B^3's tw = 2 classes of one type).  Either one, reached from a root of a
// candidate's class, would remove the candidate; its move path is written in the slot format of round35_stable_mm
// --path ("stepK_KIND"), checkable by round43_stable_pathcheck.py / round41_stable_q1check.py.
//
// Mode band:  band44 band ALT CAP MOVES [--twmax K] [--residtw T] [--ref REF.lt [--reftw R]] [--targets B.lt]
//                  [--budget N] [--timelimit S] [--dump FILE [--dumptw D]] [--dumpnew FILE] [--pathdir DIR] [--tag TAG]
//                  [--maxpaths M] [--out OUT]
//   Breadth-first closure of the roots (lines "tw V code" of ALT) among polyhedra with <= CAP vertices and tw <= K
//   (the "tw <= K band").  With --ref (a list of classes, e.g. the closed tw <= R band of the same roots), every class
//   met with tw <= R that is NOT in REF is NEW; a new class whose BFS parent is not new and has tw > R is an ENTRY:
//   the parent is a BRIDGE (a class with tw > R joining the reference band to a new region with tw <= R).  Output:
//   status (EXHAUSTED = the band is closed at this cap, or BUDGET), sizes by (V, tw) and by layer, new classes by
//   (V, tw), entries, distinct bridges by (V, tw), escapes and meetings with paths, least residuals by (V, tw).
//
// Mode best:  band44 best ALT CAP MOVES --key KEY [--twmax K] [--residtw T] [--fptw F] [--targets B.lt]
//                  [--budget N] [--timelimit S] [--pathdir DIR] [--tag TAG] [--maxhits H] [--out OUT]
//   Best-first search from the roots: the stored class with the least key is expanded next (ties: first stored first).
//     KEY twV:   (tw, V)                       - the lowest-twist region first (nested bands, smallest V first);
//     KEY resid: (greedy residual, tw, V)      - residual descent (residual computed for tw <= T, else 1000);
//     KEY novel: (tw, novelty, V)              - a class with tw <= F whose T-invariant fingerprint
//                (tw, |Hom(Gamma, A_5)|, sorted cone-removal counts kappa) was not seen before is expanded first.
//   T preserves Gamma and every cone involution (research/round-43-stable.md Lemma 2.1(a)), so the fingerprint is
//   constant on T-classes; "novel" steers the search across T-classes.  Stops at the H-th escape/meeting, budget,
//   time limit, or when no class is left (EXHAUSTED: the restricted component is closed).
//
// Mode fp:     band44 fp LT     fingerprints (tw, V, A_5 count, sorted kappa) of the classes of LT (one line each).
// Mode glue:   band44 glue LT   gluing data of the classes of LT (input of round44_stable_orbcover.py).
// Mode gdescent: band44 gdescent LT CAPPLUS [--budget N]   generalized descent for Conjecture 4.1 (see the mode).
//
// Build (S = scratch directory with the libraries of round43_stable_runs.sh part build):
//   sed 's/^int main(int argc, char\*\* argv) {/int round43_main(int argc, char** argv) {/' \
//       experiments/round43_stable_meet.cpp > $S/round43_meet_lib.cpp
//   g++ -O2 -march=native -std=c++17 -I $S -I experiments -o band44 experiments/round44_stable_band.cpp
#include "round43_meet_lib.cpp"

#include <queue>

struct CodeSet {
    Store st;
    CodeSet() { st.init(1 << 16); }
    size_t load(const string& fn, int maxtw) {
        vector<Poly> ps;
        read_lt(fn, ps);
        vector<uint8_t> buf(STRIDE);
        for (auto& P : ps) {
            int tw = 0;
            string c = canon(P, &tw);
            if (tw > maxtw) continue;
            pack_code(c, buf.data());
            bool ins;
            st.insert(buf.data(), 0xFFFFFFFFu, 255, 0, 0, ins);
        }
        return st.n;
    }
    bool has(const uint8_t* key) const { return st.n > 0 && st.find(key) >= 0; }
};

// T-invariant fingerprint: |Hom(Gamma, A_5)| and the sorted cone-removal counts (round43 conecounts)
static string fingerprint(const Poly& P, long long* a5out = nullptr) {
    GPres G = make_pres(P);
    int k = (int)G.twface.size();
    vector<long long> cnt(k, 0);
    TietzeEnum TE;
    TE.G = &G;
    TE.S = &A5T;
    TE.setup();
    TE.cb = [&](const vector<int>& im) {
        for (int i = 0; i < k; i++) {
            int h = 0;
            for (int x : G.words[G.twface[i]]) { int y = im[abs(x) - 1]; h = A5T.mul[h * A5T.N + (x > 0 ? y : A5T.inv[y])]; }
            if (h == 0) cnt[i]++;
        }
        return true;
    };
    TE.run();
    sort(cnt.begin(), cnt.end());
    if (a5out) *a5out = TE.count;
    string s = to_string(k) + ":" + to_string(TE.count) + ":";
    for (int i = 0; i < k; i++) s += (i ? "," : "") + to_string(cnt[i]);
    return s;
}


// cells of P as corner cycles; cnt[f][u] = number of corners of cell f at vertex u; twf[f] = twisted
static void cell_corners(const Poly& P, vector<vector<int>>& cnt, vector<int>& twf) {
    int V = P.V;
    vector<char> used(16 * V, 0);
    cnt.clear();
    twf.clear();
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b) continue;
                if (used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                vector<int> c(V, 0);
                int cv = v, ci = a, co = b;
                int lab = -1;
                for (int s2 = 0; s2 < 4; s2++) if (s2 != a && s2 != b) { lab = s2; break; }
                int lab0 = lab;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    c[cv]++;
                    lab = P.perm[4 * cv + co][lab];
                    int h = 4 * cv + co, h2 = P.partner[h];
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                cnt.push_back(c);
                twf.push_back(lab != lab0);
            }
}

// flip-free N^{-1} children of P: children Q = N_v^{-1} P such that P = N_u Q at a vertex u of Q where every cell of Q
// has an even number of corners (m = 0; research/round-43-stable.md Prop. 3.1'); then Gamma(Q) = Gamma(P)/<<y>>.
// With GD_FLIPS: also when every cell with an odd number of corners at u is untwisted in Q (= twisted in P), the
// hypothesis of Prop. 3.1' (by Prop. 2.1(a) of round-36-orbifold, tw_P(f) = tw_Q(f) + c_u(f) mod 2).
static int GD_FLIPS = 0;  // 1: also N^{-1} steps whose flipped cells (odd c_u(f)) are all untwisted in the child
static vector<Poly> flipfree_ninv(const Poly& P, const string& cP) {
    vector<Poly> out;
    set<string> seen;
    for_moves(P, K_NINV, [&](const Poly& Q, int) {
        string cq = canon(Q);
        if (seen.count(cq)) return;
        vector<vector<int>> cnt;
        vector<int> twf;
        cell_corners(Q, cnt, twf);
        vector<char> even(Q.V, 1);
        for (size_t f = 0; f < cnt.size(); f++)
            for (int u = 0; u < Q.V; u++)
                if ((cnt[f][u] & 1) && !(GD_FLIPS && twf[f] == 0)) even[u] = 0;
        bool ok = false;
        for_moves(Q, K_N, [&](const Poly& R2, int idx) {
            if (ok) return;
            int u = idx / 8;
            if (!even[u]) return;
            if (canon(R2) == cP) ok = true;
        });
        if (ok) { seen.insert(cq); out.push_back(Q); }
    });
    return out;
}

static void write_chain(const Store& st, size_t j, const string& fn) {
    vector<size_t> ch = chain(st, j);
    FILE* f = fopen(fn.c_str(), "w");
    if (!f) return;
    for (size_t s = 0; s < ch.size(); s++)
        write_poly(f, "step" + to_string(s) + "_" + (s == 0 ? string("start") : string(KNAME[st.kind[ch[s]]])), poly_at(st, ch[s]));
    fclose(f);
}

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    vector<string> pos;
    map<string, string> opt;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    if (pos.empty()) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = pos[0];
    if (mode == "glue") {
        // the gluing data of every class of LT in write_poly format ("classI_twT V", then 4V lines "partner p0 p1 p2 p3":
        // end h = 4v + a of vertex v is joined to end partner[h], and the local labels at v map to those at the other
        // vertex by p; dually, face a of tetrahedron v is glued to face partner[h] & 3 of tetrahedron partner[h] >> 2)
        vector<Poly> ps;
        read_lt(pos.at(1), ps);
        for (size_t i = 0; i < ps.size(); i++) write_poly(stdout, "class" + to_string(i + 1) + "_tw" + to_string(tw_of(ps[i])), ps[i]);
        return 0;
    }
    if (mode == "gdescent") {
        // band44 gdescent LT CAPPLUS [--budget N]: for each all-twisted class P (tw = V + 1) of LT, a breadth-first
        // search among moves that preserve freeness in the forward direction - T and T^{-1} (Gamma is unchanged) and
        // flip-free N^{-1} (Gamma(Q) = Gamma(P)/<<y>>, a quotient by one cone involution: research/round-43-stable.md
        // Prop. 3.1') - within the cap V(P) + CAPPLUS, for an all-twisted class with fewer vertices than P.  If one
        // exists and P were free, that class would be a smaller free all-twisted class (a smaller counterexample to
        // Conjecture 4.1).  Output per class: FOUND (path length, V reached) or NONE (states explored).
        vector<Poly> ps;
        read_lt(pos.at(1), ps);
        int cplus = atoi(pos.at(2).c_str());
        long bud = opt.count("--budget") ? atol(opt["--budget"].c_str()) : 200000;
        // --flips 1: also N^{-1} steps with flips whose flipped cells are twisted in the source (untwisted in the
        // child): then Gamma(child) is a quotient of Gamma(P)/<<y>> killing r_f instead of r_f^2 for those cells, and
        // freeness is still inherited (round-43-stable Prop. 3.1')
        GD_FLIPS = opt.count("--flips") ? atoi(opt["--flips"].c_str()) : 0;
        map<pair<int, int>, array<long, 2>> tab;
        for (size_t li = 0; li < ps.size(); li++) {
            const Poly& P0 = ps[li];
            int tw0 = 0;
            string c0 = canon(P0, &tw0);
            int cap = P0.V + cplus;
            map<string, pair<string, int>> par;  // code -> (parent code, kind: 0 T, 3 Tinv, 9 flip-free Ninv)
            deque<string> q;
            par[c0] = {"", -1};
            q.push_back(c0);
            string goal;
            long nst = 0;
            while (!q.empty() && goal.empty() && (long)par.size() < bud) {
                string c = q.front();
                q.pop_front();
                nst++;
                Poly P = decode(c);
                auto add = [&](const Poly& Q, int kind) {
                    if (!goal.empty()) return;
                    int twq = 0;
                    string cq = canon(Q, &twq);
                    if (par.count(cq)) return;
                    par[cq] = {c, kind};
                    if (twq == Q.V + 1 && Q.V < P0.V) { goal = cq; return; }
                    q.push_back(cq);
                };
                if (P.V + 1 <= cap) for_moves(P, K_T, [&](const Poly& Q, int) { add(Q, 0); });
                for_moves(P, K_TINV, [&](const Poly& Q, int) { add(Q, 3); });
                for (auto& Q : flipfree_ninv(P, c)) add(Q, 9);
            }
            int found = goal.empty() ? 0 : 1;
            tab[{P0.V, found}][0]++;
            if (found) {
                vector<int> ks;
                for (string c = goal; !par[c].first.empty(); c = par[c].first) ks.push_back(par[c].second);
                reverse(ks.begin(), ks.end());
                string kk;
                for (int k : ks) kk += string(kk.empty() ? "" : ",") + (k == 0 ? "T" : k == 3 ? "Tinv" : "Ninv0");
                printf("%zu V=%d FOUND len=%zu reachedV=%d kinds=%s states=%zu\n", li + 1, P0.V, ks.size(), (int)(unsigned char)goal[0],
                       kk.c_str(), par.size());
            } else
                printf("%zu V=%d NONE states=%zu%s\n", li + 1, P0.V, par.size(), q.empty() ? " (closed)" : " (budget)");
            fflush(stdout);
        }
        for (auto& [k, e] : tab) fprintf(stderr, "V=%d %s: %ld\n", k.first, k.second ? "descent found" : "no descent", e[0]);
        return 0;
    }
    if (mode == "fp") {
        vector<Poly> ps;
        read_lt(pos.at(1), ps);
        for (size_t i = 0; i < ps.size(); i++) {
            long long a5 = 0;
            string fp = fingerprint(ps[i], &a5);
            printf("%zu V=%d fp=%s\n", i + 1, ps[i].V, fp.c_str());
            fflush(stdout);
        }
        return 0;
    }
    FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : stdout;
    string pathdir = opt.count("--pathdir") ? opt["--pathdir"] : "";
    string tag = opt.count("--tag") ? opt["--tag"] : mode;
    long budget = opt.count("--budget") ? atol(opt["--budget"].c_str()) : 10000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3000;
    int twmax = opt.count("--twmax") ? atoi(opt["--twmax"].c_str()) : 99;
    int residtw = opt.count("--residtw") ? atoi(opt["--residtw"].c_str()) : -1;
    int maxpaths = opt.count("--maxpaths") ? atoi(opt["--maxpaths"].c_str()) : 20;
    int maxhits = opt.count("--maxhits") ? atoi(opt["--maxhits"].c_str()) : 1;
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    if (mode != "band" && mode != "best") { fprintf(stderr, "unknown mode\n"); return 1; }

    string afile = pos.at(1);
    int cap = atoi(pos.at(2).c_str());
    auto kinds = parse_kinds(pos.at(3));
    if (cap > 16) { fprintf(stderr, "CAP <= 16\n"); return 1; }
    STRIDE = 1 + 6 * cap;
    CodeSet ref, tgt;
    int reftw = opt.count("--reftw") ? atoi(opt["--reftw"].c_str()) : 3;
    bool haveref = opt.count("--ref"), havetgt = opt.count("--targets");
    if (haveref) fprintf(out, "reference set %s: %zu classes with tw <= %d\n", opt["--ref"].c_str(), ref.load(opt["--ref"], reftw), reftw);
    if (havetgt) fprintf(out, "target set %s: %zu classes\n", opt["--targets"].c_str(), tgt.load(opt["--targets"], 99));
    FILE* dump = opt.count("--dump") ? fopen(opt["--dump"].c_str(), "w") : nullptr;
    int dumptw = opt.count("--dumptw") ? atoi(opt["--dumptw"].c_str()) : twmax;
    FILE* dumpnew = opt.count("--dumpnew") ? fopen(opt["--dumpnew"].c_str(), "w") : nullptr;

    Store st;
    st.init(1 << 20);
    st.arena.reserve((size_t)(budget + 1000000) * STRIDE);
    st.parent.reserve(budget + 1000000);
    st.kind.reserve(budget + 1000000);
    st.side.reserve(budget + 1000000);
    st.depth.reserve(budget + 1000000);
    vector<uint8_t> twv, isnew;
    twv.reserve(budget + 1000000);
    isnew.reserve(budget + 1000000);
    vector<uint8_t> buf(STRIDE);
    map<pair<int, int>, long> byVtw, newVtw, bridgeVtw;
    map<pair<int, int>, int> minres;
    long nresid = 0, nescape = 0, nmeet = 0, nnew = 0, nentry = 0, nbridge = 0, ndirect = 0;
    vector<uint8_t> isbridge;
    isbridge.reserve(budget + 1000000);
    bool stop = false;

    // key machinery for mode best
    string key = opt.count("--key") ? opt["--key"] : "twV";
    int fptw = opt.count("--fptw") ? atoi(opt["--fptw"].c_str()) : 2;
    set<string> fpseen;
    map<string, long> fpcount;
    typedef pair<uint64_t, uint32_t> QE;
    priority_queue<QE, vector<QE>, greater<QE>> pq;
    long nfp = 0;

    // handle a newly stored class j (polyhedron Q, twist twq, parent par or -1); returns its residual (or -1)
    auto handle_new = [&](size_t j, const Poly& Q, int twq, long par) -> int {
        twv.push_back((uint8_t)twq);
        isnew.push_back(0);
        isbridge.push_back(0);
        byVtw[{Q.V, twq}]++;
        if (dump && twq <= dumptw) fprintf(dump, "%d %d %s\n", twq, Q.V, code_str(unpack_code(st.at(j))).c_str());
        int res = -1;
        if (havetgt && tgt.has(st.at(j))) {
            nmeet++;
            fprintf(out, "MEETING %ld tw=%d V=%d len=%d code=%s\n", nmeet, twq, Q.V, (int)st.depth[j],
                    code_str(canon(Q)).c_str());
            fflush(out);
            if (!pathdir.empty() && nmeet <= maxpaths) write_chain(st, j, pathdir + "/meet_" + tag + "_" + to_string(nmeet) + ".txt");
            if (nmeet + nescape >= maxhits) stop = true;
        }
        if (twq == 0 || twq <= residtw) {
            res = twq == 0 ? 0 : residual_of(Q).resid;
            nresid++;
            auto k2 = make_pair(Q.V, twq);
            if (!minres.count(k2) || res < minres[k2]) minres[k2] = res;
            if (res == 0) {
                nescape++;
                fprintf(out, "ESCAPE %ld tw=%d V=%d len=%d code=%s\n", nescape, twq, Q.V, (int)st.depth[j], code_str(canon(Q)).c_str());
                fflush(out);
                if (!pathdir.empty() && nescape <= maxpaths) write_chain(st, j, pathdir + "/escape_" + tag + "_" + to_string(nescape) + ".txt");
                if (nmeet + nescape >= maxhits) stop = true;
            }
        }
        if (haveref && twq <= reftw && !ref.has(st.at(j))) {
            nnew++;
            isnew[j] = 1;
            newVtw[{Q.V, twq}]++;
            if (dumpnew) fprintf(dumpnew, "%d %d %s\n", twq, Q.V, code_str(unpack_code(st.at(j))).c_str());
            if (par >= 0 && !isnew[par]) {
                if (twv[par] > reftw) {
                    nentry++;
                    if (!isbridge[par]) {
                        isbridge[par] = 1;
                        nbridge++;
                        Poly B = poly_at(st, par);
                        bridgeVtw[{B.V, twv[par]}]++;
                    }
                    if (nentry <= 5)
                        fprintf(out, "ENTRY %ld new tw=%d V=%d via bridge tw=%d (depth %d) code=%s\n", nentry, twq, Q.V, (int)twv[par],
                                (int)st.depth[par], code_str(canon(Q)).c_str());
                    if (!pathdir.empty() && nentry <= maxpaths) write_chain(st, j, pathdir + "/entry_" + tag + "_" + to_string(nentry) + ".txt");
                } else
                    ndirect++;  // a new class adjacent to the reference band inside the band: REF is not closed here
            }
        }
        return res;
    };
    auto keyof = [&](const Poly& Q, int twq, int res, size_t j) -> uint64_t {
        uint64_t seq = (uint64_t)j & ((1ULL << 40) - 1);
        if (key == "resid") {
            uint64_t r = res < 0 ? 1000 : (uint64_t)min(res, 1000);
            return (r << 50) | ((uint64_t)min(twq, 31) << 45) | ((uint64_t)Q.V << 40) | seq;
        }
        if (key == "novel") {
            uint64_t nov = 1;
            if (twq <= fptw) {
                string fp = fingerprint(Q);
                nfp++;
                fpcount[fp]++;
                if (!fpseen.count(fp)) { fpseen.insert(fp); nov = 0; }
            }
            return ((uint64_t)min(twq, 31) << 50) | (nov << 49) | ((uint64_t)Q.V << 40) | seq;
        }
        return ((uint64_t)min(twq, 31) << 50) | ((uint64_t)Q.V << 40) | seq;
    };

    // roots
    vector<Poly> pa;
    read_lt(afile, pa);
    vector<uint32_t> layer;
    for (auto& P : pa) {
        if (P.V > cap) { fprintf(stderr, "root with V > cap\n"); return 1; }
        int tw = 0;
        string c = canon(P, &tw);
        if (tw > twmax) continue;
        pack_code(c, buf.data());
        bool ins;
        long j = st.insert(buf.data(), 0xFFFFFFFFu, 255, 0, 0, ins);
        if (ins) {
            layer.push_back((uint32_t)j);
            int res = handle_new((size_t)j, P, tw, -1);
            if (mode == "best") pq.push({keyof(P, tw, res, (size_t)j), (uint32_t)j});
        }
    }
    fprintf(out, "%s %s cap=%d moves=%s twmax=%d residtw=%d roots=%zu budget=%ld%s%s\n", mode.c_str(), tag.c_str(), cap,
            pos.at(3).c_str(), twmax, residtw, layer.size(), budget, mode == "best" ? " key=" : "", mode == "best" ? key.c_str() : "");
    fflush(out);
    long nexp = 0;
    bool exhausted = false, budget_hit = false;
    vector<long> lsz{(long)layer.size()};
    map<pair<int, int>, long> expVtw;
    int maxdepth = 0;
    auto expand = [&](uint32_t i) {
        Poly P = poly_at(st, i);
        nexp++;
        expVtw[{P.V, (int)twv[i]}]++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            if (stop) break;
            for_moves(P, k, [&](const Poly& Q, int) {
                if (stop) return;
                int twq = 0;
                string c = canon(Q, &twq);
                if (twq > twmax) return;
                pack_code(c, buf.data());
                bool ins;
                long j = st.insert(buf.data(), i, (uint8_t)k, 0, (uint8_t)min(255, st.depth[i] + 1), ins);
                if (ins) {
                    maxdepth = max(maxdepth, (int)st.depth[j]);
                    int res = handle_new((size_t)j, Q, twq, (long)i);
                    if (mode == "best") pq.push({keyof(Q, twq, res, (size_t)j), (uint32_t)j});
                    else lsz.back()++;
                }
            });
        }
    };
    if (mode == "band") {
        while (!stop) {
            if (layer.empty()) { exhausted = true; break; }
            lsz.push_back(0);
            size_t n0 = st.n;
            for (size_t li = 0; li < layer.size() && !stop; li++) {
                expand(layer[li]);
                if ((nexp & 16383) == 0) {
                    fprintf(stderr, "   %s expanded %ld stored %zu new %ld entries %ld %.0fs\n", tag.c_str(), nexp, st.n, nnew, nentry, elapsed());
                    if (elapsed() > tl) { budget_hit = true; break; }
                }
                if ((long)st.n > budget) { budget_hit = true; break; }
            }
            if (budget_hit) break;
            vector<uint32_t> next;
            for (size_t j = n0; j < st.n; j++) next.push_back((uint32_t)j);
            layer.swap(next);
        }
    } else {
        while (!stop) {
            if (pq.empty()) { exhausted = true; break; }
            uint32_t i = pq.top().second;
            pq.pop();
            expand(i);
            if ((nexp & 4095) == 0) {
                fprintf(stderr, "   %s expanded %ld stored %zu queue %zu fps %zu %.0fs\n", tag.c_str(), nexp, st.n, pq.size(), fpseen.size(), elapsed());
                if (elapsed() > tl) { budget_hit = true; break; }
            }
            if ((long)st.n > budget) { budget_hit = true; break; }
        }
    }
    const char* status = (nescape || nmeet) ? "HIT" : exhausted ? "EXHAUSTED" : "BUDGET";
    fprintf(out, "%s %s: stored=%zu expanded=%ld maxdepth=%d secs=%.0f%s\n", tag.c_str(), status, st.n, nexp, maxdepth, elapsed(),
            exhausted ? " [closed: every neighbour within the cap and the twist band was stored]" : "");
    fprintf(out, "escapes=%ld meetings=%ld residual tests=%ld\n", nescape, nmeet, nresid);
    if (residtw >= 0 || true) {
        fprintf(out, "least residual by (V,tw):");
        for (auto& [k2, r] : minres) fprintf(out, " (%d,%d):%d", k2.first, k2.second, r);
        fprintf(out, "\n");
    }
    fprintf(out, "stored by (V,tw):");
    for (auto& [k2, c] : byVtw) fprintf(out, " (%d,%d):%ld", k2.first, k2.second, c);
    fprintf(out, "\nexpanded by (V,tw):");
    for (auto& [k2, c] : expVtw) fprintf(out, " (%d,%d):%ld", k2.first, k2.second, c);
    fprintf(out, "\n");
    if (mode == "band") {
        fprintf(out, "layer sizes:");
        for (long x : lsz) fprintf(out, " %ld", x);
        fprintf(out, "\n");
    }
    if (haveref) {
        fprintf(out, "new classes (tw <= %d, not in the reference set): %ld; entries %ld through %ld distinct bridges; direct %ld\n",
                reftw, nnew, nentry, nbridge, ndirect);
        fprintf(out, "new by (V,tw):");
        for (auto& [k2, c] : newVtw) fprintf(out, " (%d,%d):%ld", k2.first, k2.second, c);
        fprintf(out, "\nbridges by (V,tw):");
        for (auto& [k2, c] : bridgeVtw) fprintf(out, " (%d,%d):%ld", k2.first, k2.second, c);
        fprintf(out, "\n");
    }
    if (mode == "best" && key == "novel") {
        fprintf(out, "fingerprints computed %ld, distinct %zu:", nfp, fpseen.size());
        for (auto& [f, c] : fpcount) fprintf(out, " [%s]x%ld", f.c_str(), c);
        fprintf(out, "\n");
    }
    if (dump) fclose(dump);
    if (dumpnew) fclose(dumpnew);
    if (out != stdout) fclose(out);
    return 0;
}
