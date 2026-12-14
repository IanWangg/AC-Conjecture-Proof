// Round 35 `stable`: copy of Round 33's engine (round33_stable_mm.cpp, unchanged moves and canonical form) with one
// addition: `--dumptw T --dumpfile OUT` streams every class with at most T twisted cells to OUT as it is found
// (line: "tw V code"), so low-twist classes of large or time-limited components can be analysed without dumping
// all codes.  Original header follows.
// Round 33 `stable`: C++ port of Round 32's Matveev/King move engine (round32_stable_moves.py) on special
// polyhedra in Round 25's slot encoding, with breadth-first searches over isomorphism classes.
//
// Moves: T (2->3), N (1->2, twisted bigon), L (King's L~, 1->3) and the inverses Tinv, Ninv, Linv.  The move
// tables (round33_stable_mm_tables.h) are generated from Round 25's configurations by
// round33_stable_export.py with the same sheet-name rules as round25_kingtv_core.replace and
// round32_stable_moves.match_config; forward N and L use Round 32's coset representatives of slot orders.
// The canonical form is Round 32's canon() (vertex invariants from faces, BFS code minimised over start
// vertices with the least invariant and all 24 labellings), so codes agree with the Python ones; this is
// tested by round33_stable_mmcheck.py.
//
//   mm neigh  FILE NAME                      canonical codes of all neighbours, by move kind
//   mm canon  FILE NAME                      canonical code
//   mm search FILE NAME CAP MOVES [opts]     BFS of the component of NAME among polyhedra with <= CAP vertices
//        opts: --target V (stop at first polyhedron with <= V vertices)  --maxstates N  --timelimit S
//              --path OUT (write the path start -> best polyhedron, slot encoding)  --dump OUT (all codes)
//        --tw0 1 (stop at the first polyhedron without twisted cells: a special spine of B^3 if contractible)
//        --maxtw T (discard polyhedra with more than T twisted cells: a pruned, non-exhaustive search)
//   mm anneal FILE NAME CAP MOVES [--temp T --lam L --steps N --seed S --timelimit S --out OUT]
//        Metropolis walk on E = tw + L*max(0, V - V0) below CAP; records (tw, V) improvements; stops at tw = 0
//   mm descend FILE NAME MAXSLACK MOVES [opts]  iterated: BFS at slack 1..MAXSLACK until a polyhedron of smaller
//        complexity (--order Vtw: (V, #twisted) lexicographic [default]; twV: (#twisted, V)) is found; restart
//        opts: --timelimit S (per BFS)  --maxstates N  --path OUT (concatenated path)  --b3 FILE (stop names)
//              --abscap V (never exceed V vertices)  --tw0 1
//
// Build: g++ -O2 -march=native -std=c++17 -o mm round33_stable_mm.cpp
#include <bits/stdc++.h>
using namespace std;

struct ExtRow { int i, X, j, Pl; int lm[4]; };
struct IntRow { int i, X, j, Y; int p[4]; };
struct ReplPlan { int a, b, next; ExtRow ext[8]; int nint; IntRow in[8]; };
struct MatchRow { int i, X, j, Y; int lm[4]; };
struct MatchPlan { int n, nrows; MatchRow rows[8]; };
#include "round33_stable_mm_tables.h"

static int PERMS4[24][4];
static void init_perms() {
    int a[4] = {0, 1, 2, 3}, k = 0;
    do { for (int i = 0; i < 4; i++) PERMS4[k][i] = a[i]; k++; } while (next_permutation(a, a + 4));
}

struct Poly {
    int V = 0;
    vector<int> partner;            // 4V half-edges
    vector<array<int8_t, 4>> perm;  // perm[h][t] (t != h%4) = slot at partner vertex; perm[h][h%4] = -1
};

