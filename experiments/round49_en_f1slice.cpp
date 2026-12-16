// Round 49, track en (research/round-49-en.md §1): the exact f1 slice of E(n).
//
// f1 = Fam(W_E, [R_n]), W_E = xyXYYYXYYYXyxyyy, R_n = x^n y X^(n-1) y.  A cyclic word V is an f1-partner iff
// phi(V) is conjugate in Q = Z/5 * Z/2 = <a> * <b> to phi(R_n)^eps and p(V) - q(V) = -eps (Round 48 Lemma 4.3), where
// phi: x -> a^3 b a^2 b a^3 b, y -> b a^2 (Round 48 §4.1).  Since V -> V^-1 swaps eps, the slice up to rotation and
// inversion is the set of cyclic words with eps = +1: phi(V) ~ phi(R_n) = T (cyclic normal form, 2M syllables, weight
// K = 18n - 23) and p - q = -1.  This program enumerates all of them with |V| <= C.
//
// Method (exhaustiveness: research/round-49-en.md §1.2, Lemma 1.1 "clean cut" and Lemma 1.2 "prefix invariant"):
//  * Lemma 1.1: if 3C < K (C = 2n + 22, n >= 8), every such V has a rotation V' (cut at a letter boundary) whose linear
//    normal form N(V') is "clean": a rotation tau of T, or a^j tau[1..2M-1] a^k with a^(j+k) = tau[0] (split a-syllable).
//  * Lemma 1.2: for every prefix P of such a V', N(P) = A z with A a prefix of N(V') except that the last syllable of A
//    may be a partial a-power, and
//       (a) loss(P) + 6 f(P) + 2 w(z) <= 9C - K          (loss = sum of letter weights - weight of N(P); f = # y^{+-1})
//       (b) w(z) + K - w(A) <= 9 (C - |P|).
//  * The DFS runs over freely reduced words, keeps N(P) as a stack, and for every phase (rotation of T) the set of phases
//    whose target matches the stack bottom (bitsets M[k]); it prunes when (a) or (b) fails for the best phase, and
//    records every prefix whose normal form is clean-complete with p - q = -1 and v_last != v_1^-1 (cyclically reduced).
//    Every recorded word is a partner by construction; it is re-tested independently by experiments/round48_en_f1test.py.
// Output: the slice (canonical = least rotation, letters x < X < y < Y as 'x','X','y','Y' in this order) one per line,
// and statistics.  usage: ./f1slice n C OUTFILE [D [RCCAP]]   (D = 0 switches the return-cost bound off)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <string>
#include <vector>
#include <unordered_set>
#include <unordered_map>
#include <algorithm>
#include <map>
#include <array>
using namespace std;

static const int MAXS = 1024;     // stack capacity (syllables); asserted
static const int NWMAX = 8;       // up to 512 phases
static int NW;                    // words per bitset
typedef uint64_t BS[NWMAX];

// syllables: 1..4 = a^k, 5 = b
static int wt[6] = {0, 1, 2, 2, 1, 1};
static inline bool isA(int s) { return s >= 1 && s <= 4; }
static const int IMG[4][6] = {{3, 5, 2, 5, 3, 5}, {5, 2, 5, 3, 5, 2}, {5, 2, 0, 0, 0, 0}, {3, 5, 0, 0, 0, 0}};
static const int IMGLEN[4] = {6, 6, 2, 2};
static const int LW[4] = {9, 9, 3, 3};
static const char LCH[4] = {'x', 'X', 'y', 'Y'};
static const int PQ[4] = {1, -1, -1, 1};   // contribution to p - q

static int n, Ccap, K, LT, BUD;
static vector<int> T;                      // target cyclic normal form, length LT
static vector<vector<array<uint64_t, NWMAX>>> Bits;   // Bits[k][s]
static vector<array<uint64_t, NWMAX>> Flex;            // Flex[k]
static array<uint64_t, NWMAX> Tfirst[6];   // phases with T[phi0] == s

