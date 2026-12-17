// Round 56 `stable` (research/round-56-stable.md): one-move neighbours of the classes of a class list, by move kind.
//
// For every class of a class list ("tw V code" lines, Round 51's .lt format) every move of the six kinds of Round
// 35's engine (T, N, L, Tinv, Ninv, Linv; no cap unless --cap) is applied; every distinct result (canonical code)
// whose twisted count is <= --twmax (default 2) is written as
//   idx KIND tw V code
// (idx = 1-based row of the source class; one line per (source, kind, distinct result)).  The class-list lines of
// the results can be cut out with `cut -d' ' -f3-`.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o nbr56 experiments/round56_stable_nbr.cpp
// Usage: nbr56 LT [--twmax T] [--cap C] [--rows a:b] [--kinds T,N,L,Tinv,Ninv,Linv]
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
    if (argc < 2) { fprintf(stderr, "usage: see header\n"); return 1; }
    int twmax = 2, cap = 1 << 30, r0 = 1, r1 = INT_MAX;
    vector<int> kinds = {0, 1, 2, 3, 4, 5};
    for (int i = 2; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--twmax") twmax = atoi(argv[i + 1]);
        else if (a == "--cap") cap = atoi(argv[i + 1]);
        else if (a == "--rows") sscanf(argv[i + 1], "%d:%d", &r0, &r1);
        else if (a == "--kinds") {
            kinds.clear();
            stringstream ss(argv[i + 1]); string t;
            while (getline(ss, t, ',')) for (int k = 0; k < 6; k++) if (t == m35::KNAME[k]) kinds.push_back(k);
        }
    }
    ifstream in(argv[1]);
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
        if ((int)nums.size() != (int)code.size()) { fprintf(stderr, "row %d: bad code length\n", row); return 1; }
        for (size_t i = 0; i < nums.size(); i++) code[i] = (char)nums[i];
        Poly P = m35::decode(code);
        int twc;
        m35::canon(P, &twc);
        if (twc != tw) { fprintf(stderr, "row %d: tw mismatch\n", row); return 1; }
        for (int k : kinds) {
            set<string> seen;
            m35::for_moves(P, k, [&](const Poly& Q, int) {
                if (Q.V > cap) return;
                int tq;
                string cq = m35::canon(Q, &tq);
                if (tq > twmax) return;
                if (!seen.insert(cq).second) return;
                printf("%d %s %d %d %s\n", row, m35::KNAME[k], tq, Q.V, m35::code_str(cq).c_str());
            });
        }
        fflush(stdout);
    }
    return 0;
}
