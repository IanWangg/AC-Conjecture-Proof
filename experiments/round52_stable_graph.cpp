// Round 52 `stable` (research/round-52-stable.md, section 2): the move graph of an explored region and its
// T-components.
//
// Input: an LT file ("tw V code..." per class, code = mm35's canonical code as space-separated bytes, as written by
// down51 --dumptw / mm35 --dumptw), a vertex cap CAP and a move list.  For every listed class and every move kind
// (Round 35's engine mm35, included verbatim; nothing of it is changed) all moves with V + growth <= CAP are applied,
// every result is canonicalised and looked up among the listed classes.  Output:
//   PREFIX.edges   one line per move  "i j kind param"  (i, j = 0-based line numbers in the LT file, j = -1 if the
//                  result is not listed; kind as mm35's KNAME; param = mm35's move parameter: T: half-edge h,
//                  N/L: 8 v + r, inverse moves: embedding index)
//   PREFIX.tcomp   one line per class "i comp" where comp = least line number of its component in the graph of
//                  T^{+-1} edges among the listed classes (union-find)
// and a summary (classes, edges per kind, edges leaving the list, T-components and their size distribution, the
// numbers of N- and L-edges joining two different T-components).
//
// T preserves the pair (Gamma(P), H_Sigma) up to isomorphism (Rounds 35-36, Round 50 section 2.1), so every property
// of that pair (membership in Q_G, the least certificate degree d(P), freeness) is constant on T-components.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o graph52 experiments/round52_stable_graph.cpp
// Usage: graph52 LTFILE CAP MOVES PREFIX [--tup 1]
//   --tup 1: classes with V = CAP that have a common T-neighbour (V = CAP + 1, exact canonical codes) are joined too.
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;

static vector<int> uf;
static int findp(int x) { while (uf[x] != x) { uf[x] = uf[uf[x]]; x = uf[x]; } return x; }
static void unite(int a, int b) { a = findp(a); b = findp(b); if (a == b) return; if (a < b) uf[b] = a; else uf[a] = b; }

