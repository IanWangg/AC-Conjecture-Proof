// Round 35 `stable`: count homomorphisms from the orbifold group
//     Gamma(P) = < edges of S(P) mod tree | boundary of untwisted cells, (boundary of twisted cells)^2 >
// to a finite permutation group G, by backtracking over edge labels (gauge fixed on a spanning tree), and
// count the surjective ones.  Independent of GAP and of the Python tools (own decoder, own face tracing).
//
// Facts used (round-35-stable section 1/2):
//   * if Gamma(P) = (Z/2)^{*k} (k = tw), then |Hom(Gamma, G)| = (1 + i(G))^k, i(G) = number of involutions;
//   * w: Gamma -> Z/2 has kernel pi_1(P~); an epimorphism Gamma -> A5 restricts to an epimorphism
//     ker w -> A5 (A5 has no subgroup of index 2), so for k = 2 it certifies pi_1(P~) is not Z;
//   * sanity: with every cell treated as untwisted (the presentation of P) the count must be 1 for
//     contractible P (pi_1(P) = 1).
//
// Input: lines "tw V code" (round35_stable_mm --dumptw).  Output per class: tw V |Hom(pi1 P,G)| |Hom(Gamma,G)|
// #epi(Gamma->G) expected(1+i)^tw.
//   homcount GROUP FILE [--tw LIST] [--limit N] [--plain 0|1] [--maxnodes N]
//     GROUP in {A5, S5, PSL27, S4, A4, S3, D5, D7}; --plain 0 skips the |Hom(pi1 P, G)| sanity count;
//     a count of -1 means the search hit --maxnodes (rerun with a larger limit).  Per-class lines go to
//     stdout ("tw V plain orb epi expect nondih"), the histogram to stderr.
// Build: g++ -O2 -march=native -std=c++17 -o homcount round35_stable_homcount.cpp
#include <bits/stdc++.h>
using namespace std;

typedef vector<int> Perm;

struct Group {
    int n;                      // order
    vector<vector<int>> mul;    // mul[a][b] = a*b (apply a then b, as words left to right)
    vector<int> inv;
    int id;
    vector<char> invol;         // x^2 = 1 (including identity)
    int ninv;                   // involutions (excluding identity)
};

static Group make_group(const vector<Perm>& gens) {
    int d = gens[0].size();
    vector<Perm> els;
    map<Perm, int> idx;
    Perm e(d);
    iota(e.begin(), e.end(), 0);
    els.push_back(e);
    idx[e] = 0;
    for (size_t i = 0; i < els.size(); i++) {
        for (auto& g : gens) {
            Perm p(d);
            for (int x = 0; x < d; x++) p[x] = g[els[i][x]];  // els[i] then g
            if (!idx.count(p)) { idx[p] = els.size(); els.push_back(p); }
        }
    }
    Group G;
    G.n = els.size();
    G.id = 0;
    G.mul.assign(G.n, vector<int>(G.n));
    G.inv.assign(G.n, 0);
    for (int a = 0; a < G.n; a++)
        for (int b = 0; b < G.n; b++) {
            Perm p(d);
            for (int x = 0; x < d; x++) p[x] = els[b][els[a][x]];  // a then b
            G.mul[a][b] = idx[p];
        }
    for (int a = 0; a < G.n; a++)
        for (int b = 0; b < G.n; b++)
            if (G.mul[a][b] == 0) G.inv[a] = b;
    G.invol.assign(G.n, 0);
    G.ninv = 0;
    for (int a = 0; a < G.n; a++) {
        G.invol[a] = (G.mul[a][a] == 0);
        if (G.invol[a] && a != 0) G.ninv++;
    }
    return G;
}

static Perm P_(initializer_list<int> l) { return Perm(l); }

struct Poly {
    int V;
    vector<int> partner;
    vector<array<int, 4>> perm;
};

static Poly decode(const vector<int>& c) {
    Poly P;
    P.V = c[0];
    P.partner.assign(4 * P.V, -1);
    P.perm.assign(4 * P.V, {-1, -1, -1, -1});
    int base = 13;
    for (int i = 0; i < P.V; i++)
        for (int l = 0; l < 4; l++) {
            int b = base + (4 * i + l) * 5;
            P.partner[4 * i + l] = 4 * c[b] + c[b + 1];
            int k = 2;
            for (int l3 = 0; l3 < 4; l3++) {
                if (l3 == l) continue;
                P.perm[4 * i + l][l3] = c[b + k];
                k++;
            }
        }
    return P;
}

