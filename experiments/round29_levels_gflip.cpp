// Round 29 (levels): generalized one-substitution ("flip") search for a tower Q_m = <x,y | R^m>.
//
// For every rotation W of R^{+-1}, every subword length k in [KMIN, KMAX], put
//     A  = the prefix of W^inf of length k,   Z = the rotation of W starting at position k mod |R|,
//     A' = A Z^{-m} freely reduced            (|A'| = m|R| - k; A = A' in Q_m),
// and for every v in VLIST and every word c of length <= LC with det[ev(c); ev(v)] = +-1 test
//   (B) reduce A c by Lemma F1 moves u <- cyc(rot(u) rot(v^{+-1})) (v fixed, best-first, EB pops,
//       growth <= +2, exactly as reduce_fixed_v of experiments/round28_towers_flipsearch.py) to b and
//       look (b, v) up (all 8 signed letter images) in AK(3)'s exhausted free cyclic-AC component
//       (text dump of the qbfs queue; Round 24 canonical forms);
//   (A) for (B)-hits only: reduce A' c the same way (EA pops) to a and test the proved criterion
//       "a primitive and v a generator of F2/<<a>>"  (then (A'c, v) ~AC (x,y) in F2), or membership of
//       (a, v) in an exhausted component of the trivial pair (optional second dump).
// A hit (A)+(B) means: AK(3) ~AC (b,v) ~AC (Ac, v) in F2 (Aut-closure of AK(3)'s class), (Ac, v) ~AC
// (A'c, v) in Q_m (ONE substitution: (Ac)^{-1} A'c = c^{-1} Z^{-m} c is a conjugate of R^{-+m}),
// (A'c, v) ~AC (x,y) in F2: the tower closes at level m.  Hits are only candidates until the explicit
// certificate (experiments/round29_levels_cert.py) has been built and replayed.
// For k = |R| this is the M = m mode of round28_towers_flipsearch.py; for m = 2 and k = |R| its usual mode.
//
// Usage: gflip R m KMIN KMAX LC EB EA AKDUMP VLIST [TRIVDUMP]     (KMIN may be a list "k1,k2,...")
//   AKDUMP / TRIVDUMP: lines "A B" (one pair per orbit), VLIST: one word per line.
#include <bits/stdc++.h>
using namespace std;

