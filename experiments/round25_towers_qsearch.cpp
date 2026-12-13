// Round 25 (towers track): symmetry-reduced cyclic-product BFS in a one-relator group with torsion
// <x,y | S>, S = R^m (m >= 2, R not a proper power).  Derived from round24_quotients_fast.cpp
// (same state space and move set) with three changes:
//   (1) Dehn reduction is the run-based rule of round24_quotients_fast.cpp, generalized to any
//       periodic relator: a maximal cyclic run that is a subword of (S^{+-1})^inf (any phase) and
//       has length >= floor(|S|/2)+1 is replaced by the inverse of its complement in the relator
//       (if the run has length >= |S|, |S| letters are deleted).  Every replacement is an identity
//       in the group; by Newman's spelling theorem greedy reduction decides the word problem.
//       Runs are maximal, so the rule does not depend on the rotation of the cyclic word.
//   (2) Optional symmetry reduction by a group D of signed letter permutations that maps the
//       relator S to a cyclic permutation of S^{+-1} (so D acts by automorphisms of the quotient
//       and maps primitive coordinates to primitive coordinates).  States are D-orbits; each orbit
//       is stored as its least representative.  A HIT in the quotient graph gives an AC path in the
//       group from some sigma(start); the path is transported back to the literal start and printed
//       as a literal cyclic path (the certificate builder re-derives and checks every step).
//   (3) Hit criterion: a new state with a primitive coordinate whose exponent matrix has |det| = 1
//       (for [x,y]^n |det| = 1 is automatic).  Products that Dehn-reduce to the empty word are
//       counted (TRIVIALCOORD) but not used.
// Usage: round25_towers_qsearch R m cap symm [s0 s1] [max_states_millions]
//   symm: none | D8 (all 8 signed permutations; checked to preserve S) | auto (largest subgroup
//         of the 8 signed permutations preserving S up to cyclic permutation and inversion).
// Output: NOHIT/HIT line; on HIT the literal cyclic path (one state "A B" per line).
#include <bits/stdc++.h>
using namespace std;
typedef unsigned char u8;
static int CAP;
static const char LET[4] = {'x', 'X', 'y', 'Y'};
static inline u8 inv1(u8 c) { return c ^ 1; }
struct W { u8 a[96]; int n; };
static void winv(const W& w, W& r) { r.n = w.n; for (int i = 0; i < w.n; i++) r.a[i] = inv1(w.a[w.n - 1 - i]); }
static void cycred(W& w) {
    int i = 0, j = w.n;
    while (j - i >= 2 && w.a[i] == inv1(w.a[j - 1])) { i++; j--; }
    if (i) memmove(w.a, w.a + i, j - i);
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
// ---------------- relator data ----------------
static vector<u8> TT[2];  // TT[0] = S, TT[1] = S^{-1}
static int LS, LR, K0;    // |S|, |R|, threshold
// For pattern o, NXT[o][prev][cur] tells whether letter cur can follow letter prev inside (TT[o])^inf
// at SOME phase; runs are computed exactly via phase sets below.
static void setup_relator(const char* R, int m) {
    vector<u8> r;
    for (const char* s = R; *s; s++) r.push_back(*s == 'x' ? 0 : *s == 'X' ? 1 : *s == 'y' ? 2 : 3);
    LR = r.size();
    TT[0].clear();
    for (int k = 0; k < m; k++) for (u8 c : r) TT[0].push_back(c);
    LS = TT[0].size();
    TT[1].assign(LS, 0);
    for (int i = 0; i < LS; i++) TT[1][i] = inv1(TT[0][LS - 1 - i]);
    K0 = LS / 2 + 1;
}
// Maximal-run Dehn step. A "run" is a cyclic interval w[i..i+l-1] (l <= L) equal to TT[o][j..j+l-1]
// (indices mod LS) for some o, j.  We find, over all (i, o, j), the matches; a match is maximal if it
// cannot be extended to the left or right with the same (o, j) (and l < L).  Because R is not a proper
// power, a match of length >= LR determines j mod LR.  We take the longest maximal match of length
// >= K0; ties are broken by the smallest resulting canonical word (rotation-invariant).  At the caps
// used in this round (cap < 2*K0 - 4) at most one maximal match of length >= K0 exists in any word, so
// the tie-break never fires; this is asserted at run time (counter TIES).
static long long TIES = 0;
static void canon(const W& w, W& out);
static int wcmp(const W& a, const W& b);
static bool dehn_step(W& w) {
    int L = w.n;
    if (L < K0) return false;
    int bestl = 0; W best; best.n = -1; int nbest = 0;
    for (int o = 0; o < 2; o++) {
        for (int j = 0; j < LR; j++) {          // phases mod LR suffice (TT is LR-periodic)
            for (int i = 0; i < L; i++) {
                // is (i, o, j) the left end of a match? require w[i] == TT[o][j] and not extendable left
                if (w.a[i] != TT[o][j]) continue;
                int l = 1;
                while (l < L && l < LS + 1 && w.a[(i + l) % L] == TT[o][(j + l) % LS]) l++;
                {
                    // left-maximality; if the linear word read from i matches entirely (l == L) and is
                    // also left-extendable, the cyclic word is fully periodic and we take i == 0 only
                    bool leftext = (w.a[(i - 1 + L) % L] == TT[o][(j - 1 + LS) % LS]);
                    if (l < L) { if (leftext) continue; }
                    else if (leftext && i != 0) continue;
                }
                if (l < K0) continue;
                if (l > LS) l = LS;
                // build replacement word: rotate to start at i, replace w[i..i+l-1]
                W t; t.n = 0;
                for (int q = LS - 1; q >= l; q--) t.a[t.n++] = inv1(TT[o][(j + q) % LS]);
                for (int q = l; q < L; q++) t.a[t.n++] = w.a[(i + q) % L];
                freered(t); cycred(t);
                if (l > bestl) { bestl = l; best = t; nbest = 1; }
                else if (l == bestl) {
                    nbest++;
                    W c1, c2; canon(t, c1); canon(best, c2);
                    if (wcmp(c1, c2) < 0) best = t;
                }
            }
        }
    }
    if (bestl == 0) return false;
    if (nbest > 1) TIES++;
    w = best;
    return true;
}
static void dehn(W& w) { while (w.n >= K0 && dehn_step(w)) {} }
// ---------------- canonical forms ----------------
static const u8 RK[4] = {2, 0, 3, 1};  // ASCII order X<Y<x<y
static int booth(const u8* s, int n) {
    static int f[256];
    static u8 ss[256];
    for (int i = 0; i < 2 * n; i++) ss[i] = RK[s[i % n]];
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
    for (int t = 0; t < n; t++) {
        u8 x = RK[a[(ia + t) % n]], y = RK[b[(ib + t) % n]];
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
    int m = min(a.n, b.n);
    for (int i = 0; i < m; i++) if (a.a[i] != b.a[i]) return RK[a.a[i]] < RK[b.a[i]] ? -1 : 1;
    return a.n < b.n ? -1 : (a.n > b.n ? 1 : 0);
}
// pair order: (A,B) with A <= B; compare pairs lexicographically
static int pcmp(const W& A, const W& B, const W& C, const W& D) {
    int c = wcmp(A, C); if (c) return c; return wcmp(B, D);
}
// ---------------- symmetry group ----------------
struct Sg { u8 m[4]; };
static vector<Sg> SYM;
static void apply_sym(const Sg& s, const W& w, W& r) { r.n = w.n; for (int i = 0; i < w.n; i++) r.a[i] = s.m[w.a[i]]; }
static Sg sg_compose(const Sg& a, const Sg& b) { Sg c; for (int i = 0; i < 4; i++) c.m[i] = a.m[b.m[i]]; return c; }  // a after b
static Sg sg_inverse(const Sg& a) { Sg c; for (int i = 0; i < 4; i++) c.m[a.m[i]] = i; return c; }
static bool preserves_relator(const Sg& s) {
    W w; w.n = LS; for (int i = 0; i < LS; i++) w.a[i] = s.m[TT[0][i]];
    W c1, c2; canon(w, c1);
    W r; r.n = LS; for (int i = 0; i < LS; i++) r.a[i] = TT[0][i];
    canon(r, c2);
    return wcmp(c1, c2) == 0;
}
static void setup_sym(const string& mode) {
    vector<Sg> all;
    // image of x: 0..3; image of y: a letter of the other generator
    for (int ix = 0; ix < 4; ix++) for (int e = 0; e < 2; e++) {
        int iy = (ix < 2 ? 2 : 0) + e;
        Sg s; s.m[0] = ix; s.m[1] = ix ^ 1; s.m[2] = iy; s.m[3] = iy ^ 1;
        all.push_back(s);
    }
    SYM.clear();
    if (mode == "none") { SYM.push_back(all[0]); return; }
    for (auto& s : all) if (preserves_relator(s)) SYM.push_back(s);
    if (mode == "D8" && SYM.size() != 8) { fprintf(stderr, "D8 requested but only %zu signed permutations preserve S\n", SYM.size()); exit(1); }
}
// state canonical form under SYM: returns index of sigma realizing the minimum
static int dcanon(const W& A, const W& B, W& oA, W& oB) {
    int bi = -1;
    W tA, tB, cA, cB;
    for (size_t k = 0; k < SYM.size(); k++) {
        apply_sym(SYM[k], A, tA); apply_sym(SYM[k], B, tB);
        canon(tA, cA); canon(tB, cB);
        if (wcmp(cA, cB) > 0) swap(cA, cB);
        if (bi < 0 || pcmp(cA, cB, oA, oB) < 0) { oA = cA; oB = cB; bi = k; }
    }
    return bi;
}
// ---------------- primitivity ----------------
static void expsum(const W& w, int& ex, int& ey) {
    ex = ey = 0;
    for (int i = 0; i < w.n; i++) { u8 c = w.a[i]; if (c == 0) ex++; else if (c == 1) ex--; else if (c == 2) ey++; else ey--; }
}
static bool is_primitive(const W& w0) {
    int ex, ey; expsum(w0, ex, ey);
    bool hx = 0, hX = 0, hy = 0, hY = 0;
    for (int i = 0; i < w0.n; i++) { u8 c = w0.a[i]; if (c == 0) hx = 1; else if (c == 1) hX = 1; else if (c == 2) hy = 1; else hY = 1; }
    if ((hx && hX) || (hy && hY) || w0.n == 0) return false;
    if (std::gcd(abs(ex), abs(ey)) != 1) return false;
    vector<u8> w(w0.a, w0.a + w0.n);
    auto apply = [&](const vector<u8>& v, u8 a, u8 mm) {
        vector<u8> out;
        for (u8 c : v) {
            if (c == a) { out.push_back(a); out.push_back(mm); }
            else if (c == inv1(a)) { out.push_back(inv1(mm)); out.push_back(inv1(a)); }
            else out.push_back(c);
        }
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
// ---------------- storage ----------------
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
static vector<Key> keys;
static vector<uint32_t> parent;
static vector<uint32_t> table;
static size_t mask;
static inline size_t hsh(const Key& k) { uint64_t h = k.a * 0x9E3779B97F4A7C15ULL ^ (k.b * 0xC2B2AE3D27D4EB4FULL); h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32; return (size_t)h; }
static void grow() {
    size_t ns = table.size() * 2;
    vector<uint32_t>().swap(table);
    table.assign(ns, UINT32_MAX);
    mask = ns - 1;
    for (uint32_t id = 0; id < keys.size(); id++) {
        size_t p = hsh(keys[id]) & mask;
        while (table[p] != UINT32_MAX) p = (p + 1) & mask;
        table[p] = id;
    }
}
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

// maximal cyclic run length of w w.r.t. the patterns (S^{+-1})^inf; returns 1000 if w is fully periodic
static int maxrun(const W& w) {
    int L = w.n, best = 0;
    if (L == 0) return 0;
    for (int o = 0; o < 2; o++)
        for (int j = 0; j < LR; j++)
            for (int i = 0; i < L; i++) {
                if (w.a[i] != TT[o][j]) continue;
                int l = 1;
                while (l < L && w.a[(i + l) % L] == TT[o][(j + l) % LS]) l++;
                if (l == L && w.a[(i - 1 + L) % L] == TT[o][(j - 1 + LS) % LS]) return 1000;
                best = max(best, l);
            }
    return best;
}
static long long NFAST = 0, NSLOW = 0;
// enumerate successors of (A,B): callback(newcoord (cyclically reduced, Dehn-reduced), other coordinate Qw)
// slow == true forces the reference enumeration (explicit product, free/cyclic reduction, Dehn).
// Fast path (used when no product of this state can contain a run of length >= K0, so Dehn cannot fire):
// the cancellation lengths k1 (middle) and k2 (cyclic) are computed first; if k1+k2 < min(|P|,|Q|) the
// reduced cyclic product is P[i+k2 .. i-1-k1] q0[j+k1 .. j-1-k2] of length |P|+|Q|-2(k1+k2); products
// longer than the cap are skipped without being built, and of the cuts inside one maximal cancelling
// run only the one with k1 == 0 is emitted (all cuts of a run give the same cyclic word).  Otherwise the
// product is built explicitly as in the reference enumeration.
template <class F> static void successors(const W& A, const W& B, F cb, bool slow = false) {
    W P, Qw, q0, prod;
    int mrA = slow ? 1000 : maxrun(A), mrB = slow ? 1000 : maxrun(B);
    bool fast = !slow && (mrA + mrB + max(mrA, mrB) < K0);
    if (fast) NFAST++; else NSLOW++;
    for (int which = 0; which < 2; which++) {
        P = which ? B : A; Qw = which ? A : B;
        int LP = P.n, LQ = Qw.n, mn = min(LP, LQ);
        for (int sgn = 0; sgn < 2; sgn++) {
            if (sgn) winv(Qw, q0); else q0 = Qw;
            for (int i = 0; i < LP; i++) {
                for (int j = 0; j < LQ; j++) {
                    if (fast) {
                        int k1 = 0;
                        while (k1 < mn && P.a[(i - 1 - k1 + 2 * LP) % LP] == inv1(q0.a[(j + k1) % LQ])) k1++;
                        if (k1 < mn) {
                            int k2 = 0;
                            while (k1 + k2 < mn && P.a[(i + k2) % LP] == inv1(q0.a[(j - 1 - k2 + 2 * LQ) % LQ])) k2++;
                            if (k1 + k2 < mn) {
                                if (k1 > 0) continue;  // same cyclic word as the cut of this run with k1 == 0
                                int newlen = LP + LQ - 2 * (k1 + k2);
                                if (newlen + LQ > CAP) continue;
                                prod.n = 0;
                                for (int t = i + k2; t < i + LP - k1; t++) prod.a[prod.n++] = P.a[t % LP];
                                for (int t = j + k1; t < j + LQ - k2; t++) prod.a[prod.n++] = q0.a[t % LQ];
                                if (!cb(prod, Qw)) return;
                                continue;
                            }
                        }
                        // fall through to the explicit product
                    }
                    prod.n = 0;
                    for (int t = 0; t < LP; t++) prod.a[prod.n++] = P.a[(i + t) % LP];
                    for (int t = 0; t < LQ; t++) prod.a[prod.n++] = q0.a[(j + t) % LQ];
                    freered(prod); cycred(prod);
                    if (prod.n >= K0) dehn(prod);
                    if (!cb(prod, Qw)) return;
                }
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "usage: R m cap symm [s0 s1] [max_states_millions]\n"); return 1; }
    setup_relator(argv[1], atoi(argv[2]));
    CAP = atoi(argv[3]);
    if (CAP > 58) return 1;
    setup_sym(argv[4]);
    const char* s0 = "xxxYYYY"; const char* s1 = "xyxYXY";
    if (argc >= 7) { s0 = argv[5]; s1 = argv[6]; }
    size_t maxst = (argc >= 8) ? (size_t)(atof(argv[7]) * 1e6) : 60000000ULL;
    fprintf(stderr, "relator |S|=%d |R|=%d K0=%d cap=%d symmetry group order %zu\n", LS, LR, K0, CAP, SYM.size());
    W A0, B0, cA, cB;
    parse(s0, A0); parse(s1, B0); dehn(A0); dehn(B0);
    dcanon(A0, B0, cA, cB);
    keys.reserve(min(maxst + 16, (size_t)200000000));
    parent.reserve(min(maxst + 16, (size_t)200000000));
    table.assign(1 << 22, UINT32_MAX); mask = table.size() - 1;
    bool ins;
    find_or_insert(pack(cA, cB), UINT32_MAX, ins);
    size_t head = 0, layer_end = 1; int depth = 0; int64_t hit = -1;
    long long ntrivial = 0;
    const bool SLOWMODE = getenv("SLOW") != nullptr;
    auto t0 = chrono::steady_clock::now();
    W A, B, nA, nB, c;
    while (head < keys.size() && hit < 0 && keys.size() < maxst) {
        if (head == layer_end) {
            depth++; layer_end = keys.size();
            fprintf(stderr, "depth %d states %zu time %.1f\n", depth, keys.size(), chrono::duration<double>(chrono::steady_clock::now() - t0).count());
        }
        unpack(keys[head], A, B);
        uint32_t me = head++;
        successors(A, B, [&](const W& prod, const W& Qw) -> bool {
            if (prod.n == 0) { ntrivial++; return true; }
            if (prod.n + Qw.n > CAP) return true;
            W cc; canon(prod, cc);
            W oA, oB;
            dcanon(cc, Qw, oA, oB);
            uint32_t id = find_or_insert(pack(oA, oB), me, ins);
            if (ins && is_primitive(cc)) {
                int ex1, ey1, ex2, ey2; expsum(cc, ex1, ey1); expsum(Qw, ex2, ey2);
                if (abs(ex1 * ey2 - ey1 * ex2) == 1) { hit = id; return false; }
            }
            return true;
        }, SLOWMODE);
    }
    double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    if (hit < 0) {
        printf("NOHIT R=%s m=%s cap=%d symm=%zu states=%zu exhausted=%d depth=%d trivialcoord=%lld ties=%lld fast=%lld slow=%lld time=%.1f\n", argv[1], argv[2], CAP, SYM.size(), keys.size(), (int)(head >= keys.size()), depth, ntrivial, TIES, NFAST, NSLOW, el);
        return 0;
    }
    vector<uint32_t> path;
    for (int64_t v = hit;; v = parent[v]) { path.push_back(v); if (parent[v] == UINT32_MAX) break; }
    reverse(path.begin(), path.end());
    printf("HIT R=%s m=%s cap=%d symm=%zu states=%zu steps=%zu trivialcoord=%lld ties=%lld time=%.1f\n", argv[1], argv[2], CAP, SYM.size(), keys.size(), path.size() - 1, ntrivial, TIES, el);
    // transport the orbit path back to the literal start
    W T0A, T0B; canon(A0, T0A); canon(B0, T0B); if (wcmp(T0A, T0B) > 0) swap(T0A, T0B);
    // sigma0: maps literal start to stored orbit rep
    W S0A, S0B; unpack(keys[path[0]], S0A, S0B);
    int s0i = -1;
    for (size_t k = 0; k < SYM.size(); k++) {
        W tA, tB, x1, x2; apply_sym(SYM[k], T0A, tA); apply_sym(SYM[k], T0B, tB); canon(tA, x1); canon(tB, x2);
        if (wcmp(x1, x2) > 0) swap(x1, x2);
        if (pcmp(x1, x2, S0A, S0B) == 0) { s0i = k; break; }
    }
    if (s0i < 0) { fprintf(stderr, "transport failed at start\n"); return 2; }
    Sg tau = sg_inverse(SYM[s0i]);
    vector<pair<string, string>> lit;
    lit.push_back({str(T0A), str(T0B)});
    for (size_t k = 0; k + 1 < path.size(); k++) {
        W SA, SB, NA, NB; unpack(keys[path[k]], SA, SB); unpack(keys[path[k + 1]], NA, NB);
        bool found = false; W MA, MB; int sig = -1;
        successors(SA, SB, [&](const W& prod, const W& Qw) -> bool {
            if (prod.n == 0 || prod.n + Qw.n > CAP) return true;
            W cc; canon(prod, cc);
            for (size_t q = 0; q < SYM.size(); q++) {
                W tA, tB, x1, x2; apply_sym(SYM[q], cc, tA); apply_sym(SYM[q], Qw, tB); canon(tA, x1); canon(tB, x2);
                if (wcmp(x1, x2) > 0) swap(x1, x2);
                if (pcmp(x1, x2, NA, NB) == 0) { MA = cc; MB = Qw; sig = q; found = true; return false; }
            }
            return true;
        }, true);
        if (!found) { fprintf(stderr, "transport failed at step %zu\n", k); return 2; }
        // literal next state = tau(M)
        W tA, tB, x1, x2; apply_sym(tau, MA, tA); apply_sym(tau, MB, tB); canon(tA, x1); canon(tB, x2);
        if (wcmp(x1, x2) > 0) swap(x1, x2);
        lit.push_back({str(x1), str(x2)});
        tau = sg_compose(tau, sg_inverse(SYM[sig]));
    }
    for (auto& s : lit) printf("%s %s\n", s.first.c_str(), s.second.c_str());
    return 0;
}
