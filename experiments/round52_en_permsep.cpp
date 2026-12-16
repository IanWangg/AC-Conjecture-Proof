// Round 52 en §2.3 (research/round-52-en.md): finite-quotient family test for non-torus frozen words.
// Input lines:  W s t1 t2 ... tk   (W the frozen relator, s a partner of the node, t_i candidate partners).
// For K in the list of degrees, every homomorphism G_W = <x, y | W> -> S_K is enumerated up to conjugation (x -> a class
// representative a, y -> every b in S_K with W(a, b) = 1).  t_i is SEPARATED from s if some homomorphism gives t_i(a, b) and
// s(a, b) different cycle types (then t_i is conjugate to neither s nor s^{-1} in G_W, i.e. (W, t_i) is not in Fam(W, [s])).
// Output per input line: W s, number of homomorphisms per degree, and for every t_i either "sep K a b" (a, b as image lists)
// or "OPEN".  A line checker (round52_en_permcheck.py) re-verifies every certificate from scratch.
// usage: round52_en_permsep K1,K2,... < input > output
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <sstream>
#include <iostream>
using namespace std;
typedef vector<int> Perm;
static int K;
static Perm mul(const Perm& p, const Perm& q) { Perm r(K); for (int i = 0; i < K; i++) r[i] = q[p[i]]; return r; }   // p then q
static Perm inv(const Perm& p) { Perm r(K); for (int i = 0; i < K; i++) r[p[i]] = i; return r; }
static vector<int> cyctype(const Perm& p) {
    vector<int> seen(K, 0), c;
    for (int i = 0; i < K; i++) if (!seen[i]) { int l = 0, j = i; while (!seen[j]) { seen[j] = 1; j = p[j]; l++; } c.push_back(l); }
    sort(c.begin(), c.end()); return c;
}
static Perm evalw(const string& w, const Perm& a, const Perm& b, const Perm& A, const Perm& B) {
    Perm r(K); for (int i = 0; i < K; i++) r[i] = i;
    for (char c : w) { const Perm& g = c == 'x' ? a : c == 'X' ? A : c == 'y' ? b : B; r = mul(r, g); }
    return r;
}
static bool isId(const Perm& p) { for (int i = 0; i < K; i++) if (p[i] != i) return false; return true; }
int main(int argc, char** argv) {
    vector<int> degs; { stringstream ss(argc > 1 ? argv[1] : "5,6"); string t; while (getline(ss, t, ',')) degs.push_back(atoi(t.c_str())); }
    // precompute per degree: class representatives (one per cycle type) and all permutations
    vector<vector<Perm>> reps(degs.size()), all(degs.size());
    for (size_t d = 0; d < degs.size(); d++) {
        K = degs[d]; Perm p(K); for (int i = 0; i < K; i++) p[i] = i;
        vector<vector<int>> types;
        do { all[d].push_back(p); auto ct = cyctype(p); if (find(types.begin(), types.end(), ct) == types.end()) { types.push_back(ct); reps[d].push_back(p); } } while (next_permutation(p.begin(), p.end()));
    }
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        stringstream ss(line); string W, s, t; ss >> W >> s; vector<string> T; while (ss >> t) T.push_back(t);
        vector<string> res(T.size(), "OPEN"); vector<long> nh(degs.size(), 0);
        for (size_t d = 0; d < degs.size(); d++) {
            K = degs[d];
            bool allsep = true; for (auto& r : res) if (r == "OPEN") allsep = false;
            if (allsep) break;
            for (auto& a : reps[d]) { Perm A = inv(a);
                for (auto& b : all[d]) { Perm B = inv(b);
                    if (!isId(evalw(W, a, b, A, B))) continue;
                    nh[d]++;
                    auto cs = cyctype(evalw(s, a, b, A, B));
                    for (size_t i = 0; i < T.size(); i++) {
                        if (res[i] != "OPEN") continue;
                        if (cyctype(evalw(T[i], a, b, A, B)) != cs) {
                            string c = "sep " + to_string(K) + " ";
                            for (int j = 0; j < K; j++) c += to_string(a[j]) + (j + 1 < K ? "," : " ");
                            for (int j = 0; j < K; j++) c += to_string(b[j]) + (j + 1 < K ? "," : "");
                            res[i] = c;
                        }
                    }
                }
            }
        }
        printf("%s %s homs", W.c_str(), s.c_str()); for (size_t d = 0; d < degs.size(); d++) printf(" S%d:%ld", degs[d], nh[d]); printf("\n");
        for (size_t i = 0; i < T.size(); i++) printf("  %s %s\n", T[i].c_str(), res[i].c_str());
        fflush(stdout);
    }
    return 0;
}
