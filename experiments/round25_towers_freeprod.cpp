// Round 25 (towers track): exact AC distances in the free products G = <x, y | x^m, y^k>
// (m, k >= 0; 0 means no relation, so (0,0) is F itself), by bidirectional BFS on normal forms.
//
// Instructions (research-e, 15, closed under inverses): invert u0 or u1; swap; u0 <- u0 u1^{+-1};
// u1 <- u1 u0^{+-1}; u_i <- g^-1 u_i g for g in {x, X, y, Y}.  Start phi(U), target (x, y).
// Normal form: a reduced word in which every maximal run of a generator of finite order n has
// exponent e in the balanced range -n/2 < e <= n/2 (spelled out as letters), e.g. for n = 2 only "x".
// This is the standard normal form of a free product of cyclic groups (unique), so equality of
// elements is equality of strings.  Bidirectional search as in round25_towers_bidir2.cpp: the
// smaller frontier is expanded by one full layer; the first meeting gives the exact distance; at the
// state cap (checked inside a layer) the completed radii give d >= rA + rB + 1 (research-e Lemma 6).
//
// Usage: freeprod m k max_states_millions < pres.txt     (lines: name w0 w1 over x X y Y)
// Output: FREEPROD name d v (radii rA rB, states n)   or   d >= v ...
// With PATHS=1 in the environment, also prints a shortest path as "PATH name len" followed by len+1
// lines "u0 u1" (normal forms, "-" for the empty word), from phi(U) to (x, y); it can be replayed by
// experiments/round25_towers_fpverify.py.
#include <bits/stdc++.h>
using namespace std;

static int ORD[2];  // order of x, y (0 = infinite)
static bool WANTPATH = false;

static inline int gen(char c) { return (c == 'x' || c == 'X') ? 0 : 1; }
static inline int sgn(char c) { return (c == 'x' || c == 'y') ? 1 : -1; }
static inline char letter(int g, int s) { return g == 0 ? (s > 0 ? 'x' : 'X') : (s > 0 ? 'y' : 'Y'); }

static inline int balance(int e, int n) {  // representative of e mod n in (-n/2, n/2]
    if (n == 0) return e;
    int r = ((e % n) + n) % n;
    if (2 * r > n) r -= n;
    return r;
}

// append one letter to a word in normal form, keeping it in normal form
static inline void push(string& w, char c) {
    int g = gen(c), s = sgn(c), n = ORD[g];
    if (n == 0) {  // free generator: plain free reduction
        if (!w.empty() && w.back() == letter(g, -s)) w.pop_back(); else w.push_back(c);
        return;
    }
    if (w.empty() || gen(w.back()) != g) {
        int e = balance(s, n);
        if (e == 0) return;
        for (int i = 0; i < abs(e); i++) w.push_back(letter(g, e));
        return;
    }
    // top run of generator g (at most n/2 letters, all of one sign)
    size_t len = 0;
    int ts = sgn(w.back());
    while (len < w.size() && gen(w[w.size() - 1 - len]) == g) len++;
    int e = balance(ts * (int)len + s, n);
    w.resize(w.size() - len);
    for (int i = 0; i < abs(e); i++) w.push_back(letter(g, e));
}
static string mul(const string& a, const string& b) { string w = a; for (char c : b) push(w, c); return w; }
static string inv(const string& a) {
    string w;
    for (size_t i = a.size(); i-- > 0;) push(w, letter(gen(a[i]), -sgn(a[i])));
    return w;
}
static string nf(const string& a) { string w; for (char c : a) push(w, c); return w; }

typedef pair<string, string> St;
struct H { size_t operator()(const St& s) const { return hash<string>()(s.first) * 1000003u ^ hash<string>()(s.second); } };

static void nbrs(const St& s, vector<St>& out, const string G[4], const string Gi[4]) {
    out.clear();
    const string &u = s.first, &v = s.second;
    string iu = inv(u), iv = inv(v);
    out.push_back({iu, v}); out.push_back({u, iv}); out.push_back({v, u});
    out.push_back({mul(u, v), v}); out.push_back({mul(u, iv), v});
    out.push_back({u, mul(v, u)}); out.push_back({u, mul(v, iu)});
    for (int k = 0; k < 4; k++) {
        out.push_back({mul(mul(Gi[k], u), G[k]), v});
        out.push_back({u, mul(mul(Gi[k], v), G[k])});
    }
}

