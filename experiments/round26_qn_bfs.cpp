// Round 26 (qn track): compact, disk-backed, checkpointable cyclic-product BFS in a one-relator group
// with torsion G = <x,y | S>, S = R^m (m >= 2, R cyclically reduced, not a proper power), with an
// optional RUN-ADAPTIVE CAP (the relator-targeted search of research/round-26-qn.md, Section 3).
//
// State space, moves, Dehn rule, symmetry reduction and hit criterion are those of
// experiments/round25_towers_qsearch.cpp (which derives from round24_quotients_fast.cpp):
//   * a state is an unordered pair {A,B} of cyclic words up to rotation and inversion, stored up to a
//     group D of signed letter permutations mapping S to a cyclic permutation of S^{+-1};
//   * a move replaces A by the Dehn-reduced, cyclically reduced product rot(A,i) * rot(B^{+-1},j)
//     (or B by the analogous product);
//   * Dehn rule: a maximal cyclic run that is a subword of (S^{+-1})^inf with length >= K0 =
//     floor(|S|/2)+1 is replaced by the inverse of its complement in the relator (longest run first,
//     ties by smallest canonical result; counter TIES);
//   * hit: a new state whose new coordinate is primitive and whose exponent matrix has |det| = 1.
// Differences to round25_towers_qsearch.cpp (none changes the explored set in plain mode):
//   (1) keys are 64-bit (base-3 code of the two canonical words with a length offset table), the
//       visited set is an open-addressing table of keys only (about 10.7 bytes per state at load .75),
//       and the BFS queue (key, parent index) is a disk file of 12-byte records in BFS order;
//   (2) checkpoint/resume (--time limit; the run can be continued with --resume);
//   (3) canonical forms are minimal packed rotations (any canonical form gives the same orbit sets);
//   (4) RUN-ADAPTIVE CAP: a state s is admitted iff |s| <= N, or |s| <= N + DELTA and s contains a
//       relator run of length >= R0 (maxrun over both coordinates; maxrun is invariant under rotation,
//       inversion and D, so the rule is well defined on orbits).  DELTA = 0 is the plain cap-N search.
// Usage:
//   round26_qn_bfs --R xyXY --m 8 --cap N [--delta D --r0 R0] [--symm D8|auto|none]
//                  [--start s0 s1] [--dir DIR] [--time SECONDS] [--resume] [--expect MILLIONS]
// Output (stdout): one NOHIT/HIT/INCOMPLETE line with statistics; on HIT the literal cyclic path
// (one state "A B" per line, Round 24 string canonical form) follows.
#include <bits/stdc++.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
using namespace std;
typedef unsigned char u8;
typedef unsigned __int128 u128;
#ifdef KEY128
typedef unsigned __int128 Key;  // compile with -DKEY128 for cap+delta > 36
#else
typedef uint64_t Key;
#endif

