// Round 33 (levels): Felsch-strategy coset enumerator (from scratch), for index computations such as
// [G : <t>] with G = <t, a | a^3, t^2 a^-1 t^-2 (a^-1 t a t^-1)^3> (= M3(A) = M3(B) of L24_53).
//
// Generators are lower-case letters; the upper-case letter is the inverse.  Columns: 2g = gen g, 2g+1 = inverse.
// Strategy: Felsch (define the first undefined entry in coset order; process every deduction by scanning all
// cyclic conjugates of the relators and their inverses that start with the deduced column; one-gap scans give
// deductions, mismatches give coincidences).  Coincidences are processed with a queue (Sims, "Computation with
// finitely presented groups", Ch. 4; Holt's variant: dead cosets keep a forward pointer).  When the deduction
// stack overflows, a full relator scan of all live cosets is done instead (lookahead).
// At the end the table is checked: every entry defined, inverse columns consistent, every relator closes at every
// coset, every subgroup generator fixes coset 1.
//
// Usage: felsch MAXCOSETS "rel1,rel2,..." "subgen1,subgen2,..."     (empty subgroup: "")
// Example: felsch 100000000 "aaa,ttATTAtaTAtaTAtaT" "t"
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;

static int NG, NC;               // generators, columns
static int64_t MAXC;
static int32_t *tab;             // tab[c*NC + col], 0 = undefined, cosets 1..
static int32_t *fwd;             // fwd[c] = c if live, else (negative-free) forward pointer to a smaller coset
static int64_t nextc = 1, nlive = 0, ndefs = 0, ncoinc = 0, maxlive = 0;
static vector<vector<int>> relconj[64];   // relconj[col] = list of cyclic conjugates (of rels and inverses) starting with col
static vector<vector<int>> rels;
static vector<pair<int32_t,int>> dedstack;
static const size_t DEDMAX = 2000000;
static bool dedoverflow = false;
static vector<int32_t> cq;       // coincidence queue (pairs)

static inline int invcol(int c) { return c ^ 1; }
static inline int32_t &T(int32_t c, int col) { return tab[(int64_t)c * NC + col]; }

static int32_t rep(int32_t c) {
    int32_t r = c;
    while (fwd[r] != r) r = fwd[r];
    while (fwd[c] != r) { int32_t n = fwd[c]; fwd[c] = r; c = n; }   // path compression
    return r;
}

static bool overflow = false;

static int32_t newcoset() {
    if (nextc + 1 >= MAXC) { overflow = true; return 0; }
    int32_t c = (int32_t)nextc++;
    fwd[c] = c;
    memset(&tab[(int64_t)c * NC], 0, sizeof(int32_t) * NC);
    nlive++; ndefs++;
    if (nlive > maxlive) maxlive = nlive;
    return c;
}

static inline void pushded(int32_t c, int col) {
    if (dedstack.size() < DEDMAX) dedstack.push_back({c, col});
    else dedoverflow = true;
}

// merge two cosets (coincidence), Holt's method
static void coincidence(int32_t a, int32_t b) {
    a = rep(a); b = rep(b);
    if (a == b) return;
    vector<int32_t> q;
    if (a > b) swap(a, b);
    fwd[b] = a; nlive--; ncoinc++;
    q.push_back(b);
    size_t qi = 0;
    while (qi < q.size()) {
        int32_t e = q[qi++];            // dead coset; transfer its entries
        for (int col = 0; col < NC; col++) {
            int32_t f = T(e, col);
            if (f == 0) continue;
            // remove back pointer f --inv--> e
            if (T(f, invcol(col)) == e) T(f, invcol(col)) = 0;
            int32_t e1 = rep(e), f1 = rep(f);
            int32_t g = T(e1, col);
            if (g != 0) {
                int32_t g1 = rep(g);
                if (g1 != f1) {         // new coincidence f1 = g1
                    int32_t lo = min(f1, g1), hi = max(f1, g1);
                    fwd[hi] = lo; nlive--; ncoinc++;
                    q.push_back(hi);
                }
            } else {
                int32_t h = T(f1, invcol(col));
                if (h != 0) {
                    int32_t h1 = rep(h);
                    if (h1 != e1) {
                        int32_t lo = min(h1, e1), hi = max(h1, e1);
                        fwd[hi] = lo; nlive--; ncoinc++;
                        q.push_back(hi);
                        // retry this column later: entries of the dead coset are still transferred when it is processed
                    }
                } else {
                    T(e1, col) = f1; T(f1, invcol(col)) = e1;
                    pushded(e1, col);
                }
            }
        }
    }
}