static bool validate(const Poly& P) {
    int n = 4 * P.V;
    for (int h = 0; h < n; h++) {
        int h2 = P.partner[h];
        if (h2 < 0 || h2 >= n || h2 == h || P.partner[h2] != h) return false;
        int s = h & 3, s2 = h2 & 3;
        if (P.perm[h][s] != -1) return false;
        int seen = 0;
        for (int t = 0; t < 4; t++) {
            if (t == s) continue;
            int y = P.perm[h][t];
            if (y < 0 || y > 3 || y == s2 || (seen >> y & 1)) return false;
            seen |= 1 << y;
            if (P.perm[h2][y] != t) return false;
        }
    }
    vector<char> vis(P.V, 0);
    vector<int> st = {0};
    vis[0] = 1;
    int cnt = 1;
    while (!st.empty()) {
        int v = st.back(); st.pop_back();
        for (int s = 0; s < 4; s++) {
            int w = P.partner[4 * v + s] >> 2;
            if (!vis[w]) { vis[w] = 1; cnt++; st.push_back(w); }
        }
    }
    return cnt == P.V;
}

// ------------------------------------------------------------------------------------------------
// generic replacement (round25_kingtv_core.replace)
static bool replace_conf(const Poly& P, const ReplPlan& pl, const int* embv, const int (*emblab)[4], Poly& Q) {
    int V = P.V;
    vector<int> rem(V, -1), vid(V, -1);
    for (int i = 0; i < pl.a; i++) {
        if (rem[embv[i]] != -1) return false;
        rem[embv[i]] = i;
    }
    int nk = 0;
    for (int v = 0; v < V; v++) if (rem[v] < 0) vid[v] = nk++;
    int V2 = nk + pl.b;
    Q.V = V2;
    Q.partner.assign(4 * V2, -1);
    Q.perm.assign(4 * V2, array<int8_t, 4>{-1, -1, -1, -1});
    int extmap[4][4], letterof[4][4];
    for (int i = 0; i < 4; i++) for (int X = 0; X < 4; X++) extmap[i][X] = -1;
    for (int r = 0; r < pl.next; r++) extmap[pl.ext[r].i][pl.ext[r].X] = r;
    for (int i = 0; i < pl.a; i++) for (int X = 0; X < 4; X++) letterof[i][emblab[i][X]] = X;
    auto translate = [&](int h, int& nh, int* mp) -> bool {
        int v = h >> 2, s = h & 3;
        if (rem[v] < 0) { nh = 4 * vid[v] + s; for (int t = 0; t < 4; t++) mp[t] = t; return true; }
        int i = rem[v], X = letterof[i][s], r = extmap[i][X];
        if (r < 0) return false;
        const ExtRow& e = pl.ext[r];
        nh = 4 * (nk + e.j) + e.Pl;
        for (int t = 0; t < 4; t++) mp[t] = (t == s) ? -1 : e.lm[letterof[i][t]];
        return true;
    };
    for (int h = 0; h < 4 * V; h++) {
        int h2 = P.partner[h];
        if (h2 < h) continue;
        int t1, t2, m1[4], m2[4];
        bool a1 = translate(h, t1, m1), a2 = translate(h2, t2, m2);
        if (!a1 || !a2) { if (a1 != a2) return false; continue; }
        if (Q.partner[t1] != -1 || Q.partner[t2] != -1) return false;
        Q.partner[t1] = t2; Q.partner[t2] = t1;
        for (int x = 0; x < 4; x++) {
            if (x == (h & 3)) continue;
            int y = P.perm[h][x];
            Q.perm[t1][m1[x]] = (int8_t)m2[y];
            Q.perm[t2][m2[y]] = (int8_t)m1[x];
        }
    }
    for (int r = 0; r < pl.nint; r++) {
        const IntRow& e = pl.in[r];
        int t1 = 4 * (nk + e.i) + e.X, t2 = 4 * (nk + e.j) + e.Y;
        if (Q.partner[t1] != -1 || Q.partner[t2] != -1) return false;
        Q.partner[t1] = t2; Q.partner[t2] = t1;
        for (int R = 0; R < 4; R++) {
            if (R == e.X) continue;
            Q.perm[t1][R] = (int8_t)e.p[R];
            Q.perm[t2][e.p[R]] = (int8_t)R;
        }
    }
    return validate(Q);
}

