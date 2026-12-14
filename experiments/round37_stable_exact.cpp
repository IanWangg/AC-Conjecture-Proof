// Round 37 `stable`: exact non-freeness tests for the orbifold group Gamma(P) and score-guided searches.
//
// Gamma(P) = < non-tree edges | untwisted face words, squared twisted face words >  (round-35-stable Lemma 1.1).
// Cover criterion (round-36-orbifold Theorem 1.3', Corollary 1.4): a contractible P with tw(P) = k >= 1 is a
// stably-trivial witness iff Gamma(P) = (Z/2)^{*k}.  This program replaces the hom-count cascade of
// round36_orbifold_mm.cpp by exact tests that never abort (research/round-37-stable.md, Section 1):
//
//  (L) Lemma 1.1 (Kurosh prediction).  If Gamma = (Z/2)^{*k} and rho: Gamma -> S_n is transitive with point
//      stabiliser H, then H_1(H; Z) = Z^r + (Z/2)^a, where a = sum_i fix(rho(d_i)), r = 1 - n + sum_i c2(rho(d_i)),
//      d_i = boundary word of the i-th twisted cell (an involution of Gamma), fix = number of fixed points,
//      c2 = number of 2-cycles.  Hence dim_{F_p} H_1(H) = r (p odd), r + a (p = 2).  Any deviation, for any
//      transitive rho and any prime p, certifies Gamma != (Z/2)^{*k}.
//  (C) |Hom((Z/2)^{*k}, S_n)| = I_n^k, I_n = #{x in S_n : x^2 = 1} (I_2 = 2, I_3 = 4, I_4 = 10).
//
//  dim_{F_p} H_1(H) = n g - (n - 1) - rank_p(Fox matrix of the relators in the permutation module F_p[H\Gamma]).
//  For index 2 and odd p the faster formula dim H_1(ker phi; F_p) = g - 1 - rank_p(Fox matrix at x -> (-1)^phi(x))
//  is used (Shapiro: F_p[Gamma/ker phi] = F_p + F_p^phi, H_1(Gamma; F_p) = 0); selftest compares the two.
//
//  Score (anneal energy): S(P) = sum_{phi != 0} sum_{p in SCOREP} h_J(p),  h_J(p) = dim H_1(ker phi; F_p) - (|J| - 1)
//  >= 0 (round-36-orbifold Proposition 5.2), S(P) = 0 is necessary for freeness, S(P) > 0 certifies non-freeness.
//
// Stages of `exact` (each complete; a class is CERTIFIED at the first deviation, otherwise FLAGGED):
//   1. index 2: all 2^k - 1 phi, primes PR2 (2, 3, ..., 97 and 2^31 - 1);  (stages 2-5 depend on k, see below)
//   2. index 3 (k <= K3 = 7, option --k3): all of Hom(Gamma, S_3) enumerated (count = 4^k, early stop above it = certificate (C));
//      every transitive rho up to conjugacy: (L) at primes PR34;
//   3. index 4, image V_4 (k <= KV4 = 6, option --kv4): all 2-dimensional subspaces of Hom(Gamma, Z/2) (regular action), (L) at PR34;
//   4. index 4, all transitive actions (images V_4, D_4, S_4): all of Hom(Gamma, S_4) (count = 10^k), if k <= KS4 = 4
//      (option --ks4);
//   5. A_5: all of Hom(Gamma, A_5) (count = 16^k) if k <= KA5, and (L) for its transitive actions of degree 5 if k <= 3.
// Certificates are written as edge images (all edges of P, half-edge numbering h < partner[h]), checkable by
// experiments/round37_stable_certcheck.py from the code alone.
//
// Modes (FILE NAME as in round35_stable_mm):
//   test     LTFILE [--ks4 K] [--cert OUT] [--flag OUT] [--maxtw T] [--only0 1]   exact test on lines "tw V code"
//   score    LTFILE                                                     score and index-2 data per line
//   selftest LTFILE                                                     fast vs full index-2 dims, all primes
//   bfs      FILE NAME CAP MOVES [--maxtw T] [--testtw T] [--timelimit S] [--maxstates N] [--ks4 K] [--flag OUT]
//            exhaustive BFS (pruned only if --maxtw); every class with tw in [1, testtw]: certified if some h_J(p) > 0
//            (p in SCOREP, first deviation), otherwise the exact test (histogram key "score>0" = certified this way)
//   anneal   FILE NAME CAP MOVES [--temp t --lam l --mu m --seed s --timelimit S --twmax T --ks4 K --flag OUT]
//            Metropolis walk on E = S(P) + l*max(0, V - V0) + m*tw (tw <= twmax), exact test on score-0 classes
//   descent  FILE NAME CAP MOVES [--maxstates N --timelimit S --twmax T]  best-first search on (S(P), V)
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o exact37 experiments/round37_stable_exact.cpp
#define main round35_mm_main
#include "round35_stable_mm.cpp"
#undef main

typedef long long ll;
static ll powmod(ll a, ll e, ll p) { ll r = 1; a %= p; if (a < 0) a += p; while (e) { if (e & 1) r = (__int128)r * a % p; a = (__int128)a * a % p; e >>= 1; } return r; }

// rank of an integer matrix (flat, nr x nc) over F_p; destructive
static int rank_mod(vector<ll>& M, int nr, int nc, ll p) {
    for (auto& x : M) { x %= p; if (x < 0) x += p; }
    int r = 0;
    for (int c = 0; c < nc && r < nr; c++) {
        int piv = -1;
        for (int i = r; i < nr; i++) if (M[(size_t)i * nc + c]) { piv = i; break; }
        if (piv < 0) continue;
        if (piv != r) for (int j = c; j < nc; j++) swap(M[(size_t)r * nc + j], M[(size_t)piv * nc + j]);
        ll inv = powmod(M[(size_t)r * nc + c], p - 2, p);
        ll* R = &M[(size_t)r * nc];
        for (int j = c; j < nc; j++) R[j] = R[j] * inv % p;
        for (int i = r + 1; i < nr; i++) {
            ll* Q = &M[(size_t)i * nc];
            ll f = Q[c];
            if (!f) continue;
            for (int j = c; j < nc; j++) if (R[j]) { Q[j] = (Q[j] - f * R[j]) % p; if (Q[j] < 0) Q[j] += p; }
        }
        r++;
    }
    return r;
}

