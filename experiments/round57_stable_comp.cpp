// Round 57 `stable` (research/round-57-stable.md, section 3): explore the tw-k component of a class and list its
// one-move returns to tw <= TWOUT, with move paths.
//
// For every start class of a class list ("tw V code", canonical codes; Round 51's .lt format) with tw = k, a
// breadth-first search runs over the classes reachable from it by the moves that keep tw = k (T, Tinv, and the
// twist-preserving L, Linv of Round 35's engine; N and Ninv always change the parity of tw, Round 55 Lemma 1.1), with
// V <= CAP and at most MAXMEM members.  From every member every move of the six kinds is applied (results with
// V <= CAP + 2, no other cap) and every distinct result with tw <= TWOUT is a "return".  Output, one line per
// (start, distinct return):
//   R row depth kind tw V code
// (depth = number of moves from the start to the member; kind = the last move), and, with --paths FILE, for each
// return the whole path as canonical codes:  "PATH row n kind_1 ... kind_n" followed by the n + 1 class lines
// "tw V code" (start first).  A summary line per start: "S row members=M complete=0|1 returns=R".
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o comp57 experiments/round57_stable_comp.cpp
// Usage: comp57 LT [--cap C] [--maxmem M] [--twout T] [--rows a:b] [--paths FILE]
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
    int cap = 1 << 30, maxmem = 20000, twout = 2, r0 = 1, r1 = INT_MAX;
    string pathf;
    for (int i = 2; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--cap") cap = atoi(argv[i + 1]);
        else if (a == "--maxmem") maxmem = atoi(argv[i + 1]);
        else if (a == "--twout") twout = atoi(argv[i + 1]);
        else if (a == "--rows") sscanf(argv[i + 1], "%d:%d", &r0, &r1);
        else if (a == "--paths") pathf = argv[i + 1];
    }
    FILE* pf = pathf.empty() ? nullptr : fopen(pathf.c_str(), "w");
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
        string code(nums.size(), '\0');
        for (size_t i = 0; i < nums.size(); i++) code[i] = (char)nums[i];
        Poly P0 = m35::decode(code);
        int tw0;
        string c0 = m35::canon(P0, &tw0);
        if (tw0 != tw) { fprintf(stderr, "row %d: tw mismatch\n", row); return 1; }
        // BFS over the tw-k component
        vector<string> mem = {c0};
        vector<int> par = {-1}, pkind = {-1}, depth = {0};
        unordered_map<string, int> idx;
        idx[c0] = 0;
        set<string> seenret;
        int nret = 0;
        bool complete = true;
        for (size_t i = 0; i < mem.size(); i++) {
            Poly P = m35::decode(mem[i]);
            for (int k = 0; k < 6; k++) {
                m35::for_moves(P, k, [&](const Poly& Q, int) {
                    if (Q.V > cap + 2) return;
                    int tq;
                    string cq = m35::canon(Q, &tq);
                    if (tq == tw && (k == 0 || k == 2 || k == 3 || k == 5)) {
                        if (Q.V > cap || idx.count(cq)) return;
                        if ((int)mem.size() >= maxmem) { complete = false; return; }
                        idx[cq] = (int)mem.size();
                        mem.push_back(cq); par.push_back((int)i); pkind.push_back(k); depth.push_back(depth[i] + 1);
                        return;
                    }
                    if (tq <= twout && seenret.insert(cq).second) {
                        nret++;
                        printf("R %d %d %s %d %d %s\n", row, depth[i], m35::KNAME[k], tq, Q.V, m35::code_str(cq).c_str());
                        if (pf) {
                            vector<int> chain;
                            for (int y = (int)i; y >= 0; y = par[y]) chain.push_back(y);
                            reverse(chain.begin(), chain.end());
                            fprintf(pf, "PATH %d %zu", row, chain.size());
                            for (size_t j = 1; j < chain.size(); j++) fprintf(pf, " %s", m35::KNAME[pkind[chain[j]]]);
                            fprintf(pf, " %s\n", m35::KNAME[k]);
                            for (int y : chain) {
                                int t2; Poly Py = m35::decode(mem[y]); string cy = m35::canon(Py, &t2);
                                fprintf(pf, "%d %d %s\n", t2, Py.V, m35::code_str(cy).c_str());
                            }
                            fprintf(pf, "%d %d %s\n", tq, Q.V, m35::code_str(cq).c_str());
                        }
                    }
                });
            }
        }
        printf("S %d members=%zu complete=%d returns=%d\n", row, mem.size(), complete ? 1 : 0, nret);
        fflush(stdout);
        if (pf) fflush(pf);
    }
    if (pf) fclose(pf);
    return 0;
}
