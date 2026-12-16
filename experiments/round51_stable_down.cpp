// Round 51 `stable` (research/round-51-stable.md, section 1): downward searches in the graph of special polyhedra with
// a compact, exact store of isomorphism classes.
//
// The moves (T, N, L and inverses) and the canonical form are Round 35's engine `mm35`
// (experiments/round35_stable_mm.cpp, included verbatim in namespace m35; nothing of it is changed).  What is new is
// the store: mm35 keeps every canonical code as a std::string in an unordered_map (about 500 bytes per class at
// V = 20), which limited Round 50's searches to 4-6 million classes under `ulimit -v 3000000`.  Here a class is
// stored as a packed record of the canonical code without its 12 invariant bytes (they are determined by the
// polyhedron, so the truncated code is still a complete invariant): per half-edge 11 bits (target index 5 bits,
// three of the four labels 2 bits each; the fourth label is determined because the four labels are a permutation of
// {0,1,2,3}, which is checked when packing).  Record size 1 + ceil(44 CAP / 8) bytes (122 at CAP = 22), plus an
// open-addressing table of 32-bit ids, a 32-bit parent and an 8-bit move kind per class.  The store is exact (record
// bytes are compared on every probe), so "exhausted" means that the whole component of the start polyhedron in the
// graph of special polyhedra with <= CAP vertices (moves as given) was listed.
//
//   down51 search FILE NAME CAP MOVES [--target V] [--tw0 1] [--maxtw T] [--maxstates N] [--timelimit S]
//                 [--order bfs|V] [--path OUT] [--dumptw T --dumpfile OUT] [--quiet 1]
//      --order bfs (default): breadth-first; --order V: always expand a known class of least V first (FIFO inside a
//      V level; heuristic order for finding drops, the set of listed classes on exhaustion is the same).
//      Stops at the first class with V <= target (status target) or tw = 0 (status untwisted, with --tw0 1).
//      Output as mm35's print_result; --path writes the path start -> best class in mm35's format (slot encoding,
//      blocks "stepI_KIND V"), readable by round33_stable_pathverify.py.
//   down51 selftest FILE NAME CAP MOVES N     pack/unpack round trip on the first N classes of a BFS
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o down51 experiments/round51_stable_down.cpp
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;
using m35::Poly;

static int CAP = 0, RECB = 0;

static void pack(const string& c, uint8_t* out) {
    memset(out, 0, RECB);
    int V = (unsigned char)c[0];
    if (V > CAP || V > 31) { fprintf(stderr, "pack: V=%d exceeds cap %d\n", V, CAP); exit(2); }
    if ((int)c.size() != 13 + 20 * V) { fprintf(stderr, "pack: bad code length\n"); exit(2); }
    out[0] = (uint8_t)V;
    size_t bit = 8;
    for (int j = 0; j < 4 * V; j++) {
        const unsigned char* e = (const unsigned char*)c.data() + 13 + 5 * j;
        int idx = e[0], l0 = e[1], l1 = e[2], l2 = e[3], l3 = e[4];
        if (idx >= V || l0 > 3 || l1 > 3 || l2 > 3 || l3 > 3 || ((1 << l0) | (1 << l1) | (1 << l2) | (1 << l3)) != 15) {
            fprintf(stderr, "pack: unexpected code entry\n"); exit(2);
        }
        uint32_t val = (uint32_t)idx | ((uint32_t)l0 << 5) | ((uint32_t)l1 << 7) | ((uint32_t)l2 << 9);
        for (int b = 0; b < 11; b++, bit++)
            if (val >> b & 1) out[bit >> 3] |= (uint8_t)(1u << (bit & 7));
    }
}

static string unpack(const uint8_t* r) {
    int V = r[0];
    string c(13 + 20 * V, '\0');
    c[0] = (char)V;
    size_t bit = 8;
    for (int j = 0; j < 4 * V; j++) {
        uint32_t val = 0;
        for (int b = 0; b < 11; b++, bit++)
            if (r[bit >> 3] >> (bit & 7) & 1) val |= 1u << b;
        int idx = val & 31, l0 = val >> 5 & 3, l1 = val >> 7 & 3, l2 = val >> 9 & 3, l3 = 6 - l0 - l1 - l2;
        char* e = &c[13 + 5 * j];
        e[0] = (char)idx; e[1] = (char)l0; e[2] = (char)l1; e[3] = (char)l2; e[4] = (char)l3;
    }
    return c;
}

