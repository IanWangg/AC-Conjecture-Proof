// Round 52 en (research/round-52-en.md §1.1): an independent second implementation of Round 50's segment-cost tables
// c+(l), c-(l) (research/round-50-en.md §1.3), written from the definitions, not from round50_en_xfree.cpp.
//
// Problem.  Q = Z/5 * Z/2, syllables a^1..a^4 (codes 1..4), b (code 5), weights |a^k| = min(k,5-k), |b| = 1.
// Letter images x = a3 b a2 b a3 b, X = b a2 b a3 b a2, y = b a2, Y = a3 b.  For the stretch letter s (x or X) with
// image P and a phase p0, a *segment* is: a suffix of a letter image whose first syllable has the type of P[p0]
// (equal, or both a-syllables), then full letter images, then optionally a proper prefix of a letter image;
// consecutive letters not mutually inverse.  It is reduced left to right on an empty stack; it is *valid for l* if the
// final stack is P^inf[p0 .. p0+l-1] and no letter s is "unexcused intact" at the end: intact = its six syllables were
// pushed as six new entries and never touched afterwards; excused (mode 1) = first or last letter of the segment, or
// between y and Y (or Y and y).  cost = loss (= weight in - weight out) + 6 * #(y-letters, partial ones included).
// Output: c(l) = minimal cost of a valid segment, among those with cost <= B, for every l.
//
// Algorithm (different from Round 50's depth-first branch and bound with dominance and return-cost memo):
// uniform-cost search (Dijkstra with a bucket queue over integer costs 0..B) on exact states
//   (K = matched length, junk = stack above the matched prefix, last letter, pending status of the top letter,
//    dlow = stack index of the top syllable of the lowest unexcused intact s in the matched prefix, or -1).
// The state determines the stack (P^inf[p0..p0+K-1] followed by the junk) and all future behaviour (see the report);
// states are merged only when equal.  Pruning (each discards only branches with no valid completion of cost <= B):
//   (J) junk: cost + 2 w(Z') + RT(Z') > B, Z' = junk without its first syllable when that syllable is an a-syllable at
//       an a-position of P (a merge may still correct it); RT = a lower bound for the cost of the remaining letters
//       whose reduced product must begin with Z'^{-1}: RT(rho) = exact minimal (loss + 6 f) over letter sequences whose
//       reduced product begins with the first min(|rho|, D) syllables of rho, from a table computed once by a separate
//       uniform-cost search (function rt_table), with the first-letter restriction ignored (a weaker, still valid bound);
//   (I) intact letter: dlow >= 0 and cost + 2 (w(entries above dlow) + 1) > B.
// usage: round52_en_costdij x|X B MODE [D [RTCAP]]  (MODE 1 = report mode; D = return-table depth, default 8;
//        RTCAP = cap of the return table, default 90: entries above it are used as RTCAP + 1, a valid lower bound)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
using namespace std;
typedef unsigned char u8;
static const int WT[6] = {0, 1, 2, 2, 1, 1};
static const vector<vector<int>> IMG = {{3,5,2,5,3,5}, {5,2,5,3,5,2}, {5,2}, {3,5}};
static inline bool isA(int s) { return s >= 1 && s <= 4; }
static inline int sinv(int s) { return s == 5 ? 5 : 5 - s; }
static int SL, B, MODE, D = 8;
static int P[6];