static int st[MAXS];
static int h = 0;                 // stack height
static int Wst = 0;               // weight of stack
static uint64_t M[MAXS + 2][NWMAX];
static int PW[MAXS + 2];          // prefix weights
static int word[256];
static int t = 0, fcnt = 0, loss = 0, pqs = 0;
static unordered_set<string> found;
static long long nodes = 0, hits = 0;
static map<int, long long> nodesByDepth;

static inline bool nonempty(const uint64_t *b) { for (int i = 0; i < NW; i++) if (b[i]) return true; return false; }
static inline bool meets(const uint64_t *a, const uint64_t *b) { for (int i = 0; i < NW; i++) if (a[i] & b[i]) return true; return false; }

static inline void recompute_from(int lo) {
    // M[k+1], PW[k+1] for k = lo .. h-1
    for (int k = lo; k < h; k++) {
        int s = st[k];
        if (k <= LT) { const auto &bk = Bits[k][s]; for (int i = 0; i < NW; i++) M[k + 1][i] = M[k][i] & bk[i]; }
        else for (int i = 0; i < NW; i++) M[k + 1][i] = 0;
        PW[k + 1] = PW[k] + wt[s];
    }
}

// push the image of letter l; returns the lowest stack index that was modified or removed
static inline int push_letter(int l) {
    int lo = h;
    for (int j = 0; j < IMGLEN[l]; j++) {
        int s = IMG[l][j];
        if (h > 0 && (isA(st[h - 1]) == isA(s))) {
            if (!isA(s)) { Wst -= 1; h--; if (h < lo) lo = h; }
            else {
                int e = (st[h - 1] + s) % 5; Wst -= wt[st[h - 1]];
                if (h - 1 < lo) lo = h - 1;
                if (e == 0) h--; else { st[h - 1] = e; Wst += wt[e]; }
            }
        } else {
            if (h >= MAXS) { fprintf(stderr, "FATAL: stack overflow\n"); exit(4); }
            st[h++] = s; Wst += wt[s];
        }
    }
    return lo;
}

static string canon(const int *w, int m) {
    string s(m, ' ');
    for (int i = 0; i < m; i++) s[i] = LCH[w[i]];
    // least rotation in the order x < X < y < Y: map to 'a'..'d' for comparison
    string key(m, ' ');
    for (int i = 0; i < m; i++) key[i] = "abcd"[w[i]];
    int best = 0;
    for (int r = 1; r < m; r++) {
        for (int i = 0; i < m; i++) {
            char c1 = key[(r + i) % m], c2 = key[(best + i) % m];
            if (c1 != c2) { if (c1 < c2) best = r; break; }
        }
    }
    string out(m, ' ');
    for (int i = 0; i < m; i++) out[i] = s[(best + i) % m];
    return out;
}

static void check_complete() {
    if (pqs != -1) return;
    if (t >= 2 && (word[t - 1] ^ 1) == word[0]) return;   // not cyclically reduced
    bool ok = false;
    if (h == LT) {
        // exact rotation: phases in M[LT] with T[phi0] == st[0]
        ok = meets(M[LT], Tfirst[st[0]].data());
    } else if (h == LT + 1 && isA(st[0]) && isA(st[LT])) {
        int c = (st[0] + st[LT]) % 5;
        if (c != 0) ok = meets(M[LT + 1], Tfirst[c].data());
    }
    if (ok) { hits++; found.insert(canon(word, t)); }
}

