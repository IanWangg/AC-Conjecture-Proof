// Round 54 `stable` (research/round-54-stable.md): bidirectional breadth-first search for a shortest move path
// between two special polyhedra A and B in the graph of special polyhedra with <= CAP vertices (moves of Round 35's
// mm35 engine, included verbatim; nothing of it is changed), optionally restricted to tw <= MAXTW.
//
//   pathfind54 FILE A B CAP MOVES [--maxtw T] [--maxstates N] [--path OUT]
//
// FILE: slot file with the polyhedra A and B (Round 33 slot format).  The path is written in the format of
// round33_stable_mm --path (polyhedra stepK_KIND, KIND = the move producing step K from step K-1), so that
// experiments/round33_stable_pathverify.py checks every step in both directions.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o pathfind54 experiments/round54_stable_pathfind.cpp
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;
using m35::Poly;

struct Node { int parent; int kind; };  // kind: move applied to parent's polyhedron to get this one

int main(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "usage: pathfind54 FILE A B CAP MOVES [--maxtw T] [--maxstates N] [--path OUT]\n"); return 2; }
    m35::init_perms();
    string file = argv[1], na = argv[2], nb = argv[3];
    int cap = atoi(argv[4]);
    auto kinds = m35::parse_kinds(argv[5]);
    int maxtw = 1 << 30; long maxstates = 20000000; string pathout;
    for (int i = 6; i + 1 < argc; i += 2) {
        string o = argv[i];
        if (o == "--maxtw") maxtw = atoi(argv[i + 1]);
        else if (o == "--maxstates") maxstates = atol(argv[i + 1]);
        else if (o == "--path") pathout = argv[i + 1];
    }
    auto polys = m35::read_polys(file);
    Poly PA = polys.at(na), PB = polys.at(nb);
    int twa, twb;
    string ca = m35::canon(PA, &twa), cb = m35::canon(PB, &twb);
    printf("A=%s V=%d tw=%d  B=%s V=%d tw=%d  cap=%d maxtw=%d\n", na.c_str(), PA.V, twa, nb.c_str(), PB.V, twb, cap, maxtw);
    // side 0 from A, side 1 from B
    vector<string> codes[2];
    vector<Node> nodes[2];
    unordered_map<string, int> idx[2];
    codes[0].push_back(ca); nodes[0].push_back({-1, -1}); idx[0][ca] = 0;
    codes[1].push_back(cb); nodes[1].push_back({-1, -1}); idx[1][cb] = 0;
    if (ca == cb) { printf("A and B are isomorphic\n"); return 0; }
    vector<int> frontier[2] = {{0}, {0}};
    int meet0 = -1, meet1 = -1, depth[2] = {0, 0};
    while (meet0 < 0) {
        int sd = frontier[0].size() <= frontier[1].size() ? 0 : 1;
        if (frontier[sd].empty()) { printf("no path (side %d exhausted at depth %d)\n", sd, depth[sd]); return 1; }
        vector<int> nf;
        for (int id : frontier[sd]) {
            Poly P = m35::decode(codes[sd][id]);
            for (int k : kinds) {
                if (m35::KGROW[k] > 0 && P.V + m35::KGROW[k] > cap) continue;
                bool stop = false;
                m35::for_moves(P, k, [&](const Poly& Q, int) {
                    if (stop) return;
                    int twq;
                    string cq = m35::canon(Q, &twq);
                    if (twq > maxtw || Q.V > cap) return;
                    if (idx[sd].count(cq)) return;
                    int nid = codes[sd].size();
                    codes[sd].push_back(cq); nodes[sd].push_back({id, k}); idx[sd][cq] = nid;
                    nf.push_back(nid);
                    auto it = idx[1 - sd].find(cq);
                    if (it != idx[1 - sd].end()) {
                        if (sd == 0) { meet0 = nid; meet1 = it->second; } else { meet1 = nid; meet0 = it->second; }
                        stop = true;
                    }
                });
                if (meet0 >= 0) break;
            }
            if (meet0 >= 0) break;
        }
        depth[sd]++;
        frontier[sd].swap(nf);
        fprintf(stderr, "side %d depth %d: frontier %zu, stored %zu + %zu\n", sd, depth[sd], frontier[sd].size(),
                codes[0].size(), codes[1].size());
        if ((long)(codes[0].size() + codes[1].size()) > maxstates) { printf("maxstates reached\n"); return 1; }
    }
    // assemble: A ... meet (side 0), then meet ... B (side 1 reversed)
    vector<pair<string, int>> seq;  // (code, kind producing it from previous)
    for (int x = meet0; x >= 0; x = nodes[0][x].parent) seq.push_back({codes[0][x], nodes[0][x].kind});
    reverse(seq.begin(), seq.end());
    static const int INV[6] = {3, 4, 5, 0, 1, 2};
    for (int x = meet1; nodes[1][x].parent >= 0; x = nodes[1][x].parent) {
        // codes[1][x] = k(parent); on the path we go from codes[1][x] to parent by INV[k]
        seq.push_back({codes[1][nodes[1][x].parent], INV[nodes[1][x].kind]});
    }
    printf("path: %zu moves:", seq.size() - 1);
    for (size_t i = 1; i < seq.size(); i++) printf(" %s", m35::KNAME[seq[i].second]);
    printf("\n");
    for (size_t i = 0; i < seq.size(); i++) {
        Poly Q = m35::decode(seq[i].first);
        int tw; m35::canon(Q, &tw);
        printf("  step %zu V=%d tw=%d\n", i, Q.V, tw);
    }
    if (!pathout.empty()) {
        FILE* f = fopen(pathout.c_str(), "w");
        for (size_t i = 0; i < seq.size(); i++)
            m35::write_poly(f, "step" + to_string(i) + "_" + (i == 0 ? string("start") : string(m35::KNAME[seq[i].second])),
                            m35::decode(seq[i].first));
        fclose(f);
    }
    return 0;
}