int main(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "usage: freeprod m k max_states_millions < pres\n"); return 1; }
    ORD[0] = atoi(argv[1]); ORD[1] = atoi(argv[2]);
    WANTPATH = getenv("PATHS") && atoi(getenv("PATHS")) == 1;
    size_t maxs = (size_t)(atof(argv[3]) * 1e6);
    string G[4] = {nf("x"), nf("X"), nf("y"), nf("Y")}, Gi[4];
    for (int k = 0; k < 4; k++) Gi[k] = inv(G[k]);
    // self-check of the normal form: x^m = 1, y^k = 1, g g^-1 = 1
    for (int g = 0; g < 2; g++) {
        if (ORD[g] > 0) { string w; for (int i = 0; i < ORD[g]; i++) push(w, letter(g, 1)); if (!w.empty()) { fprintf(stderr, "order check failed\n"); return 1; } }
        if (!mul(G[2 * g], Gi[2 * g]).empty()) { fprintf(stderr, "inverse check failed\n"); return 1; }
    }
    string name, w0, w1;
    while (cin >> name >> w0 >> w1) {
        St S{nf(w0), nf(w1)}, T{nf("x"), nf("y")};
        if (S == T) { printf("FREEPROD %s d 0\n", name.c_str()); fflush(stdout); continue; }
        unordered_map<St, uint8_t, H> tab;  // 1 + (side << 7) + depth
        unordered_map<St, St, H> par;       // PATHS=1: parent (towards S on side 0, towards T on side 1)
        St meetS, meetT;
        tab.reserve(min(maxs, (size_t)4000000) + 16);
        tab[S] = 1; tab[T] = 1 + 128;
        vector<St> FA{S}, FB{T}, NF, nb;
        int rA = 0, rB = 0; long long res = -1; bool capped = false;
        while (res < 0) {
            bool expandA = FA.size() <= FB.size();
            auto& F = expandA ? FA : FB;
            int side = expandA ? 0 : 1;
            int& r = expandA ? rA : rB;
            NF.clear();
            for (auto& s : F) {
                nbrs(s, nb, G, Gi);
                for (auto& t : nb) {
                    auto it = tab.find(t);
                    if (it != tab.end()) {
                        int tside = (it->second - 1) >> 7, tdep = (it->second - 1) & 127;
                        if (tside != side) {
                            res = (long long)r + 1 + tdep;
                            if (side == 0) { meetS = s; meetT = t; } else { meetS = t; meetT = s; }
                            break;
                        }
                    } else {
                        tab.emplace(t, (uint8_t)(1 + (side << 7) + (r + 1)));
                        if (WANTPATH) par.emplace(t, s);
                        NF.push_back(t);
                    }
                }
                if (res >= 0) break;
                if (tab.size() > maxs) { capped = true; break; }
            }
            if (res >= 0 || capped) break;
            r++;
            F.swap(NF);
            if (F.empty()) { res = -2; break; }
        }
        if (capped && res < 0) printf("FREEPROD %s d >= %d (radii %d %d, states %zu)\n", name.c_str(), rA + rB + 1, rA, rB, tab.size());
        else if (res == -2) printf("FREEPROD %s d inf (component exhausted, states %zu)\n", name.c_str(), tab.size());
        else {
            printf("FREEPROD %s d %lld (radii %d %d, states %zu)\n", name.c_str(), res, rA, rB, tab.size());
            if (WANTPATH) {
                vector<St> a, b;
                for (St c = meetS;; c = par.at(c)) { a.push_back(c); if (c == S) break; }
                reverse(a.begin(), a.end());
                for (St c = meetT;; c = par.at(c)) { b.push_back(c); if (c == T) break; }
                a.insert(a.end(), b.begin(), b.end());
                printf("PATH %s %zu\n", name.c_str(), a.size() - 1);
                for (auto& st : a) printf("%s %s\n", st.first.empty() ? "-" : st.first.c_str(), st.second.empty() ? "-" : st.second.c_str());
            }
        }
        fflush(stdout);
    }
    return 0;
}