// scan cyclic conjugate w from coset c, deduce if one gap, coincide if mismatch (no definitions)
static void scan_deduce(int32_t c, const vector<int> &w) {
    int n = (int)w.size();
    int32_t f = c; int i = 0;
    while (i < n) { int32_t nx = T(f, w[i]); if (nx == 0) break; f = nx; i++; }
    if (i == n) { if (f != c) coincidence(f, c); return; }
    int32_t b = c; int j = n - 1;
    while (j >= i) { int32_t nx = T(b, invcol(w[j])); if (nx == 0) break; b = nx; j--; }
    if (j < i) { coincidence(f, b); return; }
    if (j == i) {               // one gap: deduction f --w[i]--> b (both entries are undefined here)
        T(f, w[i]) = b; T(b, invcol(w[i])) = f;
        pushded(f, w[i]);
    }
}

// HLT-style scan with definitions (used only for the subgroup generators at coset 1)
static void scan_and_fill(int32_t c, const vector<int> &w) {
    int n = (int)w.size();
    while (!overflow) {
        c = rep(c);
        int32_t f = c; int i = 0;
        while (i < n) { int32_t nx = T(f, w[i]); if (nx == 0) break; f = nx; i++; }
        if (i == n) { if (f != c) coincidence(f, c); return; }
        int32_t b = c; int j = n - 1;
        while (j >= i) { int32_t nx = T(b, invcol(w[j])); if (nx == 0) break; b = nx; j--; }
        if (j < i) { coincidence(f, b); return; }
        if (j == i) { T(f, w[i]) = b; T(b, invcol(w[i])) = f; pushded(f, w[i]); return; }
        int32_t d = newcoset(); if (overflow) return;
        T(f, w[i]) = d; T(d, invcol(w[i])) = f; pushded(f, w[i]);
    }
}

static void process_deductions() {
    while (!dedstack.empty() && !overflow) {
        auto d = dedstack.back(); dedstack.pop_back();
        int32_t c = d.first; int col = d.second;
        if (fwd[c] != c) continue;
        for (auto &w : relconj[col]) {
            if (fwd[c] != c) break;
            scan_deduce(c, w);
        }
        int32_t e = T(c, col);
        if (e != 0 && fwd[e] == e) {
            for (auto &w : relconj[invcol(col)]) {
                if (fwd[e] != e) break;
                scan_deduce(e, w);
            }
        }
    }
    if (dedoverflow && !overflow) {    // lookahead: full scan of every live coset
        dedoverflow = false; dedstack.clear();
        for (int32_t c = 1; c < nextc && !overflow; c++) {
            if (fwd[c] != c) continue;
            for (auto &r : rels) {
                if (fwd[c] != c) break;
                scan_deduce(c, r);
            }
            if (dedstack.size() > DEDMAX / 2) { process_deductions(); }
        }
        process_deductions();
    }
}

