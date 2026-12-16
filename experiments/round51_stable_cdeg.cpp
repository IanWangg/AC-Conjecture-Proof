// Round 51 `stable` (research/round-51-stable.md, section 3): exhaustive boundary test in every degree d <= 6,
// independent of GAP.
//
// For every input line "tw V code [label...]" and every d = 2..6 the program runs Round 49's exhaustive enumeration
// of homomorphisms rho: Gamma(P) -> S_d (walk49's `bdry_degn`, included verbatim in namespace w49; the first free
// generator runs over one representative per conjugacy class, every other non-tree edge over all of S_d, untwisted
// cells must have trivial and twisted cells involutive holonomy) and asks whether some rho has more Sigma-pullback
// components than Gamma-orbits (Theorem D (iv')).  Unlike walk49's cascade, the test is run whatever the earlier
// verdicts (THMC, D_p) are.  Output per line:  tw V  r2 r3 r4 r5 r6  dmin
//   r_d = 1 (a certificate of size d exists; the first one found is written with --cert), 0 (exhaustive: none),
//   -1 (leaf limit hit: undecided);  dmin = least d with r_d = 1, or ">6" if all r_d = 0, or "?" otherwise.
// A Gamma-set of size <= 6 that is a certificate can be padded by fixed points (one more Gamma-orbit and, Sigma
// being connected, one more pullback component), so r_6 = 0 alone proves: no certificate of size <= 6.
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o cdeg51 experiments/round51_stable_cdeg.cpp
// Usage: cdeg51 LTFILE [--maxleavesn N] [--cert FILE] [--dmax 6] [--stopfirst 1]
//   --stopfirst 1: stop at the least d with a certificate (later r_d are printed as "."), enough for dmin.
#include <bits/stdc++.h>
namespace w49 {
#include "round49_stable_walk.cpp"
}
using namespace std;

int main(int argc, char** argv) {
    w49::r36::init_perms();
    if (argc < 2) { fprintf(stderr, "usage: cdeg51 LTFILE [--maxleavesn N] [--cert FILE] [--dmax 6]\n"); return 1; }
    map<string, string> opt;
    for (int i = 2; i + 1 < argc; i += 2) opt[argv[i]] = argv[i + 1];
    if (opt.count("--maxleavesn")) w49::DEGN_MAXLEAVES = atoll(opt["--maxleavesn"].c_str());
    int dmax = opt.count("--dmax") ? atoi(opt["--dmax"].c_str()) : 6;
    bool stopfirst = opt.count("--stopfirst") && opt["--stopfirst"] == "1";
    FILE* cf = opt.count("--cert") ? fopen(opt["--cert"].c_str(), "w") : nullptr;
    ifstream in(argv[1]);
    string line;
    while (getline(in, line)) {
        stringstream ss(line);
        vector<int> c;
        string t;
        while (ss >> t) {
            bool num = !t.empty() && all_of(t.begin(), t.end(), [](char ch) { return isdigit((unsigned char)ch) || ch == '-'; });
            if (!num) break;
            c.push_back(atoi(t.c_str()));
        }
        if (c.size() < 3) continue;
        string code, cs;
        for (size_t k = 2; k < c.size(); k++) { code.push_back((char)c[k]); if (k > 2) cs += " "; cs += to_string(c[k]); }
        w49::r36::Poly P = w49::r36::decode(code);
        printf("%d %d ", c[0], c[1]);
        int dmin = -1;
        bool unknown = false;
        bool certdone = false;
        auto t0 = chrono::steady_clock::now();
        for (int d = 2; d <= dmax; d++) {
            if (stopfirst && dmin > 0) { printf(" ."); continue; }
            string cl;
            int r = w49::bdry_degn(P, d, &cl, cs);
            printf(" %d", r);
            if (r == 1 && dmin < 0) dmin = d;
            if (r == -1) unknown = true;
            if (r == 1 && cf && !certdone) { fprintf(cf, "%s\n", cl.c_str()); certdone = true; }
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        if (dmin > 0) printf("  dmin=%d", dmin);
        else if (unknown) printf("  dmin=?");
        else printf("  dmin=>%d", dmax);
        printf("  (%.1fs)\n", secs);
        fflush(stdout);
    }
    if (cf) fclose(cf);
    return 0;
}