// ---- Return cost (Lemma 1.3 of the report).  RC(rho, l) = min { loss(S) + 6 f(S) : S freely reduced, first letter
// != l^-1, the normal form N(S) has the prefix rho }.  If N(P) = A z and the suffix S of V' cancels z, then N(S) has the
// prefix z^-1, hence the prefix rho = (top D syllables of z)^-1, so loss(S) + 6 f(S) >= RC(rho, l).  Computed exactly up
// to RCCAP by branch and bound (bound in rc_dfs: the part above the first mismatch must be cancelled, and the mismatching
// syllable merged or cancelled); values above RCCAP are stored as RCCAP + 1 (still a valid lower bound).
static int RCCAP = 60;
static int RCD = 10;
static unordered_map<uint64_t, int> rcmemo;
static int rc_rho[64], rc_len, rc_best;
static int rc_st[512], rc_h, rc_W;
static long long rc_calls = 0, rc_nodes = 0;
static void rc_dfs(int last, int cost) {
    rc_nodes++;
    int m = rc_h < rc_len ? rc_h : rc_len, j = 0;
    while (j < m && rc_st[j] == rc_rho[j]) j++;
    if (j == rc_len) { if (cost < rc_best) rc_best = cost; return; }
    // Lower bound for every extension S U that reaches the prefix rho (report §1.3, Lemma 1.3): if the stack disagrees with
    // rho at index j < rc_h, the reduction of N(S) N(U) must cancel the part Y above j (junction loss 2 w(Y)) and then either
    // merge syllable j into rho[j] (loss w(s) + w(r - s) - w(r) >= 0, same factor only) or cancel it and go deeper (>= 2 w(s)).
    // (Round 49 fix: an earlier version charged 2 w(s) in both cases, which is not valid for merges; results unchanged.)
    int hw = 0, mlb = 0;
    if (j < rc_h) {
        for (int i = j + 1; i < rc_h; i++) hw += wt[rc_st[i]];
        int s = rc_st[j], r = rc_rho[j];
        mlb = 2 * wt[s];
        if (isA(s) && isA(r)) { int d = ((r - s) % 5 + 5) % 5, m1 = wt[s] + wt[d] - wt[r]; if (m1 < mlb) mlb = m1; }
    }
    if (cost + 2 * hw + mlb >= rc_best) return;
    for (int l = 0; l < 4; l++) {
        if (last >= 0 && (last ^ 1) == l) continue;
        int add = (l >= 2) ? 6 : 0;
        if (cost + add >= rc_best) continue;
        int h0 = rc_h, W0 = rc_W, sv[8], base = h0 - 6 < 0 ? 0 : h0 - 6;
        for (int i = base; i < h0; i++) sv[i - base] = rc_st[i];
        for (int jj = 0; jj < IMGLEN[l]; jj++) {
            int s = IMG[l][jj];
            if (rc_h > 0 && (isA(rc_st[rc_h - 1]) == isA(s))) {
                if (!isA(s)) { rc_W -= 1; rc_h--; }
                else { int e = (rc_st[rc_h - 1] + s) % 5; rc_W -= wt[rc_st[rc_h - 1]]; if (e == 0) rc_h--; else { rc_st[rc_h - 1] = e; rc_W += wt[e]; } }
            } else { if (rc_h >= 500) { fprintf(stderr, "FATAL: rc stack\n"); exit(4); } rc_st[rc_h++] = s; rc_W += wt[s]; }
        }
        int dl = LW[l] - (rc_W - W0);
        rc_dfs(l, cost + add + dl);
        rc_h = h0; rc_W = W0;
        for (int i = base; i < h0; i++) rc_st[i] = sv[i - base];
    }
}
static int RC(const int *rho, int len, int l) {
    if (len == 0) return 0;
    uint64_t key = (uint64_t)(l + 1) | ((uint64_t)len << 3);
    for (int i = 0; i < len; i++) key |= (uint64_t)rho[i] << (8 + 3 * i);
    auto it = rcmemo.find(key);
    if (it != rcmemo.end()) return it->second;
    rc_calls++;
    for (int i = 0; i < len; i++) rc_rho[i] = rho[i];
    rc_len = len; rc_best = RCCAP + 1; rc_h = 0; rc_W = 0;
    rc_dfs(l, 0);
    rcmemo[key] = rc_best;
    return rc_best;
}
static inline int inv_syl(int s) { return s == 5 ? 5 : 5 - s; }

