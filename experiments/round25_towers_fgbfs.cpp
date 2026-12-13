// Round 25 (towers track): exact AC distances in a finite 2-generated group Q = <a,b>.
//
// The group is given by a faithful representation of the two generators a = phi(x), b = phi(y):
//   magnus p c            : image of F in the units of F_p<X,Y>/(degree > c), x -> 1+X, y -> 1+Y
//                            (research-e's P_c^{(p)}; for p = 2 the explicit 2-group chain)
//   mat N proj a11 a12 a21 a22 b11 b12 b21 b22
//                          : 2x2 matrices over Z/N (proj = 1: modulo +-I)
//   perm FILE              : two permutations (one per line, images of 1..d, 1-based) e.g. from GAP
// The program enumerates Q (closure under right multiplication by a, b), builds the full
// multiplication table, and runs two exact breadth-first searches over ALL pairs of Q x Q starting
// from the target (a,b):
//   d  : research-e's 15 instructions: invert u0 / u1; swap; u0 <- u0 u1^{+-1}; u1 <- u1 u0^{+-1};
//        u_i <- g^-1 u_i g for g in {a, a^-1, b, b^-1}.  (Every instruction has an inverse instruction,
//        so the graph is undirected and the BFS from (a,b) gives the distance TO (a,b).)
//   d* : the same Nielsen instructions, and u_i <- g^-1 u_i g for ARBITRARY g in Q (one move).
// Then it evaluates every pair of words given on stdin ("name w0 w1" per line; letters xXyY) and
// prints name, d, d*.  Also printed: |Q|, size of the component of (a,b) (all pairs whose exponent
// image is unimodular lie in it when Q is a p-group etc.; we just report the count), the maximal
// distance (eccentricity of (a,b)) in both metrics, and the distance histograms.
// Optional (environment LENSTAT=L [LENSTAT_MIN=m]): rotation/inversion-minimized distances over all
// classes of unimodular pairs of cyclic words of total length L (see the end of main).
// Usage: round25_towers_fgbfs <group spec>  < presentations.txt
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;

// ---------------- representations ----------------
struct Rep {
    virtual ~Rep() {}
    virtual int dim() const = 0;                       // length of element vector
    virtual vector<int> one() const = 0;
    virtual vector<int> mul(const vector<int>& a, const vector<int>& b) const = 0;
    virtual vector<int> normalize(const vector<int>& a) const { return a; }
};
// truncated Magnus algebra: monomials of degree 1..c in X,Y indexed by (deg, bits)
struct Magnus : Rep {
    int p, c, D;
    vector<int> off;  // offset of degree k block
    Magnus(int p_, int c_) : p(p_), c(c_) {
        off.assign(c + 2, 0);
        D = 0;
        for (int k = 1; k <= c; k++) { off[k] = D; D += (1 << k); }
    }
    int dim() const override { return D + 1; }  // coefficient 0 = constant term
    vector<int> one() const override { vector<int> v(D + 1, 0); v[0] = 1; return v; }
    // element = constant + sum coef * monomial; monomial of degree k with bits m (bit t = letter t: 0 X, 1 Y)
    vector<int> mul(const vector<int>& A, const vector<int>& B) const override {
        vector<int> R(D + 1, 0);
        // constant parts
        auto coef = [&](const vector<int>& V, int k, int m) -> int { return k == 0 ? V[0] : V[1 + off[k] + m]; };
        for (int ka = 0; ka <= c; ka++) {
            int na = ka == 0 ? 1 : (1 << ka);
            for (int ma = 0; ma < na; ma++) {
                int ca = coef(A, ka, ma);
                if (!ca) continue;
                for (int kb = 0; ka + kb <= c; kb++) {
                    int nb = kb == 0 ? 1 : (1 << kb);
                    for (int mb = 0; mb < nb; mb++) {
                        int cb = coef(B, kb, mb);
                        if (!cb) continue;
                        int k = ka + kb, m = ma | (mb << ka);
                        int idx = k == 0 ? 0 : 1 + off[k] + m;
                        R[idx] = (R[idx] + ca * cb) % p;
                    }
                }
            }
        }
        return R;
    }
    vector<int> gen(int which) const {  // 1+X or 1+Y
        vector<int> v = one();
        v[1 + off[1] + which] = 1;
        return v;
    }
};
struct Mat : Rep {
    int N; bool proj;
    Mat(int N_, bool proj_) : N(N_), proj(proj_) {}
    int dim() const override { return 4; }
    vector<int> one() const override { return {1, 0, 0, 1}; }
    vector<int> mul(const vector<int>& A, const vector<int>& B) const override {
        long long a = ((long long)A[0] * B[0] + (long long)A[1] * B[2]) % N;
        long long b = ((long long)A[0] * B[1] + (long long)A[1] * B[3]) % N;
        long long c = ((long long)A[2] * B[0] + (long long)A[3] * B[2]) % N;
        long long d = ((long long)A[2] * B[1] + (long long)A[3] * B[3]) % N;
        return normalize({(int)a, (int)b, (int)c, (int)d});
    }
    vector<int> normalize(const vector<int>& A) const override {
        if (!proj) return A;
        vector<int> B(4);
        for (int i = 0; i < 4; i++) B[i] = (N - A[i]) % N;
        return min(A, B);
    }
};
struct Perm : Rep {
    int d;
    Perm(int d_) : d(d_) {}
    int dim() const override { return d; }
    vector<int> one() const override { vector<int> v(d); iota(v.begin(), v.end(), 0); return v; }
    vector<int> mul(const vector<int>& A, const vector<int>& B) const override {  // first A then B
        vector<int> R(d);
        for (int i = 0; i < d; i++) R[i] = B[A[i]];
        return R;
    }
};