// pattern matching (round32_stable_moves.match_config)
struct Emb { int v[4]; int lab[4][4]; };
static void match_conf(const Poly& P, const MatchPlan& mp, vector<Emb>& out) {
    out.clear();
    for (int v0 = 0; v0 < P.V; v0++) {
        for (int pi = 0; pi < 24; pi++) {
            Emb e;
            bool set[4] = {false, false, false, false};
            e.v[0] = v0;
            for (int X = 0; X < 4; X++) e.lab[0][X] = PERMS4[pi][X];
            set[0] = true;
            int stk[8], sp = 0;
            stk[sp++] = 0;
            bool bad = false;
            while (sp && !bad) {
                int nm = stk[--sp];
                int v = e.v[nm];
                for (int r = 0; r < mp.nrows && !bad; r++) {
                    const MatchRow& row = mp.rows[r];
                    if (row.i != nm) continue;
                    int h = 4 * v + e.lab[nm][row.X], h2 = P.partner[h];
                    int v2 = h2 >> 2, s2 = h2 & 3;
                    int lab2[4];
                    lab2[row.Y] = s2;
                    for (int R = 0; R < 4; R++) if (R != row.X) lab2[row.lm[R]] = P.perm[h][e.lab[nm][R]];
                    if (set[row.j]) {
                        if (e.v[row.j] != v2) { bad = true; break; }
                        for (int X = 0; X < 4; X++) if (e.lab[row.j][X] != lab2[X]) { bad = true; break; }
                    } else {
                        set[row.j] = true;
                        e.v[row.j] = v2;
                        for (int X = 0; X < 4; X++) e.lab[row.j][X] = lab2[X];
                        stk[sp++] = row.j;
                    }
                }
            }
            if (bad) continue;
            bool all = true;
            for (int i = 0; i < mp.n; i++) all &= set[i];
            if (!all) continue;
            bool distinct = true;
            for (int i = 0; i < mp.n; i++) for (int j = i + 1; j < mp.n; j++) if (e.v[i] == e.v[j]) distinct = false;
            if (!distinct) continue;
            out.push_back(e);
        }
    }
}

enum Kind { K_T = 0, K_N = 1, K_L = 2, K_TINV = 3, K_NINV = 4, K_LINV = 5 };
static const char* KNAME[6] = {"T", "N", "L", "Tinv", "Ninv", "Linv"};
static const int KGROW[6] = {1, 1, 2, -1, -1, -2};

template <class F>
static void for_moves(const Poly& P, int kind, F&& cb) {
    Poly Q;
    if (kind == K_T) {
        for (int h = 0; h < 4 * P.V; h++) {
            int h2 = P.partner[h];
            if (h2 < h) continue;
            int u = h >> 2, w = h2 >> 2;
            if (u == w) continue;
            int others[3], k = 0;
            for (int s = 0; s < 4; s++) if (s != (h & 3)) others[k++] = s;
            int embv[2] = {u, w};
            int lab[2][4];
            for (int i = 0; i < 3; i++) { lab[0][i] = others[i]; lab[1][i] = P.perm[h][others[i]]; }
            lab[0][3] = h & 3; lab[1][3] = h2 & 3;
            if (replace_conf(P, PLAN_T, embv, lab, Q)) cb(Q, h);
        }
    } else if (kind == K_N || kind == K_L) {
        const ReplPlan& pl = kind == K_N ? PLAN_N : PLAN_L;
        int nr = kind == K_N ? NREPS_N : NREPS_L;
        for (int v = 0; v < P.V; v++)
            for (int r = 0; r < nr; r++) {
                int lab[1][4];
                for (int X = 0; X < 4; X++) lab[0][X] = kind == K_N ? REPS_N[r][X] : REPS_L[r][X];
                int embv[1] = {v};
                if (replace_conf(P, pl, embv, lab, Q)) cb(Q, 8 * v + r);
            }
    } else {
        const MatchPlan& mp = kind == K_TINV ? MATCH_T : kind == K_NINV ? MATCH_N : MATCH_L;
        const ReplPlan& pl = kind == K_TINV ? PLAN_TINV : kind == K_NINV ? PLAN_NINV : PLAN_LINV;
        vector<Emb> embs;
        match_conf(P, mp, embs);
        int idx = 0;
        for (auto& e : embs) {
            if (replace_conf(P, pl, e.v, e.lab, Q)) cb(Q, idx);
            idx++;
        }
    }
}

