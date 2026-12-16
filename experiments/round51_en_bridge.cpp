// Round 51 en (experiments/round51_en_bridge.cpp): minimal cost of a *bridge* (research/round-51-en.md §1.4).
// A bridge for the stretch letter s (s = x: P = phi(x) = a3 b a2 b a3 b; s = X: P = phi(X) = b a2 b a3 b a2) is a non-empty
// freely reduced word B such that in s B s both copies of s are literal: the reduction of phi(B), started on a base whose top
// is the last syllable of P, never touches the base, and its normal form is exactly P^j (j >= 0); and no letter s of B is
// literal (B contains no literal copy of s; in particular B != s^j).  Cost(B) = loss(B) + 6 #(y-letters) = 9e + 9f - 9j.
// Output: for every j the minimal cost of a bridge with N(B) = P^j among those of cost <= BUDGET (exact branch and bound),
// with a witness, and the overall minimum.
// Bounds used (each a valid lower bound on the cost of every completion):
//  (i)  junk bound: the stack must become a prefix of P^inf; every entry above the matched prefix must be removed (an entry of
//       current weight w costs >= 2w to remove, triangle inequality), except that the first mismatching a-syllable may be
//       corrected by merges (cost >= |s| + |r - s| - |r|);
//  (ii) intact bound: every intact letter s on the stack must later be touched, which needs every entry above its top
//       syllable removed (>= 2 w(above)) and one more merge or cancellation (>= 1).
// usage: round51_en_bridge x|X BUDGET [MAXLET]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <string>
using namespace std;
static const int IMG[4][6] = {{3,5,2,5,3,5},{5,2,5,3,5,2},{5,2,0,0,0,0},{3,5,0,0,0,0}};
static const int IMGLEN[4] = {6,6,2,2};
static const int LW[4] = {9,9,3,3};
static const int wt[6] = {0,1,2,2,1,1};
static inline bool isA(int s){ return s>=1 && s<=4; }
static int S_LET, BUDGET, MAXLET = 60;
static int P[6];
static int st[4096], org[4096], h = 0;          // stack above the base; org = letter index (or -1 once merged)
static bool intact[512];                        // intact[i]: letter i is s and none of its syllables touched so far
static int word[512], wl = 0;
static long long nodes = 0;
static int best[64]; static string wit[64];
static const char *LET = "xXyY";

static int lower_bound(int cost) {
    // matched prefix of P^inf
    int k = 0;
    while (k < h && st[k] == P[k % 6]) k++;
    int junk = 0;
    if (k < h) {
        int s = st[k], r = P[k % 6];
        int m1 = 2 * wt[s];
        if (isA(s) && isA(r)) { int d = ((r - s) % 5 + 5) % 5; int m2 = wt[s] + wt[d] - wt[r]; if (m2 < m1) m1 = m2; }
        junk = m1;
        for (int i = k + 1; i < h; i++) junk += 2 * wt[st[i]];
    }
    // lowest intact letter s
    int itb = 0;
    for (int i = 0; i < h; i++) {
        int o = org[i];
        if (o >= 0 && intact[o]) {      // first syllable of the lowest intact letter (its six syllables are st[i..i+5])
            int above = 0;
            for (int t = i + 6; t < h; t++) above += wt[st[t]];
            itb = 2 * above + 1;
            break;
        }
    }
    return cost + (junk > itb ? junk : itb);
}

static void record(int cost) {
    // final: stack == P^j exactly, no intact letter s
    if (h % 6) return;
    for (int i = 0; i < h; i++) if (st[i] != P[i % 6]) return;
    for (int i = 0; i < wl; i++) if (intact[i]) return;
    int j = h / 6;
    if (j >= 64) return;
    if (word[wl - 1] == (S_LET ^ 1)) return;     // s B s must be freely reduced
    if (cost < best[j]) {
        best[j] = cost; wit[j] = "";
        for (int i = 0; i < wl; i++) wit[j] += LET[word[i]];
    }
}

// dfs on the accumulated (letter weight + 6f) value; cost = acc - w(stack)
void dfs_c(int acc) {
    int w = 0; for (int i = 0; i < h; i++) w += wt[st[i]];
    int cost = acc - w;
    nodes++;
    if (wl > 0) record(cost);
    if (wl >= MAXLET) return;
    for (int l = 0; l < 4; l++) {
        if (wl == 0 && l == (S_LET ^ 1)) continue;
        if (wl > 0 && (word[wl - 1] ^ 1) == l) continue;
        int h0 = h; static int svs[64][4096], sos[64][4096]; static bool svi[64][512];
        int dep = wl;
        memcpy(svs[dep], st, sizeof(int) * h0); memcpy(sos[dep], org, sizeof(int) * h0);
        memcpy(svi[dep], intact, sizeof(bool) * (wl + 1));
        int c = acc + LW[l] + (l >= 2 ? 6 : 0);
        int idx = wl; word[wl++] = l; intact[idx] = (l == S_LET);
        bool ok = true;
        for (int q = 0; q < IMGLEN[l]; q++) {
            int s = IMG[l][q];
            if (h == 0) {
                if (isA(s) == isA(P[5])) { ok = false; break; }
                st[h] = s; org[h] = idx; h++;
            } else if (isA(st[h - 1]) == isA(s)) {
                intact[idx] = false;
                int o = org[h - 1]; if (o >= 0) intact[o] = false;
                if (!isA(s)) { h--; }
                else { int e = (st[h - 1] + s) % 5; if (e == 0) h--; else { st[h - 1] = e; org[h - 1] = -1; } }
            } else { st[h] = s; org[h] = idx; h++; }
        }
        if (ok) {
            int w2 = 0; for (int i = 0; i < h; i++) w2 += wt[st[i]];
            if (lower_bound(c - w2) <= BUDGET) dfs_c(c);
        }
        wl--; h = h0; memcpy(st, svs[dep], sizeof(int) * h0); memcpy(org, sos[dep], sizeof(int) * h0);
        memcpy(intact, svi[dep], sizeof(bool) * (wl + 1));
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s x|X BUDGET [MAXLET]\n", argv[0]); return 1; }
    S_LET = (argv[1][0] == 'x') ? 0 : 1;
    BUDGET = atoi(argv[2]);
    if (argc > 3) MAXLET = atoi(argv[3]);
    if (MAXLET > 63) MAXLET = 63;
    for (int i = 0; i < 6; i++) P[i] = IMG[S_LET][i];
    for (int j = 0; j < 64; j++) best[j] = 1 << 29;
    dfs_c(0);
    printf("# bridge search: s = %s, budget %d, max letters %d, DFS nodes %lld\n", argv[1], BUDGET, MAXLET, nodes);
    int mn = 1 << 29, mj = -1;
    for (int j = 0; j < 64; j++) if (best[j] < (1 << 29)) {
        printf("j=%d (N(B) = P^%d): min cost %d, witness %s (%zu letters)\n", j, j, best[j], wit[j].c_str(), wit[j].size());
        if (best[j] < mn) { mn = best[j]; mj = j; }
    }
    if (mj >= 0) printf("minimum over j: %d (j = %d)\n", mn, mj);
    else printf("no bridge of cost <= %d\n", BUDGET);
    return 0;
}