static void dfs() {
    for (int l = 0; l < 4; l++) {
        if (t > 0 && (word[t - 1] ^ 1) == l) continue;      // freely reduced
        if (t + 1 > Ccap) return;
        if (l >= 2 && fcnt + 1 > 36) continue;
        // save
        int h0 = h, W0 = Wst, sv[8], base = h0 - 6 < 0 ? 0 : h0 - 6;
        for (int i = base; i < h0; i++) sv[i - base] = st[i];
        int lo = push_letter(l);
        recompute_from(lo);
        word[t++] = l; if (l >= 2) fcnt++; pqs += PQ[l];
        int sumLW = loss + 0; (void)sumLW;
        // loss of the prefix: total letter weight - Wst
        int oldloss = loss;
        loss = loss + LW[l] - (Wst - W0);
        nodes++;
        // best match
        int ks = h;
        while (ks > 0 && !nonempty(M[ks])) ks--;
        int kA = ks;
        if (ks < h && isA(st[ks]) && ks <= LT && meets(M[ks], Flex[ks].data())) kA = ks + 1;
        int wA = PW[kA];
        int wz = Wst - wA;
        bool okp = (loss + 6 * fcnt + 2 * wz <= BUD) && (wz + K - wA <= 9 * (Ccap - t));
        if (okp && h > kA && RCD > 0) {
            int D = h - kA < RCD ? h - kA : RCD, rho[64];
            for (int i = 0; i < D; i++) rho[i] = inv_syl(st[h - 1 - i]);
            int extra = RC(rho, D, l);
            okp = (loss + 6 * fcnt + 2 * wz + extra <= BUD);
        }
        if (okp) {
            check_complete();
            dfs();
        }
        // restore
        t--; if (l >= 2) fcnt--; pqs -= PQ[l]; loss = oldloss;
        h = h0; Wst = W0;
        for (int i = base; i < h0; i++) st[i] = sv[i - base];
        if (lo < base) { fprintf(stderr, "FATAL: undo window\n"); exit(4); }
        recompute_from(lo);
    }
}