// ------------------------------------------------------------------------------------------------
// faces, twistedness, canonical form (round32_stable_moves.canon)
static void faces_info(const Poly& P, vector<int>& vinv_flat /* V x 12 sorted pairs */, int* nfaces = nullptr,
                       int* ntw = nullptr) {
    int V = P.V;
    // corner id = (v*4 + a)*4 + b
    vector<char> used(16 * V, 0);
    vector<vector<pair<int, int>>> inv(V);
    int nf = 0, nt = 0;
    vector<int> cyc;
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b) continue;
                if (used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                cyc.clear();
                int cv = v, ci = a, co = b;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    cyc.push_back((cv * 4 + ci) * 4 + co);
                    int h = 4 * cv + co, h2 = P.partner[h];
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                // twistedness
                int lab = -1;
                for (int s = 0; s < 4; s++) if (s != a && s != b) { lab = s; break; }
                int lab0 = lab;
                for (int c : cyc) {
                    int cv2 = c >> 4, co2 = c & 3;
                    lab = P.perm[4 * cv2 + co2][lab];
                }
                int tw = lab != lab0;
                nf++; nt += tw;
                int L = (int)cyc.size();
                for (int c : cyc) inv[c >> 4].push_back({L, tw});
            }
    vinv_flat.assign(12 * V, 0);
    for (int v = 0; v < V; v++) {
        sort(inv[v].begin(), inv[v].end());
        for (int k = 0; k < 6; k++) { vinv_flat[12 * v + 2 * k] = inv[v][k].first; vinv_flat[12 * v + 2 * k + 1] = inv[v][k].second; }
    }
    if (nfaces) *nfaces = nf;
    if (ntw) *ntw = nt;
}

static string canon(const Poly& P, int* ntw_out = nullptr) {
    int V = P.V;
    vector<int> vin;
    int ntw = 0;
    faces_info(P, vin, nullptr, &ntw);
    if (ntw_out) *ntw_out = ntw;
    // minimal invariant
    int vmin = 0;
    for (int v = 1; v < V; v++)
        if (lexicographical_compare(vin.begin() + 12 * v, vin.begin() + 12 * v + 12, vin.begin() + 12 * vmin,
                                    vin.begin() + 12 * vmin + 12)) vmin = v;
    vector<int> starts;
    for (int v = 0; v < V; v++) if (equal(vin.begin() + 12 * v, vin.begin() + 12 * v + 12, vin.begin() + 12 * vmin)) starts.push_back(v);
    int L = 20 * V;
    vector<int> best(L, INT_MAX), code(L);
    bool have = false;
    vector<array<int, 4>> lab(V);
    vector<int> idx(V), order(V);
    for (int v0 : starts) {
        for (int pi = 0; pi < 24; pi++) {
            fill(idx.begin(), idx.end(), -1);
            for (int s = 0; s < 4; s++) lab[v0][s] = PERMS4[pi][s];
            idx[v0] = 0; order[0] = v0;
            int no = 1, pos = 0;
            int cmp = have ? 0 : -1;  // -1: already smaller than best (or no best), 0: equal so far
            bool abort = false;
            for (int i = 0; i < no; i++) {
                int v = order[i];
                int invl[4];
                for (int s = 0; s < 4; s++) invl[lab[v][s]] = s;
                int start = pos;
                for (int l = 0; l < 4; l++) {
                    int s = invl[l], h = 4 * v + s, h2 = P.partner[h];
                    int v2 = h2 >> 2, s2 = h2 & 3;
                    if (idx[v2] < 0) {
                        array<int, 4> l2;
                        l2[s2] = l;
                        for (int x = 0; x < 4; x++) if (x != s) l2[P.perm[h][x]] = lab[v][x];
                        lab[v2] = l2;
                        idx[v2] = no; order[no++] = v2;
                    }
                    code[pos++] = idx[v2];
                    code[pos++] = lab[v2][s2];
                    for (int l3 = 0; l3 < 4; l3++) {
                        if (l3 == l) continue;
                        code[pos++] = lab[v2][P.perm[h][invl[l3]]];
                    }
                }
                if (cmp == 0) {
                    for (int k = start; k < pos; k++) {
                        if (code[k] < best[k]) { cmp = -1; break; }
                        if (code[k] > best[k]) { abort = true; break; }
                    }
                    if (abort) break;
                }
            }
            if (abort) continue;
            if (cmp == -1 || !have) { best = code; have = true; }
        }
    }
    string out;
    out.reserve(1 + 12 + L);
    out.push_back((char)V);
    for (int k = 0; k < 12; k++) out.push_back((char)vin[12 * vmin + k]);
    for (int k = 0; k < L; k++) out.push_back((char)best[k]);
    return out;
}

