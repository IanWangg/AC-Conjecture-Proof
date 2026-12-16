// Round 52 `stable` (research/round-52-stable.md, section 2): qfix51 (experiments/round51_stable_qfix.cpp, Round 51
// section 2.1, unchanged otherwise) with randomised restarts, for FINDING witnesses of membership in Q_{S5} / Q_{A5}
// on classes with many twisted cells, where the deterministic depth-first search has a heavy tail.
//
// Changes against qfix51: (1) at every search node the labels of a free edge are tried in a per-edge random order
// (a random permutation of the group elements per edge, drawn afresh at every restart); (2) per action the search
// is restarted with budgets B, 2B, 4B, ... nodes (--restart B, default 100000) until a witness is found or the total
// budget --maxnodes is spent; (3) --actions lists the actions to try, in order (default: all of the group(s) given,
// 5, 6, 10 points).  A found witness is a complete consistent assignment exactly as in qfix51 (rho a homomorphism
// onto G with rho(H_Sigma) fixing the point 0) and is written as the same BCERT line, to be checked by Round 48's
// line checker.  Restarts make the search incomplete: R = 0 (exhaustive non-existence) is only reported when one
// restart finished without hitting its budget; otherwise R = -1 (undecided).
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o qfix52 experiments/round52_stable_qfix.cpp
// Usage: qfix52 LTFILE [--maxnodes N] [--restart B] [--cert FILE] [--groups A5,S5] [--actions S5on6,S5on5,...]
//               [--seed S] [--all 1 [--maxall M]]
//   --all 1: one exhaustive run per action that records EVERY witness (complete consistent assignment onto G with
//            rho(H_Sigma) fixing the point 0), all written as BCERT lines; ':all=K' is appended to the action field.
#include <bits/stdc++.h>
namespace w49 {
#include "round49_stable_walk.cpp"
}
using namespace std;
using w49::r36::Poly;
using w49::r36::OFace;

struct PGroup {
    string name;
    int m = 0, N = 0;
    vector<vector<int>> el;
    vector<int> mul, inv;  // mul[a*N+b]: a first, then b  (x -> el[b][el[a][x]])
    vector<char> sq1;
    void build(const string& nm, int mm, const vector<vector<int>>& gens) {
        name = nm; m = mm;
        map<vector<int>, int> idx;
        vector<int> id(m);
        iota(id.begin(), id.end(), 0);
        el = {id}; idx[id] = 0;
        for (size_t i = 0; i < el.size(); i++)
            for (auto& g : gens) {
                vector<int> p(m);
                for (int x = 0; x < m; x++) p[x] = g[el[i][x]];
                if (!idx.count(p)) { idx[p] = el.size(); el.push_back(p); }
            }
        N = el.size();
        mul.assign(N * N, 0); inv.assign(N, 0); sq1.assign(N, 0);
        vector<int> p(m);
        for (int a = 0; a < N; a++)
            for (int b = 0; b < N; b++) {
                for (int x = 0; x < m; x++) p[x] = el[b][el[a][x]];
                mul[a * N + b] = idx[p];
            }
        for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) if (mul[a * N + b] == 0) inv[a] = b;
        for (int a = 0; a < N; a++) sq1[a] = mul[a * N + a] == 0;
    }
};

