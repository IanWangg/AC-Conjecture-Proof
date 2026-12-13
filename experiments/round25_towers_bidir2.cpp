// Round 25 (towers track): exact AC distance d (research-e's 15 instructions: invert u0/u1, swap,
// u0 <- u0 u1^{+-1}, u1 <- u1 u0^{+-1}, u_i <- g^-1 u_i g for g in {a, a^-1, b, b^-1}) from phi(U) to
// phi(x,y) in a finite group given by a faithful representation, by bidirectional breadth-first
// search (no enumeration of the group).  Generic second implementation of round25_towers_bidir.cpp
// (which handles only research-e's 2-groups P_c^{(2)}, c <= 5).
//   magnus p c                 : image of F in the units of F_p<X,Y>/(degree > c), x -> 1+X, y -> 1+Y
//                                (needs (2^{c+1}-2) * ceil(log2 p) <= 128 bits)
//   mat N proj a11 a12 a21 a22 b11 b12 b21 b22
//                              : 2x2 matrices over Z/N (N < 2^31), proj = 1: modulo +-I
// Lemma (research-e Lemma 6): if the balls of radii rA, rB about start and target are complete and
// disjoint, the distance is >= rA + rB + 1; the first edge between the balls gives the exact value.
// Usage: round25_towers_bidir2 <spec> max_states_millions < presentations.txt   ("name w0 w1")
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
typedef array<u64, 2> El;   // packed group element
// ---------------- representations ----------------
static int MODE;            // 0 magnus, 1 mat
static int P, Cc, NM, BITS; // magnus: prime, class, #monomials, bits per coefficient
static int N, PROJ;         // mat
static int OFFS[16];
static inline void unpack(const El& e, uint8_t* c, int n, int bits) {
    u64 mask = (1ULL << bits) - 1;
    for (int i = 0; i < n; i++) { int pos = i * bits; c[i] = (e[pos >> 6] >> (pos & 63)) & mask; }
}
static inline El pack(const uint8_t* c, int n, int bits) {
    El e{0, 0};
    for (int i = 0; i < n; i++) { int pos = i * bits; e[pos >> 6] |= (u64)c[i] << (pos & 63); }
    return e;
}
// magnus product (1+A)(1+B) = 1 + A + B + AB
static El mmul(const El& x, const El& y) {
    uint8_t A[128], B[128], R[128];
    unpack(x, A, NM, BITS); unpack(y, B, NM, BITS);
    for (int i = 0; i < NM; i++) R[i] = (A[i] + B[i]) % P;
    for (int i = 1; i < Cc; i++)
        for (int j = 1; i + j <= Cc; j++) {
            int oi = OFFS[i], oj = OFFS[j], ok = OFFS[i + j];
            for (int b = 0; b < (1 << j); b++) {
                int bb = B[oj + b];
                if (!bb) continue;
                for (int a = 0; a < (1 << i); a++) {
                    int aa = A[oi + a];
                    if (!aa) continue;
                    int k = ok + (a | (b << i));
                    R[k] = (R[k] + aa * bb) % P;
                }
            }
        }
    return pack(R, NM, BITS);
}
static El mneg(const El& x) {  // -A (as nilpotent part)
    uint8_t A[128];
    unpack(x, A, NM, BITS);
    for (int i = 0; i < NM; i++) A[i] = (P - A[i]) % P;
    return pack(A, NM, BITS);
}
// nilpotent product A*B (pure, no constant): mmul(A,B) - A - B
static El nmul(const El& x, const El& y) {
    uint8_t A[128], B[128], R[128];
    El r = mmul(x, y);
    unpack(r, R, NM, BITS); unpack(x, A, NM, BITS); unpack(y, B, NM, BITS);
    for (int i = 0; i < NM; i++) R[i] = (R[i] + 2 * P - A[i] - B[i]) % P;
    return pack(R, NM, BITS);
}
static El nadd(const El& x, const El& y) {
    uint8_t A[128], B[128];
    unpack(x, A, NM, BITS); unpack(y, B, NM, BITS);
    for (int i = 0; i < NM; i++) A[i] = (A[i] + B[i]) % P;
    return pack(A, NM, BITS);
}
static El minv(const El& x) {  // (1+A)^-1 = sum_k (-A)^k
    El m = mneg(x), pw = m, R = m;
    for (int k = 2; k <= Cc; k++) { pw = nmul(pw, m); R = nadd(R, pw); }
    return R;
}
// matrices: element packs a11 a12 (32 bits each) in e[0] and a21 a22 in e[1] (N < 2^31)
static inline void munp(const El& e, int* m) { for (int i = 0; i < 4; i++) m[i] = (int)((e[i >> 1] >> (32 * (i & 1))) & 0xFFFFFFFFULL); }
static inline El mcanon(int* m) {
    if (PROJ) {
        int ng[4];
        for (int i = 0; i < 4; i++) ng[i] = (N - m[i]) % N;
        if (lexicographical_compare(ng, ng + 4, m, m + 4)) for (int i = 0; i < 4; i++) m[i] = ng[i];
    }
    El e{0, 0};
    for (int i = 0; i < 4; i++) e[i >> 1] |= (u64)m[i] << (32 * (i & 1));
    return e;
}
static El xmul(const El& x, const El& y) {
    int a[4], b[4], r[4];
    munp(x, a); munp(y, b);
    r[0] = (int)(((long long)a[0] * b[0] + (long long)a[1] * b[2]) % N);
    r[1] = (int)(((long long)a[0] * b[1] + (long long)a[1] * b[3]) % N);
    r[2] = (int)(((long long)a[2] * b[0] + (long long)a[3] * b[2]) % N);
    r[3] = (int)(((long long)a[2] * b[1] + (long long)a[3] * b[3]) % N);
    return mcanon(r);
}
static El xinv(const El& x) {  // det = 1: inverse = adjugate
    int a[4], r[4];
    munp(x, a);
    r[0] = a[3]; r[1] = (N - a[1]) % N; r[2] = (N - a[2]) % N; r[3] = a[0];
    return mcanon(r);
}
static El ONE;
static inline El MUL(const El& x, const El& y) { return MODE == 0 ? mmul(x, y) : xmul(x, y); }
static inline El INV(const El& x) { return MODE == 0 ? minv(x) : xinv(x); }
// ---------------- hash table (open addressing, one table, side in the tag byte) ----------------
struct Key { El u, v; };
static inline bool keq(const Key& a, const Key& b) { return a.u == b.u && a.v == b.v; }
static inline u64 khash(const Key& k) {
    u64 h = k.u[0] * 0x9E3779B97F4A7C15ULL;
    h ^= (k.u[1] + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL; h ^= h >> 29;
    h ^= (k.v[0] + 0x165667B19E3779F9ULL) * 0x9E3779B97F4A7C15ULL; h ^= h >> 31;
    h ^= (k.v[1] + 0x27D4EB2F165667C5ULL) * 0xC2B2AE3D27D4EB4FULL; h ^= h >> 33;
    return h;
}
static vector<Key> TK; static vector<uint8_t> TD;  // TD: 0 = empty, else 1 + (side << 7) + depth
static u64 TMASK; static size_t TCOUNT;
static void tinit(size_t cap) { size_t c = 1; while (c < cap) c <<= 1; TK.assign(c, Key{}); TD.assign(c, 0); TMASK = c - 1; TCOUNT = 0; }
// returns pointer to tag; inserted = true if new
static uint8_t* tfind(const Key& k, bool insert, uint8_t tag, bool& inserted) {
    u64 i = khash(k) & TMASK;
    inserted = false;
    while (TD[i]) {
        if (keq(TK[i], k)) return &TD[i];
        i = (i + 1) & TMASK;
    }
    if (!insert) return nullptr;
    TK[i] = k; TD[i] = tag; TCOUNT++; inserted = true;
    return &TD[i];
}
static El GA, GB, GAi, GBi;
static void nbrs(const Key& s, vector<Key>& out) {
    out.clear();
    El u = s.u, v = s.v, iu = INV(u), iv = INV(v);
    out.push_back({iu, v}); out.push_back({u, iv}); out.push_back({v, u});
    out.push_back({MUL(u, v), v}); out.push_back({MUL(u, iv), v});
    out.push_back({u, MUL(v, u)}); out.push_back({u, MUL(v, iu)});
    El g[4] = {GA, GAi, GB, GBi}, gi[4] = {GAi, GA, GBi, GB};
    for (int k = 0; k < 4; k++) { out.push_back({MUL(MUL(gi[k], u), g[k]), v}); out.push_back({u, MUL(MUL(gi[k], v), g[k])}); }
}
static El word(const string& w) {
    El r = ONE;
    for (char ch : w) r = MUL(r, ch == 'x' ? GA : ch == 'X' ? GAi : ch == 'y' ? GB : GBi);
    return r;
}
int main(int argc, char** argv) {
    int ai = 1;
    string spec = argv[ai++];
    if (spec == "magnus") {
        MODE = 0; P = atoi(argv[ai++]); Cc = atoi(argv[ai++]);
        NM = (1 << (Cc + 1)) - 2; BITS = 1; while ((1 << BITS) < P) BITS++;
        if (NM * BITS > 128 || Cc > 7) { fprintf(stderr, "too large\n"); return 1; }
        for (int k = 1; k <= Cc + 1; k++) OFFS[k] = (1 << k) - 2;
        ONE = El{0, 0};
        uint8_t c[128] = {0};
        c[OFFS[1] + 0] = 1; GA = pack(c, NM, BITS); c[OFFS[1] + 0] = 0;
        c[OFFS[1] + 1] = 1; GB = pack(c, NM, BITS);
    } else if (spec == "mat") {
        MODE = 1; N = atoi(argv[ai++]); PROJ = atoi(argv[ai++]);
        if (N < 2) { fprintf(stderr, "N out of range\n"); return 1; }  // any int N >= 2: products < 2^62
        int m[4];
        for (int i = 0; i < 4; i++) m[i] = (int)(((atoll(argv[ai++]) % N) + N) % N);
        GA = mcanon(m);
        for (int i = 0; i < 4; i++) m[i] = (int)(((atoll(argv[ai++]) % N) + N) % N);
        GB = mcanon(m);
        int one[4] = {1, 0, 0, 1};
        ONE = mcanon(one);
        int a[4], b[4];
        munp(GA, a); munp(GB, b);
        if ((((long long)a[0] * a[3] - (long long)a[1] * a[2]) % N + N) % N != 1 || (((long long)b[0] * b[3] - (long long)b[1] * b[2]) % N + N) % N != 1) {
            fprintf(stderr, "det != 1\n"); return 1;
        }
    } else { fprintf(stderr, "unknown spec\n"); return 1; }
    size_t maxs = (size_t)(atof(argv[ai++]) * 1e6);
    GAi = INV(GA); GBi = INV(GB);
    if (!(MUL(GA, GAi) == ONE) || !(MUL(GB, GBi) == ONE) || !(MUL(GAi, GA) == ONE)) { fprintf(stderr, "inverse check failed\n"); return 1; }
    tinit((size_t)(maxs * 1.45) + 1024);
    string name, w0, w1;
    while (cin >> name >> w0 >> w1) {
        Key S{word(w0), word(w1)}, T{GA, GB};
        if (keq(S, T)) { printf("BIDIR2 %s d 0\n", name.c_str()); fflush(stdout); continue; }
        fill(TD.begin(), TD.end(), 0); TCOUNT = 0;
        bool ins;
        tfind(S, true, 1 + 0, ins); tfind(T, true, 1 + 128, ins);
        vector<Key> FA{S}, FB{T}, nb, NF;
        int rA = 0, rB = 0; long long res = -1; bool capped = false;
        while (res < 0) {
            bool expandA = FA.size() <= FB.size();
            auto& F = expandA ? FA : FB;
            int side = expandA ? 0 : 1;
            int& r = expandA ? rA : rB;
            NF.clear();
            for (auto& s : F) {
                nbrs(s, nb);
                for (auto& t : nb) {
                    uint8_t* tg = tfind(t, true, (uint8_t)(1 + (side << 7) + (r + 1)), ins);
                    if (!ins) {
                        int tside = (*tg - 1) >> 7, tdep = (*tg - 1) & 127;
                        if (tside != side) { res = (long long)r + 1 + tdep; break; }
                    } else NF.push_back(t);
                }
                if (res >= 0) break;
                // stop inside a layer once the state cap is passed; the bound below then uses only the
                // completed radii rA, rB (research-e Lemma 6), and the table load stays below 1/1.45
                if (TCOUNT > maxs) { capped = true; break; }
            }
            if (res >= 0) break;
            if (capped) break;
            r++;
            F.swap(NF);
            if (F.empty()) { res = -2; break; }
            if (TCOUNT > maxs) { capped = true; break; }
        }
        if (capped) printf("BIDIR2 %s d >= %d (radii %d %d, states %zu)\n", name.c_str(), rA + rB + 1, rA, rB, TCOUNT);
        else if (res == -2) printf("BIDIR2 %s d inf (component exhausted, states %zu)\n", name.c_str(), TCOUNT);
        else printf("BIDIR2 %s d %lld (radii %d %d, states %zu)\n", name.c_str(), res, rA, rB, TCOUNT);
        fflush(stdout);
    }
    return 0;
}