// reduction helpers for computing T
static vector<int> reduce_lin(const vector<int> &w) {
    vector<int> s;
    for (int x : w) {
        if (!s.empty() && isA(s.back()) == isA(x)) {
            if (!isA(x)) s.pop_back();
            else { int e = (s.back() + x) % 5; s.pop_back(); if (e) s.push_back(e); }
        } else s.push_back(x);
    }
    return s;
}
static vector<int> cycred(vector<int> s) {
    while (s.size() >= 2 && isA(s.front()) == isA(s.back())) {
        if (!isA(s.front())) { s.erase(s.begin()); s.pop_back(); }
        else {
            int e = (s.front() + s.back()) % 5; s.erase(s.begin()); s.pop_back();
            if (e) s.insert(s.begin(), e);
        }
    }
    return s;
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "--rctest")) {
        // unit test of RC (experiments/round49_en_f1checks.py rcbrute): stdin lines "l len s0 s1 ...", prints RC(rho, l)
        if (argc > 2) RCCAP = atoi(argv[2]);
        int l, len;
        while (scanf("%d %d", &l, &len) == 2) {
            int rho[64];
            for (int i = 0; i < len; i++) if (scanf("%d", &rho[i]) != 1) return 1;
            printf("%d\n", RC(rho, len, l));
        }
        return 0;
    }
    if (argc < 4) { fprintf(stderr, "usage: %s n C OUTFILE [D [RCCAP]]  |  %s --rctest [RCCAP]\n", argv[0], argv[0]); return 1; }
    n = atoi(argv[1]); Ccap = atoi(argv[2]);
    if (argc > 4) RCD = atoi(argv[4]);
    if (argc > 5) RCCAP = atoi(argv[5]);
    if (RCD > 18) { fprintf(stderr, "FATAL: RCD <= 18\n"); return 1; }
    // T = cyclic normal form of phi(R_n), R_n = x^n y X^(n-1) y
    vector<int> img;
    auto app = [&](int l) { for (int j = 0; j < IMGLEN[l]; j++) img.push_back(IMG[l][j]); };
    for (int i = 0; i < n; i++) app(0);
    app(2);
    for (int i = 0; i < n - 1; i++) app(1);
    app(2);
    T = cycred(reduce_lin(img));
    LT = T.size();
    K = 0; for (int s : T) K += wt[s];
    BUD = 9 * Ccap - K;
    if (K != 18 * n - 23) { fprintf(stderr, "FATAL: K = %d != 18n - 23\n", K); return 2; }
    if (!(3 * Ccap < K)) { fprintf(stderr, "FATAL: the clean-cut lemma needs 3C < K (C = %d, K = %d)\n", Ccap, K); return 2; }
    NW = (LT + 63) / 64;
    if (NW > NWMAX) { fprintf(stderr, "FATAL: too many phases\n"); return 2; }
    // Bits
    Bits.assign(LT + 1, vector<array<uint64_t, NWMAX>>(6));
    Flex.assign(LT + 1, array<uint64_t, NWMAX>());
    for (int k = 0; k <= LT; k++) for (int s = 0; s < 6; s++) for (int i = 0; i < NWMAX; i++) Bits[k][s][i] = 0;
    for (int k = 0; k <= LT; k++) for (int i = 0; i < NWMAX; i++) Flex[k][i] = 0;
    for (int s = 0; s < 6; s++) for (int i = 0; i < NWMAX; i++) Tfirst[s][i] = 0;
    for (int p = 0; p < LT; p++) {
        int s0 = T[p];
        Tfirst[s0][p >> 6] |= 1ULL << (p & 63);
        for (int s = 1; s <= 5; s++) {
            // k = 0: flexible a-power, exact b
            if ((isA(s) && isA(s0)) || (s == 5 && s0 == 5)) Bits[0][s][p >> 6] |= 1ULL << (p & 63);
            // k = LT: final split remainder (a-syllable) if T[p] is an a-syllable
            if (isA(s) && isA(s0)) Bits[LT][s][p >> 6] |= 1ULL << (p & 63);
        }
        if (isA(s0)) { Flex[0][p >> 6] |= 1ULL << (p & 63); Flex[LT][p >> 6] |= 1ULL << (p & 63); }
        for (int k = 1; k < LT; k++) {
            int sk = T[(p + k) % LT];
            Bits[k][sk][p >> 6] |= 1ULL << (p & 63);
            if (isA(sk)) Flex[k][p >> 6] |= 1ULL << (p & 63);
        }
    }
    for (int i = 0; i < NW; i++) M[0][i] = 0;
    for (int p = 0; p < LT; p++) M[0][p >> 6] |= 1ULL << (p & 63);
    PW[0] = 0;
    printf("# n = %d, cap C = %d, key: %d syllables, weight K = %d = 18n - 23, budget 9C - K = %d\n", n, Ccap, LT, K, BUD);
    dfs();
    vector<string> out(found.begin(), found.end());
    sort(out.begin(), out.end(), [](const string &a, const string &b) { return a.size() != b.size() ? a.size() < b.size() : a < b; });
    FILE *fo = fopen(argv[3], "w");
    for (auto &s : out) fprintf(fo, "%s\n", s.c_str());
    fclose(fo);
    map<int, int> byLen, byY;
    for (auto &s : out) { byLen[s.size()]++; int y = 0; for (char c : s) if (c == 'y' || c == 'Y') y++; byY[y]++; }
    printf("# DFS nodes %lld, complete prefixes %lld, slice words (up to rotation and inversion) %zu\n", nodes, hits, out.size());
    printf("# return-cost table: D = %d, cap %d, entries %zu, searches %lld, search nodes %lld\n", RCD, RCCAP, rcmemo.size(), rc_calls, rc_nodes);
    printf("# by length:"); for (auto &kv : byLen) printf(" %d:%d", kv.first, kv.second); printf("\n");
    printf("# by number of y-letters:"); for (auto &kv : byY) printf(" %d:%d", kv.first, kv.second); printf("\n");
    return 0;
}