// ------------------------------------------------------------------------------------------------
// presentation of Gamma(P)
struct GPres {
    int V = 0, E = 0, g = 0, k = 0;
    vector<int> edge_h;                 // edge id -> min half-edge
    vector<int> gen_of_edge;            // edge id -> generator or -1 (tree edge)
    vector<vector<pair<int, int>>> fe;  // per face: (edge id, sign)
    vector<vector<int>> words;          // per face: word in generators, letters +-(i+1) (unsquared)
    vector<char> twf;                   // per face: twisted
    vector<int> twface;                 // indices of the twisted faces
    vector<vector<int>> rels;           // relators of Gamma (twisted squared)
    vector<uint64_t> phibasis;          // basis of Hom(Gamma, Z/2), bitmask over generators
};

static GPres make_pres(const Poly& P) {
    GPres G;
    int V = P.V;
    G.V = V;
    vector<int> eoh(4 * V, -1);
    for (int h = 0; h < 4 * V; h++)
        if (h < P.partner[h]) { eoh[h] = G.E; eoh[P.partner[h]] = G.E; G.edge_h.push_back(h); G.E++; }
    // faces (same tracing as round35/36: corner (v, in, out), leave through h = 4v + out)
    vector<char> used(16 * V, 0);
    for (int v = 0; v < V; v++)
        for (int a = 0; a < 4; a++)
            for (int b = 0; b < 4; b++) {
                if (a == b || used[(v * 4 + a) * 4 + b] || used[(v * 4 + b) * 4 + a]) continue;
                vector<pair<int, int>> bd;
                int cv = v, ci = a, co = b;
                int lab0 = 0;
                while (lab0 == a || lab0 == b) lab0++;
                int lab = lab0;
                while (true) {
                    used[(cv * 4 + ci) * 4 + co] = 1;
                    int h = 4 * cv + co, h2 = P.partner[h];
                    bd.push_back({eoh[h], h < h2 ? +1 : -1});
                    lab = P.perm[h][lab];
                    int nv = h2 >> 2, ns = h2 & 3, no = P.perm[h][ci];
                    if (nv == v && ns == a && no == b) break;
                    cv = nv; ci = ns; co = no;
                }
                G.fe.push_back(bd);
                G.twf.push_back(lab != lab0);
            }
    // BFS spanning tree from vertex 0
    vector<char> tree(G.E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[eoh[h]] = 1; q.push_back(u); }
        }
    }
    G.gen_of_edge.assign(G.E, -1);
    for (int e = 0; e < G.E; e++) if (!tree[e]) G.gen_of_edge[e] = G.g++;
    for (size_t f = 0; f < G.fe.size(); f++) {
        vector<int> w;
        for (auto& [e, s] : G.fe[f]) if (G.gen_of_edge[e] >= 0) w.push_back(s * (G.gen_of_edge[e] + 1));
        G.words.push_back(w);
        if (G.twf[f]) { G.twface.push_back(f); vector<int> w2 = w; w2.insert(w2.end(), w.begin(), w.end()); G.rels.push_back(w2); }
        else G.rels.push_back(w);
    }
    G.k = G.twface.size();
    if (G.g > 63) { fprintf(stderr, "too many generators\n"); exit(2); }
    // Hom(Gamma, Z/2): phi on generators with phi(untwisted word) = 0
    vector<uint64_t> rows;
    for (size_t f = 0; f < G.words.size(); f++)
        if (!G.twf[f]) { uint64_t r = 0; for (int x : G.words[f]) r ^= 1ULL << (abs(x) - 1); rows.push_back(r); }
    map<int, uint64_t> piv;  // pivot column -> row
    for (uint64_t r : rows) {
        for (auto& [c, pr] : piv) if (r >> c & 1) r ^= pr;
        if (!r) continue;
        int c = 63 - __builtin_clzll(r);
        for (auto& [c2, pr] : piv) if (pr >> c & 1) pr ^= r;
        piv[c] = r;
    }
    for (int fc = 0; fc < G.g; fc++) {
        if (piv.count(fc)) continue;
        uint64_t v = 1ULL << fc;
        for (auto& [c, pr] : piv) if (pr >> fc & 1) v |= 1ULL << c;
        G.phibasis.push_back(v);
    }
    return G;
}
static inline int parity_word(const vector<int>& w, uint64_t phi) {
    int c = 0;
    for (int x : w) c ^= (phi >> (abs(x) - 1)) & 1;
    return c;
}

