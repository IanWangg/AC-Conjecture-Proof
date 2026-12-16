// Round 52 en (research/round-52-en.md §1.1): Round 50's segment-cost tables c+(l), c-(l) recomputed by a different
// algorithm -- a final-word dynamic programme over creators, merges and excursions with excursion costs from a
// context-free fixpoint -- written from the definitions (research/round-50-en.md §1.3), not from round50_en_xfree.cpp.
//
// Definitions.  Syllables a^1..a^4 (codes 1..4), b (5); weights 1,2,2,1 and 1.  Images x = a3 b a2 b a3 b,
// X = b a2 b a3 b a2, y = b a2, Y = a3 b.  Stretch letter s (x or X), P = image of s, phase p0, F = P^inf[p0 ..].
// A segment (suffix of a letter image starting with a syllable of the type of F[0], full letters, prefix of a letter
// image; consecutive letters not inverse) is valid for l if its left-to-right reduction is F[0..l-1] and no letter s
// is unexcused intact (six syllables pushed as new entries, never touched); excused (MODE 1): first or last letter of
// the segment, or between y and Y (Y and y).  cost = loss + 6 * #(y-letters, a partial first letter included).
// c(l) = least cost of a valid segment; only costs <= B are reported.
//
// Decomposition (proved in the report, §1.1): reduce a segment whose result is F[0..l-1].  Let c_k be the input
// syllable that creates the entry of F[k] (c_0 = the first syllable of a minimal segment, which loses nothing by
// starting there).  Between c_k and c_{k+1} (and after c_{l-1}) the input consists of *excursions* -- syllable strings
// that are pushed above F[k] and removed again without touching it -- and *merges* into F[k] (a-syllables, the value
// of the entry never becoming 1 on the way).  An excursion over a base of factor f is a concatenation of primitives;
// a primitive starts with a syllable u of the other factor and *kills* it: for u = b, an excursion over a b-base and
// then a cancelling b; for u = a^v, excursions over an a-base alternating with merging a-syllables until the value is 1.
// cost = total input weight + 6 f - w(F[0..l-1]).  A letter s is intact iff all six of its syllables are creators
// (for X also: no merge into its last syllable).  So
//   (1) Ex_f(p, p'), Kill_b(q, p'), Kill_a(q, v, p') (input positions p, p', q) are the least fixpoint of the grammar
//       above (positive costs; Bellman-Ford iteration to stability, values capped at B + 1);
//   (2) a Dijkstra over (k, value of the top entry, next position, flags of the current letter) builds F syllable by
//       syllable and records c(k + 1) whenever the top entry is complete.
// Positions: (letter, index) with index >= 1 (inside a letter), or (letter, 0, previous letter).
// usage: round52_en_costgram x|X B MODE      (report: B = 221, MODE 1 and 0)
//        round52_en_costgram x|X B bridge JMAX   (bridge table of Round 51 Lemma 1.5, j = 0..JMAX, costs <= B)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <queue>
#include <tuple>
#include <algorithm>
#include <cstdint>
using namespace std;
static const int WT[6] = {0, 1, 2, 2, 1, 1};
static const int IMG[4][6] = {{3,5,2,5,3,5}, {5,2,5,3,5,2}, {5,2,0,0,0,0}, {3,5,0,0,0,0}};
static const int LEN[4] = {6, 6, 2, 2};
static inline bool isA(int s) { return s >= 1 && s <= 4; }
static inline int fac(int s) { return isA(s) ? 0 : 1; }      // 0 = a-factor, 1 = b-factor
static int SL, B, MODE, INF;
// ---------------------------------------------------------------- positions
struct Pos { int l, i, prev; };              // prev only for i == 0 (0..3), -1 otherwise
static vector<Pos> POS; static int NP;
static int pid[4][6][5];                      // pid[l][i][prev+1]
static int sy(int p) { return IMG[POS[p].l][POS[p].i]; }
// next positions after reading the syllable at p, with transition cost (+6 entering a y-letter)
static vector<vector<pair<int,int>>> NXT;
static void buildPos() {
    memset(pid, -1, sizeof pid);
    for (int l = 0; l < 4; l++) {
        for (int pr = 0; pr < 4; pr++) { if ((pr ^ 1) == l) continue; pid[l][0][pr + 1] = POS.size(); POS.push_back({l, 0, pr}); }
        for (int i = 1; i < LEN[l]; i++) { pid[l][i][0] = POS.size(); POS.push_back({l, i, -1}); }
    }
    NP = POS.size(); NXT.assign(NP, {});
    for (int p = 0; p < NP; p++) {
        int l = POS[p].l, i = POS[p].i;
        if (i + 1 < LEN[l]) NXT[p].push_back({pid[l][i + 1][0], 0});
        else for (int l2 = 0; l2 < 4; l2++) { if ((l ^ 1) == l2) continue; NXT[p].push_back({pid[l2][0][l + 1], l2 >= 2 ? 6 : 0}); }
    }
}
// ---------------------------------------------------------------- excursion grammar
static vector<int> EX[2];                       // EX[f][p*NP+p2]
static vector<int> KB;                          // KB[q*NP+p2]
static vector<int> KA;                          // KA[(q*5+v)*NP+p2], v = 1..4
static vector<int> PR[2];                       // PR[f][p*NP+p2]: primitive over base factor f starting at p
static inline int add(int a, int b) { int s = a + b; return s > INF ? INF : s; }
static void grammar() {
    for (int f = 0; f < 2; f++) { EX[f].assign(NP * NP, INF); PR[f].assign(NP * NP, INF); for (int p = 0; p < NP; p++) EX[f][p * NP + p] = 0; }
    KB.assign(NP * NP, INF); KA.assign(NP * 5 * NP, INF);
    bool changed = true; int it = 0;
    while (changed) {
        changed = false; it++;
        // Kill_b(q, p2) = min_{q'} Ex_b(q, q') + [sy(q') = b] (w(b) + trans(q' -> p2))
        for (int q = 0; q < NP; q++) for (int q1 = 0; q1 < NP; q1++) {
            int e = EX[1][q * NP + q1]; if (e >= INF || sy(q1) != 5) continue;
            for (auto& nx : NXT[q1]) { int c = add(e, WT[5] + nx.second); int& t = KB[q * NP + nx.first]; if (c < t) { t = c; changed = true; } }
        }
        // Kill_a(q, v, p2) = min_{q'} Ex_a(q, q') + [sy(q') = a^s] (w(a^s) + trans + (v+s == 0 ? 0 : Kill_a(next, v+s, p2)))
        for (int q = 0; q < NP; q++) for (int v = 1; v <= 4; v++) for (int q1 = 0; q1 < NP; q1++) {
            int e = EX[0][q * NP + q1]; if (e >= INF || !isA(sy(q1))) continue;
            int s = sy(q1), v2 = (v + s) % 5;
            for (auto& nx : NXT[q1]) {
                int base = add(e, WT[s] + nx.second);
                if (v2 == 0) { int& t = KA[(q * 5 + v) * NP + nx.first]; if (base < t) { t = base; changed = true; } }
                else for (int p2 = 0; p2 < NP; p2++) {
                    int k = KA[(nx.first * 5 + v2) * NP + p2]; if (k >= INF) continue;
                    int c = add(base, k); int& t = KA[(q * 5 + v) * NP + p2]; if (c < t) { t = c; changed = true; }
                }
            }
        }
        // Prim_f(p, p2): u = sy(p) of factor != f, then kill it
        for (int f = 0; f < 2; f++) for (int p = 0; p < NP; p++) {
            int u = sy(p); if (fac(u) == f) continue;
            for (auto& nx : NXT[p]) for (int p2 = 0; p2 < NP; p2++) {
                int k = isA(u) ? KA[(nx.first * 5 + u) * NP + p2] : KB[nx.first * NP + p2]; if (k >= INF) continue;
                int c = add(WT[u] + nx.second, k); int& t = PR[f][p * NP + p2]; if (c < t) { t = c; changed = true; }
            }
        }
        // Ex_f(p, p2) = min_{p1} Ex_f(p, p1) + Prim_f(p1, p2)
        for (int f = 0; f < 2; f++) for (int p = 0; p < NP; p++) for (int p1 = 0; p1 < NP; p1++) {
            int e = EX[f][p * NP + p1]; if (e >= INF) continue;
            for (int p2 = 0; p2 < NP; p2++) {
                int r = PR[f][p1 * NP + p2]; if (r >= INF) continue;
                int c = add(e, r); int& t = EX[f][p * NP + p2]; if (c < t) { t = c; changed = true; }
            }
        }
    }
    int mn[2] = {INF, INF};
    for (int f = 0; f < 2; f++) for (int p = 0; p < NP; p++) for (int p2 = 0; p2 < NP; p2++) if (p != p2) mn[f] = min(mn[f], EX[f][p * NP + p2]);
    fprintf(stderr, "grammar fixpoint after %d sweeps; least nonempty excursion cost over an a-base %d, over a b-base %d\n", it, mn[0], mn[1]);
}
// ---------------------------------------------------------------- main DP
static int P6[6];
// state: k (index of the top final entry), v (its current value), p (next position), cand (current letter is s, all
// syllables so far creators), prevL (letter before the current letter, 4 = none), first (current letter is the
// segment's first letter), pendX (an unexcused all-creator X whose last syllable is the top entry; a merge clears it,
// a new creator would make it intact: forbidden).
static const int KMAX = 80;
static inline int skey(int k, int v, int p, int cand, int prevL, int first, int pendX) {
    return ((((((k * 6 + v) * NP + p) * 2 + cand) * 5 + prevL) * 2 + first) * 2 + pendX);
}

