// Round 42 `stable` (research/round-42-stable.md, section 1): exhaustive cap-c components of special polyhedra under
// T^{+-1}, N^{+-1} (optionally L~^{+-1}), with a freeness / untwistedness test on every class and a move path to the
// first hit.  Memory-compact version of Round 39's `resid39 bfs` and Round 41's `reach41 reach`.
//
// For the classes reachable from the start classes through polyhedra with at most CAP vertices (breadth-first, so the
// first hit is a nearest one), every class Y is tested:
//   * untwisted (tw(Y) = 0): Y is contractible (moves are 3-deformations of a contractible start), its thickening is
//     a contractible 3-manifold, a ball (Perelman), so Y /^ B^3 \_ pt;
//   * residual 0 (round39_stable_resid.cpp, greedy phase of the Round 38 prover): Gamma(Y) = (Z/2)^{*tw}, and by
//     Theorem 1.3' of round-36-orbifold Y /^ O(Y) \_ pt.  The residual is only the search criterion; a certificate
//     for Y must be produced by round38_stable_freeproof.py and checked by round38_stable_freecheck.py.
// At the first hit the search stops (unless --all 1) and writes the path (slot encoding, steps "stepK_KIND", the
// format of round35_stable_mm search --path and reach41) for round41_stable_q1check.py / round33_stable_pathverify.py.
// If there is no hit, the run is an exhaustive enumeration of the cap-CAP component: its size and the (V, tw) table
// are exact, and "no free or untwisted class at cap CAP" is a computed bound (residual 0 is sufficient, not
// necessary, for freeness: the run can miss a free class with positive greedy residual; see the report).
//
// Storage: a class is stored as its canonical BFS code (round35 canon() without the 12 invariant bytes, which are a
// function of the structure) packed into 1 + 6V bytes (vertex index 4 bits, slot label 2 bits, three sheet labels
// 2 bits each, per slot), in a fixed-stride arena, with an open-addressing hash table of 32-bit indices, parent
// indices and move kinds.  BFS order is the arena order.  CAP <= 16.
//
//   capbfs FILE NAME CAP MOVES [--start LT] [--maxstates N] [--timelimit S] [--out OUT] [--pathdir DIR]
//          [--dumplo T --dumphi T --dump OUT] [--all 1] [--noresid 1] [--residtime S] [--tag TAG]
//     --residmaxtw T: residuals only for classes with tw <= T (all classes are still tested for tw = 0).
//     --check LT [--checkout OUT]: after the search, report which classes of LT ("tw V code" lines) are in the
//     stored set, by (V, tw); with --checkout, list them as "tw V index depth code".
//     --residtime S: residuals only during the first S seconds, then the BFS continues without them (untwisted
//     classes are still detected); the summary gives the BFS depth up to which every class was residual-tested.
//     FILE NAME: polyhedron in slot encoding (round37_stable_input_*.txt); --start LT: additional start classes
//     ("tw V code" lines).  OUT: the summary (table V tw classes resid0 min_resid, and FOUND / NOTFOUND lines).
//
// Build:
//   sed 's/^int main(int argc, char\*\* argv) {/int round37_main(int argc, char** argv) {/' \
//       experiments/round37_stable_exact.cpp > $S/round37_exact_lib.cpp
//   sed 's/^int main(int argc, char\*\* argv) {/int round39_main(int argc, char** argv) {/' \
//       experiments/round39_stable_resid.cpp > $S/round39_resid_lib.cpp
//   g++ -O2 -march=native -std=c++17 -I $S -I experiments -o capbfs42 experiments/round42_stable_capbfs.cpp
#include "round39_resid_lib.cpp"

static int STRIDE = 0;

static void pack_code(const string& c, uint8_t* out) {
    int V = (unsigned char)c[0];
    memset(out, 0, STRIDE);
    out[0] = (uint8_t)V;
    int base = 13;
    int nslots = 4 * V;
    uint8_t* p = out + 1;
    for (int s = 0; s < nslots; s += 2) {
        uint32_t w[2] = {0, 0};
        for (int t = 0; t < 2; t++) {
            int b = base + (s + t) * 5;
            uint32_t idx = (unsigned char)c[b], lab = (unsigned char)c[b + 1], l1 = (unsigned char)c[b + 2],
                     l2 = (unsigned char)c[b + 3], l3 = (unsigned char)c[b + 4];
            if (idx > 15 || lab > 3 || l1 > 3 || l2 > 3 || l3 > 3) { fprintf(stderr, "pack: value out of range\n"); exit(2); }
            w[t] = (idx << 8) | (lab << 6) | (l1 << 4) | (l2 << 2) | l3;
        }
        uint32_t x = (w[0] << 12) | w[1];  // 24 bits
        *p++ = (uint8_t)(x >> 16);
        *p++ = (uint8_t)(x >> 8);
        *p++ = (uint8_t)x;
    }
}