// dim_{F_p} H_1(stabiliser) for a transitive permutation representation (img[i] = image of generator i as a
// permutation of {0..n-1}, right action d -> img[i][d]); full Fox matrix in the permutation module.
static int h1dim_perm(const GPres& G, int n, const vector<array<int8_t, 8>>& img, ll p) {
    int nc = n * G.g, nr = n * (int)G.rels.size();
    vector<ll> M((size_t)nr * nc, 0);
    vector<array<int8_t, 8>> inv(G.g);
    for (int i = 0; i < G.g; i++) for (int d = 0; d < n; d++) inv[i][img[i][d]] = d;
    int row = 0;
    for (auto& R : G.rels)
        for (int c0 = 0; c0 < n; c0++, row++) {
            int d = c0;
            ll* Mr = &M[(size_t)row * nc];
            for (int x : R) {
                int i = abs(x) - 1;
                if (x > 0) { Mr[i * n + d] += 1; d = img[i][d]; }
                else { d = inv[i][d]; Mr[i * n + d] -= 1; }
            }
            if (d != c0) { fprintf(stderr, "relator not closed\n"); exit(3); }
        }
    int rk = rank_mod(M, nr, nc, p);
    return nc - (n - 1) - rk;
}
// fast index 2, odd p: dim H_1(ker phi; F_p) = g - 1 - rank_p(Fox at x -> (-1)^phi(x))
static int h1dim_idx2_odd(const GPres& G, uint64_t phi, ll p) {
    int nc = G.g, nr = G.rels.size();
    vector<ll> M((size_t)nr * nc, 0);
    for (int r = 0; r < nr; r++) {
        int c = 0;
        ll* Mr = &M[(size_t)r * nc];
        for (int x : G.rels[r]) {
            int i = abs(x) - 1;
            int ph = phi >> i & 1;
            if (x > 0) { Mr[i] += c ? -1 : 1; c ^= ph; }
            else { c ^= ph; Mr[i] -= c ? -1 : 1; }
        }
    }
    return nc - 1 - rank_mod(M, nr, nc, p);
}
// Kurosh prediction for a transitive rho of degree n: (r, a)
static pair<int, int> predict(const GPres& G, int n, const vector<array<int8_t, 8>>& img) {
    vector<array<int8_t, 8>> inv(G.g);
    for (int i = 0; i < G.g; i++) for (int d = 0; d < n; d++) inv[i][img[i][d]] = d;
    int a = 0, c2 = 0;
    for (int f : G.twface) {
        int perm[8];
        for (int d = 0; d < n; d++) {
            int x = d;
            for (int l : G.words[f]) { int i = abs(l) - 1; x = l > 0 ? img[i][x] : inv[i][x]; }
            perm[d] = x;
        }
        for (int d = 0; d < n; d++) {
            if (perm[perm[d]] != d) { fprintf(stderr, "twisted holonomy not an involution\n"); exit(3); }
            if (perm[d] == d) a++;
            else if (perm[d] > d) c2++;
        }
    }
    return {1 - n + c2, a};
}
static bool transitive(const GPres& G, int n, const vector<array<int8_t, 8>>& img) {
    int seen = 1, st[8], sp = 0;
    st[sp++] = 0;
    while (sp) {
        int d = st[--sp];
        for (int i = 0; i < G.g; i++) {
            int e = img[i][d];
            if (!(seen >> e & 1)) { seen |= 1 << e; st[sp++] = e; }
            // inverse images are covered since the group generated is finite (orbits of a group = orbits of gens)
        }
    }
    return seen == (1 << n) - 1;
}

static const vector<ll> PR2 = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79,
                               83, 89, 97, 2147483647LL};
static vector<ll> PR34 = {2, 3, 5, 7, 11, 13, 2147483647LL};
static vector<ll> SCOREP = {3, 5, 7};
static int KS4 = 4;

// ------------------------------------------------------------------------------------------------
// symmetric group tables and Hom(Gamma, S_n) enumeration
struct Sym {
    int n = 0, N = 0;
    vector<array<int8_t, 8>> el;
    vector<int> mul, inv;
    vector<char> sq1;
};
static int perm_parity(const array<int8_t, 8>& a, int n) {
    int s = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (a[i] > a[j]) s ^= 1;
    return s;
}
static Sym make_sym(int n, bool even_only = false) {
    Sym S;
    S.n = n;
    array<int8_t, 8> a{};
    for (int i = 0; i < n; i++) a[i] = i;
    do { if (!even_only || perm_parity(a, n) == 0) S.el.push_back(a); } while (next_permutation(a.begin(), a.begin() + n));
    S.N = S.el.size();
    map<array<int8_t, 8>, int> idx;
    for (int i = 0; i < S.N; i++) idx[S.el[i]] = i;
    S.mul.assign(S.N * S.N, 0);
    S.inv.assign(S.N, 0);
    S.sq1.assign(S.N, 0);
    for (int x = 0; x < S.N; x++)
        for (int y = 0; y < S.N; y++) {
            array<int8_t, 8> z{};
            for (int d = 0; d < n; d++) z[d] = S.el[y][S.el[x][d]];  // "x then y"
            S.mul[x * S.N + y] = idx[z];
        }
    for (int x = 0; x < S.N; x++) for (int y = 0; y < S.N; y++) if (S.mul[x * S.N + y] == 0) S.inv[x] = y;
    for (int x = 0; x < S.N; x++) S.sq1[x] = S.mul[x * S.N + x] == 0;
    return S;
}
static Sym S3T, S4T, A5T;
static int KA5 = 5;