// A_5 / S_5 on 5 points; on 6 points (PGL(2,5) acting on P^1(F_5) = {0..4, inf=5}); on 10 two-subsets
static vector<vector<int>> gens_on6(bool full) {
    // PSL(2,5) = <x -> x+1, x -> -1/x>; PGL(2,5) adds x -> 2x
    auto f = [](function<int(int)> g) { vector<int> p(6); for (int x = 0; x < 6; x++) p[x] = g(x); return p; };
    auto inv5 = [](int x) { for (int y = 1; y < 5; y++) if (x * y % 5 == 1) return y; return -1; };
    vector<vector<int>> g;
    g.push_back(f([](int x) { return x == 5 ? 5 : (x + 1) % 5; }));
    g.push_back(f([&](int x) { if (x == 5) return 0; if (x == 0) return 5; return (5 - inv5(x)) % 5; }));
    if (full) g.push_back(f([](int x) { return x == 5 ? 5 : (2 * x) % 5; }));
    return g;
}
static vector<vector<int>> gens_on10(const vector<vector<int>>& g5) {
    vector<pair<int, int>> pairs;
    for (int a = 0; a < 5; a++) for (int b = a + 1; b < 5; b++) pairs.push_back({a, b});
    vector<vector<int>> out;
    for (auto& g : g5) {
        vector<int> p(10);
        for (int i = 0; i < 10; i++) {
            int a = g[pairs[i].first], b = g[pairs[i].second];
            if (a > b) swap(a, b);
            for (int j = 0; j < 10; j++) if (pairs[j] == make_pair(a, b)) p[i] = j;
        }
        out.push_back(p);
    }
    return out;
}

static long long MAXNODES = 2000000000LL;
static vector<vector<int>> VORD;  // per edge: the order in which labels are tried
static bool ALLMODE = false;     // --all 1: enumerate every witness (one exhaustive run, no restarts)
static long long MAXALL = 100000; // --maxall: stop the enumeration after this many witnesses
static vector<vector<int>> allcerts;
static mt19937_64 RNG(52);

struct Search {
    const PGroup* G;
    const Poly* P;
    vector<OFace> F;
    int E = 0, V = 0;
    vector<int> order, lab, forced, eoh;
    vector<vector<int>> check_at;
    vector<vector<array<int, 3>>> sarcs;  // per edge: (sigma node a, sigma node b, dir) ; b = rho(e)^dir (a)
    vector<int> lam, trail;
    long long nodes = 0;
    bool found = false, aborted = false;
    vector<int> cert;
    int hol(const OFace& f) const {
        int h = 0, N = G->N;
        for (auto& [e, s] : f.bd) h = G->mul[h * N + (s > 0 ? lab[e] : G->inv[lab[e]])];
        return h;
    }
    bool ok_face(int fi) const { int h = hol(F[fi]); return F[fi].tw ? G->sq1[h] : h == 0; }
    // propagate lambda from the arcs of the edges in `start` (labels known); returns false on conflict
    bool propagate(int e0) {
        // worklist of sigma nodes whose lambda became known
        vector<int> work;
        auto apply = [&](int a, int b, int dir, int g) -> bool {
            // b = g^dir (a)
            int la = lam[a], lb = lam[b];
            const vector<int>& p = G->el[g];
            if (la >= 0) {
                int t = dir > 0 ? p[la] : -1;
                if (dir < 0) { for (int x = 0; x < G->m; x++) if (p[x] == la) { t = x; break; } }
                if (lb >= 0) return lb == t;
                lam[b] = t; trail.push_back(b); work.push_back(b);
                return true;
            }
            if (lb >= 0) {
                int t = dir > 0 ? -1 : p[lb];
                if (dir > 0) { for (int x = 0; x < G->m; x++) if (p[x] == lb) { t = x; break; } }
                lam[a] = t; trail.push_back(a); work.push_back(a);
            }
            return true;
        };
        for (auto& ar : sarcs[e0]) if (!apply(ar[0], ar[1], ar[2], lab[e0])) return false;
        while (!work.empty()) {
            int x = work.back(); work.pop_back();
            for (auto& [e, ar] : nodearcs[x]) {
                if (lab[e] < 0) continue;
                if (!apply(ar[0], ar[1], ar[2], lab[e])) return false;
            }
        }
        return true;
    }
    vector<vector<pair<int, array<int, 3>>>> nodearcs;
    void undo(size_t t) { while (trail.size() > t) { lam[trail.back()] = -1; trail.pop_back(); } }
    bool onto() const {
        vector<char> in(G->N, 0);
        vector<int> st = {0};
        in[0] = 1;
        int cnt = 1;
        vector<int> gens;
        for (int e = 0; e < E; e++) if (lab[e] > 0) gens.push_back(lab[e]);
        while (!st.empty()) {
            int a = st.back(); st.pop_back();
            for (int g : gens) { int b = G->mul[a * G->N + g]; if (!in[b]) { in[b] = 1; cnt++; st.push_back(b); } }
        }
        return cnt == G->N;
    }
    void rec(size_t i) {
        if (found || aborted) return;
        if (++nodes > MAXNODES) { aborted = true; return; }
        if (i == order.size()) {
            if (onto()) { if (ALLMODE) { allcerts.push_back(lab); if ((long long)allcerts.size() >= MAXALL) aborted = true; } else { found = true; cert = lab; } }
            return;
        }
        int e = order[i], N = G->N;
        auto try_label = [&](int x) {
            lab[e] = x;
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) {
                size_t t = trail.size();
                if (propagate(e)) rec(i + 1);
                undo(t);
            }
            lab[e] = -1;
        };
        if (forced[i] >= 0) {
            const OFace& f = F[forced[i]];
            int A = 0, B = 0, s = 0;
            bool after = false;
            for (auto& [e2, s2] : f.bd) {
                if (e2 == e) { s = s2; after = true; continue; }
                int y = s2 > 0 ? lab[e2] : G->inv[lab[e2]];
                if (!after) A = G->mul[A * N + y]; else B = G->mul[B * N + y];
            }
            int xs = G->mul[G->inv[A] * N + G->inv[B]];
            try_label(s > 0 ? xs : G->inv[xs]);
            return;
        }
        for (int xi = 0; xi < N && !found && !aborted; xi++) try_label(VORD[e][xi]);
    }
};

