// Round 47, track en: the exact slice of the base torus family f0 = Fam(R_n, [W_E]) below a cap C, in frame I
// (research/round-47-en.md, section 1).  C++ version of experiments/round46_en_f0slice.py with the sharper merge-monotone
// bound c''.
//
// E(n) = (R_n, W_E), R_n = x^n y x^(1-n) y, W_E = xyXYYYXYYYXyxyyy, P = 2n - 1, h = n - 1.  nu = (x -> x, y -> x^h y) maps R_n
// to x^P y^2; Gbar = Z/P * Z/2 = <a, b>.  A cyclic word s = prod_j y^(s_j) x^(d_j) has residue sequence
// r_j = d_j + off(s_j, s_{j+1}) mod P, off(+,+) = h, off(-,-) = -h, off(+,-) = off(-,+) = 0 (Round 46, Prop. 4.1).
// Theorem T (Round 30): s is an f0-partner iff the residue sequence reduces (delete a 0, add its two neighbours) to a rotation of
// the key K0 with chi(s) = -1 (or of K0^-1 with chi = +1; those are the inverses of the former).
//
// Bound.  cost(r, s, t) = least |d| with d = r - off(s, t) mod P and d != 0 when s != t (a reduced word has no y Y); this is
// dist_P(r - off) except that a residue 0 between y-letters of opposite sign costs P.  c''(rho) = N + min over cyclic sign
// patterns of sum_j cost(r_j, s_j, s_{j+1}) <= |s| for every word s with residue sequence rho, and c'' does not increase
// along a merge (research/round-47-en.md, Lemma 1.2; Round 46's c' charged 0 for that case).  So the breadth-first split
// enumeration from K0 pruned at c'' > C reaches the residue sequence of every member of length <= C (Lean
// Round46.EnSlice.pruned_complete).  Every candidate word is tested by an independent normal-form computation of nu(s).
//
// usage: f0slice n C [dumpfile]     (dumpfile: all slice words, canonical up to rotation and inversion, one per line)
// output: per level (number of splits): residue sequences kept, min c'', words found; slice size; by length; by level.
#include <bits/stdc++.h>
using namespace std;
static int n, C, P, h;
static inline int md(long long v) { v %= P; if (v < 0) v += P; return (int)v; }
static inline int dist(int v) { v = md(v); return min(v, P - v); }
static inline int offv(int s, int t) { if (s > 0 && t > 0) return h; if (s < 0 && t < 0) return -h; return 0; }
static inline int cost(int r, int s, int t) {
    int v = md(r - offv(s, t));
    if (v == 0) return (s == t) ? 0 : P;
    return min(v, P - v);
}
static int lbv(int r) { int b = INT_MAX; for (int s : {1, -1}) for (int t : {1, -1}) b = min(b, cost(r, s, t)); return b; }
static int cbound(const vector<int>& rho) {   // c''
    int N = rho.size(); int best = INT_MAX;
    for (int s1 : {1, -1}) {
        int dp[2]; dp[0] = (s1 > 0) ? 0 : INT_MAX / 2; dp[1] = (s1 < 0) ? 0 : INT_MAX / 2;   // index 0: +, 1: -
        for (int j = 0; j < N - 1; j++) {
            int nd[2] = {INT_MAX / 2, INT_MAX / 2};
            for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) {
                int v = dp[a] + cost(rho[j], a ? -1 : 1, b ? -1 : 1);
                if (v < nd[b]) nd[b] = v;
            }
            dp[0] = nd[0]; dp[1] = nd[1];
        }
        int last = (s1 > 0) ? 0 : 1;
        for (int a = 0; a < 2; a++) best = min(best, dp[a] + cost(rho[N - 1], a ? -1 : 1, s1));
        (void)last;
    }
    return N + best;
}
static vector<int> canon_rot(const vector<int>& t) {
    int N = t.size(); vector<int> best = t;
    for (int i = 1; i < N; i++) {
        vector<int> r(t.begin() + i, t.end()); r.insert(r.end(), t.begin(), t.begin() + i);
        if (r < best) best = r;
    }
    return best;
}
// ---- independent check: cyclic normal form of nu(s) in Z/P * Z/2
static vector<pair<char, int>> nf_cyc(const string& s) {
    vector<pair<char, int>> st;
    auto push = [&](char g, int e) {
        int m = (g == 'a') ? P : 2;
        if (!st.empty() && st.back().first == g) {
            int e2 = ((st.back().second + e) % m + m) % m; st.pop_back();
            if (e2) st.push_back({g, e2});
        } else { e = ((e % m) + m) % m; if (e) st.push_back({g, e}); }
    };
    for (char c : s) {
        if (c == 'x') push('a', 1);
        else if (c == 'X') push('a', -1);
        else if (c == 'y') { push('a', h); push('b', 1); }
        else { push('b', 1); push('a', -h); }
    }
    deque<pair<char, int>> dq(st.begin(), st.end());
    while (dq.size() > 1 && dq.front().first == dq.back().first) {
        char g = dq.front().first; int m = (g == 'a') ? P : 2;
        int e = (dq.front().second + dq.back().second) % m; dq.pop_front(); dq.pop_back();
        if (e) dq.push_front({g, e});
    }
    return vector<pair<char, int>>(dq.begin(), dq.end());
}
static vector<int> residues(vector<pair<char, int>> st) {
    vector<int> out; if (st.empty()) return out;
    size_t i = 0; while (i < st.size() && st[i].first != 'b') i++;
    if (i == st.size()) return out;
    rotate(st.begin(), st.begin() + i, st.end());
    for (size_t k = 0; k < st.size(); k++) if (st[k].first == 'b') {
        auto nx = st[(k + 1) % st.size()];
        out.push_back(nx.first == 'a' ? nx.second : 0);
    }
    return out;
}
static int chi(const string& s) { int v = 0; for (char c : s) v += (c == 'x') ? 2 : (c == 'X') ? -2 : (c == 'y') ? -1 : 1; return v; }
static string inv(const string& s) { string r(s.rbegin(), s.rend()); for (char& c : r) c = (c == 'x') ? 'X' : (c == 'X') ? 'x' : (c == 'y') ? 'Y' : 'y'; return r; }
static string canon(const string& w) {
    string best;
    for (const string& u : {w, inv(w)}) for (size_t i = 0; i < u.size(); i++) {
        string r = u.substr(i) + u.substr(0, i);
        if (best.empty() || r < best) best = r;
    }
    return best;
}
static set<vector<int>> TGTm, TGTp;   // rotations of K0 (chi -1) and of K0^-1 (chi +1)
static bool in_slice(const string& s) {
    vector<int> r = residues(nf_cyc(s)); int c = chi(s);
    if (c == -1 && TGTm.count(r)) return true;
    if (c == 1 && TGTp.count(r)) return true;
    return false;
}
int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: f0slice n C [dumpfile]\n"); return 1; }
    n = atoi(argv[1]); C = atoi(argv[2]); P = 2 * n - 1; h = n - 1;
    const string WE = "xyXYYYXYYYXyxyyy";
    vector<int> K0 = residues(nf_cyc(WE));
    if (K0.size() != 11 || chi(WE) != -1) { fprintf(stderr, "key error\n"); return 1; }
    vector<int> K0i; for (int i = (int)K0.size() - 1; i >= 0; i--) K0i.push_back(md(-K0[i]));
    for (size_t i = 0; i < K0.size(); i++) {
        vector<int> r(K0.begin() + i, K0.end()); r.insert(r.end(), K0.begin(), K0.begin() + i); TGTm.insert(r);
        vector<int> q(K0i.begin() + i, K0i.end()); q.insert(q.end(), K0i.begin(), K0i.begin() + i); TGTp.insert(q);
    }
    vector<int> LB(P); for (int r = 0; r < P; r++) LB[r] = lbv(r);
    vector<vector<pair<int, int>>> PAIRS(P);
    for (int e = 0; e < P; e++) { for (int u = 0; u < P; u++) PAIRS[e].push_back({LB[u] + LB[md(e - u)], u}); sort(PAIRS[e].begin(), PAIRS[e].end()); }
    unordered_set<string> found;
    map<int, int> perlevel;
    set<vector<int>> cur; cur.insert(canon_rot(K0));
    int level = 0; auto t0 = chrono::steady_clock::now();
    printf("n=%d P=%d C=%d K0=", n, P, C); for (int v : K0) printf("%d ", v); printf("(c''(K0)=%d)\n", cbound(K0));
    while (!cur.empty()) {
        int minc = INT_MAX; long long nw = 0;
        for (const auto& rho : cur) {
            int cb = cbound(rho); minc = min(minc, cb);
            int N = rho.size(), budget0 = C - N;
            vector<int> lbs(N), suf(N + 1, 0);
            for (int j = 0; j < N; j++) lbs[j] = LB[rho[j]];
            for (int j = N - 1; j >= 0; j--) suf[j] = suf[j + 1] + lbs[j];
            vector<int> sig(N), ds(N);
            for (int s1 : {1, -1}) {
                sig[0] = s1;
                function<void(int, int)> rec = [&](int j, int used) {
                    if (used + suf[j] > budget0) return;
                    if (j == N - 1) {
                        int base = md(rho[j] - offv(sig[j], s1));
                        for (int d : {base - 2 * P, base - P, base, base + P, base + 2 * P}) {
                            if (abs(d) > budget0 - used || (d == 0 && sig[j] != s1)) continue;
                            ds[j] = d; string s;
                            for (int k = 0; k < N; k++) { s += sig[k] > 0 ? 'y' : 'Y'; s += string(abs(ds[k]), ds[k] > 0 ? 'x' : 'X'); }
                            int c = chi(s); if (c != 1 && c != -1) continue;
                            if (!in_slice(s)) continue;
                            string cw = canon(s);
                            if (found.insert(cw).second) nw++;
                        }
                        return;
                    }
                    for (int s2 : {1, -1}) {
                        int base = md(rho[j] - offv(sig[j], s2));
                        for (int d : {base - 2 * P, base - P, base, base + P, base + 2 * P}) {
                            if (abs(d) > budget0 - used - suf[j + 1] || (d == 0 && sig[j] != s2)) continue;
                            sig[j + 1] = s2; ds[j] = d; rec(j + 1, used + abs(d));
                        }
                    }
                };
                rec(0, 0);
            }
        }
        perlevel[level] = nw;
        double el = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        printf("level %d: residue sequences %zu, min c'' %d, new words %lld, slice so far %zu (%.1fs)\n", level, cur.size(),
               cur.empty() ? -1 : minc, nw, found.size(), el);
        fflush(stdout);
        set<vector<int>> nxt;
        for (const auto& rho : cur) {
            int N = rho.size() + 2; int base_lb = 0; for (int e : rho) base_lb += LB[e];
            for (size_t i = 0; i < rho.size(); i++) {
                int e = rho[i]; int thr = C - N - (base_lb - LB[e]) - LB[0];
                for (auto& pr : PAIRS[e]) {
                    if (pr.first > thr) break;
                    int u = pr.second, v = md(e - u);
                    vector<int> cand(rho.begin(), rho.begin() + i); cand.push_back(u); cand.push_back(0); cand.push_back(v);
                    cand.insert(cand.end(), rho.begin() + i + 1, rho.end());
                    if (cbound(cand) > C) continue;
                    nxt.insert(canon_rot(cand));
                }
            }
        }
        cur.swap(nxt); level++;
    }
    map<int, int> bylen, bylev;
    for (const auto& w : found) { bylen[w.size()]++; int ny = 0; for (char c : w) if (c == 'y' || c == 'Y') ny++; bylev[(ny - 11) / 2]++; }
    printf("slice n=%d C=%d: %zu words (up to rotation and inversion); levels processed %d\n", n, C, found.size(), level);
    printf("by length:"); for (auto& kv : bylen) printf(" %d:%d", kv.first, kv.second); printf("\n");
    printf("by number of splits (y-count = 11 + 2k):"); for (auto& kv : bylev) printf(" %d:%d", kv.first, kv.second); printf("\n");
    // iota closure check
    size_t io = 0; for (const auto& w : found) { string t = w; for (char& c : t) c = (c == 'x') ? 'X' : (c == 'X') ? 'x' : (c == 'y') ? 'Y' : 'y'; if (found.count(canon(t))) io++; }
    printf("iota-image inside the slice: %zu of %zu\n", io, found.size());
    if (argc > 3) { vector<string> v(found.begin(), found.end()); sort(v.begin(), v.end()); FILE* f = fopen(argv[3], "w"); for (auto& w : v) fprintf(f, "%s\n", w.c_str()); fclose(f); }
    return 0;
}