static string unpack_code(const uint8_t* in) {
    int V = in[0];
    string c(13 + 20 * V, '\0');
    c[0] = (char)V;
    const uint8_t* p = in + 1;
    for (int s = 0; s < 4 * V; s += 2) {
        uint32_t x = ((uint32_t)p[0] << 16) | ((uint32_t)p[1] << 8) | p[2];
        p += 3;
        uint32_t w[2] = {x >> 12, x & 0xFFF};
        for (int t = 0; t < 2; t++) {
            int b = 13 + (s + t) * 5;
            c[b] = (char)(w[t] >> 8);
            c[b + 1] = (char)((w[t] >> 6) & 3);
            c[b + 2] = (char)((w[t] >> 4) & 3);
            c[b + 3] = (char)((w[t] >> 2) & 3);
            c[b + 4] = (char)(w[t] & 3);
        }
    }
    return c;
}

static inline uint64_t hash_bytes(const uint8_t* p, int n) {
    uint64_t h = 0x9E3779B97F4A7C15ULL ^ (uint64_t)n;
    for (int i = 0; i < n; i++) { h ^= p[i]; h *= 0x100000001B3ULL; h ^= h >> 29; }
    h ^= h >> 31; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 27;
    return h;
}

struct Store {
    vector<uint8_t> arena;
    vector<uint32_t> parent;
    vector<uint8_t> kind;
    vector<uint8_t> depth;
    vector<uint32_t> table;  // index + 1, 0 = empty
    uint64_t mask = 0;
    size_t n = 0;
    void init(size_t tsize) { table.assign(tsize, 0); mask = tsize - 1; }
    const uint8_t* at(size_t i) const { return arena.data() + i * STRIDE; }
    void rehash() {
        size_t ns = table.size() * 2;
        vector<uint32_t> nt(ns, 0);
        uint64_t nm = ns - 1;
        for (size_t i = 0; i < n; i++) {
            uint64_t h = hash_bytes(at(i), STRIDE) & nm;
            while (nt[h]) h = (h + 1) & nm;
            nt[h] = (uint32_t)(i + 1);
        }
        table.swap(nt);
        mask = nm;
    }
    long find(const uint8_t* key) const {
        uint64_t h = hash_bytes(key, STRIDE) & mask;
        while (table[h]) {
            if (memcmp(at(table[h] - 1), key, STRIDE) == 0) return (long)table[h] - 1;
            h = (h + 1) & mask;
        }
        return -1;
    }
    // returns true if inserted
    bool insert(const uint8_t* key, uint32_t par, uint8_t k, uint8_t d) {
        if (2 * (n + 1) > table.size()) rehash();
        uint64_t h = hash_bytes(key, STRIDE) & mask;
        while (table[h]) {
            if (memcmp(at(table[h] - 1), key, STRIDE) == 0) return false;
            h = (h + 1) & mask;
        }
        table[h] = (uint32_t)(n + 1);
        arena.insert(arena.end(), key, key + STRIDE);
        parent.push_back(par);
        kind.push_back(k);
        depth.push_back(d);
        n++;
        return true;
    }
};

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 5) { fprintf(stderr, "usage: see header\n"); return 1; }
    vector<string> pos;
    map<string, string> opt;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i];
        else pos.push_back(a);
    }
    string mode = pos.at(0);
    if (mode != "capbfs") { fprintf(stderr, "unknown mode\n"); return 1; }
    string file = pos.at(1), name = pos.at(2);
    int cap = atoi(pos.at(3).c_str());
    auto kinds = parse_kinds(pos.at(4));
    if (cap > 16) { fprintf(stderr, "CAP <= 16\n"); return 1; }
    STRIDE = 1 + 6 * cap;
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 30000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 5300;
    bool all = opt.count("--all") && atoi(opt["--all"].c_str());
    bool noresid = opt.count("--noresid") && atoi(opt["--noresid"].c_str());
    double residtime = opt.count("--residtime") ? atof(opt["--residtime"].c_str()) : 1e18;
    int residmaxtw = opt.count("--residmaxtw") ? atoi(opt["--residmaxtw"].c_str()) : 1 << 30;
    long first_untested = -1;
    int dlo = opt.count("--dumplo") ? atoi(opt["--dumplo"].c_str()) : 1 << 30;
    int dhi = opt.count("--dumphi") ? atoi(opt["--dumphi"].c_str()) : -1;
    FILE* dumpf = opt.count("--dump") ? fopen(opt["--dump"].c_str(), "w") : nullptr;
    FILE* out = opt.count("--out") ? fopen(opt["--out"].c_str(), "w") : stdout;
    string pathdir = opt.count("--pathdir") ? opt["--pathdir"] : "";
    string tag = opt.count("--tag") ? opt["--tag"] : name;

    vector<Poly> starts;
    if (name != "-") {
        auto polys = read_polys(file);
        if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
        starts.push_back(polys[name]);
    }
    if (opt.count("--start")) {
        vector<Poly> ps;
        read_lt(opt["--start"], ps);
        for (auto& P : ps) starts.push_back(P);
    }
    Store st;
    st.init(1 << 20);
    st.arena.reserve((size_t)min(maxstates + 200000L, 40000000L) * STRIDE);  // avoid doubling peaks under ulimit -v
    st.parent.reserve(min(maxstates + 200000L, 40000000L));
    st.kind.reserve(min(maxstates + 200000L, 40000000L));
    st.depth.reserve(min(maxstates + 200000L, 40000000L));
    vector<uint8_t> buf(STRIDE);
    for (auto& P : starts) {
        if (P.V > cap) { fprintf(stderr, "start class with V > cap\n"); return 1; }
        pack_code(canon(P), buf.data());
        st.insert(buf.data(), 0xFFFFFFFFu, 255, 0);
    }
    size_t nroots = st.n;
    fprintf(out, "capbfs %s cap=%d moves=%s roots=%zu (distinct) stride=%d\n", tag.c_str(), cap, pos.at(4).c_str(), nroots,
            STRIDE);
    fflush(out);
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    struct Cell { long n = 0, tested = 0, zero = 0; int minres = INT_MAX; };
    map<pair<int, int>, Cell> tab;
    vector<int> vin;
    long nhit = 0, nexp = 0;
    bool stopped = false, budget = false;
    long first_hit = -1;
    for (size_t i = 0; i < st.n; i++) {
        string c = unpack_code(st.at(i));
        Poly P = decode(c);
        int tw;
        faces_info(P, vin, nullptr, &tw);
        int res = 0;
        if (!noresid && first_untested < 0 && elapsed() > residtime) {
            noresid = true;
            first_untested = (long)i;
            fprintf(stderr, "   residuals stopped at class %zu (depth %d)\n", i, (int)st.depth[i]);
        }
        bool tested = !noresid && tw <= residmaxtw;
        if (tw > 0 && tested) res = residual_of(P).resid;
        else if (tw > 0) res = -1;
        auto& cell = tab[{P.V, tw}];
        cell.n++;
        if (tested || tw == 0) {
            cell.tested++;
            if (res == 0) cell.zero++;
            cell.minres = min(cell.minres, res);
        }
        if (dumpf && tw >= dlo && tw <= dhi) fprintf(dumpf, "%d %d %d %s\n", tw, P.V, res, code_str(canon(P)).c_str());
        bool hit = (tw == 0) || (tested && res == 0);
        if (hit) {
            nhit++;
            // path to the roots
            vector<size_t> path;
            for (size_t j = i;; j = st.parent[j]) { path.push_back(j); if (st.parent[j] == 0xFFFFFFFFu) break; }
            reverse(path.begin(), path.end());
            fprintf(out, "FOUND hit=%ld idx=%zu len=%zu tw=%d V=%d resid=%d code=%s\n", nhit, i, path.size() - 1, tw, P.V,
                    res, code_str(canon(P)).c_str());
            fflush(out);
            if (!pathdir.empty() && nhit <= 20) {
                FILE* f = fopen((pathdir + "/path_" + tag + "_" + to_string(nhit) + ".txt").c_str(), "w");
                for (size_t s = 0; s < path.size(); s++) {
                    uint8_t k = st.kind[path[s]];
                    write_poly(f, "step" + to_string(s) + "_" + (k == 255 ? string("start") : string(KNAME[k])),
                               decode(unpack_code(st.at(path[s]))));
                }
                fclose(f);
            }
            if (first_hit < 0) first_hit = (long)i;
            if (!all) { stopped = true; break; }
        }
        nexp++;
        if ((nexp & 65535) == 0) {
            fprintf(stderr, "   %s expanded %ld seen %zu (%.0fs)\n", tag.c_str(), nexp, st.n, elapsed());
            if (elapsed() > tl) { budget = true; break; }
        }
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                pack_code(canon(Q), buf.data());
                st.insert(buf.data(), (uint32_t)i, (uint8_t)k, (uint8_t)min(255, st.depth[i] + 1));
            });
        }
        if ((long)st.n > maxstates) { budget = true; break; }
    }
    const char* status = stopped ? "STOPPED_AT_HIT" : budget ? "BUDGET (not exhaustive)" : "EXHAUSTED";
    fprintf(out, "%s %s: classes=%zu expanded=%ld hits=%ld secs=%.0f WH=%ld mismatches=%ld\n", tag.c_str(), status, st.n,
            nexp, nhit, elapsed(), WH_APPLIED, FORMULA_MISMATCH);
    if (nhit == 0) fprintf(out, "NOTFOUND %s cap=%d classes=%zu%s\n", tag.c_str(), cap, st.n, budget ? " (budget)" : "");
    {
        map<int, long> byD;
        for (size_t j = 0; j < st.n; j++) byD[st.depth[j]]++;
        fprintf(out, "depth counts (all stored classes):");
        for (auto& [d, c] : byD) fprintf(out, " %d:%ld", d, c);
        fprintf(out, "\n");
        if (first_untested >= 0)
            fprintf(out, "residuals: classes 0..%ld tested; every class at depth <= %d tested\n", first_untested - 1,
                    (int)st.depth[first_untested] - 1);
        else if (!opt.count("--noresid"))
            fprintf(out, "residuals: every expanded class with tw <= %d tested\n", residmaxtw);
    }
    fprintf(out, "V tw classes tested resid0 min_resid   (counts over expanded classes; tested = residual computed or untwisted)\n");
    map<int, long> byV;
    for (auto& [k, cl] : tab) {
        fprintf(out, "%d %d %ld %ld %ld %d\n", k.first, k.second, cl.n, cl.tested, cl.zero, cl.minres == INT_MAX ? -1 : cl.minres);
        byV[k.first] += cl.n;
    }
    fprintf(out, "byV");
    for (auto& [v, c] : byV) fprintf(out, " %d:%ld", v, c);
    fprintf(out, "\n");
    if (opt.count("--check")) {
        // membership of the classes of an LT file in the stored set (= the cap-CAP component when EXHAUSTED)
        vector<Poly> ps;
        read_lt(opt["--check"], ps);
        FILE* cf = opt.count("--checkout") ? fopen(opt["--checkout"].c_str(), "w") : nullptr;
        map<pair<int, int>, pair<long, long>> chk;
        for (auto& P : ps) {
            int tw;
            faces_info(P, vin, nullptr, &tw);
            auto& e = chk[{P.V, tw}];
            e.first++;
            if (P.V > cap) continue;
            pack_code(canon(P), buf.data());
            long j = st.find(buf.data());
            if (j >= 0) {
                e.second++;
                if (cf) fprintf(cf, "%d %d %ld %d %s\n", tw, P.V, j, (int)st.depth[j], code_str(canon(P)).c_str());
            }
        }
        fprintf(out, "check %s (%zu classes): V tw total in_stored_set%s\n", opt["--check"].c_str(), ps.size(),
                budget ? " (stored set is NOT the whole component: budget)" : "");
        for (auto& [k, e] : chk) fprintf(out, "check %d %d %ld %ld\n", k.first, k.second, e.first, e.second);
        if (cf) fclose(cf);
    }
    if (dumpf) fclose(dumpf);
    if (out != stdout) fclose(out);
    return 0;
}