static vector<int> parse(const string &s, bool &ok) {
    vector<int> w;
    for (char ch : s) {
        if (ch >= 'a' && ch <= 'z') { int g = ch - 'a'; w.push_back(2 * g); }
        else if (ch >= 'A' && ch <= 'Z') { int g = ch - 'A'; w.push_back(2 * g + 1); }
        else { ok = false; }
    }
    return w;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: felsch MAXCOSETS rels subgens\n"); return 1; }
    MAXC = atoll(argv[1]);
    string rs = argv[2], hs = argv[3];
    // generator letters used
    int used[26] = {0};
    for (char ch : rs + hs) if (isalpha((unsigned char)ch)) used[tolower(ch) - 'a'] = 1;
    // remap letters to 0..NG-1
    int mp[26]; NG = 0;
    for (int i = 0; i < 26; i++) mp[i] = used[i] ? NG++ : -1;
    NC = 2 * NG;
    auto conv = [&](const string &s) {
        vector<int> w;
        for (char ch : s) {
            if (!isalpha((unsigned char)ch)) continue;
            int g = mp[tolower(ch) - 'a'];
            w.push_back(islower((unsigned char)ch) ? 2 * g : 2 * g + 1);
        }
        return w;
    };
    auto split = [](const string &s) { vector<string> v; string cur; for (char ch : s) { if (ch == ',') { if (!cur.empty()) v.push_back(cur); cur.clear(); } else cur += ch; } if (!cur.empty()) v.push_back(cur); return v; };
    vector<vector<int>> subg;
    for (auto &s : split(rs)) rels.push_back(conv(s));
    for (auto &s : split(hs)) subg.push_back(conv(s));
    // cyclic conjugates of relators and their inverses
    for (auto &r : rels) {
        vector<int> ri(r.rbegin(), r.rend());
        for (auto &x : ri) x = invcol(x);
        for (auto *w : {&r, &ri}) {
            int n = (int)w->size();
            for (int k = 0; k < n; k++) {
                vector<int> c(n);
                for (int i = 0; i < n; i++) c[i] = (*w)[(k + i) % n];
                auto &L = relconj[c[0]];
                if (find(L.begin(), L.end(), c) == L.end()) L.push_back(c);
            }
        }
    }
    tab = (int32_t *)malloc(sizeof(int32_t) * (size_t)MAXC * NC);
    fwd = (int32_t *)malloc(sizeof(int32_t) * (size_t)MAXC);
    if (!tab || !fwd) { fprintf(stderr, "alloc failed\n"); return 2; }
    newcoset();   // coset 1
    // trace subgroup generators from coset 1 (with definitions), then process deductions
    for (auto &h : subg) { scan_and_fill(1, h); process_deductions(); }
    // main Felsch loop
    int64_t report = 1;
    for (int32_t c = 1; c < nextc && !overflow; c++) {
        for (int col = 0; col < NC && !overflow; col++) {
            if (fwd[c] != c) break;
            if (T(c, col) != 0) continue;
            int32_t d = newcoset();
            if (overflow) break;
            T(c, col) = d; T(d, invcol(col)) = c;
            pushded(c, col);
            process_deductions();
        }
        if (ndefs >= report) {
            fprintf(stderr, "  defs %lld live %lld coinc %lld scanning %d (next %lld)\n", (long long)ndefs, (long long)nlive,
                    (long long)ncoinc, c, (long long)nextc);
            report *= 2;
        }
    }
    if (overflow) {
        printf("OVERFLOW max %lld: defs %lld live %lld maxlive %lld coinc %lld\n", (long long)MAXC, (long long)ndefs,
               (long long)nlive, (long long)maxlive, (long long)ncoinc);
        return 3;
    }
    // final check of the table
    vector<int32_t> live;
    for (int32_t c = 1; c < nextc; c++) if (fwd[c] == c) live.push_back(c);
    bool ok = true;
    for (int32_t c : live) for (int col = 0; col < NC; col++) {
        int32_t d = T(c, col);
        if (d == 0 || fwd[d] != d || T(d, invcol(col)) != c) { ok = false; }
    }
    for (int32_t c : live) for (auto &r : rels) {
        int32_t f = c; for (int x : r) f = T(f, x); if (f != c) ok = false;
    }
    for (auto &h : subg) { int32_t f = rep(1); for (int x : h) f = T(f, x); if (f != rep(1)) ok = false; }
    printf("INDEX %zu  (defs %lld, maxlive %lld, coincidences %lld, table check %s)\n", live.size(), (long long)ndefs,
           (long long)maxlive, (long long)ncoinc, ok ? "OK" : "FAILED");
    return ok ? 0 : 4;
}