static Poly decode(const string& c) {
    Poly P;
    int V = (unsigned char)c[0];
    P.V = V;
    P.partner.assign(4 * V, -1);
    P.perm.assign(4 * V, array<int8_t, 4>{-1, -1, -1, -1});
    int base = 13;
    for (int i = 0; i < V; i++)
        for (int l = 0; l < 4; l++) {
            int b = base + (4 * i + l) * 5;
            int v2 = (unsigned char)c[b], l2 = (unsigned char)c[b + 1];
            P.partner[4 * i + l] = 4 * v2 + l2;
            int k = 2;
            for (int l3 = 0; l3 < 4; l3++) {
                if (l3 == l) continue;
                P.perm[4 * i + l][l3] = (int8_t)(unsigned char)c[b + k++];
            }
        }
    return P;
}

static string code_str(const string& c) {
    string s;
    for (size_t k = 0; k < c.size(); k++) { if (k) s += ' '; s += to_string((unsigned char)c[k]); }
    return s;
}

// ------------------------------------------------------------------------------------------------
static map<string, Poly> read_polys(const string& fn) {
    map<string, Poly> out;
    ifstream f(fn);
    string name;
    int V;
    while (f >> name >> V) {
        Poly P;
        P.V = V;
        P.partner.resize(4 * V);
        P.perm.resize(4 * V);
        for (int h = 0; h < 4 * V; h++) {
            int a, b[4];
            f >> a >> b[0] >> b[1] >> b[2] >> b[3];
            P.partner[h] = a;
            for (int t = 0; t < 4; t++) P.perm[h][t] = (int8_t)b[t];
        }
        if (!validate(P)) { fprintf(stderr, "invalid polyhedron %s\n", name.c_str()); exit(1); }
        out[name] = P;
    }
    return out;
}

static void write_poly(FILE* f, const string& name, const Poly& P) {
    fprintf(f, "%s %d\n", name.c_str(), P.V);
    for (int h = 0; h < 4 * P.V; h++)
        fprintf(f, "%d %d %d %d %d\n", P.partner[h], P.perm[h][0], P.perm[h][1], P.perm[h][2], P.perm[h][3]);
}

static vector<int> parse_kinds(const string& s) {
    vector<int> ks;
    stringstream ss(s);
    string t;
    while (getline(ss, t, ',')) {
        int k = -1;
        for (int i = 0; i < 6; i++) if (t == KNAME[i]) k = i;
        if (k < 0) { fprintf(stderr, "bad move %s\n", t.c_str()); exit(1); }
        ks.push_back(k);
    }
    return ks;
}

struct SearchResult {
    string status;
    long states = 0, expanded = 0;
    int minV = 0;
    map<int, long> byV;
    map<pair<int, int>, long> byVtw;
    int minTw = 1 << 30;
    vector<string> path;  // codes from start to best
    vector<int> pathkinds;
    double secs = 0;
};