struct HomEnum {
    const GPres* G;
    const Sym* S;
    vector<int> order, img;
    vector<vector<int>> check_at;  // faces checked when position i is assigned
    vector<int> forced;            // face forcing position i (untwisted, generator occurs once) or -1
    ll count = 0, cap = -1;
    bool stop = false;
    function<bool(const vector<int>&)> cb;
    int eval(const vector<int>& w) const {
        int h = 0;
        for (int x : w) { int y = img[abs(x) - 1]; h = S->mul[h * S->N + (x > 0 ? y : S->inv[y])]; }
        return h;
    }
    bool ok(int f) const { int h = eval(G->words[f]); return G->twf[f] ? S->sq1[h] : h == 0; }
    void setup() {
        int g = G->g;
        vector<char> placed(g, 0);
        while ((int)order.size() < g) {
            vector<long> score(g, LONG_MIN);
            for (int e = 0; e < g; e++) if (!placed[e]) score[e] = 0;
            for (size_t f = 0; f < G->words.size(); f++) {
                map<int, int> un;
                for (int x : G->words[f]) if (!placed[abs(x) - 1]) un[abs(x) - 1]++;
                if (un.empty()) continue;
                int nun = 0;
                for (auto& kv : un) nun += kv.second;
                for (auto& kv : un) {
                    if (un.size() == 1) { score[kv.first] += 100; if (!G->twf[f] && kv.second == 1) score[kv.first] += 100000; }
                    score[kv.first] += 10 - min(nun, 10);
                }
            }
            int best = -1;
            for (int e = 0; e < g; e++) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
            order.push_back(best);
            placed[best] = 1;
        }
        vector<int> pos(g, -1);
        for (int i = 0; i < g; i++) pos[order[i]] = i;
        check_at.assign(g, {});
        forced.assign(g, -1);
        for (size_t f = 0; f < G->words.size(); f++) {
            int last = -1;
            for (int x : G->words[f]) last = max(last, pos[abs(x) - 1]);
            if (last < 0) continue;  // empty word: trivially satisfied (cannot happen for twisted faces)
            check_at[last].push_back(f);
            if (!G->twf[f] && forced[last] < 0) {
                int occ = 0;
                for (int x : G->words[f]) if (pos[abs(x) - 1] == last) occ++;
                if (occ == 1) forced[last] = f;
            }
        }
        img.assign(g, -1);
    }
    void rec(int i) {
        if (stop) return;
        if (i == (int)order.size()) {
            count++;
            if (cap >= 0 && count > cap) { stop = true; return; }
            if (cb && !cb(img)) stop = true;
            return;
        }
        int e = order[i];
        if (forced[i] >= 0) {
            const vector<int>& w = G->words[forced[i]];
            int A = 0, B = 0, s = 0;
            bool after = false;
            for (int x : w) {
                if (abs(x) - 1 == e) { s = x > 0 ? 1 : -1; after = true; continue; }
                int y = img[abs(x) - 1];
                y = x > 0 ? y : S->inv[y];
                if (!after) A = S->mul[A * S->N + y]; else B = S->mul[B * S->N + y];
            }
            int xs = S->mul[S->inv[A] * S->N + S->inv[B]];
            img[e] = s > 0 ? xs : S->inv[xs];
            bool good = true;
            for (int f : check_at[i]) if (!ok(f)) { good = false; break; }
            if (good) rec(i + 1);
            img[e] = -1;
            return;
        }
        for (int x = 0; x < S->N && !stop; x++) {
            img[e] = x;
            bool good = true;
            for (int f : check_at[i]) if (!ok(f)) { good = false; break; }
            if (good) rec(i + 1);
        }
        img[e] = -1;
    }
};

// ------------------------------------------------------------------------------------------------
// verdicts and certificates
struct Verdict {
    bool cert = false;
    string kind;       // idx2 / idx3 / idx4v / idx4 / count3 / count4
    string detail;
    int stages = 0;    // number of stages completed without a deviation
    ll n3 = -1, n4 = -1, na5 = -1, cls3 = 0, cls4 = 0, cls4v = 0, cls5 = 0;
};
static FILE* CERTF = nullptr;
static string edge_images(const GPres& G, int n, const vector<array<int8_t, 8>>& img) {
    // images of all edges (tree edges -> identity), as strings of digits, in edge order (h < partner[h])
    string s;
    for (int e = 0; e < G.E; e++) {
        if (e) s += ',';
        int gi = G.gen_of_edge[e];
        for (int d = 0; d < n; d++) s += char('0' + (gi < 0 ? d : img[gi][d]));
    }
    return s;
}
static void emit_cert(const GPres& G, const string& code, const string& kind, int n, const vector<array<int8_t, 8>>& img,
                      ll p, int got, int r, int a) {
    if (!CERTF) return;
    fprintf(CERTF, "CERT %s n=%d p=%lld dim=%d pred_r=%d pred_a=%d rho=%s code=%s\n", kind.c_str(), n, p, got, r, a,
            edge_images(G, n, img).c_str(), code_str(code).c_str());
    fflush(CERTF);
}
// test one transitive rho at the given primes; returns true if a deviation was found (and fills V)
static bool test_rho(const GPres& G, const string& code, const string& kind, int n, const vector<array<int8_t, 8>>& img,
                     const vector<ll>& primes, Verdict& Vd) {
    auto [r, a] = predict(G, n, img);
    for (ll p : primes) {
        int got = h1dim_perm(G, n, img, p);
        int want = r + (p == 2 ? a : 0);
        if (got != want) {
            Vd.cert = true;
            Vd.kind = kind;
            char buf[200];
            snprintf(buf, sizeof buf, "n=%d p=%lld dim=%d pred=%d (r=%d a=%d)", n, p, got, want, r, a);
            Vd.detail = buf;
            emit_cert(G, code, kind, n, img, p, got, r, a);
            return true;
        }
    }
    return false;
}
static vector<array<int8_t, 8>> img_from_phi(const GPres& G, uint64_t phi) {
    vector<array<int8_t, 8>> img(G.g);
    for (int i = 0; i < G.g; i++) { int b = phi >> i & 1; img[i][0] = b; img[i][1] = 1 - b; }
    return img;
}
static vector<uint64_t> all_phis(const GPres& G) {
    vector<uint64_t> out;
    for (uint64_t m = 1; m < (1ULL << G.k); m++) {
        uint64_t phi = 0;
        for (int b = 0; b < G.k; b++) if (m >> b & 1) phi ^= G.phibasis[b];
        out.push_back(phi);
    }
    return out;
}
static int Jsize(const GPres& G, uint64_t phi) {
    int J = 0;
    for (int f : G.twface) J += parity_word(G.words[f], phi);
    return J;
}

// score: sum over phi != 0 and p in SCOREP of h_J(p); also returns the first certificate (phi, p) if any
static int score_of(const GPres& G, uint64_t* cphi = nullptr, ll* cp = nullptr) {
    if (G.k == 0) return 0;
    int S = 0;
    for (uint64_t phi : all_phis(G)) {
        int J = Jsize(G, phi);
        if (J < 1) { fprintf(stderr, "phi with |J| = 0\n"); exit(3); }
        for (ll p : SCOREP) {
            int d = h1dim_idx2_odd(G, phi, p);
            int h = d - (J - 1);
            if (h < 0) { fprintf(stderr, "Proposition 5.2 violated: h = %d\n", h); exit(3); }
            if (h > 0 && cphi && *cphi == 0) { *cphi = phi; *cp = p; }
            S += h;
        }
    }
    return S;
}