static uint64_t rhash(const uint8_t* r) {
    uint64_t h = 0x9E3779B97F4A7C15ULL ^ (uint64_t)RECB;
    int i = 0;
    for (; i + 8 <= RECB; i += 8) {
        uint64_t w;
        memcpy(&w, r + i, 8);
        h ^= w; h *= 0xff51afd7ed558ccdULL; h ^= h >> 32;
    }
    uint64_t w = 0;
    memcpy(&w, r + i, RECB - i);
    h ^= w; h *= 0xc4ceb9fe1a85ec53ULL; h ^= h >> 29; h *= 0xff51afd7ed558ccdULL; h ^= h >> 32;
    return h;
}

struct Store {
    vector<unique_ptr<uint8_t[]>> blocks;
    size_t per_block = 1 << 16, n = 0;
    vector<uint32_t> tab;
    size_t mask = 0;
    vector<uint32_t> parent;
    vector<int8_t> kind;
    uint8_t* rec(size_t i) { return blocks[i / per_block].get() + (i % per_block) * (size_t)RECB; }
    void init(size_t cap2) { tab.assign(cap2, 0); mask = cap2 - 1; }
    void grow() {
        vector<uint32_t> nt(tab.size() * 2, 0);
        size_t nm = nt.size() - 1;
        for (size_t i = 0; i < n; i++) {
            size_t p = rhash(rec(i)) & nm;
            while (nt[p]) p = (p + 1) & nm;
            nt[p] = (uint32_t)(i + 1);
        }
        tab.swap(nt);
        mask = nm;
    }
    // returns (id, inserted)
    pair<size_t, bool> insert(const uint8_t* r, uint32_t par, int8_t k) {
        size_t p = rhash(r) & mask;
        while (tab[p]) {
            size_t id = tab[p] - 1;
            if (memcmp(rec(id), r, RECB) == 0) return {id, false};
            p = (p + 1) & mask;
        }
        if (n % per_block == 0) blocks.emplace_back(new uint8_t[per_block * (size_t)RECB]);
        memcpy(rec(n), r, RECB);
        tab[p] = (uint32_t)(n + 1);
        parent.push_back(par);
        kind.push_back(k);
        size_t id = n++;
        if (n * 4 > tab.size() * 3) grow();
        return {id, true};
    }
};