static bool STOP_TW0 = false;
static int MAXTW = 1 << 30;   // --maxtw: polyhedra with more twisted cells are discarded (pruned, heuristic search)
static int DUMPTW = -1;        // --dumptw: stream classes with tw <= DUMPTW to DUMPF
static FILE* DUMPF = nullptr;
// optional improvement predicate (descend): stop at the first polyhedron with better(V, tw)
static function<bool(int, int)> BETTER;
static SearchResult bfs(const Poly& P0, int cap, const vector<int>& kinds, int target, long maxstates,
                        double timelimit, const set<string>* stopset, bool verbose, const string& dump) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    SearchResult R;
    unordered_map<string, int> index;
    index.reserve(1 << 20);
    vector<const string*> codes;
    vector<int> parent;
    vector<int8_t> pkind;
    int tw0;
    string c0 = canon(P0, &tw0);
    R.byVtw[{P0.V, tw0}]++;
    R.minTw = tw0;
    if (DUMPF && tw0 <= DUMPTW) fprintf(DUMPF, "%d %d %s\n", tw0, P0.V, code_str(c0).c_str());
    auto it0 = index.emplace(c0, 0).first;
    codes.push_back(&it0->first);
    parent.push_back(-1);
    pkind.push_back(-1);
    int best = 0, minV = P0.V;
    R.status = "exhausted";
    size_t head = 0;
    bool done = false;
    if (stopset && stopset->count(c0)) { R.status = "stopset"; done = true; }
    while (!done && head < codes.size()) {
        if ((long)codes.size() > maxstates) { R.status = "maxstates"; break; }
        if ((R.expanded & 255) == 0 && elapsed() > timelimit) { R.status = "timelimit"; break; }
        int cur = (int)head++;
        Poly P = decode(*codes[cur]);
        R.expanded++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                if (done) return;
                int twq;
                string cq = canon(Q, &twq);
                if (twq > MAXTW) return;
                auto ins = index.emplace(std::move(cq), (int)codes.size());
                if (!ins.second) return;
                R.byVtw[{Q.V, twq}]++;
                if (DUMPF && twq <= DUMPTW) fprintf(DUMPF, "%d %d %s\n", twq, Q.V, code_str(ins.first->first).c_str());
                if (twq < R.minTw) {
                    R.minTw = twq;
                    if (verbose) fprintf(stderr, "   new minimum twisted count %d (V=%d) after %zu states\n", twq, Q.V, codes.size());
                }
                codes.push_back(&ins.first->first);
                parent.push_back(cur);
                pkind.push_back((int8_t)k);
                int id = (int)codes.size() - 1;
                if (Q.V < minV) {
                    minV = Q.V; best = id;
                    if (verbose) fprintf(stderr, "   new minimum V=%d after %zu states (%.0fs)\n", Q.V, codes.size(), elapsed());
                    if (target > 0 && Q.V <= target) { R.status = "target"; done = true; }
                }
                if (stopset && stopset->count(*codes[id])) { R.status = "stopset"; best = id; done = true; }
                if (STOP_TW0 && twq == 0 && !done) { R.status = "untwisted"; best = id; done = true; }
                if (BETTER && !done && BETTER(Q.V, twq)) { R.status = "better"; best = id; done = true; }
            });
            if (done) break;
        }
        if (verbose && (R.expanded % 200000) == 0)
            fprintf(stderr, "   expanded %ld states %zu minV %d (%.0fs)\n", R.expanded, codes.size(), minV, elapsed());
    }
    R.states = (long)codes.size();
    R.minV = minV;
    for (auto* c : codes) R.byV[(unsigned char)(*c)[0]]++;
    vector<int> chain;
    for (int x = best; x != -1; x = parent[x]) chain.push_back(x);
    reverse(chain.begin(), chain.end());
    for (int x : chain) { R.path.push_back(*codes[x]); R.pathkinds.push_back(pkind[x]); }
    if (!dump.empty()) {
        FILE* f = fopen(dump.c_str(), "w");
        for (auto* c : codes) fprintf(f, "%s\n", code_str(*c).c_str());
        fclose(f);
    }
    R.secs = elapsed();
    return R;
}

