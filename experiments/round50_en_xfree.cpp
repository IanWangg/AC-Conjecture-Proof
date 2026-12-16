// Round 50 en (experiments/round50_en_xfree.cpp): local search for stretch segments without a good literal stretch letter.
// See research/round-50-en.md §1.  Usage: round50_en_xfree x|X B KCAP RCD MODE   (report runs: B=221 KCAP=90 RCD=10 MODE=1).
// MODE 0: every literal stretch letter is forbidden; MODE 1: a literal stretch letter is excused if it is the first or the
// last letter of the segment or sits between y and Y (or Y and y), i.e. only *good* literal letters are forbidden.
// A segment Sigma_R (suffix of a letter image, full letter images, prefix of a letter image; consecutive letters
// not inverse) whose reduction is a factor R of P^inf (P = phi(x), resp. phi(X)) containing no literal stretch letter.
// Cost = loss(Sigma_R) + 6 * #(y-letters).  Output: the maximal |R| (syllables) over all such segments with cost <= B,
// and the minimal cost per length.  Exact branch and bound with (i) the junk bound 2 w(z) + RC'(rho), (ii) the
// intact-letter bound, (iii) dominance memo on the state (phi0, min(k, KCAP), d, z, last letter).
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;
static const int IMG[4][6] = {{3,5,2,5,3,5},{5,2,5,3,5,2},{5,2,0,0,0,0},{3,5,0,0,0,0}};
static const int IMGLEN[4] = {6,6,2,2};
static const int LW[4] = {9,9,3,3};
static int wt[6] = {0,1,2,2,1,1};
static inline bool isA(int s){ return s>=1 && s<=4; }
static inline int inv_syl(int s) { return s == 5 ? 5 : 5 - s; }
static int P[6]; static int SL; static int B; static int MODE = 0; static int KCAP = 90; static int RCD = 12; static int RCCAP = 240;
// ---------------- RC': min cost of a segment (full letters, then optionally a prefix of a letter image) whose reduced
// image has prefix rho; first letter != l^-1.  Branch and bound with the same bound as round49 (valid for prefixes too).
static unordered_map<string, int> rcmemo;
static int rc_rho[64], rc_len, rc_best; static int rc_st[1024], rc_h;
static long long rc_nodes = 0;
static int rc_lb(int cost) {
    int m = rc_h < rc_len ? rc_h : rc_len, j = 0;
    while (j < m && rc_st[j] == rc_rho[j]) j++;
    if (j == rc_len) return -1; // reached
    int hw = 0, mlb = 0;
    if (j < rc_h) {
        for (int i = j + 1; i < rc_h; i++) hw += wt[rc_st[i]];
        int s = rc_st[j], r = rc_rho[j];
        mlb = 2 * wt[s];
        if (isA(s) && isA(r)) { int d = ((r - s) % 5 + 5) % 5, m1 = wt[s] + wt[d] - wt[r]; if (m1 < mlb) mlb = m1; }
    }
    return cost + 2 * hw + mlb;
}
static void rc_dfs(int last, int cost) {
    rc_nodes++;
    for (int l = 0; l < 4; l++) {
        if (last >= 0 && (last ^ 1) == l) continue;
        int add = (l >= 2) ? 6 : 0;
        if (cost + add >= rc_best) continue;
        int h0 = rc_h, sv[8], base = h0 - 6 < 0 ? 0 : h0 - 6;
        for (int i = base; i < h0; i++) sv[i - base] = rc_st[i];
        int c = cost + add; bool cont = true;
        for (int jj = 0; jj < IMGLEN[l]; jj++) {
            int s = IMG[l][jj];
            if (rc_h > 0 && (isA(rc_st[rc_h - 1]) == isA(s))) {
                if (!isA(s)) { c += 2; rc_h--; }
                else { int e = (rc_st[rc_h - 1] + s) % 5; c += wt[rc_st[rc_h-1]] + wt[s]; if (e == 0) rc_h--; else { rc_st[rc_h - 1] = e; c -= wt[e]; } }
            } else { rc_st[rc_h++] = s; }
            int lb = rc_lb(c);
            if (lb < 0) { if (c < rc_best) rc_best = c; cont = false; break; } // prefix reached (stop allowed mid-letter)
            if (lb >= rc_best) { cont = false; break; }
        }
        if (cont) rc_dfs(l, c);
        rc_h = h0; for (int i = base; i < h0; i++) rc_st[i] = sv[i - base];
    }
}
struct RCM { int lb; int ex; };
static unordered_map<string, RCM> rcm2;
// true iff RC'(rho, l) <= t
static bool RCok(const int *rho, int len, int l, int t) {
    if (len == 0) return t >= 0;
    if (t < 0) return false;
    string key; key.push_back((char)(l + 1)); for (int i = 0; i < len; i++) key.push_back((char)rho[i]);
    auto it = rcm2.find(key);
    if (it != rcm2.end()) {
        if (it->second.ex >= 0) return it->second.ex <= t;
        if (it->second.lb > t) return false;
    }
    for (int i = 0; i < len; i++) rc_rho[i] = rho[i];
    rc_len = len; rc_best = t + 1; rc_h = 0; rc_dfs(l, 0);
    RCM r; if (rc_best <= t) { r.ex = rc_best; r.lb = rc_best; } else { r.ex = -1; r.lb = t + 1; }
    rcm2[key] = r; return r.ex >= 0;
}
// ---------------- main search
struct E { int s, li, si; };
static E st[8192]; static int h = 0;
static int word[2048]; static int nl = 0;
static long long nodes = 0, memohits = 0, nlcapHits = 0; static int maxnl = 0;
static int best = -1; static int bestCost[8192];
static int phi0;
static int dlow = -1; // stack index of the top syllable (b) of the lowest intact stretch letter, or -1
static unordered_map<string, vector<pair<int,int>>> memo;
static vector<int> bestWord; static int bestPhi = -1;
static inline void pushSyl(int s, int li, int si, int &dloss) {
    if (h > 0 && isA(st[h-1].s) == isA(s)) {
        if (!isA(s)) { dloss += 2; h--; }
        else {
            int e = (st[h-1].s + s) % 5; dloss += wt[st[h-1].s] + wt[s];
            if (e == 0) h--; else { st[h-1].s = e; st[h-1].li = -1; st[h-1].si = -1; dloss -= wt[e]; }
        }
    } else { st[h].s = s; st[h].li = li; st[h].si = si; h++; }
    if (h > 8000) { fprintf(stderr, "overflow\n"); exit(3); }
}
static int K_, KK_, WZ_;
static void matchInfo() {
    int k = 0; while (k < h && st[k].s == P[(phi0 + k) % 6]) k++;
    int kk = k; if (k < h && isA(st[k].s) && isA(P[(phi0 + k) % 6])) kk = k + 1;
    int wz = 0; for (int i = kk; i < h; i++) wz += wt[st[i].s];
    K_ = k; KK_ = kk; WZ_ = wz;
}
static bool junkOK(int last, int cost) {
    int len = h - KK_; if (len <= 0) return true;
    int D = len < RCD ? len : RCD; int rho[64];
    for (int i = 0; i < D; i++) rho[i] = inv_syl(st[h - 1 - i].s);
    return RCok(rho, D, last, B - cost - 2 * WZ_);
}
static bool intactLB(int cost) {
    if (dlow < 0) return true;
    if (dlow >= h) { return true; }
    int above = 0; for (int i = dlow + 1; i < h; i++) above += wt[st[i].s];
    return cost + 2 * (above + 1) <= B;
}
static void updIntactAfterPop() { if (dlow >= 0 && dlow >= h) dlow = -1; else if (dlow >= 0 && !(st[dlow].li >= 0 && st[dlow].si == 5)) dlow = -1; }
static bool topIntactOf(int li) {
    if (h < 6) return false;
    int p = h - 6;
    if (st[p].li != li || st[p].si != 0 || word[li] != SL) return false;
    for (int t = 0; t < 6; t++) if (st[p+t].li != li || st[p+t].si != t) return false;
    return true;
}
static void checkNewIntact() {
    if (MODE != 0) return;              // MODE 1: decided when the next letter is known (resolvePending)
    if (K_ < h) return;
    if (topIntactOf(nl - 1) && dlow < 0) dlow = h - 1;
}
// MODE 1: before pushing letter l, decide the status of the previous letter if it is an intact stretch letter on top
static void resolvePending(int l) {
    if (MODE == 0 || nl == 0) return;
    int li = nl - 1;
    if (!topIntactOf(li)) return;
    bool excused = (li == 0) || (word[li-1] >= 2 && (word[li-1] ^ 1) == l);
    if (!excused) { matchInfo(); if (K_ == h && dlow < 0) dlow = h - 1; }
}
static bool topIntact() {
    if (h < 6) return false;
    int p = h - 6; int li = st[p].li;
    if (li < 0 || st[p].si != 0 || word[li] != SL) return false;
    for (int t = 0; t < 6; t++) if (st[p+t].li != li || st[p+t].si != t) return false;
    return true;
}
static void record(int cost) {
    if (K_ == h && dlow < 0 && (MODE == 1 || !topIntact())) {
        if (h > best) { best = h; bestWord.assign(word, word + nl); bestPhi = phi0; }
        if (bestCost[h] < 0 || cost < bestCost[h]) bestCost[h] = cost;
    }
}
static bool dominated(int cost) {
    // key: phi0, min(K_,KCAP), dlow depth (relative to K_), junk string, last letter
    string key; key.reserve(16 + h - K_);
    key.push_back((char)phi0); int kc = K_ < KCAP ? K_ : KCAP; key.push_back((char)(kc & 127)); key.push_back((char)(kc >> 7));
    int dd = dlow < 0 ? 255 : (K_ - 1 - dlow); if (dd > 250) dd = 250; key.push_back((char)dd);
    key.push_back((char)word[nl-1]);
    if (MODE == 1) { int pend = topIntactOf(nl - 1) ? (nl >= 2 ? word[nl-2] : 4) : 5; key.push_back((char)(10 + pend)); }
    for (int i = K_; i < h; i++) key.push_back((char)st[i].s);
    auto &v = memo[key];
    for (auto &pr : v) if (pr.first <= cost && pr.second >= K_) { memohits++; return true; }
    // remove entries dominated by the new one
    vector<pair<int,int>> nv; for (auto &pr : v) if (!(cost <= pr.first && K_ >= pr.second)) nv.push_back(pr);
    nv.push_back({cost, K_}); v.swap(nv);
    return false;
}
static void dfs(int cost);
static void tryLetter(int l, int cost, int sFrom) {
    int c2 = cost + (l >= 2 ? 6 : 0);
    if (c2 > B) return;
    int h0 = h; int base = h0 - 6 < 0 ? 0 : h0 - 6; E sv[8];
    for (int i = base; i < h0; i++) sv[i - base] = st[i];
    int dlow0 = dlow;
    resolvePending(l);
    word[nl++] = l; nodes++; if (nl > maxnl) maxnl = nl;
    int dloss = 0; bool alive = true; int lowh = h0;
    for (int j = sFrom; j < IMGLEN[l] && alive; j++) {
        pushSyl(IMG[l][j], nl - 1, j, dloss);
        if (h < lowh) lowh = h;
        updIntactAfterPop();
        matchInfo();
        int c = c2 + dloss;
        if (c + 2 * WZ_ > B) { alive = false; break; }
        if (!intactLB(c)) { alive = false; break; }
        record(c);
    }
    if (alive) {
        checkNewIntact();
        int c = c2 + dloss;
        matchInfo();
        if (intactLB(c) && junkOK(l, c) && !dominated(c)) { if (nl < 2000) dfs(c); else nlcapHits++; }
    }
    nl--; h = h0; for (int i = base; i < h0; i++) st[i] = sv[i - base]; dlow = dlow0;
    if (lowh < base) { fprintf(stderr, "undo window\n"); exit(3); }
}
static void dfs(int cost) {
    for (int l = 0; l < 4; l++) {
        if (nl > 0 && (word[nl-1] ^ 1) == l) continue;
        tryLetter(l, cost, 0);
    }
}
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: round50_en_xfree x|X B [KCAP RCD MODE]\n"); return 1; }
    SL = (argv[1][0] == 'x') ? 0 : 1; B = atoi(argv[2]);
    if (argc > 3) KCAP = atoi(argv[3]);
    if (argc > 4) RCD = atoi(argv[4]);
    if (argc > 5) MODE = atoi(argv[5]);
    for (int i = 0; i < 6; i++) P[i] = IMG[SL][i];
    for (int i = 0; i < 8192; i++) bestCost[i] = -1;
    for (phi0 = 0; phi0 < 6; phi0++) {
        memo.clear();
        for (int l = 0; l < 4; l++)
            for (int s = 0; s < IMGLEN[l]; s++) {
                if (!(IMG[l][s] == P[phi0] || (isA(IMG[l][s]) && isA(P[phi0])))) continue;
                h = 0; nl = 0; dlow = -1;
                tryLetter(l, 0, s);
            }
    }
    printf("MODE=%d stretch %c B=%d KCAP=%d RCD=%d nodes=%lld memohits=%lld rcnodes=%lld rcmemo=%zu maxlen=%d\n", MODE, SL ? 'X' : 'x', B, KCAP, RCD, nodes, memohits, rc_nodes, rcm2.size(), best);
    printf("min cost by length:"); for (int i = 0; i <= best; i++) if (bestCost[i] >= 0) printf(" %d:%d", i, bestCost[i]); printf("\n");
    printf("max segment letters %d, depth-cap prunes %lld (must be 0), max length %d < KCAP %d (needed for the cap, see report)\n", maxnl, nlcapHits, best, KCAP);
    printf("witness phi0=%d word=", bestPhi); for (int c : bestWord) printf("%c", "xXyY"[c]); printf("\n");
    return 0;
}