// first deviation at index 2 (odd p in SCOREP): true iff some h_J(p) > 0 (a certificate); stops at the first one
static bool first_dev_idx2(const GPres& G) {
    if (G.k == 0) return false;
    for (uint64_t m = 1; m < (1ULL << G.k); m++) {
        uint64_t phi = 0;
        for (int b = 0; b < G.k; b++) if (m >> b & 1) phi ^= G.phibasis[b];
        int J = Jsize(G, phi);
        for (ll p : SCOREP)
            if (h1dim_idx2_odd(G, phi, p) - (J - 1) > 0) return true;
    }
    return false;
}

static ll ipow(ll b, int e) { ll r = 1; while (e--) r *= b; return r; }
static int K3 = 7, KV4 = 6;  // stage 2 (index 3) for k <= K3, stage 3 (V4) for k <= KV4 (raise with --k3, --kv4)

static Verdict exact_test(const Poly& P, const string& code) {
    Verdict Vd;
    GPres G = make_pres(P);
    if (G.k == 0) { Vd.kind = "untwisted"; return Vd; }
    if ((int)G.phibasis.size() != G.k) { fprintf(stderr, "dim Hom(Gamma,Z/2) = %zu != k = %d\n", G.phibasis.size(), G.k); exit(3); }
    // stage 1: index 2, all phi, primes PR2
    auto phis = all_phis(G);
    for (uint64_t phi : phis) {
        int J = Jsize(G, phi);
        auto img = img_from_phi(G, phi);
        int r = J - 1, a = 2 * (G.k - J);
        for (ll p : PR2) {
            int got = p == 2 ? h1dim_perm(G, 2, img, p) : h1dim_idx2_odd(G, phi, p);
            int want = r + (p == 2 ? a : 0);
            if (got != want) {
                Vd.cert = true; Vd.kind = "idx2";
                char buf[200];
                snprintf(buf, sizeof buf, "|J|=%d p=%lld dim=%d pred=%d", J, p, got, want);
                Vd.detail = buf;
                emit_cert(G, code, "idx2", 2, img, p, got, r, a);
                return Vd;
            }
        }
    }
    Vd.stages = 1;
    // stage 2: index 3 via Hom(Gamma, S3)
    if (G.k <= K3) {
        HomEnum H;
        H.G = &G; H.S = &S3T;
        H.setup();
        H.cap = ipow(4, G.k);
        unordered_set<string> seen;
        bool dev = false;
        H.cb = [&](const vector<int>& im) {
            vector<array<int8_t, 8>> img(G.g);
            for (int i = 0; i < G.g; i++) img[i] = S3T.el[im[i]];
            if (!transitive(G, 3, img)) return true;
            // canonical form under conjugation
            string best;
            for (int s = 0; s < S3T.N; s++) {
                string c(G.g, 0);
                int si = S3T.inv[s];
                for (int i = 0; i < G.g; i++) c[i] = (char)S3T.mul[S3T.mul[si * S3T.N + im[i]] * S3T.N + s];
                if (best.empty() || c < best) best = c;
            }
            if (!seen.insert(best).second) return true;
            Vd.cls3++;
            if (test_rho(G, code, "idx3", 3, img, PR34, Vd)) { dev = true; return false; }
            return true;
        };
        H.rec(0);
        if (dev) return Vd;
        Vd.n3 = H.count;
        if (H.count != ipow(4, G.k)) {
            Vd.cert = true; Vd.kind = "count3";
            Vd.detail = "|Hom(Gamma,S3)| " + string(H.count > H.cap ? "> " : "= ") + to_string(min(H.count, H.cap + 1)) +
                        " != 4^k";
            return Vd;
        }
    }
    else { Vd.kind = "FLAGGED"; return Vd; }
    Vd.stages = 2;
    // stage 3: index 4 with image V4 (regular action): 2-dimensional subspaces of Hom(Gamma, Z/2)
    if (G.k <= KV4) {
        int m = phis.size();
        for (int a = 0; a < m; a++)
            for (int b = a + 1; b < m; b++) {
                // phis[x] corresponds to mask x+1; the subspace {a+1, b+1, (a+1)^(b+1)}: canonical if a, b are the two smallest
                int c = ((a + 1) ^ (b + 1)) - 1;
                if (c < b) continue;
                vector<array<int8_t, 8>> img(G.g);
                for (int i = 0; i < G.g; i++) {
                    int t = (phis[a] >> i & 1) | ((phis[b] >> i & 1) << 1);
                    for (int d = 0; d < 4; d++) img[i][d] = d ^ t;
                }
                Vd.cls4v++;
                if (test_rho(G, code, "idx4v", 4, img, PR34, Vd)) return Vd;
            }
    }
    else { Vd.kind = "FLAGGED"; return Vd; }
    Vd.stages = 3;
    // stage 4: all transitive actions of degree 4 via Hom(Gamma, S4), if k <= KS4
    if (G.k <= KS4) {
        HomEnum H;
        H.G = &G; H.S = &S4T;
        H.setup();
        H.cap = ipow(10, G.k);
        unordered_set<string> seen;
        bool dev = false;
        H.cb = [&](const vector<int>& im) {
            vector<array<int8_t, 8>> img(G.g);
            for (int i = 0; i < G.g; i++) img[i] = S4T.el[im[i]];
            if (!transitive(G, 4, img)) return true;
            string best;
            for (int s = 0; s < S4T.N; s++) {
                string c(G.g, 0);
                int si = S4T.inv[s];
                for (int i = 0; i < G.g; i++) c[i] = (char)S4T.mul[S4T.mul[si * S4T.N + im[i]] * S4T.N + s];
                if (best.empty() || c < best) best = c;
            }
            if (!seen.insert(best).second) return true;
            Vd.cls4++;
            if (test_rho(G, code, "idx4", 4, img, PR34, Vd)) { dev = true; return false; }
            return true;
        };
        H.rec(0);
        if (dev) return Vd;
        Vd.n4 = H.count;
        if (H.count != ipow(10, G.k)) {
            Vd.cert = true; Vd.kind = "count4";
            Vd.detail = "|Hom(Gamma,S4)| " + string(H.count > H.cap ? "> " : "= ") + to_string(min(H.count, H.cap + 1)) +
                        " != 10^k";
            return Vd;
        }
        Vd.stages = 4;
    }
    // stage 5: |Hom(Gamma, A5)| = 16^k, and (L) for the transitive actions of degree 5 through A5, if k <= KA5
    if (G.k <= KA5) {
        HomEnum H;
        H.G = &G; H.S = &A5T;
        H.setup();
        H.cap = ipow(16, G.k);
        unordered_set<string> seen;
        bool dev = false;
        H.cb = [&](const vector<int>& im) {
            if (G.k > 3) return true;
            vector<array<int8_t, 8>> img(G.g);
            for (int i = 0; i < G.g; i++) img[i] = A5T.el[im[i]];
            if (!transitive(G, 5, img)) return true;
            string best;
            for (int s = 0; s < A5T.N; s++) {
                string c(G.g, 0);
                int si = A5T.inv[s];
                for (int i = 0; i < G.g; i++) c[i] = (char)A5T.mul[A5T.mul[si * A5T.N + im[i]] * A5T.N + s];
                if (best.empty() || c < best) best = c;
            }
            if (!seen.insert(best).second) return true;
            Vd.cls5++;
            if (G.k > 3) return true;  // (L) at degree 5 only for k <= 3 (cost); the count below is complete
            if (test_rho(G, code, "idx5", 5, img, PR34, Vd)) { dev = true; return false; }
            return true;
        };
        H.rec(0);
        if (dev) return Vd;
        Vd.na5 = H.count;
        if (H.count != ipow(16, G.k)) {
            Vd.cert = true; Vd.kind = "countA5";
            Vd.detail = "|Hom(Gamma,A5)| " + string(H.count > H.cap ? "> " : "= ") + to_string(min(H.count, H.cap + 1)) +
                        " != 16^k";
            return Vd;
        }
        Vd.stages = 5;
    }
    Vd.kind = "FLAGGED";
    return Vd;
}