static void print_result(const SearchResult& R) {
    printf("status=%s states=%ld expanded=%ld minV=%d secs=%.1f byV={", R.status.c_str(), R.states, R.expanded, R.minV, R.secs);
    bool first = true;
    for (auto& kv : R.byV) { printf("%s%d: %ld", first ? "" : ", ", kv.first, kv.second); first = false; }
    printf("} minTw=%d\n  (V,tw)={", R.minTw);
    first = true;
    for (auto& kv : R.byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n");
    fflush(stdout);
}


// ------------------------------------------------------------------------------------------------
// randomised walk (Metropolis on E = tw + lam * max(0, V - V0)), heuristic; writes every new record
// (lexicographic (tw, V)) polyhedron to OUT; stops at tw = 0.
static void anneal(const Poly& P0, int cap, const vector<int>& kinds, double temp, double lam, long steps,
                   unsigned seed, double timelimit, const string& out) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U01(0, 1);
    Poly P = P0;
    int tw;
    canon(P, &tw);
    vector<int> vin;
    int V0 = P0.V;
    auto energy = [&](int V, int t) { return t + lam * max(0, V - V0); };
    double E = energy(P.V, tw);
    int bestTw = tw, bestV = P.V;
    long acc = 0;
    map<int, long> visitsTw;
    FILE* f = fopen(out.c_str(), "w");
    write_poly(f, "start_tw" + to_string(tw), P);
    fflush(f);
    vector<Poly> cand;
    for (long it = 0; it < steps; it++) {
        if ((it & 1023) == 0 && elapsed() > timelimit) break;
        int k = kinds[rng() % kinds.size()];
        if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
        cand.clear();
        for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
        if (cand.empty()) continue;
        const Poly& Q = cand[rng() % cand.size()];
        int twq;
        faces_info(Q, vin, nullptr, &twq);
        double Eq = energy(Q.V, twq);
        if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
            P = Q; E = Eq; tw = twq; acc++;
            visitsTw[tw]++;
            if (tw < bestTw || (tw == bestTw && P.V < bestV)) {
                bestTw = tw; bestV = P.V;
                fprintf(stderr, "   step %ld: record tw=%d V=%d (%.0fs)\n", it, tw, P.V, elapsed());
                write_poly(f, "rec_step" + to_string(it) + "_tw" + to_string(tw) + "_V" + to_string(P.V), P);
                fflush(f);
                if (tw == 0) break;
            }
        }
    }
    fclose(f);
    printf("anneal: best tw=%d V=%d accepted=%ld secs=%.0f visits by tw={", bestTw, bestV, acc, elapsed());
    for (auto& kv : visitsTw) printf("%d: %ld, ", kv.first, kv.second);
    printf("}\n");
}