struct Face { vector<pair<int, int>> bd; bool tw; };  // (edge index, +1/-1)

static vector<Face> faces(const Poly& P, vector<int>& edge_of_half, int& E) {
    int V = P.V;
    edge_of_half.assign(4 * V, -1);
    E = 0;
    for (int h = 0; h < 4 * V; h++)
        if (h < P.partner[h]) { edge_of_half[h] = E; edge_of_half[P.partner[h]] = E; E++; }
    set<array<int, 3>> used;
    vector<Face> out;
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b || used.count({v, a, b}) || used.count({v, b, a})) continue;
                vector<array<int, 3>> cyc;
                int cv = v, ci = a, co = b;
                while (true) {
                    used.insert({cv, ci, co});
                    cyc.push_back({cv, ci, co});
                    int h = 4 * cv + co, h2 = P.partner[h];
                    int nv = h2 / 4, ns = h2 % 4, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                int lab0 = 0;
                while (lab0 == a || lab0 == b) lab0++;
                int lab = lab0;
                Face F;
                for (auto& t : cyc) {
                    int h = 4 * t[0] + t[2];
                    lab = P.perm[h][lab];
                    F.bd.push_back({edge_of_half[h], h < P.partner[h] ? +1 : -1});
                }
                F.tw = (lab != lab0);
                out.push_back(F);
            }
    return out;
}

struct Counter {
    const Group* G;
    int E;
    vector<Face> F;
    vector<int> order;            // free edges in assignment order
    vector<vector<int>> check_at; // faces to check after assigning order[i]
    vector<int> forced_face;      // for order[i]: an untwisted face where order[i] is the last free edge, once
    vector<int> lab;              // current labels (-1 unassigned)
    vector<char> twisted_rule;    // per face: 1 = require h^2 = 1, 0 = require h = 1
    long long count = 0, epi = 0, nodes = 0, maxnodes = 50000000LL, nondihedral = 0;
    bool aborted = false;
    bool want_epi = false;
    vector<int> free_edges;

    int hol(const Face& f) const {
        int h = G->id;
        for (auto& [e, s] : f.bd) h = G->mul[h][s > 0 ? lab[e] : G->inv[lab[e]]];
        return h;
    }
    int image_order() const {
        vector<char> in(G->n, 0);
        vector<int> gens;
        for (int e : free_edges) gens.push_back(lab[e]);
        vector<int> st = {G->id};
        in[G->id] = 1;
        for (size_t i = 0; i < st.size(); i++)
            for (int g : gens) {
                int x = G->mul[st[i]][g];
                if (!in[x]) { in[x] = 1; st.push_back(x); }
            }
        return (int)st.size();
    }
    bool generates_all() const {
        vector<char> in(G->n, 0);
        vector<int> gens;
        for (int e : free_edges) gens.push_back(lab[e]);
        vector<int> st = {G->id};
        in[G->id] = 1;
        for (size_t i = 0; i < st.size(); i++)
            for (int g : gens) {
                int x = G->mul[st[i]][g];
                if (!in[x]) { in[x] = 1; st.push_back(x); }
            }
        return (int)st.size() == G->n;
    }
    void rec(size_t i) {
        if (aborted) return;
        if (++nodes > maxnodes) { aborted = true; return; }
        if (i == order.size()) {
            count++;
            if (want_epi) {
                int o = image_order();
                if (o == G->n) epi++;
                // finite images of D_infinity are generated by involutions: orders 1, 2, 4 or dihedral 2m;
                // an image of odd order > 1 or of order 12 (A4) or 60 (A5) is not such an image
                if ((o % 2 == 1 && o > 1) || (G->n == 60 && (o == 12 || o == 60)) ||
                    (G->n == 24 && (o == 12 || o == 24)) || (G->n == 12 && o == 12) ||
                    (G->n == 168 && (o == 12 || o == 21 || o == 24 || o == 168)) ||
                    (G->n == 120 && (o == 12 || o == 20 || o == 24 || o == 60 || o == 120))) nondihedral++;
            }
            return;
        }
        int e = order[i];
        if (forced_face[i] >= 0) {
            // solve hol(face) = 1 for the unique occurrence of e: hol = A * x^s * B -> x^s = A^-1 B^-1
            const Face& f = F[forced_face[i]];
            int A = G->id, B = G->id, s = 0;
            bool after = false;
            for (auto& [e2, s2] : f.bd) {
                if (e2 == e) { s = s2; after = true; continue; }
                int y = s2 > 0 ? lab[e2] : G->inv[lab[e2]];
                if (!after) A = G->mul[A][y]; else B = G->mul[B][y];
            }
            int xs = G->mul[G->inv[A]][G->inv[B]];
            lab[e] = s > 0 ? xs : G->inv[xs];
            bool ok = true;
            for (int fi : check_at[i]) {
                int h = hol(F[fi]);
                if (twisted_rule[fi] ? !G->invol[h] : h != G->id) { ok = false; break; }
            }
            if (ok) rec(i + 1);
            lab[e] = -1;
            return;
        }
        for (int x = 0; x < G->n; x++) {
            lab[e] = x;
            bool ok = true;
            for (int fi : check_at[i]) {
                int h = hol(F[fi]);
                if (twisted_rule[fi] ? !G->invol[h] : h != G->id) { ok = false; break; }
            }
            if (ok) rec(i + 1);
        }
        lab[e] = -1;
    }
};