// ------------------------------------------------------------------------------------------------
struct TestStats {
    map<pair<int, string>, long> hist;  // (tw, kind)
    map<pair<int, int>, long> scorehist; // (tw, min(score, 99))
    long tested = 0, flagged = 0;
    FILE* flagf = nullptr;
    void record(const Poly& P, int tw, const string& code, const char* tag, int score = -1) {
        tested++;
        if (score >= 0) scorehist[{tw, min(score, 99)}]++;
        if (score > 0) { hist[{tw, "score>0 (idx2 odd p)"}]++; return; }
        // the certificate refers to the canonical code, so test the polyhedron decoded from it (same class as P)
        Poly Pc = decode(code);
        auto t0 = chrono::steady_clock::now();
        Verdict Vd = exact_test(Pc, code);
        double dt = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        if (dt > 5) fprintf(stderr, "   slow exact test: %.1fs tw=%d V=%d -> %s %s\n", dt, tw, P.V, Vd.kind.c_str(), Vd.detail.c_str());
        string k = Vd.kind;
        hist[{tw, k}]++;
        if (!Vd.cert && k == "FLAGGED") {
            flagged++;
            fprintf(stderr, "   FLAGGED (%s): tw=%d V=%d stages=%d n3=%lld n4=%lld cls3=%lld cls4v=%lld cls4=%lld\n", tag, tw,
                    P.V, Vd.stages, Vd.n3, Vd.n4, Vd.cls3, Vd.cls4v, Vd.cls4);
            if (flagf) { fprintf(flagf, "%d %d %s\n", tw, P.V, code_str(code).c_str()); fflush(flagf); }
        }
    }
    void print() const {
        printf("exact tests: tested=%ld flagged=%ld\n  verdicts (tw, kind): ", tested, flagged);
        for (auto& kv : hist) printf("(%d,%s):%ld ", kv.first.first, kv.first.second.c_str(), kv.second);
        printf("\n  score histogram (tw, score capped 99): ");
        for (auto& kv : scorehist) printf("(%d,%d):%ld ", kv.first.first, kv.first.second, kv.second);
        printf("\n");
        fflush(stdout);
    }
};

static void bfs_exact(const Poly& P0, int cap, const vector<int>& kinds, int maxtw, int testtw, long maxstates,
                      double timelimit, TestStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    unordered_map<string, int> index;
    vector<const string*> codes;
    map<pair<int, int>, long> byVtw;
    int minscore = INT_MAX;
    string mincode;
    auto handle = [&](const Poly& Q, int twq, const string& c, const char* tag) {
        byVtw[{Q.V, twq}]++;
        if (twq >= 1 && twq <= testtw) {
            GPres G = make_pres(Q);
            int sc = first_dev_idx2(G) ? 1 : 0;  // 1: some h_J(p) > 0 (certified); 0: go to the exact test
            if (sc < minscore) { minscore = sc; mincode = c; }
            S.record(Q, twq, c, tag, sc);
        } else if (twq == 0) {
            printf("UNTWISTED class met: V=%d code=%s\n", Q.V, code_str(c).c_str());
        }
    };
    int tw0;
    string c0 = canon(P0, &tw0);
    auto it0 = index.emplace(c0, 0).first;
    codes.push_back(&it0->first);
    handle(P0, tw0, c0, "start");
    string status = "exhausted";
    size_t head = 0;
    long expanded = 0;
    while (head < codes.size()) {
        if ((long)codes.size() > maxstates) { status = "maxstates"; break; }
        if ((expanded & 255) == 0 && elapsed() > timelimit) { status = "timelimit"; break; }
        Poly P = decode(*codes[head++]);
        expanded++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                int twq;
                if (maxtw < (1 << 29)) {
                    vector<int> vin0;
                    faces_info(Q, vin0, nullptr, &twq);
                    if (twq > maxtw) return;
                }
                string cq = canon(Q, &twq);
                auto ins = index.emplace(std::move(cq), (int)codes.size());
                if (!ins.second) return;
                codes.push_back(&ins.first->first);
                handle(Q, twq, ins.first->first, "bfs");
            });
        }
        if ((expanded % 10000) == 0)
            fprintf(stderr, "   expanded %ld states %zu tested %ld flagged %ld (%.0fs)\n", expanded, codes.size(), S.tested,
                    S.flagged, elapsed());
    }
    printf("status=%s states=%zu expanded=%ld secs=%.1f\n  (V,tw)={", status.c_str(), codes.size(), expanded, elapsed());
    bool first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n  min score %d\n", minscore);
    S.print();
}

