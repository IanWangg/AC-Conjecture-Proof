// Round 55 `stable` (research/round-55-stable.md, section 1): local analysis of the twisted cells of low-tw members.
//
// For every class of a class list ("tw V code" lines, Round 51's .lt format) this program
//   * traces the cells (faces) with Round 35's corner-cycle rule (the same rule as faces_info in
//     round35_stable_mm.cpp, re-implemented here so that the cell of every corner is known) and reports, for the
//     twisted cells, their lengths (number of corners) and the number of twisted bigons;
//   * reports the number of vertices v with the "N-drop pattern": every twisted cell has an odd number of corners
//     at v and every untwisted cell an even number (Round 36 Proposition 2.1: N at v flips exactly the cells with
//     an odd number of corners at v and adds one twisted bigon, so tw(N_v P) = 1 exactly for these v when tw(P) = 2);
//   * applies every move of the six kinds of Round 35's engine (T, N, L, Tinv, Ninv, Linv; no cap unless --cap)
//     and counts the moves by kind and by the twisted count of the result;
//   * with --depth 2: the least tw met within two moves (all moves, V <= cap), by a radius-2 search over classes.
// Output, one line per class:
//   tw V | twlen=[lengths of the twisted cells] tb=#twisted bigons | ndrop=#vertices with the N-drop pattern |
//   per kind K: K:#moves[tw->count,...] | min1=least tw after one move | (min2=least tw within two moves)
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o local55 experiments/round55_stable_local.cpp
// Usage: local55 LT [--cap C] [--depth 1|2] [--rows a:b]
//        local55 --slots FILE NAME   (print the class-list line "tw V code" of the named polyhedron of a slot file)
#include <bits/stdc++.h>
namespace m35 {
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main
}  // namespace m35
using namespace std;
using m35::Poly;

struct Cell { int len; int tw; vector<int> corners; };  // corner id = (v*4 + a)*4 + b (in-slot a, out-slot b)

static vector<Cell> cells(const Poly& P) {
    int V = P.V;
    vector<char> used(16 * V, 0);
    vector<Cell> out;
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b) continue;
                if (used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                Cell C;
                int cv = v, ci = a, co = b;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    C.corners.push_back((cv * 4 + ci) * 4 + co);
                    int h = 4 * cv + co, h2 = P.partner[h];
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                int lab = -1;
                for (int s = 0; s < 4; s++) if (s != a && s != b) { lab = s; break; }
                int lab0 = lab;
                for (int c : C.corners) lab = P.perm[4 * (c >> 4) + (c & 3)][lab];
                C.tw = lab != lab0;
                C.len = (int)C.corners.size();
                out.push_back(C);
            }
    return out;
}

int main(int argc, char** argv) {
    m35::init_perms();
    if (argc < 2) { fprintf(stderr, "usage: see header\n"); return 1; }
    string lt = argv[1];
    if (lt == "--slots" && argc >= 4) {
        auto polys = m35::read_polys(argv[2]);
        if (!polys.count(argv[3])) { fprintf(stderr, "no polyhedron %s\n", argv[3]); return 1; }
        int t;
        string c = m35::canon(polys[argv[3]], &t);
        printf("%d %d %s\n", t, polys[argv[3]].V, m35::code_str(c).c_str());
        return 0;
    }
    int cap = 1 << 30, depth = 1, r0 = 1, r1 = INT_MAX;
    for (int i = 2; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--cap") cap = atoi(argv[i + 1]);
        else if (a == "--depth") depth = atoi(argv[i + 1]);
        else if (a == "--rows") { sscanf(argv[i + 1], "%d:%d", &r0, &r1); }
    }
    ifstream in(lt);
    string line;
    int row = 0;
    while (getline(in, line)) {
        if (line.empty()) continue;
        row++;
        if (row < r0 || row > r1) continue;
        istringstream is(line);
        int tw, V;
        is >> tw >> V;
        vector<int> nums;
        int x;
        while (is >> x) nums.push_back(x);
        string code(13 + 20 * V, '\0');
        // the class-list code is code_str(canon): the bytes of the canonical code as integers
        if ((int)nums.size() != (int)code.size()) { fprintf(stderr, "row %d: bad code length %zu\n", row, nums.size()); return 1; }
        for (size_t i = 0; i < nums.size(); i++) code[i] = (char)nums[i];
        Poly P = m35::decode(code);
        int twc;
        string cc = m35::canon(P, &twc);
        if (twc != tw) { fprintf(stderr, "row %d: tw mismatch\n", row); return 1; }
        if (cc != code) fprintf(stderr, "row %d: code is not canonical (used as given)\n", row);
        auto C = cells(P);
        vector<int> twl;
        int tb = 0;
        for (auto& c : C) if (c.tw) { twl.push_back(c.len); if (c.len == 2) tb++; }
        sort(twl.begin(), twl.end());
        // corner counts per vertex
        vector<int> cellof(16 * V, -1);
        for (size_t k = 0; k < C.size(); k++) for (int c : C[k].corners) cellof[c] = (int)k;
        int ndrop = 0;
        for (int v = 0; v < V; v++) {
            map<int, int> cnt;
            for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) if (a != b && cellof[(v * 4 + a) * 4 + b] >= 0) cnt[cellof[(v * 4 + a) * 4 + b]]++;
            bool ok = true;
            for (size_t k = 0; k < C.size(); k++) {
                int c = cnt.count((int)k) ? cnt[(int)k] : 0;
                if (C[k].tw && c % 2 == 0) ok = false;
                if (!C[k].tw && c % 2 == 1) ok = false;
            }
            if (ok) ndrop++;
        }
        printf("%d %d | twlen=[", tw, V);
        for (size_t i = 0; i < twl.size(); i++) printf("%s%d", i ? "," : "", twl[i]);
        printf("] tb=%d | ndrop=%d |", tb, ndrop);
        int min1 = INT_MAX;
        set<string> lvl1;
        vector<Poly> lvl1p;
        for (int k = 0; k < 6; k++) {
            map<int, int> h;
            int n = 0;
            m35::for_moves(P, k, [&](const Poly& Q, int) {
                if (Q.V > cap) return;
                int tq;
                string cq = m35::canon(Q, &tq);
                h[tq]++; n++;
                min1 = min(min1, tq);
                if (depth >= 2 && lvl1.insert(cq).second) lvl1p.push_back(Q);
            });
            printf(" %s:%d[", m35::KNAME[k], n);
            bool f = true;
            for (auto& kv : h) { printf("%s%d->%d", f ? "" : ",", kv.first, kv.second); f = false; }
            printf("]");
        }
        printf(" | min1=%d", min1 == INT_MAX ? -1 : min1);
        if (depth >= 2) {
            int min2 = min1;
            for (auto& Q : lvl1p)
                for (int k = 0; k < 6; k++)
                    m35::for_moves(Q, k, [&](const Poly& R, int) {
                        if (R.V > cap) return;
                        int tr;
                        m35::canon(R, &tr);
                        min2 = min(min2, tr);
                    });
            printf(" min2=%d", min2 == INT_MAX ? -1 : min2);
        }
        printf("\n");
        fflush(stdout);
    }
    return 0;
}