// ---------------------------------------------------------------- return table RT
// RT[rho] for every normal form rho of length 1..D (as a string of syllable codes): minimal loss + 6 f over letter
// sequences u (full letters, last one possibly a proper prefix) whose reduced product N(u) begins with rho.
// Computed by a uniform-cost search from the empty stack, recording the cost of every prefix (length <= D) of every
// stack met (also after proper prefixes of a letter).  A state whose entries above height D weigh wtop with
// cost + 2 wtop + 1 > RTCAP has its bottom D syllables fixed for every continuation of cost <= RTCAP (removing an entry
// of weight w costs >= 2w, touching one more >= 1), so it is recorded and not expanded.  Entries above RTCAP: "> RTCAP".
static unordered_map<string, int> RT;
static int RTCAP;
static void rt_table() {
    // state: stack (string of codes), last letter (0..3, 4 = none).  cost = loss + 6f so far.
    vector<vector<pair<string, int>>> bucket(RTCAP + 1);
    unordered_map<string, int> best;
    auto key = [](const string& st, int last) { string k = st; k.push_back((char)(10 + last)); return k; };
    best[key("", 4)] = 0; bucket[0].push_back({"", 4});
    long long nst = 0;
    for (int c = 0; c <= RTCAP; c++) {
        for (size_t qi = 0; qi < bucket[c].size(); qi++) {
            string st = bucket[c][qi].first; int last = bucket[c][qi].second;
            auto it = best.find(key(st, last)); if (it == best.end() || it->second < c) continue;
            nst++;
            // record every prefix of length 1..D of the current stack
            for (int j = 1; j <= (int)st.size() && j <= D; j++) {
                string r = st.substr(0, j); auto jt = RT.find(r);
                if (jt == RT.end() || jt->second > c) RT[r] = c;
            }
            for (int l = 0; l < 4; l++) {
                if (last < 4 && (last ^ 1) == l) continue;
                int cc = c + (l >= 2 ? 6 : 0);
                string s2 = st;
                for (size_t j = 0; j < IMG[l].size(); j++) {
                    int s = IMG[l][j];
                    if (!s2.empty() && isA(s2.back()) == isA(s)) {
                        int t = s2.back();
                        if (!isA(s)) { cc += 2; s2.pop_back(); }
                        else { int e = (t + s) % 5; cc += WT[t] + WT[s] - WT[e]; if (e == 0) s2.pop_back(); else s2.back() = (char)e; }
                    } else s2.push_back((char)s);
                    if (cc > RTCAP) break;
                    // a proper prefix of the letter is a possible end of u: record its stack prefixes
                    if (j + 1 < IMG[l].size()) {
                        for (int q = 1; q <= (int)s2.size() && q <= D; q++) {
                            string r = s2.substr(0, q); auto jt = RT.find(r);
                            if (jt == RT.end() || jt->second > cc) RT[r] = cc;
                        }
                    }
                }
                if (cc > RTCAP) continue;
                int wtop = 0; for (size_t i = (s2.size() > (size_t)D ? D : s2.size()); i < s2.size(); i++) wtop += WT[(int)s2[i]];
                if (cc + 2 * wtop + 1 > RTCAP && (int)s2.size() > D) {
                    // bottom D syllables fixed: record and do not expand
                    for (int q = 1; q <= D; q++) { string r = s2.substr(0, q); auto jt = RT.find(r); if (jt == RT.end() || jt->second > cc) RT[r] = cc; }
                    continue;
                }
                string k2 = key(s2, l); auto bt = best.find(k2);
                if (bt == best.end() || bt->second > cc) { best[k2] = cc; bucket[cc].push_back({s2, l}); }
            }
        }
        vector<pair<string, int>>().swap(bucket[c]);
    }
    fprintf(stderr, "RT table: depth %d, cap %d, states %lld, entries %zu\n", D, RTCAP, nst, RT.size());
}
static inline int rt_lookup(const u8* rho, int len) {
    if (len <= 0) return 0;
    int m = len < D ? len : D;
    string r((const char*)rho, m);
    auto it = RT.find(r);
    return it == RT.end() ? RTCAP + 1 : it->second;
}

