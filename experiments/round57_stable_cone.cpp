// Round 57 `stable` (research/round-57-stable.md, section 2): cone profiles.
//
// For a presentation of Gamma(P) written by round56_stable_gamma.py (twisted relators T written unsquared: they are
// the cone elements kappa_1, ..., kappa_tw of the twisted cells, in the cell order of round34_stable_twist.faces;
// untwisted relators U), every homomorphism Gamma -> G is enumerated (the depth-first search of
// round56_stable_epi.cpp, copied: greedy generator order, first image over conjugacy-class representatives weighted
// by class size), and every EPIMORPHISM rho is sorted by its kill mask
//     m(rho) = { k : rho(kappa_k) = 1 }  (a bit mask over the T relators).
// For a set S of cone classes, Gamma / <<kappa(S)>> is the presentation with the relators of S unsquared, so
//     #Epi(Gamma / <<kappa(S)>>, G) = sum over masks m containing S of #{rho : m(rho) = m}         (*)
// (an epimorphism of the quotient is exactly an epimorphism of Gamma that kills kappa(S)).  Aut(G) acts freely on
// epimorphisms and preserves masks, so every mask count is divisible by |Aut G|.
//
// Output per presentation (one line):
//   idx tw V ngen GROUP homs=H epis/Aut=E masks=m1:c1,m2:c2,...  |tail
// with c_i = #{epimorphisms with mask m_i} / |Aut G|; with --profile 1 also
//   prof=<k>:<min over |S| = k of (*)/Aut>,...   (k = 0 .. tw)   and   zero2=<sets S with |S| = tw - 2 and (*) = 0>
// (|S| = tw - 2: the groups left after killing all but two cone classes, e.g. the six "pair quotients" of a tw-4
// group, which are the groups of the tw-2 members one lowering move L~^-1 below its tw-4 component; Proposition 2.3
// and Theorem 2.1 of Round 56).
//
// Build: g++ -O2 -march=native -std=c++17 -o cone57 experiments/round57_stable_cone.cpp
// Usage: cone57 PRES GROUP[,GROUP...] [--maxnodes N] [--profile 1]
#include <bits/stdc++.h>
using namespace std;

struct Grp {
    string name; int m = 0, N = 0; long long aut = 1;
    vector<vector<int>> el; vector<int> mul, inv; vector<int> cls_rep, cls_size;
    void build(const string& nm, int mm, const vector<vector<int>>& gens, long long au) {
        name = nm; m = mm; aut = au;
        map<vector<int>, int> idx; vector<int> id(m); iota(id.begin(), id.end(), 0);
        el = {id}; idx[id] = 0;
        for (size_t i = 0; i < el.size(); i++)
            for (auto& g : gens) {
                vector<int> p(m); for (int x = 0; x < m; x++) p[x] = g[el[i][x]];
                if (!idx.count(p)) { idx[p] = el.size(); el.push_back(p); }
            }
        N = el.size(); mul.assign((size_t)N * N, 0); inv.assign(N, 0);
        vector<int> p(m);
        for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) {
            for (int x = 0; x < m; x++) p[x] = el[b][el[a][x]];
            mul[(size_t)a * N + b] = idx[p];
        }
        for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) if (mul[(size_t)a * N + b] == 0) inv[a] = b;
        vector<int> seen(N, 0);
        for (int a = 0; a < N; a++) {
            if (seen[a]) continue;
            set<int> c;
            for (int g = 0; g < N; g++) c.insert(mul[(size_t)mul[(size_t)inv[g] * N + a] * N + g]);
            for (int x : c) seen[x] = 1;
            cls_rep.push_back(a); cls_size.push_back((int)c.size());
        }
    }
    bool generates(const vector<int>& gs) const {
        vector<char> in(N, 0); vector<int> q = {0}; in[0] = 1;
        for (size_t i = 0; i < q.size(); i++) for (int g : gs) { int y = mul[(size_t)q[i] * N + g]; if (!in[y]) { in[y] = 1; q.push_back(y); } }
        return (int)q.size() == N;
    }
};

static vector<int> P1map(int p, function<pair<int,int>(int,int)> f) {
    vector<int> out(p + 1);
    for (int x = 0; x <= p; x++) {
        int a = x == p ? 1 : x, b = x == p ? 0 : 1;
        auto [c, d] = f(a, b);
        c = ((c % p) + p) % p; d = ((d % p) + p) % p;
        if (d == 0) out[x] = p;
        else { int di = 1; while (di * d % p != 1) di++; out[x] = c * di % p; }
    }
    return out;
}

static Grp make(const string& nm) {
    Grp G;
    if (nm == "A5") G.build(nm, 5, {{1, 2, 3, 4, 0}, {1, 2, 0, 3, 4}}, 120);
    else if (nm == "S5") G.build(nm, 5, {{1, 2, 3, 4, 0}, {1, 0, 2, 3, 4}}, 120);
    else if (nm == "L27") G.build(nm, 8, {P1map(7, [](int a, int b) { return make_pair(a + b, b); }),
                                         P1map(7, [](int a, int b) { return make_pair(-b, a); })}, 336);
    else { fprintf(stderr, "unknown group %s\n", nm.c_str()); exit(1); }
    return G;
}

