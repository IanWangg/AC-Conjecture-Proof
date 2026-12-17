// Round 55 `stable` (research/round-55-stable.md, section 3): Round 53's down53 (experiments/round53_stable_down.cpp)
// with two additions, so that the low-tw classes of the transient top level (V = CAP, remembered only by a
// fingerprint in down53) can be listed and tested:
//   --dumptw T --dump FILE   every class met for the first time (stored or top level) with tw <= T is appended to
//                            FILE as a class-list line "tw V code" (the format of Round 51's .lt files);
//   mode regen               (with --resume CK --dumptw T --dump FILE): load a down53 checkpoint, apply again every
//                            up-move that reaches V = CAP from every stored class that has been expanded (stored,
//                            V < CAP, not in the queue) and list the distinct results with tw <= T.  These are
//                            exactly the top-level classes met before the checkpoint (top-level classes arise only
//                            in this way); as a consistency check every regenerated fingerprint is looked up in the
//                            checkpoint's fingerprint table ("absent" must be 0) and the number of distinct
//                            regenerated fingerprints is compared with the table's count.
// Nothing else is changed: the search itself, the checkpoint format and the resume are down53's (a down53
// checkpoint resumes here and vice versa).
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o down55 experiments/round55_stable_down.cpp
//
// down53's header follows.
//
// Round 53 `stable` (research/round-53-stable.md, section 1): Round 52's down52 (experiments/round52_stable_down.cpp)
// with checkpoint / resume, so that a slack-s search can run in segments of at most 90 minutes.
//
// Everything that decides the search is copied verbatim from down52 (pack / unpack / rhash / fphash / Store / FPSet,
// the main loop, the transient top level, the orders V and Vtw).  Added:
//   --ckpt FILE    when a segment stops on its time limit (status timelimit), the complete search state is written
//                  to FILE (atomically: FILE.tmp, then rename): the stored records with parents and move kinds, the
//                  fingerprint table, the queue (every bucket in order), the (V, tw) counts, minV / minTw / best and
//                  the counters;
//   --resume FILE  start from such a state instead of the start polyhedron (CAP, record size, order, transient,
//                  fpbits, maxtw, moves and the start's canonical code must agree; checked).
// A resumed run continues exactly where the previous segment stopped (same queue order), so a chain of segments
// lists the same classes as one long run with the same parameters.  The reported "secs" is the total over all
// segments.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o down53 experiments/round53_stable_down.cpp
//
// down52's header follows.
//
// Round 52 `stable` (research/round-52-stable.md, section 1): least-V-first downward searches with a transient top
// level.
//
// Round 51's down51 (experiments/round51_stable_down.cpp) stores every class of the component of the start in the
// graph of special polyhedra with <= CAP vertices as a packed record (about 130 bytes per class) and, in order V,
// expands classes of least V first.  Every move changes V by +-1 or +-2 (mm35: T, N: +1, L: +2, inverses: -1, -2),
// so a class with V = CAP is joined only to classes with V < CAP.  Here, with --transient 1, such top-level classes
// are NOT stored: each is remembered only by a 64-bit fingerprint (a hash of its packed canonical code, in a fixed
// open-addressing table of 2^fpbits slots) and is expanded at once, when it is first generated (its down-moves
// T^-1, N^-1, L^-1 are applied and every new result is stored and queued).  A top-level class is stored (not queued)
// only when it is the parent of a new class, so that paths can be written.  The classes with V < CAP are stored
// exactly as in down51 (same packed records, same exact open-addressing store, record bytes compared on every
// probe).  So memory is about 8 bytes per top-level class instead of 130, which is what lets a slack-s search run
// until its time limit; the cost of a top-level class is one expansion (down-moves only).
//
// Exactness: the stored part is exact.  Two different top-level classes with equal 64-bit fingerprints would make
// the second one skipped (never expanded); with n top-level classes the probability of any such collision is
// below n^2 / 2^65 (< 10^-3 for n = 10^8).  A found path is checked by the independent verifier anyway.
//
// Orders: --order V (least V first, FIFO inside a level, as down51) or --order Vtw (least V, then least tw, FIFO
// inside a (V, tw) bucket).
//
//   down52 search FILE NAME CAP MOVES [--target V] [--tw0 1] [--maxtw T] [--maxstates N] [--timelimit S]
//                 [--order V|Vtw] [--transient 0|1] [--fpbits B] [--path OUT] [--quiet 1]
//      status: target (a class with V <= target), untwisted (tw = 0, with --tw0 1), exhausted, timelimit,
//      maxstates (stored classes), fpfull (fingerprint table 90 % full).
//
// pack / unpack / rhash / Store are copied verbatim from round51_stable_down.cpp; the move engine is Round 35's mm35
// (experiments/round35_stable_mm.cpp, included verbatim in namespace m35; nothing of it is changed).
//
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