// ---------------------------------------------------------------- main search
struct St { vector<u8> stk; int dlow; };
static int phase;
static inline int Pat(int i) { return P[(phase + i) % 6]; }
static long long NSTATES = 0, NEXP = 0;
static vector<int> cbest;
static int maxlen = -1;
// evaluate stack: matched length K, weight of Z', and the reversed inverse of Z' (top first) for RT
static inline void evalStack(const vector<u8>& s, int& K, int& wz, u8* rho, int& rlen) {
    int h = s.size(); K = 0; while (K < h && s[K] == Pat(K)) K++;
    int kk = K; if (K < h && isA(s[K]) && isA(Pat(K))) kk = K + 1;
    wz = 0; for (int i = kk; i < h; i++) wz += WT[s[i]];
    rlen = 0; for (int i = h - 1; i >= kk && rlen < D; i--) rho[rlen++] = (u8)sinv(s[i]);
}
static string mkkey(const vector<u8>& s, int K, int dlow, int last, int pend) {
    string k; k.reserve(8 + s.size() - K);
    k.push_back((char)K); k.push_back((char)(dlow + 1)); k.push_back((char)last); k.push_back((char)pend);
    for (size_t i = K; i < s.size(); i++) k.push_back((char)s[i]);
    return k;
}
struct QE { string key; };
static vector<vector<string>> bucket;
static unordered_map<string, int> bestc;
static inline void recordLen(int h, int c) {
    if ((int)cbest.size() <= h) cbest.resize(h + 1, -1);
    if (cbest[h] < 0 || c < cbest[h]) cbest[h] = c;
    if (h > maxlen) maxlen = h;
}
// push letter l from syllable sFrom onto state (stack, dlow) at cost c; pend = pending code of the previous letter
// (0 none, 1 first-letter, 2 left y, 3 left Y, 4 left other); last = previous letter (-1 if none).
static void expand(vector<u8> stk, int dlow, int last, int pend, int c, int l, int sFrom) {
    int h = stk.size();
    // resolve the pending top letter (an intact stretch letter on top) now that its right neighbour l is known
    if (pend != 0) {
        bool exc = (MODE == 1) && (pend == 1 || (pend == 2 && l == 3) || (pend == 3 && l == 2));
        if (!exc && dlow < 0) {
            int K = 0; while (K < h && stk[K] == Pat(K)) K++;
            if (K == h) dlow = h - 1;
        }
    }
    int cc = c + (l >= 2 ? 6 : 0);
    if (cc > B) return;
    bool clean = true;
    u8 rho[64]; int K, wz, rlen;
    for (size_t j = sFrom; j < IMG[l].size(); j++) {
        int s = IMG[l][j];
        bool interact = !stk.empty() && (isA(stk.back()) == isA(s));
        if (interact) {
            if (j == (size_t)sFrom) clean = false;
            int t = stk.back();
            if (!isA(s)) { cc += 2; stk.pop_back(); if (dlow >= (int)stk.size()) dlow = -1; }
            else {
                int e = (t + s) % 5; cc += WT[t] + WT[s] - WT[e];
                if (dlow == (int)stk.size() - 1) dlow = -1;      // the top syllable of the dlow letter is touched
                if (e == 0) stk.pop_back(); else stk.back() = (u8)e;
            }
        } else stk.push_back((u8)s);
        evalStack(stk, K, wz, rho, rlen);
        // mid-letter: junk bound only (the rest of the input starts inside a letter image); after the letter: + RT
        int rt = (j + 1 == IMG[l].size()) ? rt_lookup(rho, rlen) : 0;
        if (cc + 2 * wz + rt > B) return;
        if (dlow >= 0) { int ab = 0; for (size_t i = dlow + 1; i < stk.size(); i++) ab += WT[stk[i]]; if (cc + 2 * (ab + 1) > B) return; }
        // mode 0: a segment may not end with a full intact stretch letter (the last letter is excused only in mode 1)
        bool endIntact = (MODE == 0) && l == SL && sFrom == 0 && clean && j + 1 == IMG[l].size();
        if (K == (int)stk.size() && dlow < 0 && !endIntact) recordLen(K, cc);
    }
    // full letter pushed (from sFrom): new state
    int npend = 0;
    if (l == SL && sFrom == 0 && clean) npend = (last < 0) ? 1 : (last == 2 ? 2 : (last == 3 ? 3 : 4));
    string k = mkkey(stk, K, dlow, l, npend);
    auto it = bestc.find(k);
    if (it == bestc.end() || it->second > cc) { bestc[k] = cc; bucket[cc].push_back(k); NSTATES++; }
}
int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: round52_en_costdij x|X B MODE [D]\n"); return 1; }
    SL = (argv[1][0] == 'x') ? 0 : 1; B = atoi(argv[2]); MODE = atoi(argv[3]); if (argc > 4) D = atoi(argv[4]);
    for (int i = 0; i < 6; i++) P[i] = IMG[SL][i];
    RTCAP = (argc > 5) ? atoi(argv[5]) : 90; if (RTCAP > B) RTCAP = B; rt_table();
    size_t peak = 0;
    for (phase = 0; phase < 6; phase++) {
        bucket.assign(B + 1, {}); bestc.clear();
        for (int l = 0; l < 4; l++)
            for (size_t s = 0; s < IMG[l].size(); s++) {
                int sy = IMG[l][s];
                if (!(sy == P[phase] || (isA(sy) && isA(P[phase])))) continue;
                expand(vector<u8>(), -1, -1, 0, 0, l, s);
            }
        for (int c = 0; c <= B; c++) {
            for (size_t qi = 0; qi < bucket[c].size(); qi++) {
                const string k = bucket[c][qi];
                auto it = bestc.find(k); if (it == bestc.end() || it->second < c) continue;
                NEXP++;
                int K = (u8)k[0], dlow = (int)(u8)k[1] - 1, last = (u8)k[2], pend = (u8)k[3];
                vector<u8> stk; stk.reserve(K + k.size());
                for (int i = 0; i < K; i++) stk.push_back((u8)Pat(i));
                for (size_t i = 4; i < k.size(); i++) stk.push_back((u8)k[i]);
                for (int l = 0; l < 4; l++) { if ((last ^ 1) == l) continue; expand(stk, dlow, last, pend, c, l, 0); }
            }
            vector<string>().swap(bucket[c]);
        }
        peak = max(peak, bestc.size());
        fprintf(stderr, "phase %d done: states so far %lld, expanded %lld, map %zu\n", phase, NSTATES, NEXP, bestc.size());
    }
    printf("round52_en_costdij stretch %c B=%d MODE=%d D=%d states=%lld expanded=%lld peakmap=%zu maxlen=%d\n", SL ? 'X' : 'x', B, MODE, D, NSTATES, NEXP, peak, maxlen);
    printf("min cost by length:"); for (int i = 0; i < (int)cbest.size(); i++) if (cbest[i] >= 0) printf(" %d:%d", i, cbest[i]); printf("\n");
    return 0;
}