#define swap_(p, q) do { char t_ = p; p = q; q = t_; } while (0)
static inline char INV(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static string inv(const string& w) { string r(w.rbegin(), w.rend()); for (auto& c : r) c = INV(c); return r; }
static string fr(const string& w) {
    string s; s.reserve(w.size());
    for (char c : w) { if (!s.empty() && s.back() == INV(c)) s.pop_back(); else s.push_back(c); }
    return s;
}
static string cyc(const string& w0) {
    string w = fr(w0);
    size_t i = 0, j = w.size();
    while (j - i >= 2 && w[i] == INV(w[j - 1])) { i++; j--; }
    return w.substr(i, j - i);
}
// least rotation (ASCII order X<Y<x<y, as Python string comparison)
static string minrot(const string& w) {
    int n = w.size(); if (n == 0) return w;
    string s = w + w; int i = 0, j = 1, k = 0;
    while (i < n && j < n && k < n) {
        char a = s[i + k], b = s[j + k];
        if (a == b) { k++; continue; }
        if (a > b) i = i + k + 1; else j = j + k + 1;
        if (i == j) j++;
        k = 0;
    }
    int st = min(i, j);
    return s.substr(st, n);
}
static string canon(const string& w) {  // min over rotations of w and w^-1 (flipsearch canon)
    if (w.empty()) return w;
    string a = minrot(w), b = minrot(inv(w));
    return a < b ? a : b;
}
static pair<int,int> expo(const string& w) {
    int a = 0, b = 0;
    for (char c : w) { if (c == 'x') a++; else if (c == 'X') a--; else if (c == 'y') b++; else b--; }
    return {a, b};
}
// the 8 signed letter permutations (same list and order as flipsearch SIGNED)
static vector<array<char,128>> SIGNED;
static void init_signed() {
    for (int swap = 0; swap < 2; swap++) for (int sx = 0; sx < 2; sx++) for (int sy = 0; sy < 2; sy++) {
        char a = swap ? 'y' : 'x', b = swap ? 'x' : 'y';
        char A = toupper(a), B = toupper(b);
        if (sx) swap_(a, A);
        if (sy) swap_(b, B);
        array<char,128> m{}; m['x'] = a; m['X'] = A; m['y'] = b; m['Y'] = B;
        SIGNED.push_back(m);
    }
}
static string apply_map(const array<char,128>& m, const string& w) { string r = w; for (auto& c : r) c = m[(int)c]; return r; }

// best-first reduction with fixed v (exact port of reduce_fixed_v)
static string reduce_fixed_v(const string& u0, const string& v, int expansions) {
    vector<string> vrots;
    for (const string& w : {v, inv(v)}) for (size_t j = 0; j < w.size(); j++) vrots.push_back(w.substr(j) + w.substr(0, j));
    string start = canon(cyc(u0));
    unordered_set<string> seen; seen.insert(start);
    priority_queue<pair<int,string>, vector<pair<int,string>>, greater<pair<int,string>>> h;
    h.push({(int)start.size(), start});
    string best = start; int k = 0;
    while (!h.empty() && k < expansions) {
        auto [L, u] = h.top(); h.pop(); k++;
        if (u.size() < best.size()) best = u;
        for (size_t i = 0; i < u.size(); i++) {
            string ur = u.substr(i) + u.substr(0, i);
            for (const string& vr : vrots) {
                string w = cyc(ur + vr);
                if ((int)w.size() > L + 2) continue;
                w = canon(w);
                if (seen.insert(w).second) h.push({(int)w.size(), w});
            }
        }
    }
    return best;
}
// Whitehead automorphisms of the second kind (as flipsearch WH)
static vector<array<string,128>> WHM;
static void init_wh() {
    const char* pairs[2][2] = {{"x", "y"}, {"y", "x"}};
    for (auto& p : pairs) {
        string s = p[0], t = p[1], S = inv(s), T = inv(t);
        for (string img : {s + t, s + T, t + s, T + s}) {
            array<string,128> m; m[(int)s[0]] = img; m[(int)S[0]] = inv(img); m[(int)t[0]] = t; m[(int)T[0]] = T;
            WHM.push_back(m);
        }
    }
}
static string subst(const array<string,128>& m, const string& w) { string r; for (char c : w) r += m[(int)c]; return fr(r); }
static bool criterion_trivial(string a, string v) {
    a = cyc(a);
    while (true) {
        int bi = -1; string ba;
        for (size_t i = 0; i < WHM.size(); i++) {
            string a2 = cyc(subst(WHM[i], a));
            if (a2.size() < a.size() && (bi < 0 || a2.size() < ba.size())) { bi = i; ba = a2; }
        }
        if (bi < 0) break;
        a = ba; v = subst(WHM[bi], v);
    }
    if (a.size() != 1) return false;
    auto ex = expo(v);
    return (a[0] == 'x' || a[0] == 'X') ? abs(ex.second) == 1 : abs(ex.first) == 1;
}
static unordered_set<string> load_comp(const string& path) {
    unordered_set<string> S; ifstream f(path); string A, B;
    while (f >> A >> B) { string a = canon(A), b = canon(B); if (b < a) swap(a, b); S.insert(a + "|" + b); }
    return S;
}
static bool in_comp(const unordered_set<string>& S, const string& b, const string& v) {
    for (auto& m : SIGNED) {
        string p = canon(apply_map(m, b)), q = canon(apply_map(m, v));
        if (q < p) swap(p, q);
        if (S.count(p + "|" + q)) return true;
    }
    return false;
}
int main(int argc, char** argv) {
    if (argc < 10) { fprintf(stderr, "usage: gflip R m KMIN KMAX LC EB EA AKDUMP VLIST [TRIVDUMP]\n"); return 1; }
    init_signed(); init_wh();
    string R = argv[1]; int m = atoi(argv[2]), KMIN = atoi(argv[3]), KMAX = atoi(argv[4]), LC = atoi(argv[5]);
    vector<int> KL;  // KMIN may be a comma-separated list of k values (then KMAX is ignored)
    { string ks = argv[3]; if (ks.find(',') != string::npos) { stringstream ss(ks); string t; while (getline(ss, t, ',')) KL.push_back(atoi(t.c_str())); } else for (int k = KMIN; k <= KMAX; k++) KL.push_back(k); }
    int EB = atoi(argv[6]), EA = atoi(argv[7]);
    auto AK = load_comp(argv[8]);
    vector<string> VL; { ifstream f(argv[9]); string w; while (f >> w) VL.push_back(w); }
    unordered_set<string> TR; bool havetr = argc > 10; if (havetr) TR = load_comp(argv[10]);
    fprintf(stderr, "AK states %zu, v-list %zu, trivial states %zu\n", AK.size(), VL.size(), TR.size());
    // c list: all reduced words of length 1..LC
    vector<string> CL; { vector<string> cur = {""};
        for (int l = 1; l <= LC; l++) { vector<string> nx;
            for (auto& w : cur) for (char c : string("xXyY")) if (w.empty() || w.back() != INV(c)) nx.push_back(w + c);
            for (auto& w : nx) CL.push_back(w); cur = nx; } }
    set<string> Wset; for (const string& RR : {R, inv(R)}) for (size_t j = 0; j < RR.size(); j++) Wset.insert(RR.substr(j) + RR.substr(0, j));
    vector<string> Ws(Wset.begin(), Wset.end());
    int n = R.size();
    long ntr = 0, nB = 0, nA = 0;
    for (auto& v : VL) {
        auto ev = expo(v);
        for (auto& c : CL) {
            auto ec = expo(c);
            if (abs(ec.first * ev.second - ec.second * ev.first) != 1) continue;
            for (auto& W : Ws) {
                for (int k : KL) { if (k < 1 || k >= m * n) continue;
                    string Winf; while ((int)Winf.size() < k) Winf += W;
                    string A = Winf.substr(0, k);
                    int r = k % n; string Z = W.substr(r) + W.substr(0, r);
                    string Ap = A; for (int i = 0; i < m; i++) Ap += inv(Z);
                    Ap = fr(Ap);
                    ntr++;
                    string b = reduce_fixed_v(A + c, v, EB);
                    if (!in_comp(AK, b, v)) continue;
                    nB++;
                    string a = reduce_fixed_v(Ap + c, v, EA);
                    bool ok = criterion_trivial(a, v);
                    bool ok2 = !ok && havetr && in_comp(TR, a, v);
                    if (!ok && !ok2) {
                        printf("B-ONLY W=%s k=%d c=%s v=%s  b=%s  a=%s\n", W.c_str(), k, c.c_str(), v.c_str(), b.c_str(), a.c_str());
                        continue;
                    }
                    nA++;
                    printf("HIT m=%d W=%s k=%d c=%s v=%s  A=%s A'=%s  (Ac,v)->(%s,v) in AK(3) comp; (A'c,v)->(%s,v) %s\n",
                           m, W.c_str(), k, c.c_str(), v.c_str(), A.c_str(), Ap.c_str(), b.c_str(), a.c_str(),
                           ok ? "trivial by criterion" : "in trivial component");
                    fflush(stdout);
                }
            }
        }
    }
    printf("DONE R=%s m=%d k=[%d,%d] LC=%d EB=%d EA=%d tests=%ld passB=%ld hits=%ld\n", R.c_str(), m, KMIN, KMAX, LC, EB, EA, ntr, nB, nA);
    return 0;
}