struct Pres { int idx, tw, V, n; vector<pair<char, vector<int>>> rels; string tail; };

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: cone57 PRES GROUPS [--maxnodes N] [--profile 1]\n"); return 1; }
    string pf = argv[1], gl = argv[2];
    long long maxnodes = LLONG_MAX; bool profile = false;
    for (int i = 3; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--maxnodes") maxnodes = atoll(argv[i + 1]);
        else if (a == "--profile") profile = atoi(argv[i + 1]) != 0;
    }
    vector<Grp> groups;
    { stringstream ss(gl); string t; while (getline(ss, t, ',')) groups.push_back(make(t)); }
    ifstream in(pf); string line; vector<Pres> ps;
    while (getline(in, line)) {
        if (line.empty()) continue;
        istringstream is(line); string tag; is >> tag;
        if (tag == "P") { Pres p; int nr; is >> p.idx >> p.tw >> p.V >> p.n >> nr; getline(is, p.tail); ps.push_back(p); }
        else { int L; is >> L; vector<int> w(L); for (auto& x : w) is >> x; ps.back().rels.push_back({tag[0], w}); }
    }
    for (auto& P : ps) {
        int n = P.n;
        vector<int> tidx;  // positions of the T relators, in order
        for (size_t r = 0; r < P.rels.size(); r++) if (P.rels[r].first == 'T') tidx.push_back((int)r);
        int ntw = (int)tidx.size();
        if (ntw > 20) { fprintf(stderr, "too many cone classes\n"); return 1; }
        vector<int> order, pos(n + 1, -1); vector<char> used(n + 1, 0);
        for (int k = 0; k < n; k++) {
            int best = -1; long long bs = -1;
            for (int g = 1; g <= n; g++) if (!used[g]) {
                long long s = 0;
                for (auto& r : P.rels) {
                    bool ok = true, has = false;
                    for (int x : r.second) { int a = abs(x); if (a == g) has = true; else if (!used[a]) { ok = false; break; } }
                    if (ok && has) s += 1000000 - (long long)r.second.size();
                    else if (has) s += 1;
                }
                if (s > bs) { bs = s; best = g; }
            }
            used[best] = 1; pos[best] = k; order.push_back(best);
        }
        vector<vector<int>> at(n);
        for (size_t r = 0; r < P.rels.size(); r++) {
            int d = -1; for (int x : P.rels[r].second) d = max(d, pos[abs(x)]);
            if (d < 0) d = 0;
            at[d].push_back((int)r);
        }
        printf("%d %d %d %d", P.idx, P.tw, P.V, n);
        for (auto& G : groups) {
            const int N = G.N;
            vector<int> img(n + 1, 0);
            long long homs = 0, epis = 0, nodes = 0; bool aborted = false;
            map<int, long long> mask;
            auto evalw = [&](const vector<int>& w) {
                int e = 0;
                for (int x : w) { int a = img[abs(x)]; e = G.mul[(size_t)e * N + (x > 0 ? a : G.inv[a])]; }
                return e;
            };
            function<void(int, long long)> dfs = [&](int k, long long wt) {
                if (aborted) return;
                if (++nodes > maxnodes) { aborted = true; return; }
                if (k == n) {
                    homs += wt;
                    vector<int> gs; for (int g = 1; g <= n; g++) gs.push_back(img[g]);
                    if (G.generates(gs)) {
                        epis += wt;
                        int m = 0;
                        for (int j = 0; j < ntw; j++) if (evalw(P.rels[tidx[j]].second) == 0) m |= 1 << j;
                        mask[m] += wt;
                    }
                    return;
                }
                int g = order[k];
                auto tryv = [&](int v, long long w2) {
                    img[g] = v;
                    for (int r : at[k]) {
                        int e = evalw(P.rels[r].second);
                        if (P.rels[r].first == 'T') { if (G.mul[(size_t)e * N + e] != 0) return; }
                        else if (e != 0) return;
                    }
                    dfs(k + 1, w2);
                };
                if (k == 0) { for (size_t c = 0; c < G.cls_rep.size() && !aborted; c++) tryv(G.cls_rep[c], wt * G.cls_size[c]); }
                else for (int v = 0; v < N && !aborted; v++) tryv(v, wt);
            };
            if (n == 0) { homs = 1; epis = (N == 1); }
            else dfs(0, 1);
            if (aborted) { printf("  %s ABORTED nodes=%lld", G.name.c_str(), nodes); continue; }
            printf("  %s homs=%lld epis/Aut=%lld masks=", G.name.c_str(), homs, epis / G.aut);
            bool first = true;
            for (auto& [m, c] : mask) {
                printf("%s%d:%lld%s", first ? "" : ",", m, c / G.aut, c % G.aut ? "(NONINTEGRAL)" : "");
                first = false;
            }
            if (first) printf("-");
            if (profile) {
                // prof: for each k, the least number of epimorphisms (up to Aut) killing some k-set of cone classes
                printf(" prof=");
                for (int k = 0; k <= ntw; k++) {
                    long long mn = LLONG_MAX;
                    for (int S = 0; S < (1 << ntw); S++) {
                        if (__builtin_popcount(S) != k) continue;
                        long long s = 0;
                        for (auto& [m, c] : mask) if ((m & S) == S) s += c;
                        mn = min(mn, s / G.aut);
                    }
                    printf("%s%d:%lld", k ? "," : "", k, mn);
                }
                printf(" zero2=");
                bool any = false;
                if (ntw >= 2) for (int S = 0; S < (1 << ntw); S++) {
                    if (__builtin_popcount(S) != ntw - 2) continue;
                    long long s = 0;
                    for (auto& [m, c] : mask) if ((m & S) == S) s += c;
                    if (s == 0) { printf("%s%d", any ? "," : "", S); any = true; }
                }
                if (!any) printf("-");
            }
        }
        printf(" |%s\n", P.tail.c_str());
        fflush(stdout);
    }
    return 0;
}