int main(int argc, char** argv) {
    m35::init_perms();
    if (argc < 5) { fprintf(stderr, "usage: graph52 LTFILE CAP MOVES PREFIX\n"); return 1; }
    string ltf = argv[1];
    int CAP = atoi(argv[2]);
    auto kinds = m35::parse_kinds(argv[3]);
    string prefix = argv[4];
    vector<string> codes;
    vector<int> tws;
    unordered_map<string, int> idx;
    {
        ifstream f(ltf);
        string line;
        while (getline(f, line)) {
            if (line.empty()) continue;
            stringstream ss(line);
            int tw, V;
            ss >> tw >> V;
            string c;
            int b;
            while (ss >> b) c.push_back((char)b);
            if ((int)c.size() != 13 + 20 * V || (unsigned char)c[0] != V) { fprintf(stderr, "bad line %zu\n", codes.size()); return 2; }
            // the listed code must be canonical: canon(decode(c)) == c
            int twc;
            if (m35::canon(m35::decode(c), &twc) != c || twc != tw) { fprintf(stderr, "line %zu: not a canonical code\n", codes.size()); return 2; }
            if (idx.count(c)) { fprintf(stderr, "duplicate class at line %zu\n", codes.size()); return 2; }
            idx[c] = (int)codes.size();
            codes.push_back(c);
            tws.push_back(tw);
        }
    }
    int n = codes.size();
    uf.resize(n);
    iota(uf.begin(), uf.end(), 0);
    FILE* fe = fopen((prefix + ".edges").c_str(), "w");
    map<int, long> perkind, outside;
    vector<array<int, 3>> nl;  // N / L edges (i, j, kind) inside the list
    for (int i = 0; i < n; i++) {
        m35::Poly P = m35::decode(codes[i]);
        for (int k : kinds) {
            if (m35::KGROW[k] > 0 && P.V + m35::KGROW[k] > CAP) continue;
            m35::for_moves(P, k, [&](const m35::Poly& Q, int param) {
                string cq = m35::canon(Q);
                auto it = idx.find(cq);
                int j = it == idx.end() ? -1 : it->second;
                fprintf(fe, "%d %d %s %d\n", i, j, m35::KNAME[k], param);
                perkind[k]++;
                if (j < 0) { outside[k]++; return; }
                if (k == m35::K_T || k == m35::K_TINV) unite(i, j);
                else nl.push_back({i, j, k});
            });
        }
    }
    fclose(fe);
    // --tup 1: also join classes that have a common T-neighbour one level above the cap (exact codes); a T-path
    // P -> R <- P' through a class R with V(R) = CAP + 1 shows that P and P' have isomorphic (Gamma, H_Sigma)
    if (argc > 5 && string(argv[5]) == "--tup" && atoi(argv[6]) >= 1) {
        unordered_map<string, int> above;
        long nm = 0, joins = 0;
        for (int i = 0; i < n; i++) {
            m35::Poly P = m35::decode(codes[i]);
            if (P.V != CAP) continue;
            m35::for_moves(P, m35::K_T, [&](const m35::Poly& Q, int) {
                string cq = m35::canon(Q);
                nm++;
                auto it = above.find(cq);
                if (it == above.end()) above.emplace(std::move(cq), i);
                else if (findp(it->second) != findp(i)) { unite(it->second, i); joins++; }
            });
        }
        printf("tup 1: %ld T-moves from the top level, %zu distinct classes at V = %d, %ld joins\n", nm, above.size(), CAP + 1, joins);
        fflush(stdout);
        if (atoi(argv[6]) >= 2) {
            // --tup 2: join through common T-neighbours two levels above the cap: P -> R -> R2 <- R' <- P'.  The
            // V = CAP + 2 classes are sorted by a 128-bit fingerprint of their canonical code; every equal-fingerprint
            // pair is re-derived (stored source R and move parameter) and compared by exact canonical code before it
            // is used, so a fingerprint collision can never cause a join.
            vector<pair<const string*, int>> lev1;
            for (auto& kv : above) lev1.push_back({&kv.first, kv.second});
            struct Rec { uint64_t a, b; uint32_t r; int32_t h; };
            vector<Rec> recs;
            auto fp = [](const string& c, uint64_t& a, uint64_t& b) {
                a = 0xcbf29ce484222325ULL; b = 0x84222325cbf29ce4ULL;
                for (unsigned char ch : c) { a ^= ch; a *= 0x100000001b3ULL; b += ch; b *= 0xff51afd7ed558ccdULL; b ^= b >> 31; }
            };
            for (size_t r = 0; r < lev1.size(); r++) {
                m35::Poly R = m35::decode(*lev1[r].first);
                m35::for_moves(R, m35::K_T, [&](const m35::Poly& Q, int h) {
                    string cq = m35::canon(Q);
                    Rec x; fp(cq, x.a, x.b); x.r = (uint32_t)r; x.h = h;
                    recs.push_back(x);
                });
            }
            sort(recs.begin(), recs.end(), [](const Rec& u, const Rec& v) { return u.a != v.a ? u.a < v.a : u.b < v.b; });
            auto exact = [&](const Rec& x) {
                m35::Poly R = m35::decode(*lev1[x.r].first);
                string out;
                m35::for_moves(R, m35::K_T, [&](const m35::Poly& Q, int h) { if (h == x.h) out = m35::canon(Q); });
                return out;
            };
            long joins2 = 0, verified = 0, distinct = 0;
            for (size_t s = 0; s < recs.size();) {
                size_t e = s;
                while (e < recs.size() && recs[e].a == recs[s].a && recs[e].b == recs[s].b) e++;
                distinct++;
                string c0;
                for (size_t t = s + 1; t < e; t++) {
                    int p = lev1[recs[s].r].second, q = lev1[recs[t].r].second;
                    if (findp(p) == findp(q)) continue;
                    if (c0.empty()) c0 = exact(recs[s]);
                    if (exact(recs[t]) != c0) { fprintf(stderr, "fingerprint collision (ignored)\n"); continue; }
                    verified++;
                    unite(p, q);
                    joins2++;
                }
                s = e;
            }
            printf("tup 2: %zu T-moves from level 1, %ld distinct classes at V = %d, %ld joins (each verified by exact codes)\n",
                   recs.size(), distinct, CAP + 2, joins2);
        }
    }
    FILE* ft = fopen((prefix + ".tcomp").c_str(), "w");
    map<int, int> csize;
    map<int, set<int>> ctw;
    for (int i = 0; i < n; i++) { int r = findp(i); fprintf(ft, "%d %d\n", i, r); csize[r]++; ctw[r].insert(tws[i]); }
    fclose(ft);
    printf("classes %d, cap %d\n", n, CAP);
    for (auto& kv : perkind) printf("  moves %s: %ld (%ld leave the list)\n", m35::KNAME[kv.first], kv.second, outside[kv.first]);
    map<int, int> sizedist;
    int mixedtw = 0;
    for (auto& kv : csize) { sizedist[kv.second]++; if (ctw[kv.first].size() > 1) mixedtw++; }
    printf("T-components: %zu (components containing classes of different tw: %d)\n", csize.size(), mixedtw);
    printf("  size distribution:");
    for (auto& kv : sizedist) printf(" %d:%d", kv.first, kv.second);
    printf("\n");
    long nlcross = 0, nlin = 0;
    set<pair<int, int>> cpairs;
    for (auto& e : nl) {
        int a = findp(e[0]), b = findp(e[1]);
        if (a == b) nlin++; else { nlcross++; cpairs.insert({min(a, b), max(a, b)}); }
    }
    printf("N/L edges inside the list: %zu (inside one T-component: %ld, joining two: %ld; distinct component pairs %zu)\n",
           nl.size(), nlin, nlcross, cpairs.size());
    return 0;
}