static void anneal_exact(const Poly& P0, int cap, const vector<int>& kinds, double temp, double lam, double mu,
                         unsigned seed, double timelimit, int twmax, TestStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U01(0, 1);
    unordered_map<string, int> scache;  // canonical code -> score
    auto score_poly = [&](const Poly& Q, int twq, string* cc) {
        string c = canon(Q);
        if (cc) *cc = c;
        auto it = scache.find(c);
        if (it != scache.end()) return it->second;
        GPres G = make_pres(Q);
        int sc = score_of(G);
        scache.emplace(c, sc);
        S.record(Q, twq, c, "anneal", sc);
        return sc;
    };
    Poly P = P0;
    vector<int> vin;
    int tw;
    faces_info(P, vin, nullptr, &tw);
    int V0 = P0.V;
    string cc;
    int sc = score_poly(P, tw, &cc);
    auto energy = [&](int V, int t, int s) { return s + lam * max(0, V - V0) + mu * t; };
    double E = energy(P.V, tw, sc);
    long acc = 0, steps = 0;
    map<int, long> visits;
    int best = sc;
    vector<Poly> cand;
    map<int, int> minscore_by_tw;
    while (true) {
        if ((steps & 63) == 0 && elapsed() > timelimit) break;
        steps++;
        int k = kinds[rng() % kinds.size()];
        if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
        cand.clear();
        for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
        if (cand.empty()) continue;
        const Poly& Q = cand[rng() % cand.size()];
        int twq;
        faces_info(Q, vin, nullptr, &twq);
        if (twq > twmax || twq == 0) {
            if (twq == 0) printf("UNTWISTED class met: V=%d\n", Q.V);
            continue;
        }
        int sq = score_poly(Q, twq, nullptr);
        double Eq = energy(Q.V, twq, sq);
        if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
            P = Q; E = Eq; tw = twq; sc = sq; acc++;
            visits[tw]++;
            if (!minscore_by_tw.count(tw) || sq < minscore_by_tw[tw]) minscore_by_tw[tw] = sq;
            if (sq < best) { best = sq; fprintf(stderr, "   new best score %d at tw=%d V=%d (%.0fs)\n", sq, tw, P.V, elapsed()); }
        }
    }
    printf("anneal: steps=%ld accepted=%ld distinct classes scored=%zu secs=%.0f best score=%d\n  visits by tw={", steps, acc,
           scache.size(), elapsed(), best);
    for (auto& kv : visits) printf("%d: %ld, ", kv.first, kv.second);
    printf("}\n  min score by tw={");
    for (auto& kv : minscore_by_tw) printf("%d: %d, ", kv.first, kv.second);
    printf("}\n");
    S.print();
}

// best-first search on (score, V): expands the best unexpanded class
static void descent_exact(const Poly& P0, int cap, const vector<int>& kinds, long maxstates, double timelimit, int twmax,
                          TestStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    unordered_map<string, int> seen;
    typedef tuple<int, int, long> Key;  // score, V, serial
    priority_queue<Key, vector<Key>, greater<Key>> pq;
    vector<string> store;
    auto push = [&](const Poly& Q, const string& c, int twq) {
        if (seen.count(c)) return;
        GPres G = make_pres(Q);
        int sc = score_of(G);
        seen.emplace(c, sc);
        S.record(Q, twq, c, "descent", sc);
        store.push_back(c);
        pq.push(Key(sc, Q.V, (long)store.size() - 1));
    };
    int tw0;
    string c0 = canon(P0, &tw0);
    push(P0, c0, tw0);
    long expanded = 0;
    int best = INT_MAX;
    string status = "exhausted";
    map<int, int> minscore_by_tw;
    while (!pq.empty()) {
        if ((long)seen.size() > maxstates) { status = "maxstates"; break; }
        if (elapsed() > timelimit) { status = "timelimit"; break; }
        auto [sc, V, id] = pq.top(); pq.pop();
        if (sc < best) { best = sc; fprintf(stderr, "   best score %d (V=%d) after %ld expansions (%.0fs)\n", sc, V, expanded, elapsed()); }
        Poly P = decode(store[id]);
        expanded++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                int twq;
                vector<int> vin0;
                faces_info(Q, vin0, nullptr, &twq);
                if (twq > twmax) return;
                if (twq == 0) { printf("UNTWISTED class met: V=%d\n", Q.V); return; }
                string cq = canon(Q);
                if (!seen.count(cq)) { push(Q, cq, twq); if (!minscore_by_tw.count(twq) || seen[cq] < minscore_by_tw[twq]) minscore_by_tw[twq] = seen[cq]; }
            });
        }
    }
    printf("descent: status=%s classes=%zu expanded=%ld secs=%.0f best score=%d\n  min score by tw={", status.c_str(),
           seen.size(), expanded, elapsed(), best);
    for (auto& kv : minscore_by_tw) printf("%d: %d, ", kv.first, kv.second);
    printf("}\n");
    S.print();
}

static vector<pair<int, string>> read_lt(const string& fn, vector<Poly>& polys) {
    vector<pair<int, string>> out;
    ifstream in(fn);
    string line;
    while (getline(in, line)) {
        stringstream ss(line);
        vector<int> c;
        int x;
        while (ss >> x) c.push_back(x);
        if (c.size() < 3) continue;
        string code;
        for (size_t k = 2; k < c.size(); k++) code.push_back((char)c[k]);
        polys.push_back(decode(code));
        out.push_back({c[0], code});
    }
    return out;
}

