// Round 24 (quotients track): cyclic-product BFS in a one-relator group with torsion <x,y | R^m>,
// derived from round24_quotients_fast.cpp (only the Dehn routine and the command line differ).
// Same state space and move set as round24_quotients_search.cpp (which is the reference
// implementation); this version only changes data structures:
//   * letters are bytes 0..3 (x=0, X=1, y=2, Y=3), words are short arrays;
//   * the Dehn routine is skipped when the cyclically reduced product has length <= 2n
//     (no run of length > 2n can occur);
//   * canonical cyclic form via Booth's least-rotation algorithm (word and inverse);
//   * open-addressing hash table of 128-bit packed states with parent links.
// Output format identical to the reference engine (states printed with letters xXyY), so
// round24_quotients_cert.py builds certificates from either engine.
// Usage: round24_quotients_gen R m cap [s0 s1] [max_states_millions]   (m >= 2; R not a proper power)
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char u8;
static int NN, CAP;
static const char LET[4] = {'x', 'X', 'y', 'Y'};
static inline u8 inv1(u8 c) { return c ^ 1; }
// fnext: x->y, y->X, X->Y, Y->x   (codes x0 X1 y2 Y3)
static const u8 FN[4] = {2, 3, 1, 0};
static inline u8 gn(u8 c) { return FN[c] ^ 1; }

struct W { u8 a[64]; int n; };

static void winv(const W& w, W& r) { r.n = w.n; for (int i = 0; i < w.n; i++) r.a[i] = inv1(w.a[w.n - 1 - i]); }