struct VHash { size_t operator()(const vector<int>& v) const { u64 h = 1469598103934665603ULL; for (int x : v) { h ^= (u64)(x + 1); h *= 1099511628211ULL; } return h; } };

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "usage: magnus p c | mat N proj a11 a12 a21 a22 b11 b12 b21 b22 | perm FILE\n"); return 1; }
    string kind = argv[1];
    unique_ptr<Rep> rep;
    vector<int> ga, gb;
    string desc;
    if (kind == "magnus") {
        int p = atoi(argv[2]), c = atoi(argv[3]);
        auto* m = new Magnus(p, c); rep.reset(m);
        ga = m->gen(0); gb = m->gen(1);
        desc = "P_" + to_string(c) + "^(" + to_string(p) + ")";
    } else if (kind == "mat") {
        int N = atoi(argv[2]); bool proj = atoi(argv[3]);
        rep.reset(new Mat(N, proj));
        ga = {atoi(argv[4]), atoi(argv[5]), atoi(argv[6]), atoi(argv[7])};
        gb = {atoi(argv[8]), atoi(argv[9]), atoi(argv[10]), atoi(argv[11])};
        for (auto& v : ga) v = ((v % N) + N) % N;
        for (auto& v : gb) v = ((v % N) + N) % N;
        ga = rep->normalize(ga); gb = rep->normalize(gb);
        desc = string(proj ? "PSL" : "SL") + "-image mod " + to_string(N);
    } else if (kind == "perm") {
        // file: images of 1..d under a, then under b (2d integers; any whitespace, GAP line-continuation
        // backslashes are ignored)
        ifstream in(argv[2]);
        stringstream buf; buf << in.rdbuf();
        string all = buf.str();
        {   // GAP breaks long lines with a backslash-newline, possibly inside a number: delete those pairs
            string t2; for (size_t i = 0; i < all.size(); i++) { if (all[i] == '\\' && i + 1 < all.size() && all[i + 1] == '\n') { i++; continue; } t2.push_back(all[i]); }
            all = t2;
        }
        vector<int> v; stringstream ss(all); int t; while (ss >> t) v.push_back(t - 1);
        if (v.size() % 2) { fprintf(stderr, "odd number of entries\n"); return 1; }
        ga.assign(v.begin(), v.begin() + v.size() / 2); gb.assign(v.begin() + v.size() / 2, v.end());
        rep.reset(new Perm(ga.size()));
        desc = string("perm group from ") + argv[2];
    } else { fprintf(stderr, "unknown kind\n"); return 1; }

    // enumerate group (BFS tree: element j = element par[j] * generator gj[j])
    vector<vector<int>> el;
    vector<int> par, gj;
    unordered_map<vector<int>, int, VHash> idx;
    auto add = [&](const vector<int>& v, int pa, int g) -> int {
        auto it = idx.find(v);
        if (it != idx.end()) return it->second;
        int id = el.size(); el.push_back(v); idx[v] = id; par.push_back(pa); gj.push_back(g); return id;
    };
    add(rep->normalize(rep->one()), -1, -1);
    vector<int> rm0, rm1;
    for (size_t h = 0; h < el.size(); h++) {
        vector<int> e0 = el[h];
        rm0.push_back(add(rep->mul(e0, ga), h, 0));
        rm1.push_back(add(rep->mul(e0, gb), h, 1));
        if (el.size() > 70000) { fprintf(stderr, "group too large\n"); return 1; }
    }
    int G = el.size();
    fprintf(stderr, "%s: |Q| = %d\n", desc.c_str(), G);
    // multiplication table: mt[i][j] = el_i * el_j = (el_i * el_par(j)) * g_j
    vector<uint32_t> mt((size_t)G * G);
    for (int i = 0; i < G; i++) {
        mt[(size_t)i * G + 0] = i;
        for (int j = 1; j < G; j++) {
            int q = mt[(size_t)i * G + par[j]];
            mt[(size_t)i * G + j] = gj[j] == 0 ? rm0[q] : rm1[q];
        }
    }
    fprintf(stderr, "table built\n");
    int e = 0;  // identity index
    vector<int> inv(G);
    for (int i = 0; i < G; i++) for (int j = 0; j < G; j++) if (mt[(size_t)i * G + j] == (uint32_t)e) { inv[i] = j; break; }
    int A = idx[ga], B = idx[gb];
    int gens[4] = {A, inv[A], B, inv[B]};
    // conj tables: cj[k][u] = g^-1 u g
    vector<vector<int>> cj(4, vector<int>(G));
    for (int k = 0; k < 4; k++) for (int u = 0; u < G; u++) cj[k][u] = mt[(size_t)mt[(size_t)inv[gens[k]] * G + u] * G + gens[k]];
    // conjugacy classes (orbits under conjugation by a, b)
    vector<int> cls(G, -1); int ncls = 0; vector<vector<int>> members;
    for (int u = 0; u < G; u++) if (cls[u] < 0) {
        vector<int> st = {u}; cls[u] = ncls; members.push_back({u});
        while (!st.empty()) { int v = st.back(); st.pop_back(); for (int k = 0; k < 4; k++) { int w = cj[k][v]; if (cls[w] < 0) { cls[w] = ncls; members.back().push_back(w); st.push_back(w); } } }
        ncls++;
    }
    fprintf(stderr, "classes: %d\n", ncls);
    size_t NS = (size_t)G * G;
    auto sid = [&](int u, int v) { return (size_t)u * G + v; };
    // ---- letter metric BFS ----
    vector<uint8_t> d1(NS, 255);
    d1[sid(A, B)] = 0;
    vector<long long> hist1;
    {
        int dd = 0; long long cnt = 1; hist1.push_back(1);
        while (cnt) {
            cnt = 0;
            for (size_t s = 0; s < NS; s++) if (d1[s] == dd) {
                int u = s / G, v = s % G;
                int nb[15][2] = {{inv[u], v}, {u, inv[v]}, {v, u}, {(int)mt[sid(u, v)], v}, {(int)mt[sid(u, inv[v])], v}, {u, (int)mt[sid(v, u)]}, {u, (int)mt[sid(v, inv[u])]},
                                 {cj[0][u], v}, {cj[1][u], v}, {cj[2][u], v}, {cj[3][u], v}, {u, cj[0][v]}, {u, cj[1][v]}, {u, cj[2][v]}, {u, cj[3][v]}};
                for (auto& t : nb) { size_t q = sid(t[0], t[1]); if (d1[q] == 255) { d1[q] = dd + 1; cnt++; } }
            }
            dd++;
            if (cnt) hist1.push_back(cnt);
            if (dd > 250) break;
        }
    }
    // ---- arbitrary conjugator BFS ----
    vector<uint8_t> d2(NS, 255);
    d2[sid(A, B)] = 0;
    vector<long long> hist2;
    {
        int dd = 0; long long cnt = 1; hist2.push_back(1);
        vector<uint8_t> mk0((size_t)ncls * G), mk1((size_t)G * ncls);
        while (cnt) {
            cnt = 0;
            fill(mk0.begin(), mk0.end(), 0); fill(mk1.begin(), mk1.end(), 0);
            for (size_t s = 0; s < NS; s++) if (d2[s] == dd) {
                int u = s / G, v = s % G;
                int nb[7][2] = {{inv[u], v}, {u, inv[v]}, {v, u}, {(int)mt[sid(u, v)], v}, {(int)mt[sid(u, inv[v])], v}, {u, (int)mt[sid(v, u)]}, {u, (int)mt[sid(v, inv[u])]}};
                for (auto& t : nb) { size_t q = sid(t[0], t[1]); if (d2[q] == 255) { d2[q] = dd + 1; cnt++; } }
                mk0[(size_t)cls[u] * G + v] = 1;
                mk1[(size_t)u * ncls + cls[v]] = 1;
            }
            for (int K = 0; K < ncls; K++) for (int v = 0; v < G; v++) if (mk0[(size_t)K * G + v])
                for (int c : members[K]) { size_t q = sid(c, v); if (d2[q] == 255) { d2[q] = dd + 1; cnt++; } }
            for (int u = 0; u < G; u++) for (int K = 0; K < ncls; K++) if (mk1[(size_t)u * ncls + K])
                for (int c : members[K]) { size_t q = sid(u, c); if (d2[q] == 255) { d2[q] = dd + 1; cnt++; } }
            dd++;
            if (cnt) hist2.push_back(cnt);
            if (dd > 250) break;
        }
    }
    long long comp1 = 0, comp2 = 0;
    for (auto h : hist1) comp1 += h;
    for (auto h : hist2) comp2 += h;
    printf("GROUP %s order %d classes %d component %lld (d*: %lld) ecc_d %zu ecc_dstar %zu\n", desc.c_str(), G, ncls, comp1, comp2, hist1.size() - 1, hist2.size() - 1);
    printf("HIST_d");
    for (auto h : hist1) printf(" %lld", h);
    printf("\nHIST_dstar");
    for (auto h : hist2) printf(" %lld", h);
    printf("\n");
    // evaluate presentations
    auto img = [&](const string& w) {
        int cur = e;
        for (char ch : w) {
            int g = ch == 'x' ? gens[0] : ch == 'X' ? gens[1] : ch == 'y' ? gens[2] : gens[3];
            cur = mt[sid(cur, g)];
        }
        return cur;
    };
    string name, w0, w1;
    vector<array<string, 3>> given;
    while (cin >> name >> w0 >> w1) {
        int u = img(w0), v = img(w1);
        int a = d1[sid(u, v)], b = d2[sid(u, v)];
        printf("PRES %s %s %s d %s dstar %s\n", name.c_str(), w0.c_str(), w1.c_str(), a == 255 ? "inf" : to_string(a).c_str(), b == 255 ? "inf" : to_string(b).c_str());
        given.push_back({name, w0, w1});
    }
    // ---- optional length statistics (environment LENSTAT=L, LENSTAT_MIN=m, default 1) ----
    // For a pair of cyclic words (A,B), dmin = min of d over all rotations and inversions of each
    // coordinate and both orders (similarly d*min).  Histogram of (dmin, d*min) over ALL classes
    // {A,B} of pairs of cyclically reduced words with |A|+|B| = L, |A|,|B| >= m, and abelianization
    // of determinant +-1; then dmin, d*min of each given presentation.
    if (getenv("LENSTAT")) {
        int L = atoi(getenv("LENSTAT")), mn = getenv("LENSTAT_MIN") ? atoi(getenv("LENSTAT_MIN")) : 1;
        auto invc = [](int c) { return c ^ 1; };  // letters 0 x, 1 X, 2 y, 3 Y
        const char LT[4] = {'x', 'X', 'y', 'Y'};
        auto canon = [&](const vector<int>& w) {
            vector<int> best = w, r(w.size()), wi(w.size());
            int n = w.size();
            for (int i = 0; i < n; i++) wi[i] = invc(w[n - 1 - i]);
            for (const vector<int>* src : {(const vector<int>*)&w, (const vector<int>*)&wi})
                for (int k = 0; k < n; k++) {
                    for (int i = 0; i < n; i++) r[i] = (*src)[(i + k) % n];
                    if (r < best) best = r;
                }
            return best;
        };
        auto imgs_of = [&](const vector<int>& w) {
            vector<int> out;
            int n = w.size();
            vector<int> wi(n);
            for (int i = 0; i < n; i++) wi[i] = invc(w[n - 1 - i]);
            for (const vector<int>* src : {(const vector<int>*)&w, (const vector<int>*)&wi})
                for (int k = 0; k < n; k++) {
                    int cur = e;
                    for (int i = 0; i < n; i++) cur = mt[sid(cur, gens[(*src)[(i + k) % n]])];
                    out.push_back(cur);
                }
            sort(out.begin(), out.end());
            out.erase(unique(out.begin(), out.end()), out.end());
            return out;
        };
        struct CW { vector<int> img; int ex, ey; };
        vector<vector<CW>> reps(L + 1);
        for (int len = mn; len <= L - mn; len++) {
            // enumerate cyclically reduced words of length len, keep canonical ones
            vector<int> w(len, 0);
            function<void(int)> rec = [&](int pos) {
                if (pos == len) {
                    if (len >= 2 && w[len - 1] == invc(w[0])) return;
                    if (canon(w) != w) return;
                    CW c; c.img = imgs_of(w); c.ex = 0; c.ey = 0;
                    for (int t : w) { if (t == 0) c.ex++; else if (t == 1) c.ex--; else if (t == 2) c.ey++; else c.ey--; }
                    reps[len].push_back(c);
                    return;
                }
                for (int t = 0; t < 4; t++) {
                    if (pos > 0 && t == invc(w[pos - 1])) continue;
                    w[pos] = t; rec(pos + 1);
                }
            };
            rec(0);
        }
        auto pairmin = [&](const vector<int>& ia, const vector<int>& ib, int& m1, int& m2) {
            m1 = 255; m2 = 255;
            for (int ga : ia) for (int gb : ib) {
                size_t q1 = sid(ga, gb), q2 = sid(gb, ga);
                m1 = min(m1, (int)min(d1[q1], d1[q2])); m2 = min(m2, (int)min(d2[q1], d2[q2]));
            }
        };
        vector<long long> h1(256, 0), h2(256, 0);
        long long tot = 0;
        for (int a = mn; 2 * a <= L; a++) {
            int b = L - a;
            for (size_t i = 0; i < reps[a].size(); i++)
                for (size_t j = (a == b ? i : 0); j < reps[b].size(); j++) {
                    const CW &A = reps[a][i], &B = reps[b][j];
                    long long det = (long long)A.ex * B.ey - (long long)A.ey * B.ex;
                    if (det != 1 && det != -1) continue;
                    int m1, m2;
                    pairmin(A.img, B.img, m1, m2);
                    h1[m1]++; h2[m2]++; tot++;
                }
        }
        printf("LENSTAT L %d minlen %d classes %lld\nLENHIST_dmin", L, mn, tot);
        int top1 = 0, top2 = 0;
        for (int k = 0; k < 256; k++) { if (h1[k]) top1 = k; if (h2[k]) top2 = k; }
        for (int k = 0; k <= top1; k++) printf(" %lld", h1[k]);
        printf("\nLENHIST_dstarmin");
        for (int k = 0; k <= top2; k++) printf(" %lld", h2[k]);
        printf("\n");
        for (auto& g : given) {
            vector<int> ia, ib;
            vector<int> wa, wb;
            for (char ch : g[1]) wa.push_back(ch == 'x' ? 0 : ch == 'X' ? 1 : ch == 'y' ? 2 : 3);
            for (char ch : g[2]) wb.push_back(ch == 'x' ? 0 : ch == 'X' ? 1 : ch == 'y' ? 2 : 3);
            ia = imgs_of(wa); ib = imgs_of(wb);
            int m1, m2;
            pairmin(ia, ib, m1, m2);
            printf("PRESMIN %s d %d dstar %d\n", g[0].c_str(), m1, m2);
        }
        (void)LT;
    }
    return 0;
}
