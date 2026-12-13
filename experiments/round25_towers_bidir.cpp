// Round 25 (towers track): exact AC distance (research-e's 15 instructions) in research-e's finite
// 2-group P_c^{(2)} for c <= 6 by bidirectional breadth-first search (no full enumeration of pairs).
// P_c^{(2)} = image of F in the units of F_2<X,Y>/(degree > c), x -> 1+X, y -> 1+Y.  An element
// 1 + A is stored as the bit set of the monomials of A (degree k block: 2^k bits at offset 2^k - 2;
// monomial bit t = letter t, 0 = X, 1 = Y), so c <= 6 fits in 126 bits (unsigned __int128).
// Lemma (research-e, Lemma 6): if the balls of radii rA, rB about start and target are complete and
// disjoint the distance is >= rA + rB + 1; the first edge between the balls gives the exact distance.
// Usage: round25_towers_bidir c max_states_per_side_millions < presentations.txt   ("name w0 w1")
#include <bits/stdc++.h>
using namespace std;
typedef uint64_t u64;
typedef unsigned __int128 u128;
static int C;
static inline int OFF(int k) { return (1 << k) - 2; }
static inline u64 blk(u128 a, int k) { return (u64)(a >> OFF(k)) & ((k == 6) ? ~0ULL : ((1ULL << (1 << k)) - 1)); }
// product (1+A)(1+B) = 1 + A + B + AB
static inline u128 mul(u128 A, u128 B) {
    u128 R = A ^ B;
    for (int i = 1; i < C; i++) {
        u64 Ai = blk(A, i);
        if (!Ai) continue;
        for (int j = 1; i + j <= C; j++) {
            u64 Bj = blk(B, j);
            u64 acc = 0;
            while (Bj) {
                int m2 = __builtin_ctzll(Bj); Bj &= Bj - 1;
                acc ^= Ai << (m2 << i);
            }
            R ^= (u128)acc << OFF(i + j);
        }
    }
    return R;
}
static inline u128 inv(u128 A) {  // (1+A)^{-1} = 1 + A + A^2 + ... (char 2, A nilpotent of order <= C+1)
    u128 R = 0, P = 0;  // P = A^k as "1+P" representation is awkward; compute powers of A in algebra
    // work in the algebra: represent pure nilpotent elements N (no constant) by bitmasks; N1*N2 = AB part
    auto nmul = [&](u128 N1, u128 N2) { return mul(N1, N2) ^ N1 ^ N2; };  // (1+N1)(1+N2) - 1 - N1 - N2
    P = A; R = A;
    for (int k = 2; k <= C; k++) { P = nmul(P, A); R ^= P; }
    return R;  // 1 + R
}
struct Key { u128 a, b; bool operator==(const Key& o) const { return a == o.a && b == o.b; } };
struct KH { size_t operator()(const Key& k) const {
    u64 h = (u64)k.a * 0x9E3779B97F4A7C15ULL ^ ((u64)k.b + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
    h ^= (u64)(k.a >> 64) * 0x165667B19E3779F9ULL; h ^= ((u64)(k.b >> 64) + 0x27D4EB2F165667C5ULL) * 0x9E3779B97F4A7C15ULL;
    return h ^ (h >> 31); } };
static u128 GX, GY, GXi, GYi;
static void nbrs(const Key& s, vector<Key>& out) {
    out.clear();
    u128 u = s.a, v = s.b;
    u128 iu = inv(u), iv = inv(v);
    out.push_back({iu, v}); out.push_back({u, iv}); out.push_back({v, u});
    out.push_back({mul(u, v), v}); out.push_back({mul(u, iv), v});
    out.push_back({u, mul(v, u)}); out.push_back({u, mul(v, iu)});
    u128 g[4] = {GX, GXi, GY, GYi}, gi[4] = {GXi, GX, GYi, GY};
    for (int k = 0; k < 4; k++) { out.push_back({mul(mul(gi[k], u), g[k]), v}); out.push_back({u, mul(mul(gi[k], v), g[k])}); }
}
static u128 word(const string& w) {
    u128 r = 0;
    for (char ch : w) r = mul(r, ch == 'x' ? GX : ch == 'X' ? GXi : ch == 'y' ? GY : GYi);
    return r;
}
int main(int argc, char** argv) {
    C = atoi(argv[1]);
    size_t maxs = (size_t)(atof(argv[2]) * 1e6);
    if (C > 6) { fprintf(stderr, "c <= 6\n"); return 1; }
    GX = (u128)1 << (OFF(1) + 0); GY = (u128)1 << (OFF(1) + 1);
    GXi = inv(GX); GYi = inv(GY);
    // sanity: x * x^-1 = 1
    if (mul(GX, GXi) != 0 || mul(GY, GYi) != 0) { fprintf(stderr, "inverse failed\n"); return 1; }
    string name, w0, w1;
    while (cin >> name >> w0 >> w1) {
        Key S{word(w0), word(w1)}, T{GX, GY};
        if (S == T) { printf("BIDIR P_%d^(2) %s d 0\n", C, name.c_str()); continue; }
        unordered_map<Key, int, KH> VA, VB;  // visited with depth
        VA.reserve(1 << 22); VB.reserve(1 << 22);
        vector<Key> FA{S}, FB{T}, nb, NF;
        VA[S] = 0; VB[T] = 0;
        int rA = 0, rB = 0; long long res = -1; bool capped = false;
        while (res < 0) {
            bool expandA = FA.size() <= FB.size();
            auto& F = expandA ? FA : FB; auto& V = expandA ? VA : VB; auto& O = expandA ? VB : VA;
            int& r = expandA ? rA : rB;
            NF.clear();
            for (auto& s : F) {
                nbrs(s, nb);
                for (auto& t : nb) {
                    auto it = O.find(t);
                    if (it != O.end()) { res = (long long)r + 1 + it->second; break; }
                    if (V.emplace(t, r + 1).second) NF.push_back(t);
                }
                if (res >= 0) break;
            }
            if (res >= 0) break;
            r++;
            F.swap(NF);
            if (F.empty()) { res = -2; break; }
            if (VA.size() + VB.size() > maxs) { capped = true; break; }
        }
        if (capped) printf("BIDIR P_%d^(2) %s d >= %d (radii %d %d, states %zu)\n", C, name.c_str(), rA + rB + 1, rA, rB, VA.size() + VB.size());
        else if (res == -2) printf("BIDIR P_%d^(2) %s d inf\n", C, name.c_str());
        else printf("BIDIR P_%d^(2) %s d %lld (radii %d %d, states %zu)\n", C, name.c_str(), res, rA, rB, VA.size() + VB.size());
        fflush(stdout);
    }
    return 0;
}