static const char LET[4] = {'x', 'X', 'y', 'Y'};
static inline u8 inv1(u8 c) { return c ^ 1; }
struct W { u8 a[192]; int n; };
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
// ---------------- string canonical form (Round 24/25 convention, used for ties and output) ----------
static const u8 RK[4] = {2, 0, 3, 1};  // ASCII order X<Y<x<y
static int booth(const u8* s, int n) {
    static int f[400];
    static u8 ss[400];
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
static void canonS(const W& w, W& out) {
    int n = w.n;
    if (n == 0) { out.n = 0; return; }
    W iw; winv(w, iw);
    int k1 = booth(w.a, n), k2 = booth(iw.a, n);
    out.n = n;
    if (cmp_rot(w.a, k1, iw.a, k2, n) <= 0) { for (int t = 0; t < n; t++) out.a[t] = w.a[(k1 + t) % n]; }
    else { for (int t = 0; t < n; t++) out.a[t] = iw.a[(k2 + t) % n]; }
}
static int wcmpS(const W& a, const W& b) {
    int m = min(a.n, b.n);
    for (int i = 0; i < m; i++) if (a.a[i] != b.a[i]) return RK[a.a[i]] < RK[b.a[i]] ? -1 : 1;
    return a.n < b.n ? -1 : (a.n > b.n ? 1 : 0);
}
static string str(const W& w) { string s; for (int i = 0; i < w.n; i++) s.push_back(LET[w.a[i]]); return s; }
// ---------------- relator data and Dehn rule (verbatim logic of round25_towers_qsearch.cpp) --------
static vector<u8> TT[2];
static int LS, LR, K0;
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
static long long TIES = 0, DEHNFIRED = 0;
static bool dehn_step(W& w) {
    int L = w.n;
    if (L < K0) return false;
    int bestl = 0; W best; best.n = -1; int nbest = 0;
    for (int o = 0; o < 2; o++) {
        for (int j = 0; j < LR; j++) {
            for (int i = 0; i < L; i++) {
                if (w.a[i] != TT[o][j]) continue;
                int l = 1;
                while (l < L && l < LS + 1 && w.a[(i + l) % L] == TT[o][(j + l) % LS]) l++;
                {
                    bool leftext = (w.a[(i - 1 + L) % L] == TT[o][(j - 1 + LS) % LS]);
                    if (l < L) { if (leftext) continue; }
                    else if (leftext && i != 0) continue;
                }
                if (l < K0) continue;
                if (l > LS) l = LS;
                W t; t.n = 0;
                for (int q = LS - 1; q >= l; q--) t.a[t.n++] = inv1(TT[o][(j + q) % LS]);
                for (int q = l; q < L; q++) t.a[t.n++] = w.a[(i + q) % L];
                freered(t); cycred(t);
                if (l > bestl) { bestl = l; best = t; nbest = 1; }
                else if (l == bestl) {
                    nbest++;
                    W c1, c2; canonS(t, c1); canonS(best, c2);
                    if (wcmpS(c1, c2) < 0) best = t;
                }
            }
        }
    }
    if (bestl == 0) return false;
    if (nbest > 1) TIES++;
    w = best;
    return true;
}
static bool dehn(W& w) { bool f = false; while (w.n >= K0 && dehn_step(w)) f = true; return f; }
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
// ---------------- packed canonical forms ----------------
// A word of length l <= 63 is packed as P = sum a[i] << 2i (128 bit).  Rotation by one letter is a
// 2-bit rotate.  The canonical form of a cyclic word up to rotation and inversion is the minimal packed
// value over all rotations of w and w^{-1}.  Signed letter permutations act by XOR masks.
struct Sg { u8 m[4]; int fx, fy, sw; };
static vector<Sg> SYM;
static inline u128 maskbits(int l) { return l >= 64 ? ~(u128)0 : (((u128)1) << (2 * l)) - 1; }
static u128 LOM, HIM;  // 0101..., 1010...
static inline u128 pack(const W& w) { u128 v = 0; for (int i = w.n - 1; i >= 0; i--) v = (v << 2) | w.a[i]; return v; }
static inline u128 packinv(const W& w) { u128 v = 0; for (int i = 0; i < w.n; i++) v = (v << 2) | inv1(w.a[i]); return v; }
static inline u128 apply_sg(const Sg& s, u128 v, int l) {
    u128 m = maskbits(l);
    u128 t = (v & HIM & m) >> 1;  // bit0 of each y-type letter
    u128 r = v;
    if (s.fx) r ^= (~t) & LOM & m;
    if (s.fy) r ^= t;
    if (s.sw) r ^= HIM & m;
    return r;
}
static inline u128 minrot(u128 v, int l) {
    u128 best = v, m = maskbits(l);
    int sh = 2 * (l - 1);
    for (int k = 1; k < l; k++) {
        v = ((v >> 2) | ((v & 3) << sh)) & m;
        if (v < best) best = v;
    }
    return best;
}
static inline u128 canonP(u128 p, u128 pi, int l) { u128 a = minrot(p, l), b = minrot(pi, l); return a < b ? a : b; }
// base-3 codes and pair keys
static u128 N3[80];          // N3[l] = number of reduced words of length l (1, 4, 12, 36, ...)
static Key OFF[80][80];
static int MAXT;             // maximal total length supported by OFF
static inline u128 code3(u128 p, int l) {
    if (l == 0) return 0;
    int prev = (int)(p & 3);
    u128 c = prev;
    for (int i = 1; i < l; i++) {
        int x = (int)((p >> (2 * i)) & 3);
        int forb = prev ^ 1;
        c = c * 3 + (x < forb ? x : x - 1);
        prev = x;
    }
    return c;
}
static inline u128 decode3(u128 c, int l) {
    // inverse of code3
    if (l == 0) return 0;
    int d[80];
    for (int i = l - 1; i >= 1; i--) { d[i] = (int)(c % 3); c /= 3; }
    int prev = (int)c;
    u128 p = prev;
    for (int i = 1; i < l; i++) {
        int forb = prev ^ 1;
        int x = d[i] < forb ? d[i] : d[i] + 1;
        p |= ((u128)x) << (2 * i);
        prev = x;
    }
    return p;
}
static void setup_codes(int maxt) {
    N3[0] = 1;
    for (int l = 1; l < 80; l++) N3[l] = (l == 1) ? 4 : N3[l - 1] * 3;
    u128 off = 0;
    MAXT = maxt;
    for (int t = 2; t <= maxt; t++)
        for (int a = 1; a <= t / 2; a++) {
            int b = t - a;
            OFF[a][b] = (Key)off;
            off += N3[a] * N3[b];
#ifdef KEY128
            if (off >= (~(u128)0) / 4) { fprintf(stderr, "key range overflow at total %d\n", t); exit(1); }
#else
            if (off >= (((u128)1) << 64) - 2) { fprintf(stderr, "key range overflow at total %d: lower cap+delta or compile with -DKEY128\n", t); exit(1); }
#endif
        }
}
struct CW { u128 v; int l; };  // canonical packed word
static inline bool cwless(const CW& a, const CW& b) { return a.l != b.l ? a.l < b.l : a.v < b.v; }
static inline Key makekey(CW a, CW b) {  // a <= b
    return OFF[a.l][b.l] + (Key)(code3(a.v, a.l) * N3[b.l] + code3(b.v, b.l));
}
static void unkey(Key k, W& A, W& B) {
    // find (a,b)
    int fa = -1, fb = -1;
    for (int t = 2; t <= MAXT && fa < 0; t++)
        for (int a = 1; a <= t / 2; a++) {
            int b = t - a;
            Key lo = OFF[a][b];
            u128 hi = (u128)lo + N3[a] * N3[b];
            if (k >= lo && (u128)k < hi) { fa = a; fb = b; break; }
        }
    u128 r = (u128)(k - OFF[fa][fb]);
    u128 ca = r / N3[fb], cb = r % N3[fb];
    u128 pa = decode3(ca, fa), pb = decode3(cb, fb);
    A.n = fa; B.n = fb;
    for (int i = 0; i < fa; i++) A.a[i] = (u8)((pa >> (2 * i)) & 3);
    for (int i = 0; i < fb; i++) B.a[i] = (u8)((pb >> (2 * i)) & 3);
}
// canonical forms of a word under all symmetries: out[k] = canon(sigma_k(w))
static inline void allcanon(const W& w, CW* out) {
    u128 p = pack(w), pi = packinv(w);
    for (size_t k = 0; k < SYM.size(); k++) {
        u128 a = apply_sg(SYM[k], p, w.n), b = apply_sg(SYM[k], pi, w.n);
        out[k].v = canonP(a, b, w.n); out[k].l = w.n;
    }
}
static inline Key statekey(const CW* ca, const CW* cb, int* which_sym = nullptr) {
    // min over sigma of the sorted pair
    CW b1{0, 0}, b2{0, 0}; int bi = -1;
    for (size_t k = 0; k < SYM.size(); k++) {
        CW p = ca[k], q = cb[k];
        if (cwless(q, p)) swap(p, q);
        if (bi < 0 || cwless(p, b1) || (!cwless(b1, p) && cwless(q, b2))) { b1 = p; b2 = q; bi = k; }
    }
    if (which_sym) *which_sym = bi;
    return makekey(b1, b2);
}
static bool preserves_relator(const Sg& s) {
    W w; w.n = LS; for (int i = 0; i < LS; i++) w.a[i] = s.m[TT[0][i]];
    W c1, c2; canonS(w, c1);
    W r; r.n = LS; for (int i = 0; i < LS; i++) r.a[i] = TT[0][i];
    canonS(r, c2);
    return wcmpS(c1, c2) == 0;
}
static void setup_sym(const string& mode) {
    vector<Sg> all;
    for (int sw = 0; sw < 2; sw++) for (int fx = 0; fx < 2; fx++) for (int fy = 0; fy < 2; fy++) {
        Sg s; s.fx = fx; s.fy = fy; s.sw = sw;
        // letter map: first flips, then swap
        for (int c = 0; c < 4; c++) {
            int d = c;
            if ((d >> 1) == 0 && fx) d ^= 1;
            if ((d >> 1) == 1 && fy) d ^= 1;
            if (sw) d ^= 2;
            s.m[c] = d;
        }
        all.push_back(s);
    }
    SYM.clear();
    if (mode == "none") { SYM.push_back(all[0]); return; }
    for (auto& s : all) if (preserves_relator(s)) SYM.push_back(s);
    if (mode == "D8" && SYM.size() != 8) { fprintf(stderr, "D8 requested but only %zu signed permutations preserve S\n", SYM.size()); exit(1); }
}
static void apply_sym_word(const Sg& s, const W& w, W& r) { r.n = w.n; for (int i = 0; i < w.n; i++) r.a[i] = s.m[w.a[i]]; }
// ---------------- primitivity (as round25_towers_qsearch.cpp; complete for F2 by Whitehead) -------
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
// ---------------- visited set ----------------
static Key* HT = nullptr;
static size_t HTCAP = 0, HTN = 0, HMASK = 0;
static const Key EMPTY = ~(Key)0;
static inline size_t hsh(Key k0) { uint64_t k = (uint64_t)k0 ^ ((uint64_t)((u128)k0 >> 64) * 0xD6E8FEB86659FD93ULL); uint64_t h = k * 0x9E3779B97F4A7C15ULL; h ^= h >> 29; h *= 0xBF58476D1CE4E5B9ULL; h ^= h >> 32; return (size_t)h; }
static void ht_alloc(size_t cap) {
    HTCAP = cap; HMASK = cap - 1; HTN = 0;
    HT = (Key*)malloc(sizeof(Key) * cap);
    if (!HT) { fprintf(stderr, "out of memory (table %zu)\n", cap); exit(1); }
    for (size_t i = 0; i < cap; i++) HT[i] = EMPTY;
}
static bool ht_insert(Key k);
static void ht_grow() {
    Key* old = HT; size_t oc = HTCAP;
    ht_alloc(oc * 2);
    for (size_t i = 0; i < oc; i++) if (old[i] != EMPTY) ht_insert(old[i]);
    free(old);
}
static inline bool ht_insert(Key k) {  // true if new
    if ((HTN + 1) * 4 > HTCAP * 3) ht_grow();
    size_t p = hsh(k) & HMASK;
    while (HT[p] != EMPTY) { if (HT[p] == k) return false; p = (p + 1) & HMASK; }
    HT[p] = k; HTN++;
    return true;
}
// ---------------- disk queue ----------------
#pragma pack(push, 1)
struct Rec { Key k; uint32_t par; };
#pragma pack(pop)
static int FD = -1;
static vector<Rec> WBUF;
static uint64_t NWRITTEN = 0;  // records on disk
static uint64_t NTOTAL = 0;    // records on disk + in WBUF
static void flushw() {
    if (WBUF.empty()) return;
    size_t bytes = WBUF.size() * sizeof(Rec);
    ssize_t r = pwrite(FD, WBUF.data(), bytes, (off_t)(NWRITTEN * sizeof(Rec)));
    if (r != (ssize_t)bytes) { perror("pwrite"); exit(1); }
    NWRITTEN += WBUF.size();
    WBUF.clear();
}
static void pushrec(Key k, uint32_t par) {
    WBUF.push_back(Rec{k, par});
    NTOTAL++;
    if (WBUF.size() >= (1 << 18)) flushw();
}
static Rec readrec(uint64_t idx) {
    if (idx >= NWRITTEN) flushw();
    Rec r; ssize_t q = pread(FD, &r, sizeof(Rec), (off_t)(idx * sizeof(Rec)));
    if (q != (ssize_t)sizeof(Rec)) { perror("pread"); exit(1); }
    return r;
}
// sequential reader for the frontier
static vector<Rec> RBUF; static uint64_t RBEG = 0;
static Rec getrec(uint64_t idx) {
    if (idx < RBEG || idx >= RBEG + RBUF.size()) {
        if (idx >= NWRITTEN) flushw();
        uint64_t n = min<uint64_t>(1 << 16, NWRITTEN - idx);
        RBUF.resize(n);
        ssize_t q = pread(FD, RBUF.data(), n * sizeof(Rec), (off_t)(idx * sizeof(Rec)));
        if (q != (ssize_t)(n * sizeof(Rec))) { perror("pread"); exit(1); }
        RBEG = idx;
    }
    return RBUF[idx - RBEG];
}
// ---------------- search parameters ----------------
static int CAPN = 0, DELTA = 0, R0 = 1000, CAPMAX = 0;
static long long NFAST = 0, NSLOW = 0, NDEHNSTATE = 0, NSLACK = 0;
// successors of (A,B); callback(new coordinate, other coordinate, dehn_fired)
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
                                if (k1 > 0) continue;
                                int newlen = LP + LQ - 2 * (k1 + k2);
                                if (newlen + LQ > CAPMAX) continue;
                                prod.n = 0;
                                for (int t = i + k2; t < i + LP - k1; t++) prod.a[prod.n++] = P.a[t % LP];
                                for (int t = j + k1; t < j + LQ - k2; t++) prod.a[prod.n++] = q0.a[t % LQ];
                                if (!cb(prod, Qw, false, which)) return;
                                continue;
                            }
                        }
                    }
                    prod.n = 0;
                    for (int t = 0; t < LP; t++) prod.a[prod.n++] = P.a[(i + t) % LP];
                    for (int t = 0; t < LQ; t++) prod.a[prod.n++] = q0.a[(j + t) % LQ];
                    freered(prod); cycred(prod);
                    bool fired = false;
                    if (prod.n >= K0) fired = dehn(prod);
                    if (!cb(prod, Qw, fired, which)) return;
                }
            }
        }
    }
}
// admission test (adaptive cap)
static inline bool admit(const W& a, const W& b) {
    int t = a.n + b.n;
    if (t <= CAPN) return true;
    if (t > CAPMAX) return false;
    return maxrun(a) >= R0 || maxrun(b) >= R0;
}
static string DIR = ".";
static string ckpath() { return DIR + "/checkpoint.txt"; }
int main(int argc, char** argv) {
    string Rw = "xyXY", symm = "D8", s0 = "xxxYYYY", s1 = "xyxYXY";
    int m = 8; double tlimit = 1e18; bool resume = false; double expectM = 16;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        auto nx = [&]() { if (i + 1 >= argc) { fprintf(stderr, "missing value for %s\n", a.c_str()); exit(1); } return string(argv[++i]); };
        if (a == "--R") Rw = nx(); else if (a == "--m") m = stoi(nx()); else if (a == "--cap") CAPN = stoi(nx());
        else if (a == "--delta") DELTA = stoi(nx()); else if (a == "--r0") R0 = stoi(nx());
        else if (a == "--symm") symm = nx(); else if (a == "--start") { s0 = nx(); s1 = nx(); }
        else if (a == "--dir") DIR = nx(); else if (a == "--time") tlimit = stod(nx());
        else if (a == "--resume") resume = true; else if (a == "--expect") expectM = stod(nx());
        else { fprintf(stderr, "unknown option %s\n", a.c_str()); return 1; }
    }
    if (CAPN <= 0) { fprintf(stderr, "need --cap\n"); return 1; }
    CAPMAX = CAPN + DELTA;
    setup_relator(Rw.c_str(), m);
    setup_sym(symm);
    LOM = 0; HIM = 0; for (int i = 0; i < 64; i++) { LOM |= ((u128)1) << (2 * i); HIM |= ((u128)2) << (2 * i); }
    setup_codes(CAPMAX);
    fprintf(stderr, "relator |S|=%d |R|=%d K0=%d cap=%d delta=%d r0=%d capmax=%d symmetry order %zu\n", LS, LR, K0, CAPN, DELTA, R0, CAPMAX, SYM.size());
    mkdir(DIR.c_str(), 0755);
    string qpath = DIR + "/queue.bin";
    W A0, B0;
    auto parse = [&](const string& s, W& w) { w.n = 0; for (char c : s) w.a[w.n++] = c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : 3; freered(w); cycred(w); dehn(w); };
    parse(s0, A0); parse(s1, B0);
    size_t cap0 = 1; while (cap0 < (size_t)(expectM * 1e6 * 1.4)) cap0 <<= 1;
    if (cap0 < (1 << 20)) cap0 = 1 << 20;
    ht_alloc(cap0);
    uint64_t head = 0, layer_end = 1; int depth = 0;
    long long ntrivial = 0;
    if (!resume) {
        FD = open(qpath.c_str(), O_RDWR | O_CREAT | O_TRUNC, 0644);
        CW ca[8], cb[8]; allcanon(A0, ca); allcanon(B0, cb);
        Key k0 = statekey(ca, cb);
        ht_insert(k0); pushrec(k0, UINT32_MAX); flushw();
        if ((is_primitive(A0) || is_primitive(B0))) { printf("start state already has a primitive coordinate\n"); }
    } else {
        FILE* f = fopen(ckpath().c_str(), "r");
        if (!f) { fprintf(stderr, "no checkpoint\n"); return 1; }
        unsigned long long h, n, le; int d; long long nt, ti, df, nds, ns;
        if (fscanf(f, "%llu %llu %llu %d %lld %lld %lld %lld %lld", &h, &n, &le, &d, &nt, &ti, &df, &nds, &ns) != 9) { fprintf(stderr, "bad checkpoint\n"); return 1; }
        fclose(f);
        head = h; layer_end = le; depth = d; ntrivial = nt; TIES = ti; DEHNFIRED = df; NDEHNSTATE = nds; NSLACK = ns;
        FD = open(qpath.c_str(), O_RDWR);
        if (ftruncate(FD, (off_t)(n * sizeof(Rec))) != 0) { perror("ftruncate"); return 1; }
        NWRITTEN = n; NTOTAL = n;
        // reload keys
        vector<Rec> buf(1 << 20);
        for (uint64_t i = 0; i < n; i += buf.size()) {
            uint64_t c = min<uint64_t>(buf.size(), n - i);
            if (pread(FD, buf.data(), c * sizeof(Rec), (off_t)(i * sizeof(Rec))) != (ssize_t)(c * sizeof(Rec))) { perror("pread"); return 1; }
            for (uint64_t q = 0; q < c; q++) ht_insert(buf[q].k);
        }
        fprintf(stderr, "resumed: head %llu records %llu depth %d\n", (unsigned long long)head, (unsigned long long)n, depth);
    }
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    int64_t hit = -1;
    W A, B;
    CW cq[8], cn[8];
    double lastck = 0;
    bool incomplete = false;
    while (head < NTOTAL && hit < 0) {
        if (head == layer_end) {
            depth++; layer_end = NTOTAL;
            fprintf(stderr, "depth %d states %llu time %.1f\n", depth, (unsigned long long)NTOTAL, elapsed());
        }
        if ((head & 1023) == 0) {
            double el = elapsed();
            if (el > tlimit || el - lastck > 600) {
                flushw();
                FILE* f = fopen((ckpath() + ".tmp").c_str(), "w");
                fprintf(f, "%llu %llu %llu %d %lld %lld %lld %lld %lld\n", (unsigned long long)head, (unsigned long long)NTOTAL, (unsigned long long)layer_end, depth, ntrivial, TIES, DEHNFIRED, NDEHNSTATE, NSLACK);
                fclose(f);
                rename((ckpath() + ".tmp").c_str(), ckpath().c_str());
                lastck = el;
                if (el > tlimit) { incomplete = true; break; }
            }
        }
        Rec r = getrec(head);
        unkey(r.k, A, B);
        uint32_t me = (uint32_t)head;
        head++;
        int lastwhich = -1;
        successors(A, B, [&](const W& prod, const W& Qw, bool fired, int which) -> bool {
            if (fired) DEHNFIRED++;
            if (prod.n == 0) { ntrivial++; return true; }
            if (!admit(prod, Qw)) return true;
            if (which != lastwhich) { allcanon(Qw, cq); lastwhich = which; }
            allcanon(prod, cn);
            Key k = statekey(cn, cq);
            if (ht_insert(k)) {
                pushrec(k, me);
                if (fired) NDEHNSTATE++;
                if (prod.n + Qw.n > CAPN) NSLACK++;
                if (is_primitive(prod)) {
                    int ex1, ey1, ex2, ey2; expsum(prod, ex1, ey1); expsum(Qw, ex2, ey2);
                    if (abs(ex1 * ey2 - ey1 * ex2) == 1) { hit = (int64_t)(NTOTAL - 1); return false; }
                }
            }
            return true;
        });
    }
    flushw();
    double el = elapsed();
    if (hit < 0) {
        if (incomplete) {
            printf("INCOMPLETE R=%s m=%d cap=%d delta=%d r0=%d symm=%zu states=%llu head=%llu depth=%d time=%.1f (resume with --resume)\n", Rw.c_str(), m, CAPN, DELTA, R0, SYM.size(), (unsigned long long)NTOTAL, (unsigned long long)head, depth, el);
            return 3;
        }
        printf("NOHIT R=%s m=%d cap=%d delta=%d r0=%d symm=%zu states=%llu exhausted=1 depth=%d trivialcoord=%lld ties=%lld dehnfired=%lld dehnstates=%lld slackstates=%lld fast=%lld slow=%lld time=%.1f\n", Rw.c_str(), m, CAPN, DELTA, R0, SYM.size(), (unsigned long long)NTOTAL, depth, ntrivial, TIES, DEHNFIRED, NDEHNSTATE, NSLACK, NFAST, NSLOW, el);
        FILE* f = fopen(ckpath().c_str(), "w"); fprintf(f, "DONE\n"); fclose(f);
        if (getenv("STATS")) {
            // histogram of (total length, max relator run over both coordinates) over all stored orbits
            map<pair<int, int>, long long> H;
            for (uint64_t i = 0; i < NTOTAL; i++) {
                Rec rr = getrec(i); W a, b; unkey(rr.k, a, b);
                int mr = max(maxrun(a), maxrun(b));
                H[{a.n + b.n, min(mr, 99)}]++;
            }
            for (auto& e : H) fprintf(stderr, "STAT total %d maxrun %d count %lld\n", e.first.first, e.first.second, e.second);
        }
        return 0;
    }
    // reconstruct orbit path
    vector<Key> path;
    for (uint64_t v = (uint64_t)hit;;) {
        Rec rr = readrec(v);
        path.push_back(rr.k);
        if (rr.par == UINT32_MAX) break;
        v = rr.par;
    }
    reverse(path.begin(), path.end());
    printf("HIT R=%s m=%d cap=%d delta=%d r0=%d symm=%zu states=%llu steps=%zu trivialcoord=%lld ties=%lld dehnfired=%lld time=%.1f\n", Rw.c_str(), m, CAPN, DELTA, R0, SYM.size(), (unsigned long long)NTOTAL, path.size() - 1, ntrivial, TIES, DEHNFIRED, el);
    // transport the orbit path back to the literal start (as in round25_towers_qsearch.cpp)
    W SA, SB; unkey(path[0], SA, SB);
    int s0i = -1;
    {
        CW ca[8], cb[8]; allcanon(A0, ca); allcanon(B0, cb);
        int bi; Key k = statekey(ca, cb, &bi);
        if (k != path[0]) { fprintf(stderr, "transport failed at start\n"); return 2; }
        s0i = bi;
    }
    // literal start = A0,B0; sigma_{s0i} maps it to the stored rep.
    Sg tau = SYM[s0i];  // current literal state L satisfies: canon-orbit(tau(L)) == stored rep; we track the
                        // concrete words: cur = (CA, CB) literal words, and maintain that tau(cur) is a rotation/
                        // inversion of the stored rep coordinates.
    vector<pair<W, W>> lit;
    lit.push_back({A0, B0});
    W curA = A0, curB = B0;
    for (size_t k = 0; k + 1 < path.size(); k++) {
        // successors of the literal current state; find one whose orbit key equals path[k+1]
        bool found = false; W nA, nB;
        successors(curA, curB, [&](const W& prod, const W& Qw, bool, int) -> bool {
            if (prod.n == 0 || !admit(prod, Qw)) return true;
            CW ca[8], cb[8]; allcanon(prod, ca); allcanon(Qw, cb);
            if (statekey(ca, cb) == path[k + 1]) { nA = prod; nB = Qw; found = true; return false; }
            return true;
        }, true);
        if (!found) { fprintf(stderr, "transport failed at step %zu\n", k); return 2; }
        curA = nA; curB = nB;
        lit.push_back({curA, curB});
    }
    (void)tau;
    for (auto& s : lit) {
        W x1, x2; canonS(s.first, x1); canonS(s.second, x2);
        if (wcmpS(x1, x2) > 0) swap(x1, x2);
        printf("%s %s\n", str(x1).c_str(), str(x2).c_str());
    }
    return 0;
}