int main(int argc, char** argv) {
    m35::init_perms();
    if (argc < 4) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1], file = argv[2], name = argv[3];
    auto polys = m35::read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    Poly P0 = polys[name];
    map<string, string> opt;
    vector<string> pos;
    for (int i = 4; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i]; else pos.push_back(a);
    }
    CAP = atoi(pos.at(0).c_str());
    RECB = 1 + (44 * CAP + 7) / 8;
    auto kinds = m35::parse_kinds(pos.at(1));
    if (mode == "selftest") {
        long N = atol(pos.at(2).c_str());
        // BFS with mm35's own store, checking pack/unpack/decode round trips
        vector<uint8_t> buf(RECB);
        set<string> seen;
        deque<string> q;
        string c0 = m35::canon(P0);
        q.push_back(c0); seen.insert(c0);
        long ok = 0;
        while (!q.empty() && (long)seen.size() < N) {
            string c = q.front(); q.pop_front();
            pack(c, buf.data());
            string u = unpack(buf.data());
            Poly Q = m35::decode(u);
            if (m35::canon(Q) != c) { fprintf(stderr, "selftest: round trip FAILED\n"); return 3; }
            if (u.substr(13) != c.substr(13) || u[0] != c[0]) { fprintf(stderr, "selftest: unpack mismatch\n"); return 3; }
            ok++;
            for (int k : kinds) {
                if (m35::KGROW[k] > 0 && Q.V + m35::KGROW[k] > CAP) continue;
                m35::for_moves(Q, k, [&](const Poly& R, int) { string cr = m35::canon(R); if (!seen.count(cr)) { seen.insert(cr); q.push_back(cr); } });
            }
        }
        printf("selftest: %ld round trips OK (pack -> unpack -> decode -> canon reproduces the code)\n", ok);
        return 0;
    }
    if (mode != "search") { fprintf(stderr, "unknown mode\n"); return 1; }
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 4000000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    bool stop_tw0 = opt.count("--tw0") && opt["--tw0"] == "1";
    int maxtw = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : (1 << 30);
    int target = opt.count("--target") ? atoi(opt["--target"].c_str()) : 0;
    string order = opt.count("--order") ? opt["--order"] : "bfs";
    bool quiet = opt.count("--quiet") && opt["--quiet"] == "1";
    int dumptw = opt.count("--dumptw") ? atoi(opt["--dumptw"].c_str()) : -1;
    FILE* dumpf = dumptw >= 0 ? fopen(opt["--dumpfile"].c_str(), "w") : nullptr;
    printf("%s: V=%d cap=%d moves=%s target=%d order=%s recbytes=%d\n", name.c_str(), P0.V, CAP, pos.at(1).c_str(),
           target, order.c_str(), RECB);
    fflush(stdout);

    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    Store S;
    S.init(1 << 20);
    vector<uint8_t> buf(RECB);
    map<pair<int, int>, long> byVtw;
    int tw0;
    string c0 = m35::canon(P0, &tw0);
    pack(c0, buf.data());
    S.insert(buf.data(), UINT32_MAX, -1);
    byVtw[{P0.V, tw0}]++;
    if (dumpf && tw0 <= dumptw) fprintf(dumpf, "%d %d %s\n", tw0, P0.V, m35::code_str(c0).c_str());
    int minV = P0.V, minTw = tw0;
    size_t best = 0;
    string status = "exhausted";
    bool done = false;
    if (stop_tw0 && tw0 == 0) { status = "untwisted"; done = true; }
    // queues
    size_t head = 0;                       // bfs: ids in insertion order
    vector<vector<uint32_t>> lev(CAP + 1);  // order V: FIFO per V level
    vector<size_t> levhead(CAP + 1, 0);
    if (order == "V") lev[P0.V].push_back(0);
    long expanded = 0;
    auto next_id = [&](size_t& id) -> bool {
        if (order == "V") {
            for (int v = 0; v <= CAP; v++)
                if (levhead[v] < lev[v].size()) {
                    id = lev[v][levhead[v]++];
                    if (levhead[v] == lev[v].size()) { lev[v].clear(); lev[v].shrink_to_fit(); levhead[v] = 0; }
                    return true;
                }
            return false;
        }
        if (head < S.n) { id = head++; return true; }
        return false;
    };
    size_t cur;
    while (!done) {
        if ((long)S.n > maxstates) { status = "maxstates"; break; }
        if ((expanded & 255) == 0 && elapsed() > tl) { status = "timelimit"; break; }
        if (!next_id(cur)) break;
        Poly P = m35::decode(unpack(S.rec(cur)));
        expanded++;
        for (int k : kinds) {
            if (m35::KGROW[k] > 0 && P.V + m35::KGROW[k] > CAP) continue;
            m35::for_moves(P, k, [&](const Poly& Q, int) {
                if (done) return;
                int twq;
                string cq = m35::canon(Q, &twq);
                if (twq > maxtw) return;
                pack(cq, buf.data());
                auto ins = S.insert(buf.data(), (uint32_t)cur, (int8_t)k);
                if (!ins.second) return;
                size_t id = ins.first;
                byVtw[{Q.V, twq}]++;
                if (dumpf && twq <= dumptw) fprintf(dumpf, "%d %d %s\n", twq, Q.V, m35::code_str(cq).c_str());
                if (order == "V") lev[Q.V].push_back((uint32_t)id);
                if (twq < minTw) {
                    minTw = twq;
                    if (!quiet) fprintf(stderr, "   new minimum twisted count %d (V=%d) after %zu states\n", twq, Q.V, S.n);
                }
                if (Q.V < minV) {
                    minV = Q.V; best = id;
                    if (!quiet) fprintf(stderr, "   new minimum V=%d after %zu states (%.0fs)\n", Q.V, S.n, elapsed());
                    if (target > 0 && Q.V <= target) { status = "target"; done = true; }
                }
                if (stop_tw0 && twq == 0 && !done) { status = "untwisted"; best = id; done = true; }
            });
            if (done) break;
        }
        if (!quiet && (expanded % 500000) == 0)
            fprintf(stderr, "   expanded %ld states %zu minV %d (%.0fs)\n", expanded, S.n, minV, elapsed());
    }
    if (dumpf) fclose(dumpf);
    map<int, long> byV;
    for (auto& kv : byVtw) byV[kv.first.first] += kv.second;
    printf("status=%s states=%zu expanded=%ld minV=%d secs=%.1f byV={", status.c_str(), S.n, expanded, minV, elapsed());
    bool first = true;
    for (auto& kv : byV) { printf("%s%d: %ld", first ? "" : ", ", kv.first, kv.second); first = false; }
    printf("} minTw=%d\n  (V,tw)={", minTw);
    first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n");
    if (opt.count("--path")) {
        vector<size_t> chain;
        for (size_t x = best; x != (size_t)UINT32_MAX; x = S.parent[x]) { chain.push_back(x); if (x == 0) break; }
        reverse(chain.begin(), chain.end());
        FILE* f = fopen(opt["--path"].c_str(), "w");
        for (size_t i = 0; i < chain.size(); i++) {
            int k = S.kind[chain[i]];
            m35::write_poly(f, "step" + to_string(i) + "_" + (k < 0 ? string("start") : string(m35::KNAME[k])),
                            m35::decode(unpack(S.rec(chain[i]))));
        }
        fclose(f);
        printf("path: %zu moves written\n", chain.size() - 1);
    }
    return 0;
}