// ---------------------------------------------------------------- bridge mode (Round 51 Lemma 1.5)
// A bridge for s: a non-empty freely reduced word B such that in s B s both copies of s are literal: the reduction of
// B on a base whose top is the last syllable of P never touches the base and ends with exactly P^j (j >= 0, phase 0),
// and no letter s of B is literal.  cost = input weight + 6 f - 9 j.  Decomposition as above with the base as the
// entry F[-1] (no merges into it), creators of P^j[0..6j-1], and no exceptions for literal letters s (MODE 0).
// B ends after the group of the last entry of P^j, possibly followed by an excursion over it (B consists of full
// letters); its last letter is followed by s (free reduction: it is not s^{-1}).
static void bridgeMode(int JMAX) {
    int base = P6[5], fb = fac(base);
    auto F = [&](int k) { return P6[k % 6]; };
    vector<int> best(JMAX + 1, -1);
    int KM = 6 * JMAX + 6;
    int NS = (KM + 2) * 6 * NP * 2 * 5 * 2 * 2;
    vector<int> dist(NS, INT32_MAX);
    auto key = [&](int k, int v, int p, int cand, int prevL, int pendX) { return skey(k + 1, v, p, cand, prevL, 0, pendX); };
    typedef tuple<int,int,int,int,int,int,int> T;   // cost, k, v, p, cand, prevL, pendX
    priority_queue<T, vector<T>, greater<T>> pq;
    vector<int> wpre(KM + 2, 0); for (int k = 0; k <= KM; k++) wpre[k + 1] = wpre[k] + WT[F(k)];
    auto lossnow = [&](int cost, int k, int v) { return k < 0 ? cost : cost - wpre[k] - WT[v]; };
    long long nst = 0;
    // j = 0: B is a non-empty excursion over the base, from the start position (l, 0, s) to the position (s, 0, prev)
    for (int l = 0; l < 4; l++) {
        if ((l ^ 1) == SL) continue;
        int p0 = pid[l][0][SL + 1]; if (p0 < 0) continue;
        int c0 = (l >= 2) ? 6 : 0;
        for (int pr = 0; pr < 4; pr++) {
            int pe = pid[SL][0][pr + 1]; if (pe < 0) continue;      // the letter before the final s is pr != s^{-1}
            for (int p1 = 0; p1 < NP; p1++) {
                int e = EX[fb][p0 * NP + p1], r = PR[fb][p1 * NP + pe]; if (e >= INF || r >= INF) continue;
                int c = c0 + e + r; if (c > B) continue;
                if (best[0] < 0 || c < best[0]) best[0] = c;
            }
        }
    }
    // j >= 1
    auto advance = [&](int cost, int k, int v, int q, int cand, int prevL, int pendX) {
        if (lossnow(cost, k, v) > B) return;
        int l = POS[q].l, i = POS[q].i;
        bool letterEnds = (i + 1 == LEN[l]);
        for (auto& nx : NXT[q]) {
            int p2 = nx.first, c2 = cost + nx.second;
            int ncand = cand, nprev = prevL, npend = pendX;
            if (letterEnds) {
                if (cand) { if (SL == 0) continue; else npend = 1; }     // a literal s inside B is not allowed
                ncand = (POS[p2].l == SL) ? 1 : 0; nprev = l;
            }
            if (lossnow(c2, k, v) > B) continue;
            int kk = key(k, v, p2, ncand, nprev, npend);
            if (c2 < dist[kk]) { dist[kk] = c2; pq.push(T(c2, k, v, p2, ncand, nprev, npend)); }
        }
    };
    for (int l = 0; l < 4; l++) {
        if ((l ^ 1) == SL) continue;
        int p0 = pid[l][0][SL + 1]; if (p0 < 0) continue;
        int c0 = (l >= 2) ? 6 : 0;
        int kk = key(-1, base, p0, l == SL ? 1 : 0, SL, 0);
        if (c0 < dist[kk]) { dist[kk] = c0; pq.push(T(c0, -1, base, p0, l == SL ? 1 : 0, SL, 0)); }
    }
    while (!pq.empty()) {
        auto [cost, k, v, p, cand, prevL, pendX] = pq.top(); pq.pop();
        if (cost != dist[key(k, v, p, cand, prevL, pendX)]) continue;
        nst++;
        int f = (k < 0) ? fb : fac(F(k));
        // end of B: the top entry complete, 6j entries, then a (possibly empty) excursion over the top entry up to a
        // letter boundary followed by s, i.e. to the position (s, 0, prev) with prev != s^{-1}.  An unexcused
        // all-creator X whose last syllable is the top entry (pendX) would stay literal: not allowed.
        if (k >= 0 && v == F(k) && (k + 1) % 6 == 0 && pendX == 0) {
            int j = (k + 1) / 6;
            for (int pr = 0; pr < 4; pr++) {
                int pe = pid[SL][0][pr + 1]; if (pe < 0) continue;
                int e = EX[f][p * NP + pe]; if (e >= INF) continue;
                int c = cost + e - 9 * j;
                if (j <= JMAX && c <= B && (best[j] < 0 || c < best[j])) best[j] = c;
            }
        }
        for (int p1 = 0; p1 < NP; p1++) {
            int e = EX[f][p * NP + p1]; if (e > B) continue;
            int c1 = cost + e;
            if (lossnow(c1, k, v) > B) continue;
            int cc = cand, pl = prevL;
            if (p1 != p) { if (POS[p1].i > 0) cc = 0; else { cc = (POS[p1].l == SL) ? 1 : 0; pl = POS[p1].prev; } }
            int s = sy(p1);
            if (k >= 0 && isA(s) && f == 0) {                     // merge into F[k] (never into the base)
                int v2 = (v + s) % 5;
                if (v2 != 0) advance(c1 + WT[s], k, v2, p1, 0, pl, 0);
            }
            if (v == (k < 0 ? base : F(k)) && k + 1 < KM && fac(s) != f && (s == F(k + 1) || (isA(s) && isA(F(k + 1))))) {
                if (pendX) continue;
                int ccand = cc; if (POS[p1].i == 0) ccand = (POS[p1].l == SL) ? 1 : 0;
                advance(c1 + WT[s], k + 1, s, p1, ccand, pl, 0);
            }
        }
    }
    printf("round52_en_costgram bridge mode: stretch %c budget %d, states %lld\n", SL ? 'X' : 'x', B, nst);
    for (int j = 0; j <= JMAX; j++) { if (best[j] >= 0) printf("j=%d: min cost %d\n", j, best[j]); else printf("j=%d: no bridge of cost <= %d\n", j, B); }
}
int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: round52_en_costgram x|X B MODE   |   round52_en_costgram x|X B bridge JMAX\n"); return 1; }
    SL = argv[1][0] == 'x' ? 0 : 1; B = atoi(argv[2]); MODE = atoi(argv[3]); INF = 1 << 28;
    bool bridge = (argv[3][0] == 'b');
    for (int i = 0; i < 6; i++) P6[i] = IMG[SL][i];
    buildPos();
    INF = B + 300;     // values above B + 300 are never needed: every cost is >= 0 and we prune at B (see below)
    grammar();
    if (bridge) { bridgeMode(argc > 4 ? atoi(argv[4]) : 10); return 0; }
    vector<int> best(KMAX + 1, -1); int maxlen = 0; long long nstates = 0;
    for (int ph = 0; ph < 6; ph++) {
        auto F = [&](int k) { return P6[(ph + k) % 6]; };
        vector<int> wpre(KMAX + 2, 0); for (int k = 0; k <= KMAX; k++) wpre[k + 1] = wpre[k] + WT[F(k)];
        // dist over states; cost = input weight + 6 f so far; pruning: cost - w(F[0..k-1]) - w(v) > B (the loss so far
        // plus 6 f never decreases)
        int NS = (KMAX + 1) * 6 * NP * 2 * 5 * 2 * 2;
        vector<int> dist(NS, INT32_MAX);
        typedef tuple<int,int,int,int,int,int,int,int> T;   // cost, k, v, p, cand, prevL, first, pendX
        priority_queue<T, vector<T>, greater<T>> pq;
        auto lossnow = [&](int cost, int k, int v) { return cost - wpre[k] - WT[v]; };
        auto recordIf = [&](int cost, int k, int v) {
            if (v != F(k)) return;
            int c = cost - wpre[k + 1];
            if (c > B) return;
            if (best[k + 1] < 0 || c < best[k + 1]) best[k + 1] = c;
            if (k + 1 > maxlen) maxlen = k + 1;
        };
        // after reading syllable at position q (main syllable: creator or merge), with letter flags updated:
        // record if complete, then move to the next position(s), resolving an all-creator s letter that ends here.
        auto advance = [&](int cost, int k, int v, int q, int cand, int prevL, int first, int pendX) {
            if (lossnow(cost, k, v) > B) return;
            int l = POS[q].l, i = POS[q].i;
            bool letterEnds = (i + 1 == LEN[l]);
            // record: the segment may end here (the current letter is then the last letter; an all-creator s ending here
            // is excused in MODE 1; one not ending here is not intact)
            if (pendX == 0) {
                bool okEnd = true;
                if (cand && letterEnds && MODE == 0) okEnd = false;   // MODE 0: an intact s is never allowed
                if (okEnd) recordIf(cost, k, v);
            }
            for (auto& nx : NXT[q]) {
                int p2 = nx.first, c2 = cost + nx.second;
                int ncand = cand, nprev = prevL, nfirst = first, npend = pendX;
                if (letterEnds) {
                    int l2 = POS[p2].l;
                    if (cand) {
                        bool exc = (MODE == 1) && (first || (prevL == 2 && l2 == 3) || (prevL == 3 && l2 == 2));
                        if (!exc) { if (SL == 0) continue; else npend = 1; }
                    }
                    ncand = (l2 == SL) ? 1 : 0; nprev = l; nfirst = 0;
                }
                if (lossnow(c2, k, v) > B) continue;
                int key = skey(k, v, p2, ncand, nprev, nfirst, npend);
                if (c2 < dist[key]) { dist[key] = c2; pq.push(T(c2, k, v, p2, ncand, nprev, nfirst, npend)); }
            }
        };
        // start: creator of F[0] at any position whose syllable has the type of F[0]
        for (int p = 0; p < NP; p++) {
            int s = sy(p);
            if (!(s == F(0) || (isA(s) && isA(F(0))))) continue;
            // a start letter has no predecessor: use one representative position (l, 0, prev) per letter l (prev is
            // not used by the first letter: its excuse is "first letter", and NXT does not depend on prev)
            if (POS[p].i == 0 && pid[POS[p].l][0][POS[p].prev + 1] != p) continue;
            if (POS[p].i == 0) { int firstprev = -1; for (int pr = 0; pr < 4; pr++) if (pid[POS[p].l][0][pr + 1] >= 0) { firstprev = pr; break; } if (POS[p].prev != firstprev) continue; }
            int l = POS[p].l, c0 = WT[s] + (l >= 2 ? 6 : 0);
            int cand = (l == SL && POS[p].i == 0) ? 1 : 0;
            advance(c0, 0, s, p, cand, 4, 1, 0);
        }
        while (!pq.empty()) {
            auto [cost, k, v, p, cand, prevL, first, pendX] = pq.top(); pq.pop();
            if (cost != dist[skey(k, v, p, cand, prevL, first, pendX)]) continue;
            nstates++;
            int f = fac(F(k));
            for (int p1 = 0; p1 < NP; p1++) {
                int e = EX[f][p * NP + p1]; if (e > B) continue;   // an excursion's cost is part of the final cost
                int c1 = cost + e;
                if (lossnow(c1, k, v) > B) continue;
                // flags after the excursion: if nonempty and p is inside a letter, that letter has a non-creator syllable;
                // if p1 is inside a letter and the excursion is nonempty, that letter started inside the excursion
                int cc = cand, pl = prevL, fi = first;
                if (p1 != p) {
                    if (POS[p1].i > 0) { cc = 0; }
                    else { cc = (POS[p1].l == SL) ? 1 : 0; pl = POS[p1].prev; fi = 0; }
                    if (POS[p].i > 0 && POS[p1].i > 0) cc = 0;
                }   // empty excursion: the flags are those of the state (set by the transition into p)
                int s = sy(p1);
                // (merge) into F[k]
                if (isA(s) && f == 0) {
                    int v2 = (v + s) % 5;
                    if (v2 != 0) {
                        int c2 = c1 + WT[s];
                        // a merge syllable is not a creator (its letter is not intact); a pending X is touched
                        advance(c2, k, v2, p1, 0, pl, fi, 0);
                    }
                }
                // (create) F[k+1]
                if (v == F(k) && k + 1 < KMAX && fac(s) != f && (s == F(k + 1) || (isA(s) && isA(F(k + 1))))) {
                    if (pendX) continue;
                    int c2 = c1 + WT[s];
                    int ccand = cc;
                    if (POS[p1].i == 0) ccand = (POS[p1].l == SL) ? 1 : 0;
                    advance(c2, k + 1, s, p1, ccand, pl, fi, 0);
                }
            }
        }
    }
    printf("round52_en_costgram stretch %c B=%d MODE=%d positions=%d states=%lld maxlen=%d\n", SL ? 'X' : 'x', B, MODE, NP, nstates, maxlen);
    printf("min cost by length:"); for (int i = 1; i <= maxlen; i++) if (best[i] >= 0) printf(" %d:%d", i, best[i]); printf("\n");
    return 0;
}