int main(int argc, char** argv) {
    init_perms();
    S3T = make_sym(3);
    S4T = make_sym(4);
    A5T = make_sym(5, true);
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    vector<string> pos;
    map<string, string> opt;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) { opt[a] = argv[++i]; }
        else pos.push_back(a);
    }
    if (opt.count("--ks4")) KS4 = atoi(opt["--ks4"].c_str());
    if (opt.count("--ka5")) KA5 = atoi(opt["--ka5"].c_str());
    if (opt.count("--k3")) K3 = atoi(opt["--k3"].c_str());
    if (opt.count("--kv4")) KV4 = atoi(opt["--kv4"].c_str());
    if (opt.count("--scorep")) {
        SCOREP.clear();
        stringstream ss(opt["--scorep"]);
        string t;
        while (getline(ss, t, ',')) SCOREP.push_back(atoll(t.c_str()));
    }
    if (opt.count("--cert")) CERTF = fopen(opt["--cert"].c_str(), "w");
    TestStats S;
    if (opt.count("--flag")) S.flagf = fopen(opt["--flag"].c_str(), "w");
    int maxtwl = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : 1 << 30;
    if (mode == "test" || mode == "score" || mode == "selftest") {
        vector<Poly> polys;
        auto items = read_lt(pos.at(0), polys);
        auto t0 = chrono::steady_clock::now();
        long bad = 0, checks = 0;
        for (size_t i = 0; i < items.size(); i++) {
            const Poly& P = polys[i];
            int tw;
            vector<int> vin;
            faces_info(P, vin, nullptr, &tw);
            if (tw != items[i].first) { fprintf(stderr, "tw mismatch line %zu\n", i + 1); return 2; }
            if (tw > maxtwl) continue;
            GPres G = make_pres(P);
            if (mode == "selftest") {
                for (uint64_t phi : all_phis(G)) {
                    auto img = img_from_phi(G, phi);
                    for (ll p : PR2) {
                        if (p == 2) continue;
                        int a = h1dim_perm(G, 2, img, p), b = h1dim_idx2_odd(G, phi, p);
                        checks++;
                        if (a != b) { bad++; fprintf(stderr, "selftest mismatch line %zu p=%lld %d %d\n", i + 1, p, a, b); }
                    }
                }
                continue;
            }
            int sc = score_of(G);
            if (mode == "score") {
                printf("%d %d score=%d\n", tw, P.V, sc);
                continue;
            }
            if (opt.count("--only0") && sc > 0) continue;  // --only0 1: exact test only on score-0 classes
            Verdict Vd = exact_test(P, items[i].second);
            printf("%d %d score=%d %s %s stages=%d n3=%lld n4=%lld na5=%lld cls3=%lld cls4v=%lld cls4=%lld cls5=%lld\n", tw,
                   P.V, sc, Vd.kind.c_str(), Vd.detail.c_str(), Vd.stages, Vd.n3, Vd.n4, Vd.na5, Vd.cls3, Vd.cls4v, Vd.cls4,
                   Vd.cls5);
            S.hist[{tw, Vd.kind}]++;
            S.tested++;
            fflush(stdout);
        }
        if (mode == "selftest") printf("selftest: %ld comparisons, %ld mismatches\n", checks, bad);
        if (mode == "test") {
            fprintf(stderr, "tested %ld in %.1fs\n", S.tested,
                    chrono::duration<double>(chrono::steady_clock::now() - t0).count());
            for (auto& kv : S.hist) fprintf(stderr, "  tw=%d %s: %ld\n", kv.first.first, kv.first.second.c_str(), kv.second);
        }
        return 0;
    }
    string file = pos.at(0), name = pos.at(1);
    auto polys = read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    Poly P0 = polys[name];
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    int cap = atoi(pos.at(2).c_str());
    auto kinds = parse_kinds(pos.at(3));
    if (mode == "bfs") {
        int testtw = opt.count("--testtw") ? atoi(opt["--testtw"].c_str()) : 1 << 30;
        long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 400000000L;
        printf("%s: V=%d bfs cap=%d moves=%s maxtw=%d testtw=%d ks4=%d\n", name.c_str(), P0.V, cap, pos.at(3).c_str(), maxtwl,
               testtw, KS4);
        fflush(stdout);
        bfs_exact(P0, cap, kinds, maxtwl, testtw, maxstates, tl, S);
    } else if (mode == "anneal") {
        double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 1.0;
        double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.5;
        double mu = opt.count("--mu") ? atof(opt["--mu"].c_str()) : 0.0;
        unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 37;
        int twmax = opt.count("--twmax") ? atoi(opt["--twmax"].c_str()) : 10;
        printf("%s: V=%d anneal cap=%d moves=%s temp=%.2f lam=%.2f mu=%.2f seed=%u twmax=%d ks4=%d scorep=", name.c_str(), P0.V,
               cap, pos.at(3).c_str(), temp, lam, mu, seed, twmax, KS4);
        for (ll p : SCOREP) printf("%lld,", p);
        printf("\n");
        fflush(stdout);
        anneal_exact(P0, cap, kinds, temp, lam, mu, seed, tl, twmax, S);
    } else if (mode == "descent") {
        long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 2000000L;
        int twmax = opt.count("--twmax") ? atoi(opt["--twmax"].c_str()) : 10;
        printf("%s: V=%d descent cap=%d moves=%s twmax=%d\n", name.c_str(), P0.V, cap, pos.at(3).c_str(), twmax);
        fflush(stdout);
        descent_exact(P0, cap, kinds, maxstates, tl, twmax, S);
    } else {
        fprintf(stderr, "unknown mode\n");
        return 1;
    }
    if (CERTF) fclose(CERTF);
    if (S.flagf) fclose(S.flagf);
    return 0;
}