static long long LAST_NONDIH = 0;
static long long MAXNODES = 50000000LL;
static pair<long long, long long> count_homs(const Group& G, const Poly& P, const vector<Face>& F, int E,
                                             bool orbifold, bool want_epi) {
    int V = P.V;
    // spanning tree (BFS from vertex 0)
    vector<int> par(V, -2);
    vector<char> tree(E, 0);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] / 4;
            if (par[u] == -2) {
                par[u] = v;
                int e = -1;
                // edge index of h
                // recompute: edges numbered by min half-edge order
                tree[0] = tree[0];
                (void)e;
                q.push_back(u);
            }
        }
    }
    // redo with edge indices
    vector<int> eoh(4 * V, -1);
    {
        int k = 0;
        for (int h = 0; h < 4 * V; h++)
            if (h < P.partner[h]) { eoh[h] = k; eoh[P.partner[h]] = k; k++; }
    }
    fill(par.begin(), par.end(), -2);
    fill(tree.begin(), tree.end(), 0);
    par[0] = -1;
    q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] / 4;
            if (par[u] == -2) { par[u] = v; tree[eoh[h]] = 1; q.push_back(u); }
        }
    }
    Counter C;
    C.G = &G;
    C.E = E;
    C.F = F;
    C.lab.assign(E, -1);
    for (int e = 0; e < E; e++)
        if (tree[e]) C.lab[e] = G.id;
        else C.free_edges.push_back(e);
    C.twisted_rule.assign(F.size(), 0);
    for (size_t i = 0; i < F.size(); i++) C.twisted_rule[i] = orbifold && F[i].tw;
    // order (greedy, one edge at a time): prefer an edge that is the last unplaced edge, occurring once, of an
    // untwisted face (its label is then forced), then edges completing many faces, then edges in faces with
    // few unplaced edges
    vector<char> placed(E, 0);
    for (int e = 0; e < E; e++) if (tree[e]) placed[e] = 1;
    while (C.order.size() < C.free_edges.size()) {
        vector<long> score(E, LONG_MIN);
        for (int e : C.free_edges) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < F.size(); i++) {
            map<int, int> un;
            for (auto& [e, s] : F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                int e = kv.first;
                if (un.size() == 1) {
                    score[e] += 100;
                    if (!C.twisted_rule[i] && kv.second == 1) score[e] += 100000;
                }
                score[e] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : C.free_edges) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    // any leftover free edges (not on any face?) -- impossible for special polyhedra
    for (int e : C.free_edges) if (!placed[e]) { C.order.push_back(e); placed[e] = 1; }
    // positions
    vector<int> pos(E, -1);
    for (size_t i = 0; i < C.order.size(); i++) pos[C.order[i]] = i;
    C.check_at.assign(C.order.size(), {});
    C.forced_face.assign(C.order.size(), -1);
    vector<int> trivial_faces;  // faces with no free edge: check once
    for (size_t fi = 0; fi < F.size(); fi++) {
        int last = -1;
        for (auto& [e, s] : F[fi].bd) if (pos[e] > last) last = pos[e];
        if (last < 0) { trivial_faces.push_back(fi); continue; }
        C.check_at[last].push_back(fi);
        if (!C.twisted_rule[fi] && C.forced_face[last] < 0) {
            int occ = 0;
            for (auto& [e, s] : F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced_face[last] = fi;
        }
    }
    for (int fi : trivial_faces) {
        int h = C.hol(F[fi]);
        if (C.twisted_rule[fi] ? !G.invol[h] : h != G.id) return {0, 0};
    }
    C.want_epi = want_epi;
    C.maxnodes = MAXNODES;
    C.rec(0);
    LAST_NONDIH = C.nondihedral;
    if (C.aborted) return {-1, -1};
    return {C.count, C.epi};
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: homcount GROUP FILE [--tw LIST] [--limit N]\n"); return 1; }
    string gname = argv[1], fn = argv[2];
    set<int> tws = {2};
    long limit = 1L << 40;
    bool doplain = true;
    for (int i = 3; i + 1 < argc; i += 2) {
        string a = argv[i];
        if (a == "--tw") {
            tws.clear();
            stringstream ss(argv[i + 1]);
            string t;
            while (getline(ss, t, ',')) tws.insert(atoi(t.c_str()));
        } else if (a == "--limit") limit = atol(argv[i + 1]);
        else if (a == "--plain") doplain = atoi(argv[i + 1]);
        else if (a == "--maxnodes") MAXNODES = atoll(argv[i + 1]);
    }
    vector<Perm> gens;
    if (gname == "A5") gens = {P_({1, 2, 0, 3, 4}), P_({0, 1, 3, 4, 2}), P_({1, 0, 3, 2, 4})};
    else if (gname == "S5") gens = {P_({1, 0, 2, 3, 4}), P_({1, 2, 3, 4, 0})};
    else if (gname == "S4") gens = {P_({1, 0, 2, 3}), P_({1, 2, 3, 0})};
    else if (gname == "A4") gens = {P_({1, 2, 0, 3}), P_({1, 0, 3, 2})};
    else if (gname == "S3") gens = {P_({1, 0, 2}), P_({1, 2, 0})};
    else if (gname == "D5") gens = {P_({1, 2, 3, 4, 0}), P_({0, 4, 3, 2, 1})};
    else if (gname == "D7") gens = {P_({1, 2, 3, 4, 5, 6, 0}), P_({0, 6, 5, 4, 3, 2, 1})};
    else if (gname == "PSL27") gens = {P_({1, 2, 3, 4, 5, 6, 0}), P_({0, 2, 4, 6, 1, 3, 5}), P_({0, 1, 4, 3, 2, 6, 5})};
    else { fprintf(stderr, "unknown group\n"); return 1; }
    Group G = make_group(gens);
    fprintf(stderr, "group %s order %d involutions %d\n", gname.c_str(), G.n, G.ninv);
    ifstream in(fn);
    string line;
    long cnt = 0;
    map<tuple<int, long long, long long, long long>, long> hist;
    while (getline(in, line)) {
        stringstream ss(line);
        vector<int> c;
        int x;
        while (ss >> x) c.push_back(x);
        if (c.size() < 3) continue;
        int tw = c[0];
        if (!tws.count(tw)) continue;
        vector<int> code(c.begin() + 2, c.end());
        Poly P = decode(code);
        vector<int> eoh;
        int E;
        auto F = faces(P, eoh, E);
        int twc = 0;
        for (auto& f : F) twc += f.tw;
        if (twc != tw) { fprintf(stderr, "tw mismatch %d %d\n", twc, tw); return 2; }
        pair<long long, long long> plain = {0, 0};
        if (doplain) plain = count_homs(G, P, F, E, false, false);
        auto orb = count_homs(G, P, F, E, true, true);
        long long nond = LAST_NONDIH;
        long long expect = 1;
        for (int i = 0; i < tw; i++) expect *= (1 + G.ninv);
        printf("%d %d %lld %lld %lld %lld %lld\n", tw, P.V, plain.first, orb.first, orb.second, expect, nond);
        fflush(stdout);
        hist[{tw, plain.first, orb.first, orb.second}]++;
        if (++cnt >= limit) break;
    }
    fprintf(stderr, "classes %ld\n", cnt);
    for (auto& kv : hist)
        fprintf(stderr, "  tw=%d |Hom(pi1 P)|=%lld |Hom(Gamma)|=%lld epi=%lld : %ld\n", get<0>(kv.first),
                get<1>(kv.first), get<2>(kv.first), get<3>(kv.first), kv.second);
    return 0;
}