int main(int argc, char** argv) {
    init_perms();
    if (argc < 4) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1], file = argv[2], name = argv[3];
    auto polys = read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    Poly P0 = polys[name];
    map<string, string> opt;
    vector<string> pos;
    for (int i = 4; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) { opt[a] = argv[++i]; } else pos.push_back(a);
    }
    if (mode == "canon") { printf("%s\n", code_str(canon(P0)).c_str()); return 0; }
    if (mode == "neigh") {
        for (int k = 0; k < 6; k++) {
            set<string> cs;
            long n = 0;
            for_moves(P0, k, [&](const Poly& Q, int) { cs.insert(canon(Q)); n++; });
            printf("%s %ld %zu\n", KNAME[k], n, cs.size());
            for (auto& c : cs) printf("%s\n", code_str(c).c_str());
        }
        return 0;
    }
    long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 400000000L;
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    STOP_TW0 = opt.count("--tw0") && opt["--tw0"] == "1";
    if (opt.count("--maxtw")) MAXTW = atoi(opt["--maxtw"].c_str());
    if (opt.count("--dumptw")) { DUMPTW = atoi(opt["--dumptw"].c_str()); DUMPF = fopen(opt["--dumpfile"].c_str(), "w"); }
    set<string> stopset;
    if (opt.count("--b3")) {
        auto b3 = read_polys(opt["--b3"]);
        for (auto& kv : b3) stopset.insert(canon(kv.second));
    }
    if (mode == "search") {
        int cap = atoi(pos.at(0).c_str());
        auto kinds = parse_kinds(pos.at(1));
        int target = opt.count("--target") ? atoi(opt["--target"].c_str()) : 0;
        printf("%s: V=%d cap=%d moves=%s target=%d\n", name.c_str(), P0.V, cap, pos.at(1).c_str(), target);
        fflush(stdout);
        auto R = bfs(P0, cap, kinds, target, maxstates, tl, stopset.empty() ? nullptr : &stopset, true,
                     opt.count("--dump") ? opt["--dump"] : "");
        print_result(R);
        if (DUMPF) fclose(DUMPF);
        if (opt.count("--path")) {
            FILE* f = fopen(opt["--path"].c_str(), "w");
            for (size_t i = 0; i < R.path.size(); i++)
                write_poly(f, "step" + to_string(i) + "_" + (R.pathkinds[i] < 0 ? string("start") : string(KNAME[R.pathkinds[i]])), decode(R.path[i]));
            fclose(f);
        }
        return 0;
    }
    if (mode == "anneal") {
        int cap = atoi(pos.at(0).c_str());
        auto kinds = parse_kinds(pos.at(1));
        double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 0.7;
        double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.5;
        long steps = opt.count("--steps") ? atol(opt["--steps"].c_str()) : 100000000L;
        unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 33;
        printf("%s: V=%d anneal cap=%d temp=%.2f lam=%.2f seed=%u\n", name.c_str(), P0.V, cap, temp, lam, seed);
        fflush(stdout);
        anneal(P0, cap, kinds, temp, lam, steps, seed, tl, opt.count("--out") ? opt["--out"] : "anneal_out.txt");
        return 0;
    }
    if (mode == "descend") {
        int maxslack = atoi(pos.at(0).c_str());
        auto kinds = parse_kinds(pos.at(1));
        string order = opt.count("--order") ? opt["--order"] : "Vtw";
        int abscap = opt.count("--abscap") ? atoi(opt["--abscap"].c_str()) : 1000;
        Poly P = P0;
        vector<string> allpath = {canon(P0)};
        vector<int> allkinds = {-1};
        printf("%s: V=%d descend maxslack=%d moves=%s\n", name.c_str(), P0.V, maxslack, pos.at(1).c_str());
        fflush(stdout);
        while (true) {
            if (!stopset.empty() && stopset.count(canon(P))) { printf("reached a stop polyhedron (B^3 spine)\n"); break; }
            bool improved = false;
            int twP;
            canon(P, &twP);
            if (twP == 0) { printf("current polyhedron has no twisted cell (V=%d)\n", P.V); break; }
            int VP = P.V;
            if (order == "twV") BETTER = [VP, twP](int v, int t) { return t < twP || (t == twP && v < VP); };
            else BETTER = [VP, twP](int v, int t) { return v < VP || (v == VP && t < twP); };
            for (int sl = 1; sl <= maxslack; sl++) {
                if (P.V + sl > abscap) break;
                auto R = bfs(P, P.V + sl, kinds, 0, maxstates, tl, stopset.empty() ? nullptr : &stopset, false, "");
                printf("  from V=%d tw=%d slack %d: ", P.V, twP, sl);
                print_result(R);
                if (R.status == "better" || R.status == "stopset" || R.status == "untwisted") {
                    for (size_t i = 1; i < R.path.size(); i++) { allpath.push_back(R.path[i]); allkinds.push_back(R.pathkinds[i]); }
                    printf("    moves:");
                    for (size_t i = 1; i < R.pathkinds.size(); i++) printf(" %s", KNAME[R.pathkinds[i]]);
                    printf("\n");
                    P = decode(R.path.back());
                    improved = true;
                    break;
                }
            }
            if (opt.count("--path")) {
                FILE* f = fopen(opt["--path"].c_str(), "w");
                for (size_t i = 0; i < allpath.size(); i++)
                    write_poly(f, "step" + to_string(i) + "_" + (allkinds[i] < 0 ? string("start") : string(KNAME[allkinds[i]])), decode(allpath[i]));
                fclose(f);
            }
            if (!improved) break;
        }
        int twF;
        canon(P, &twF);
        printf("final V=%d tw=%d after %zu moves\n", P.V, twF, allpath.size() - 1);
        return 0;
    }
    fprintf(stderr, "unknown mode\n");
    return 1;
}
