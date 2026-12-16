// Round 50 en (experiments/round50_en_xfree_plain.cpp): plain DFS version of round50_en_xfree.cpp (no memo, no return cost),
// used as an independent check at small budgets.  Usage: round50_en_xfree_plain x|X B MODE
// Local search: longest factor of P^inf (P = phi(x) or phi(X)) produced by a syllable segment Sigma_R
// (suffix of a letter image, full letter images, prefix of a letter image) with no literal letter of the
// stretch type (x for P+, X for P-), at cost (loss + 6 per y-letter) <= B.  Relaxations noted in the report.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
static const int IMG[4][6] = {{3,5,2,5,3,5},{5,2,5,3,5,2},{5,2,0,0,0,0},{3,5,0,0,0,0}};
static const int IMGLEN[4] = {6,6,2,2};
static int wt[6] = {0,1,2,2,1,1};
static inline bool isA(int s){ return s>=1 && s<=4; }
static int P[6]; static int SL; // stretch letter (0 = x or 1 = X)
static int B, MODE; // MODE 0: no literal stretch letter; 1: literal allowed if first/last letter of Sigma_R or isolated between y^{+-1}
struct E { int s, li, si; };
static E st[4096]; static int h = 0;
static int word[512]; static int nl = 0;
static long long nodes = 0;
static int best = -1; static int bestCost[4096];
static int phi0;
static vector<int> bestWord; static int bestPhi, bestS;
static int firstS;
// matched length: largest k with st[i].s == P[(phi0+i)%6] for i<k
static int matchLen[4097]; // incremental
static inline bool literalAt(int p) { // entries p..p+5 form an intact image of letter SL
    if (p < 0 || p + 6 > h) return false;
    int li = st[p].li; if (li < 0 || st[p].si != 0) return false;
    if (word[li] != SL) return false;
    for (int t = 0; t < 6; t++) if (st[p+t].li != li || st[p+t].si != t) return false;
    return true;
}
static int lowestIntact() { // lowest stack position of a literal stretch letter that is not excused
    for (int p = 0; p + 6 <= h; p++) {
        if (literalAt(p)) {
            int li = st[p].li;
            if (MODE == 1) {
                if (li == 0 || li == nl - 1) continue; // first / last letter of Sigma_R (relaxation)
                int a = word[li-1], b2 = (li + 1 < nl) ? word[li+1] : -1;
                if (a >= 2 && b2 >= 2 && (a ^ 1) == b2) continue; // isolated between y and Y (deletion not reduced)
                if (a >= 2 && b2 < 0) continue; // next letter unknown yet: may become isolated -> excuse for pruning
            }
            return p;
        }
    }
    return -1;
}
static inline void pushSyl(int s, int li, int si, int &dloss) {
    if (h > 0 && isA(st[h-1].s) == isA(s)) {
        if (!isA(s)) { dloss += 2; h--; }
        else {
            int e = (st[h-1].s + s) % 5; dloss += wt[st[h-1].s] + wt[s];
            if (e == 0) h--; else { st[h-1].s = e; st[h-1].li = -1; st[h-1].si = -1; dloss -= wt[e]; }
        }
    } else { st[h].s = s; st[h].li = li; st[h].si = si; h++; }
    if (h > 4000) { fprintf(stderr, "overflow\n"); exit(3); }
}
static int computeMatch() { int k = 0; while (k < h && st[k].s == P[(phi0 + k) % 6]) k++; return k; }
static bool evalState(int cost, bool canStop) {
    // returns false if pruned
    int k = computeMatch();
    int kk = k;
    if (k < h && isA(st[k].s) && isA(P[(phi0 + k) % 6])) kk = k + 1;
    int wz = 0; for (int i = kk; i < h; i++) wz += wt[st[i].s];
    if (cost + 2 * wz > B) return false;
    int p = lowestIntact();
    if (p >= 0) { int above = 0; for (int i = p + 6; i < h; i++) above += wt[st[i].s]; if (cost + 2 * (above + 1) > B) return false; }
    if (canStop && k == h && p < 0) {
        // MODE 1 at stop: the last letter is the last letter of Sigma_R; recheck excuses with full knowledge
        if (h > best) { best = h; bestWord.assign(word, word + nl); bestPhi = phi0; bestS = firstS; }
        if (h < 4096 && (bestCost[h] < 0 || cost < bestCost[h])) bestCost[h] = cost;
    }
    return true;
}
static void dfs(int cost) {
    for (int l = 0; l < 4; l++) {
        if (nl > 0 && (word[nl-1] ^ 1) == l) continue;
        int c2 = cost + (l >= 2 ? 6 : 0);
        if (c2 > B) continue;
        E sv[16]; int h0 = h; int base = h0 - 6 < 0 ? 0 : h0 - 6;
        for (int i = base; i < h0; i++) sv[i - base] = st[i];
        word[nl++] = l; nodes++;
        int dloss = 0; bool alive = true; int lowh = h0;
        for (int j = 0; j < IMGLEN[l] && alive; j++) {
            pushSyl(IMG[l][j], nl - 1, j, dloss);
            if (h < lowh) lowh = h;
            alive = evalState(c2 + dloss, true);
        }
        if (lowh < base) { fprintf(stderr, "undo window\n"); exit(3); }
        if (alive && nl < 500) dfs(c2 + dloss);
        nl--; h = h0; for (int i = base; i < h0; i++) st[i] = sv[i - base];
    }
}
int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: xfree x|X B MODE\n"); return 1; }
    SL = (argv[1][0] == 'x') ? 0 : 1; B = atoi(argv[2]); MODE = atoi(argv[3]);
    for (int i = 0; i < 6; i++) P[i] = IMG[SL][i];
    for (int i = 0; i < 4096; i++) bestCost[i] = -1;
    for (phi0 = 0; phi0 < 6; phi0++)
        for (int l = 0; l < 4; l++)
            for (int s = 0; s < IMGLEN[l]; s++) {
                // first letter l, starting at syllable s (s > 0: partial)
                if (IMG[l][s] != P[phi0]) { if (!(isA(IMG[l][s]) && isA(P[phi0]))) continue; }
                h = 0; nl = 0; word[nl++] = l; firstS = s;
                int c = (l >= 2 ? 6 : 0), dloss = 0; bool alive = true;
                for (int j = s; j < IMGLEN[l] && alive; j++) { pushSyl(IMG[l][j], 0, j, dloss); alive = evalState(c + dloss, true); }
                if (alive) dfs(c + dloss);
            }
    printf("stretch %c B=%d MODE=%d nodes=%lld maxlen=%d\n", SL ? 'X' : 'x', B, MODE, nodes, best);
    printf("min cost by length:"); for (int i = 0; i <= best; i++) if (bestCost[i] >= 0) printf(" %d:%d", i, bestCost[i]); printf("\n");
    printf("witness phi0=%d s=%d word=", bestPhi, bestS); for (int c : bestWord) printf("%c", "xXyY"[c]); printf("\n");
    return 0;
}