// cyclically reduce in place (input freely reduced)
static void cycred(W& w) {
    int i = 0, j = w.n;
    while (j - i >= 2 && w.a[i] == inv1(w.a[j - 1])) { i++; j--; }
    if (i) { memmove(w.a, w.a + i, j - i); }
    w.n = j - i;
}
static void freered(W& w) {
    int k = 0;
    for (int i = 0; i < w.n; i++) {
        if (k && w.a[k - 1] == inv1(w.a[i])) k--;
        else w.a[k++] = w.a[i];
    }
    w.n = k;
}
// Generic cyclic Dehn reduction for the single relator S = R^m (letters 0..3), justified for m >= 2
// by Newman's spelling theorem (a non-empty freely reduced word equal to 1 contains a subword of a
// cyclic permutation of S^{+-1} of length > (m-1)|S|/m >= |S|/2).  Deterministic rule (mirrored
// exactly by round24_quotients_cert_gen.py): scan start positions i = 0..L-1 of the cyclic word;
// at the first i whose window of K0 = floor(|S|/2)+1 letters is a subword of the periodic word
// T_o = (S^{+-1})^inf (o = 0 first, then smallest phase j), extend the match as far as possible
// (at most min(L,|S|) letters), rotate the word to start at i and replace the matched piece by the
// inverse of its complement in the relator; free and cyclic reduction; repeat until no window matches.
static vector<u8> TT[2];
static int LS, K0;
static unordered_map<uint64_t, pair<int, int>> STARTMAP;
static void setup_relator(const char* R, int m) {
    vector<u8> r;
    for (const char* s = R; *s; s++) r.push_back(*s == 'x' ? 0 : *s == 'X' ? 1 : *s == 'y' ? 2 : 3);
    TT[0].clear();
    for (int k = 0; k < m; k++) for (u8 c : r) TT[0].push_back(c);
    LS = TT[0].size();
    TT[1].assign(LS, 0);
    for (int i = 0; i < LS; i++) TT[1][i] = inv1(TT[0][LS - 1 - i]);
    K0 = LS / 2 + 1;
    if (K0 > 32) { fprintf(stderr, "relator too long\n"); exit(1); }
    for (int o = 0; o < 2; o++)
        for (int j = 0; j < LS; j++) {
            uint64_t key = 0;
            for (int t = 0; t < K0; t++) key |= ((uint64_t)TT[o][(j + t) % LS]) << (2 * t);
            if (!STARTMAP.count(key)) STARTMAP[key] = make_pair(o, j);
        }
}
static void dehn(W& w) {
    while (w.n >= K0) {
        int L = w.n;
        bool found = false;
        for (int i = 0; i < L && !found; i++) {
            uint64_t key = 0;
            for (int t = 0; t < K0; t++) key |= ((uint64_t)w.a[(i + t) % L]) << (2 * t);
            auto it = STARTMAP.find(key);
            if (it == STARTMAP.end()) continue;
            int o = it->second.first, j = it->second.second;
            int lim = min(L, LS), l = K0;
            while (l < lim && w.a[(i + l) % L] == TT[o][(j + l) % LS]) l++;
            W t; t.n = 0;
            for (int q = LS - 1; q >= l; q--) t.a[t.n++] = inv1(TT[o][(j + q) % LS]);
            for (int q = l; q < L; q++) t.a[t.n++] = w.a[(i + q) % L];
            freered(t); cycred(t);
            w = t;
            found = true;
        }
        if (!found) return;
    }
}
// Booth least rotation index
static int booth(const u8* s, int n) {
    // returns start index of lexicographically least rotation, comparing with letter order LET (ASCII X<Y<x<y)
    static int f[256];
    static u8 ss[256];
    // map codes to ASCII order ranks: 'X'(1)->0, 'Y'(3)->1, 'x'(0)->2, 'y'(2)->3
    static const u8 rk[4] = {2, 0, 3, 1};
    for (int i = 0; i < 2 * n; i++) ss[i] = rk[s[i % n]];
    for (int i = 0; i < 2 * n; i++) f[i] = -1;
    int k = 0;
    for (int j = 1; j < 2 * n; j++) {
        u8 sj = ss[j];
        int i = f[j - k - 1];
        while (i != -1 && sj != ss[k + i + 1]) {
            if (sj < ss[k + i + 1]) k = j - i - 1;
            i = f[i];
        }
        if (sj != ss[k + i + 1]) {
            if (sj < ss[k]) k = j;
            f[j - k] = -1;
        } else f[j - k] = i + 1;
    }
    return k;
}
static inline int cmp_rot(const u8* a, int ia, const u8* b, int ib, int n) {
    static const u8 rk[4] = {2, 0, 3, 1};
    for (int t = 0; t < n; t++) {
        u8 x = rk[a[(ia + t) % n]], y = rk[b[(ib + t) % n]];
        if (x != y) return x < y ? -1 : 1;
    }
    return 0;
}
static void canon(const W& w, W& out) {
    int n = w.n;
    if (n == 0) { out.n = 0; return; }
    W iw; winv(w, iw);
    int k1 = booth(w.a, n), k2 = booth(iw.a, n);
    out.n = n;
    if (cmp_rot(w.a, k1, iw.a, k2, n) <= 0) { for (int t = 0; t < n; t++) out.a[t] = w.a[(k1 + t) % n]; }
    else { for (int t = 0; t < n; t++) out.a[t] = iw.a[(k2 + t) % n]; }
}
static int wcmp(const W& a, const W& b) {
    static const u8 rk[4] = {2, 0, 3, 1};
    int m = min(a.n, b.n);
    for (int i = 0; i < m; i++) if (a.a[i] != b.a[i]) return rk[a.a[i]] < rk[b.a[i]] ? -1 : 1;
    return a.n < b.n ? -1 : (a.n > b.n ? 1 : 0);
}
static bool is_primitive(const W& w0) {
    int ex = 0, ey = 0; bool hx = 0, hX = 0, hy = 0, hY = 0;
    for (int i = 0; i < w0.n; i++) {
        u8 c = w0.a[i];
        if (c == 0) { hx = 1; ex++; } else if (c == 1) { hX = 1; ex--; } else if (c == 2) { hy = 1; ey++; } else { hY = 1; ey--; }
    }
    if ((hx && hX) || (hy && hY) || w0.n == 0) return false;
    if (std::gcd(abs(ex), abs(ey)) != 1) return false;
    // Whitehead greedy with x->xy^{+-1}, y->yx^{+-1}
    vector<u8> w(w0.a, w0.a + w0.n);
    auto apply = [&](const vector<u8>& v, u8 a, u8 m) {  // a -> a m, inv(a) -> inv(m) inv(a)
        vector<u8> out;
        for (u8 c : v) {
            if (c == a) { out.push_back(a); out.push_back(m); }
            else if (c == inv1(a)) { out.push_back(inv1(m)); out.push_back(inv1(a)); }
            else out.push_back(c);
        }
        // free + cyclic reduce
        vector<u8> st;
        for (u8 c : out) { if (!st.empty() && st.back() == inv1(c)) st.pop_back(); else st.push_back(c); }
        size_t i = 0, j = st.size();
        while (j - i >= 2 && st[i] == inv1(st[j - 1])) { i++; j--; }
        return vector<u8>(st.begin() + i, st.begin() + j);
    };
    bool imp = true;
    while (imp && w.size() > 1) {
        imp = false;
        const u8 A[4] = {0, 0, 2, 2}, M[4] = {2, 3, 0, 1};
        for (int k = 0; k < 4; k++) {
            auto v = apply(w, A[k], M[k]);
            if (v.size() < w.size()) { w = v; imp = true; break; }
        }
    }
    return w.size() == 1;
}
struct Key { uint64_t a, b; };
static inline Key pack(const W& A, const W& B) {
    __uint128_t v = 0;
    int t = 0;
    for (int i = 0; i < A.n; i++, t++) v |= ((__uint128_t)A.a[i]) << (2 * t);
    for (int i = 0; i < B.n; i++, t++) v |= ((__uint128_t)B.a[i]) << (2 * t);
    v |= ((__uint128_t)((A.n << 6) | B.n)) << 116;
    return Key{(uint64_t)(v >> 64), (uint64_t)v};
}
static inline void unpack(const Key& k, W& A, W& B) {
    __uint128_t v = ((__uint128_t)k.a << 64) | k.b;
    int hdr = (int)(v >> 116), la = hdr >> 6, lb = hdr & 63;
    A.n = la; B.n = lb;
    for (int t = 0; t < la + lb; t++) { u8 c = (u8)((v >> (2 * t)) & 3); if (t < la) A.a[t] = c; else B.a[t - la] = c; }
}
// open addressing set
static vector<Key> keys;
static vector<uint32_t> parent;
static vector<uint32_t> table;
static size_t mask;
static inline size_t hsh(const Key& k) { uint64_t h = k.a * 0x9E3779B97F4A7C15ULL ^ (k.b * 0xC2B2AE3D27D4EB4FULL); h ^= h >> 29; return (size_t)h; }
static void grow() {
    size_t ns = table.size() * 2;
    vector<uint32_t> nt(ns, UINT32_MAX);
    size_t m = ns - 1;
    for (uint32_t id = 0; id < keys.size(); id++) {
        size_t p = hsh(keys[id]) & m;
        while (nt[p] != UINT32_MAX) p = (p + 1) & m;
        nt[p] = id;
    }
    table.swap(nt);
    mask = m;
}
// returns id; inserted flag
static inline uint32_t find_or_insert(const Key& k, uint32_t par, bool& ins) {
    if ((keys.size() + 1) * 2 > table.size()) grow();
    size_t p = hsh(k) & mask;
    while (table[p] != UINT32_MAX) {
        const Key& o = keys[table[p]];
        if (o.a == k.a && o.b == k.b) { ins = false; return table[p]; }
        p = (p + 1) & mask;
    }
    uint32_t id = keys.size();
    keys.push_back(k);
    parent.push_back(par);
    table[p] = id;
    ins = true;
    return id;
}
static void parse(const char* s, W& w) { w.n = 0; for (; *s; s++) { char c = *s; w.a[w.n++] = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : 3; } freered(w); cycred(w); }
static string str(const W& w) { string s; for (int i = 0; i < w.n; i++) s.push_back(LET[w.a[i]]); return s; }