// returns 1 found, 0 none, -1 aborted
static int qsearch(const Poly& P, const PGroup& G, string* certline, const string& cs, long long* nodes_out) {
    int V = P.V;
    Search C;
    C.G = &G; C.P = &P; C.V = V;
    C.F = w49::r36::oface_list(P, C.E);
    int E = C.E;
    VORD.assign(E, vector<int>(G.N));
    for (int e = 0; e < E; e++) { iota(VORD[e].begin(), VORD[e].end(), 0); shuffle(VORD[e].begin(), VORD[e].end(), RNG); }
    C.eoh.assign(4 * V, -1);
    { int k = 0; for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) { C.eoh[h] = k; C.eoh[P.partner[h]] = k; k++; } }
    vector<char> tree(E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[C.eoh[h]] = 1; q.push_back(u); }
        }
    }
    C.lab.assign(E, -1);
    vector<int> freee;
    for (int e = 0; e < E; e++) { if (tree[e]) C.lab[e] = 0; else freee.push_back(e); }
    // Sigma arcs
    C.sarcs.assign(E, {});
    C.nodearcs.assign(4 * V, {});
    for (int h = 0; h < 4 * V; h++) {
        int h2 = P.partner[h];
        if (h2 < h) continue;
        int v = h >> 2, j = h & 3, w = h2 >> 2, e = C.eoh[h];
        for (int i = 0; i < 4; i++) {
            if (i == j) continue;
            int i2 = P.perm[h][i];
            array<int, 3> ar = {4 * v + i, 4 * w + i2, 1};
            C.sarcs[e].push_back(ar);
            C.nodearcs[4 * v + i].push_back({e, ar});
            C.nodearcs[4 * w + i2].push_back({e, ar});
        }
    }
    // edge order as walk49's bdry_degn
    vector<char> placed(E, 0);
    for (int e = 0; e < E; e++) placed[e] = tree[e];
    while (C.order.size() < freee.size()) {
        vector<long> score(E, LONG_MIN);
        for (int e : freee) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < C.F.size(); i++) {
            map<int, int> un;
            for (auto& [e, s] : C.F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                if (un.size() == 1) { score[kv.first] += 100; if (!C.F[i].tw && kv.second == 1) score[kv.first] += 100000; }
                score[kv.first] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : freee) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    vector<int> pos(E, -1);
    for (size_t i = 0; i < C.order.size(); i++) pos[C.order[i]] = i;
    C.check_at.assign(C.order.size(), {});
    C.forced.assign(C.order.size(), -1);
    for (size_t fi = 0; fi < C.F.size(); fi++) {
        int last = -1;
        for (auto& [e, s] : C.F[fi].bd) last = max(last, pos[e]);
        if (last < 0) { if (!C.ok_face(fi)) return 0; continue; }
        C.check_at[last].push_back(fi);
        if (!C.F[fi].tw && C.forced[last] < 0) {
            int occ = 0;
            for (auto& [e, s] : C.F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced[last] = fi;
        }
    }
    // initial lambda: (0,0) -> 0, propagated over the tree edges
    C.lam.assign(4 * V, -1);
    C.lam[0] = 0;
    for (int e = 0; e < E; e++) if (tree[e]) {
        // propagate along tree arcs until stable (they are identity)
    }
    {
        bool changed = true;
        while (changed) {
            changed = false;
            for (int e = 0; e < E; e++) {
                if (!tree[e]) continue;
                for (auto& ar : C.sarcs[e]) {
                    int a = ar[0], b = ar[1];
                    if (C.lam[a] >= 0 && C.lam[b] < 0) { C.lam[b] = C.lam[a]; changed = true; }
                    else if (C.lam[b] >= 0 && C.lam[a] < 0) { C.lam[a] = C.lam[b]; changed = true; }
                    else if (C.lam[a] >= 0 && C.lam[b] >= 0 && C.lam[a] != C.lam[b]) return 0;  // impossible (constant)
                }
            }
        }
    }
    allcerts.clear();
    C.rec(0);
    *nodes_out = C.nodes;
    if (ALLMODE) {
        if (certline) {
            certline->clear();
            for (auto& lb : allcerts) {
                string r;
                for (int e = 0; e < E; e++) {
                    if (e) r += ";";
                    const vector<int>& g = G.el[lb[e]];
                    for (int x = 0; x < G.m; x++) { if (x) r += "."; r += to_string(g[x]); }
                }
                *certline += "BCERT qfix_" + G.name + " n=" + to_string(G.m) + " rho=" + r + " code=" + cs + "\n";
            }
        }
        if (C.aborted) return -1;
        return allcerts.empty() ? 0 : 1;
    }
    if (C.found) {
        if (certline) {
            string r;
            for (int e = 0; e < E; e++) {
                if (e) r += ";";
                const vector<int>& g = G.el[C.cert[e]];
                for (int x = 0; x < G.m; x++) { if (x) r += "."; r += to_string(g[x]); }
            }
            *certline = "BCERT qfix_" + G.name + " n=" + to_string(G.m) + " rho=" + r + " code=" + cs;
        }
        return 1;
    }
    return C.aborted ? -1 : 0;
}

int main(int argc, char** argv) {
    w49::r36::init_perms();
    if (argc < 2) { fprintf(stderr, "usage: qfix52 LTFILE [--maxnodes N] [--restart B] [--cert FILE] [--groups A5,S5] [--actions LIST] [--seed S]\n"); return 1; }
    map<string, string> opt;
    for (int i = 2; i + 1 < argc; i += 2) opt[argv[i]] = argv[i + 1];
    long long TOTALNODES = opt.count("--maxnodes") ? atoll(opt["--maxnodes"].c_str()) : 2000000000LL;
    long long RESTART = opt.count("--restart") ? atoll(opt["--restart"].c_str()) : 100000LL;
    if (opt.count("--seed")) RNG.seed(atoll(opt["--seed"].c_str()));
    if (opt.count("--all")) ALLMODE = opt["--all"] == "1";
    if (opt.count("--maxall")) MAXALL = atoll(opt["--maxall"].c_str());
    if (ALLMODE) RESTART = TOTALNODES;  // one exhaustive run
    set<string> actset;
    vector<string> actorder;
    if (opt.count("--actions")) { stringstream as(opt["--actions"]); string a; while (getline(as, a, ',')) { actset.insert(a); actorder.push_back(a); } }
    string groups = opt.count("--groups") ? opt["--groups"] : "A5,S5";
    bool stopfirst = !opt.count("--stopfirst") || opt["--stopfirst"] == "1";
    FILE* cf = opt.count("--cert") ? fopen(opt["--cert"].c_str(), "w") : nullptr;
    // actions
    vector<int> c5 = {1, 2, 3, 4, 0}, t3 = {1, 2, 0, 3, 4}, tr = {1, 0, 2, 3, 4};
    vector<pair<string, PGroup>> acts;   // name, group;  family tag in name: A5_* or S5_*
    if (groups.find("A5") != string::npos) {
        PGroup a5, a6, a10;
        a5.build("A5on5", 5, {c5, t3});
        a6.build("A5on6", 6, gens_on6(false));
        a10.build("A5on10", 10, gens_on10({c5, t3}));
        acts.push_back({"A5on5", a5}); acts.push_back({"A5on6", a6}); acts.push_back({"A5on10", a10});
    }
    if (groups.find("S5") != string::npos) {
        PGroup s5, s6, s10;
        s5.build("S5on5", 5, {c5, tr});
        s6.build("S5on6", 6, gens_on6(true));
        s10.build("S5on10", 10, gens_on10({c5, tr}));
        acts.push_back({"S5on5", s5}); acts.push_back({"S5on6", s6}); acts.push_back({"S5on10", s10});
    }
    if (!actorder.empty()) {
        vector<pair<string, PGroup>> re;
        for (auto& a : actorder) for (auto& x : acts) if (x.first == a) re.push_back(x);
        acts = re;
    }
    for (auto& [nm, G] : acts)
        fprintf(stderr, "action %s: degree %d, order %d\n", nm.c_str(), G.m, G.N);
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
        Poly P = w49::r36::decode(code);
        printf("%d %d", c[0], c[1]);
        int qa = 0, qs = 0;
        bool ua = false, us = false;
        auto t0 = chrono::steady_clock::now();
        for (auto& [nm, G] : acts) {
            bool isA = nm[0] == 'A';
            if (stopfirst && ((isA && qa) || (!isA && qs))) { printf(" %s:.", nm.c_str()); continue; }
            if (!actset.empty() && !actset.count(nm)) continue;
            string cl;
            long long nodes = 0, total = 0;
            int r = -1, nres = 0;
            for (long long b = RESTART; total < TOTALNODES; b *= 2) {
                MAXNODES = min(b, TOTALNODES - total);
                long long nd = 0;
                r = qsearch(P, G, &cl, cs, &nd);
                total += nd; nres++;
                if (r != -1) break;
            }
            nodes = total;
            printf(" %s:%d:%lld:%d", nm.c_str(), r, nodes, nres);
            if (ALLMODE) { printf(":all=%zu", allcerts.size()); if (cf) fputs(cl.c_str(), cf); if (!allcerts.empty()) { if (isA) qa = 1; else qs = 1; } continue; }
            if (r == 1) { if (isA) qa = 1; else qs = 1; if (cf) fprintf(cf, "%s\n", cl.c_str()); }
            if (r == -1) { if (isA) ua = true; else us = true; }
        }
        double secs = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        bool hasA = groups.find("A5") != string::npos, hasS = groups.find("S5") != string::npos;
        if (hasA) printf("  QA5=%s", qa ? "1" : ua ? "?" : "0");
        if (hasS) printf(" QS5=%s", qs ? "1" : us ? "?" : "0");
        printf("  (%.1fs)\n", secs);
        fflush(stdout);
        if (cf) fflush(cf);
    }
    if (cf) fclose(cf);
    return 0;
}