// a second, independent 64-bit hash for the fingerprints (FNV-1a over the record bytes, then a finaliser)
static uint64_t fphash(const uint8_t* r) {
    uint64_t h = 0xcbf29ce484222325ULL;
    for (int i = 0; i < RECB; i++) { h ^= r[i]; h *= 0x100000001b3ULL; }
    h ^= h >> 33; h *= 0xff51afd7ed558ccdULL; h ^= h >> 33; h *= 0xc4ceb9fe1a85ec53ULL; h ^= h >> 33;
    return h ? h : 1;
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
    // Round 53: append a record without lookup (resume), then rebuild() the table once
    void append_raw(const uint8_t* r) {
        if (n % per_block == 0) blocks.emplace_back(new uint8_t[per_block * (size_t)RECB]);
        memcpy(rec(n), r, RECB);
        n++;
    }
    void rebuild() {
        size_t sz = 1 << 20;
        while (n * 4 > sz * 3) sz *= 2;
        tab.assign(sz, 0);
        mask = sz - 1;
        for (size_t i = 0; i < n; i++) {
            size_t p = rhash(rec(i)) & mask;
            while (tab[p]) p = (p + 1) & mask;
            tab[p] = (uint32_t)(i + 1);
        }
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

struct FPSet {
    vector<uint64_t> t;
    size_t mask = 0, n = 0;
    void init(int bits) { t.assign((size_t)1 << bits, 0); mask = t.size() - 1; }
    bool insert(uint64_t h) {  // true if new
        size_t p = (h ^ (h >> 29)) & mask;
        while (t[p]) { if (t[p] == h) return false; p = (p + 1) & mask; }
        t[p] = h; n++;
        return true;
    }
    bool full() const { return n * 10 > t.size() * 9; }
};


// ---------------- Round 53: checkpoint / resume ----------------
struct CkHeader {
    char magic[8];
    int32_t cap, recb, orderVtw, transient, fpbits, maxtw;
    int64_t n, fpn, nbuckets, nbyvtw;
    int32_t minV, minTw;
    int64_t best, expanded, topexpanded, topstored;
    double secs;
    int64_t startlen, kindslen;
};
static void wr(FILE* f, const void* p, size_t n) {
    if (n && fwrite(p, 1, n, f) != n) { fprintf(stderr, "checkpoint: write failed\n"); exit(3); }
}
static void rd(FILE* f, void* p, size_t n) {
    if (n && fread(p, 1, n, f) != n) { fprintf(stderr, "checkpoint: read failed\n"); exit(3); }
}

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
    if (mode != "search" && mode != "regen") { fprintf(stderr, "unknown mode\n"); return 1; }
    CAP = atoi(pos.at(0).c_str());
    RECB = 1 + (44 * CAP + 7) / 8;
    auto kinds = m35::parse_kinds(pos.at(1));
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 4000000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    bool stop_tw0 = opt.count("--tw0") && opt["--tw0"] == "1";
    int maxtw = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : (1 << 30);
    int target = opt.count("--target") ? atoi(opt["--target"].c_str()) : 0;
    string order = opt.count("--order") ? opt["--order"] : "V";
    bool quiet = opt.count("--quiet") && opt["--quiet"] == "1";
    bool transient = opt.count("--transient") && opt["--transient"] == "1";
    int fpbits = opt.count("--fpbits") ? atoi(opt["--fpbits"].c_str()) : 26;
    int dumptw = opt.count("--dumptw") ? atoi(opt["--dumptw"].c_str()) : -1;
    FILE* dumpf = nullptr;
    if (dumptw >= 0) {
        if (!opt.count("--dump")) { fprintf(stderr, "--dumptw needs --dump FILE\n"); return 1; }
        dumpf = fopen(opt["--dump"].c_str(), "a");
        if (!dumpf) { fprintf(stderr, "cannot open dump file\n"); return 1; }
    }
    long dumped = 0;
    if (order != "V" && order != "Vtw") { fprintf(stderr, "order must be V or Vtw\n"); return 1; }
    printf("%s: V=%d cap=%d moves=%s target=%d order=%s transient=%d fpbits=%d recbytes=%d\n", name.c_str(), P0.V, CAP,
           pos.at(1).c_str(), target, order.c_str(), (int)transient, transient ? fpbits : 0, RECB);
    fflush(stdout);

    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    Store S;
    S.init(1 << 20);
    FPSet FP;
    if (transient) FP.init(fpbits);
    vector<uint8_t> buf(RECB), buf2(RECB);
    map<pair<int, int>, long> byVtw;  // every class met (stored or top level)
    int tw0;
    string c0 = m35::canon(P0, &tw0);
    if (transient && P0.V >= CAP) { fprintf(stderr, "start must have V < CAP with --transient 1\n"); return 1; }
    int minV = P0.V, minTw = tw0;
    size_t best = 0;
    string status = "exhausted";
    bool done = false;
    // buckets: key (V, tw) for Vtw, (V, 0) for V
    map<pair<int, int>, deque<uint32_t>> buckets;
    auto bkey = [&](int V, int tw) { return order == "Vtw" ? make_pair(V, tw) : make_pair(V, 0); };
    long expanded = 0, topexpanded = 0, topstored = 0;
    double prevsecs = 0;  // seconds of earlier segments
    string kindstr = pos.at(1);
    if (!opt.count("--resume")) {
        pack(c0, buf.data());
        S.insert(buf.data(), UINT32_MAX, -1);
        byVtw[{P0.V, tw0}]++;
        if (stop_tw0 && tw0 == 0) { status = "untwisted"; done = true; }
        buckets[bkey(P0.V, tw0)].push_back(0);
    } else {
        FILE* f = fopen(opt["--resume"].c_str(), "rb");
        if (!f) { fprintf(stderr, "cannot open checkpoint\n"); return 1; }
        CkHeader H;
        rd(f, &H, sizeof H);
        if (memcmp(H.magic, "DOWN53CK", 8) != 0) { fprintf(stderr, "bad checkpoint magic\n"); return 1; }
        string sc(H.startlen, '\0'), sk(H.kindslen, '\0');
        rd(f, &sc[0], H.startlen);
        rd(f, &sk[0], H.kindslen);
        if (H.cap != CAP || H.recb != RECB || H.orderVtw != (order == "Vtw") || H.transient != (int)transient ||
            (transient && H.fpbits != fpbits) || H.maxtw != maxtw || sc != c0 || sk != kindstr) {
            fprintf(stderr, "checkpoint parameters do not match this run\n");
            return 1;
        }
        vector<uint8_t> r(RECB);
        for (int64_t i = 0; i < H.n; i++) { rd(f, r.data(), RECB); S.append_raw(r.data()); }
        S.parent.resize(H.n);
        S.kind.resize(H.n);
        rd(f, S.parent.data(), 4 * H.n);
        rd(f, S.kind.data(), H.n);
        S.rebuild();
        if (transient) { rd(f, FP.t.data(), 8 * FP.t.size()); FP.n = H.fpn; }
        for (int64_t b = 0; b < H.nbuckets; b++) {
            int32_t kv[2]; int64_t sz;
            rd(f, kv, 8); rd(f, &sz, 8);
            vector<uint32_t> ids(sz);
            rd(f, ids.data(), 4 * sz);
            auto& dq = buckets[{kv[0], kv[1]}];
            for (auto x : ids) dq.push_back(x);
        }
        for (int64_t b = 0; b < H.nbyvtw; b++) {
            int32_t kv[2]; int64_t c;
            rd(f, kv, 8); rd(f, &c, 8);
            byVtw[{kv[0], kv[1]}] = c;
        }
        char endm[8];
        rd(f, endm, 8);
        if (memcmp(endm, "CKEND53!", 8) != 0) { fprintf(stderr, "checkpoint truncated\n"); return 1; }
        fclose(f);
        minV = H.minV; minTw = H.minTw; best = H.best;
        expanded = H.expanded; topexpanded = H.topexpanded; topstored = H.topstored; prevsecs = H.secs;
        fprintf(stderr, "   resumed: stored %zu top %zu expanded %ld (%.0fs before)\n", S.n, FP.n, expanded, prevsecs);
    }
    if (mode == "regen") {
        if (!opt.count("--resume") || dumptw < 0 || !transient) { fprintf(stderr, "regen needs --resume, --dumptw, --transient 1\n"); return 1; }
        vector<uint8_t> queued(S.n, 0);
        for (auto& kv : buckets) for (auto x : kv.second) queued[x] = 1;
        FPSet R;
        R.init(fpbits);
        long absent = 0, nexp = 0, gen = 0;
        set<string> low;
        map<int, long> lowtw;
        for (size_t i = 0; i < S.n; i++) {
            const uint8_t* r = S.rec(i);
            if (r[0] >= CAP || queued[i]) continue;
            Poly P = m35::decode(unpack(r));
            nexp++;
            for (int k : kinds) {
                if (m35::KGROW[k] <= 0 || P.V + m35::KGROW[k] != CAP) continue;
                m35::for_moves(P, k, [&](const Poly& Q, int) {
                    if (Q.V != CAP) return;
                    int twq;
                    string cq = m35::canon(Q, &twq);
                    if (twq > maxtw) return;
                    gen++;
                    pack(cq, buf.data());
                    uint64_t h = fphash(buf.data());
                    // look up h in the checkpoint's table
                    size_t p = (h ^ (h >> 29)) & FP.mask;
                    bool found = false;
                    while (FP.t[p]) { if (FP.t[p] == h) { found = true; break; } p = (p + 1) & FP.mask; }
                    if (!found) absent++;
                    R.insert(h);
                    if (twq <= dumptw && low.insert(cq).second) {
                        lowtw[twq]++;
                        fprintf(dumpf, "%d %d %s\n", twq, Q.V, m35::code_str(cq).c_str());
                    }
                });
            }
        }
        fclose(dumpf);
        printf("regen: expanded-stored=%ld generated=%ld distinct=%zu checkpoint-top=%zu absent=%ld low(tw<=%d)=%zu",
               nexp, gen, R.n, FP.n, absent, dumptw, low.size());
        for (auto& kv : lowtw) printf(" tw%d:%ld", kv.first, kv.second);
        printf("\n");
        return 0;
    }
    auto next_id = [&](size_t& id) -> bool {
        while (!buckets.empty()) {
            auto it = buckets.begin();
            if (it->second.empty()) { buckets.erase(it); continue; }
            id = it->second.front();
            it->second.pop_front();
            return true;
        }
        return false;
    };
    // register a new stored class (V < CAP or non-transient)
    auto on_new = [&](size_t id, int V, int tw) {
        byVtw[{V, tw}]++;
        if (dumpf && tw <= dumptw) {
            fprintf(dumpf, "%d %d %s\n", tw, V, m35::code_str(unpack(S.rec(id))).c_str());
            dumped++;
        }
        buckets[bkey(V, tw)].push_back((uint32_t)id);
        if (tw < minTw) {
            minTw = tw;
            if (!quiet) fprintf(stderr, "   new minimum twisted count %d (V=%d) after %zu states\n", tw, V, S.n);
        }
        if (V < minV) {
            minV = V; best = id;
            if (!quiet) fprintf(stderr, "   new minimum V=%d after %zu states (%.0fs)\n", V, S.n, elapsed());
            if (target > 0 && V <= target) { status = "target"; done = true; }
        }
        if (stop_tw0 && tw == 0 && !done) { status = "untwisted"; best = id; done = true; }
    };
    size_t cur;
    double lastrep = 0;
    while (!done) {
        if ((long)S.n > maxstates) { status = "maxstates"; break; }
        if (transient && FP.full()) { status = "fpfull"; break; }
        if ((expanded & 63) == 0 && elapsed() > tl) { status = "timelimit"; break; }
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
                if (!(transient && Q.V == CAP)) {
                    pack(cq, buf.data());
                    auto ins = S.insert(buf.data(), (uint32_t)cur, (int8_t)k);
                    if (ins.second) on_new(ins.first, Q.V, twq);
                    return;
                }
                // transient top-level class X = Q
                pack(cq, buf.data());
                if (!FP.insert(fphash(buf.data()))) return;
                byVtw[{Q.V, twq}]++;
                if (dumpf && twq <= dumptw) { fprintf(dumpf, "%d %d %s\n", twq, Q.V, m35::code_str(cq).c_str()); dumped++; }
                if (stop_tw0 && twq == 0) {
                    auto ins = S.insert(buf.data(), (uint32_t)cur, (int8_t)k);
                    status = "untwisted"; best = ins.first; done = true; return;
                }
                topexpanded++;
                size_t xid = SIZE_MAX;
                string cx = cq;
                for (int k2 : kinds) {
                    if (m35::KGROW[k2] > 0) continue;
                    m35::for_moves(Q, k2, [&](const Poly& Y, int) {
                        if (done) return;
                        int twy;
                        string cy = m35::canon(Y, &twy);
                        if (twy > maxtw) return;
                        pack(cy, buf2.data());
                        // look up first without inserting (the parent X may need to be stored first)
                        size_t p = rhash(buf2.data()) & S.mask;
                        while (S.tab[p]) {
                            if (memcmp(S.rec(S.tab[p] - 1), buf2.data(), RECB) == 0) return;
                            p = (p + 1) & S.mask;
                        }
                        if (xid == SIZE_MAX) {
                            vector<uint8_t> bx(RECB);
                            pack(cx, bx.data());
                            xid = S.insert(bx.data(), (uint32_t)cur, (int8_t)k).first;  // stored, not queued
                            topstored++;
                        }
                        auto ins = S.insert(buf2.data(), (uint32_t)xid, (int8_t)k2);
                        if (ins.second) on_new(ins.first, Y.V, twy);
                    });
                    if (done) break;
                }
            });
            if (done) break;
        }
        if (!quiet && elapsed() - lastrep > 300) {
            lastrep = elapsed();
            fprintf(stderr, "   expanded %ld stored %zu top %zu (expanded %ld, stored %ld) minV %d minTw %d (%.0fs)\n", expanded,
                    S.n, FP.n, topexpanded, topstored, minV, minTw, elapsed());
        }
    }
    map<int, long> byV;
    for (auto& kv : byVtw) byV[kv.first.first] += kv.second;
    long queued = 0;
    for (auto& kv : buckets) queued += kv.second.size();
    if (dumpf) { fclose(dumpf); printf("dumped %ld classes with tw <= %d\n", dumped, dumptw); }
    printf("status=%s stored=%zu top=%zu topexpanded=%ld topstored=%ld expanded=%ld queued=%ld minV=%d secs=%.1f byV={",
           status.c_str(), S.n, FP.n, topexpanded, topstored, expanded, queued, minV, prevsecs + elapsed());
    bool first = true;
    for (auto& kv : byV) { printf("%s%d: %ld", first ? "" : ", ", kv.first, kv.second); first = false; }
    printf("} minTw=%d\n  (V,tw)={", minTw);
    first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n");
    // the remaining queue by V (what an exhaustive run would still have to expand)
    map<int, long> qV;
    for (auto& kv : buckets) qV[kv.first.first] += kv.second.size();
    printf("  queue by V={");
    first = true;
    for (auto& kv : qV) { printf("%s%d: %ld", first ? "" : ", ", kv.first, kv.second); first = false; }
    printf("}\n");
    if (status == "timelimit" && opt.count("--ckpt")) {
        string fn = opt["--ckpt"], tmp = fn + ".tmp";
        FILE* f = fopen(tmp.c_str(), "wb");
        if (!f) { fprintf(stderr, "cannot write checkpoint\n"); return 1; }
        CkHeader H;
        memset(&H, 0, sizeof H);
        memcpy(H.magic, "DOWN53CK", 8);
        H.cap = CAP; H.recb = RECB; H.orderVtw = (order == "Vtw"); H.transient = transient; H.fpbits = transient ? fpbits : 0;
        H.maxtw = maxtw; H.n = S.n; H.fpn = FP.n; H.nbuckets = buckets.size(); H.nbyvtw = byVtw.size();
        H.minV = minV; H.minTw = minTw; H.best = best; H.expanded = expanded; H.topexpanded = topexpanded;
        H.topstored = topstored; H.secs = prevsecs + elapsed(); H.startlen = c0.size(); H.kindslen = kindstr.size();
        wr(f, &H, sizeof H);
        wr(f, c0.data(), c0.size());
        wr(f, kindstr.data(), kindstr.size());
        for (size_t i = 0; i < S.n; i++) wr(f, S.rec(i), RECB);
        wr(f, S.parent.data(), 4 * S.n);
        wr(f, S.kind.data(), S.n);
        if (transient) wr(f, FP.t.data(), 8 * FP.t.size());
        for (auto& kv : buckets) {
            int32_t k2[2] = {kv.first.first, kv.first.second};
            int64_t sz = kv.second.size();
            wr(f, k2, 8); wr(f, &sz, 8);
            vector<uint32_t> ids(kv.second.begin(), kv.second.end());
            wr(f, ids.data(), 4 * sz);
        }
        for (auto& kv : byVtw) {
            int32_t k2[2] = {kv.first.first, kv.first.second};
            int64_t c = kv.second;
            wr(f, k2, 8); wr(f, &c, 8);
        }
        wr(f, "CKEND53!", 8);
        if (fclose(f) != 0) { fprintf(stderr, "checkpoint close failed\n"); return 1; }
        if (rename(tmp.c_str(), fn.c_str()) != 0) { fprintf(stderr, "checkpoint rename failed\n"); return 1; }
        printf("checkpoint written: %s\n", fn.c_str());
    }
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