// |det| of the exponent-sum vectors of a pair.  For a pair (p,q) with p primitive, (p,q) normally
// generates F iff |det| = 1 (F/<<p>> is infinite cyclic, equal to Z^2/<exp(p)>).  For relators with
// non-zero exponent sum (unlike [x,y]^n) relator substitutions can change det, so the hit criterion
// of this engine is: a new state with a primitive coordinate and |det| = 1 (then Lemma 0.3 applies in F).
static int absdet(const W& a, const W& b) {
    int ax = 0, ay = 0, bx = 0, by = 0;
    for (int i = 0; i < a.n; i++) { u8 c = a.a[i]; if (c == 0) ax++; else if (c == 1) ax--; else if (c == 2) ay++; else ay--; }
    for (int i = 0; i < b.n; i++) { u8 c = b.a[i]; if (c == 0) bx++; else if (c == 1) bx--; else if (c == 2) by++; else by--; }
    return abs(ax * by - ay * bx);
}
int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: R m cap [s0 s1] [max_states_millions]\n"); return 1; }
    setup_relator(argv[1], atoi(argv[2])); NN = atoi(argv[2]); CAP = atoi(argv[3]);
    argv += 1; argc -= 1;
    if (CAP > 58) return 1;
    const char* s0 = "xxxYYYY"; const char* s1 = "xyxYXY";
    if (argc >= 5) { s0 = argv[3]; s1 = argv[4]; }
    size_t maxst = (argc >= 6) ? (size_t)(atof(argv[5]) * 1e6) : 120000000ULL;
    W A0, B0, cA, cB;
    parse(s0, A0); parse(s1, B0); dehn(A0); dehn(B0); canon(A0, cA); canon(B0, cB);
    if (wcmp(cA, cB) > 0) swap(cA, cB);
    table.assign(1 << 20, UINT32_MAX); mask = table.size() - 1;
    bool ins;
    find_or_insert(pack(cA, cB), UINT32_MAX, ins);
    size_t head = 0, layer_end = 1; int depth = 0; int64_t hit = -1;
    auto t0 = chrono::steady_clock::now();
    W A, B, P, Qw, q0, prod, c, nA, nB;
    while (head < keys.size() && hit < 0 && keys.size() < maxst) {
        if (head == layer_end) {
            depth++; layer_end = keys.size();
            fprintf(stderr, "depth %d states %zu time %.1f\n", depth, keys.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
        }
        unpack(keys[head], A, B);
        uint32_t me = head++;
        for (int which = 0; which < 2 && hit < 0; which++) {
            P = which ? B : A; Qw = which ? A : B;
            int LP = P.n, LQ = Qw.n;
            for (int sgn = 0; sgn < 2 && hit < 0; sgn++) {
                if (sgn) winv(Qw, q0); else q0 = Qw;
                for (int i = 0; i < LP && hit < 0; i++) {
                    for (int j = 0; j < LQ; j++) {
                        // prod = rot(P,i) + rot(q0,j)
                        prod.n = 0;
                        for (int t = 0; t < LP; t++) prod.a[prod.n++] = P.a[(i + t) % LP];
                        for (int t = 0; t < LQ; t++) prod.a[prod.n++] = q0.a[(j + t) % LQ];
                        freered(prod); cycred(prod);
                        if (prod.n >= K0) dehn(prod);
                        if (prod.n == 0) continue;
                        if (prod.n + LQ > CAP) continue;
                        canon(prod, c);
                        if (wcmp(c, Qw) <= 0) { nA = c; nB = Qw; } else { nA = Qw; nB = c; }
                        uint32_t id = find_or_insert(pack(nA, nB), me, ins);
                        if (ins && is_primitive(c) && absdet(c, Qw) == 1) { hit = id; break; }
                    }
                }
            }
        }
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    if (hit < 0) {
        printf("NOHIT m=%d cap=%d states=%zu exhausted=%d time=%.1f\n", NN, CAP, keys.size(), (int)(head >= keys.size()), el);
        return 0;
    }
    vector<uint32_t> path;
    for (int64_t v = hit;; v = parent[v]) { path.push_back(v); if (parent[v] == UINT32_MAX) break; }
    reverse(path.begin(), path.end());
    printf("HIT m=%d cap=%d states=%zu steps=%zu time=%.1f\n", NN, CAP, keys.size(), path.size() - 1, el);
    for (auto v : path) { unpack(keys[v], A, B); printf("%s %s\n", str(A).c_str(), str(B).c_str()); }
    return 0;
}
