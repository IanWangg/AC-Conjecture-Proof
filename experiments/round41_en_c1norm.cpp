// Round 41, track en: C1 in PGL(4), rigid types (4,6,8) and (6,4,8), exact and in every characteristic
// (research/round-41-en.md, section 2).
//
// Local data (char 0, exponents of zeta = zeta_616): a^7 = 1, s = ac with s^2 = 1 and eigenvalues (1,1,-1,-1), c = mu * (11th
// roots), mu^4 fixed by det s = 1 (4 choices).  Type 468: a regular (4 distinct 7th roots), c with a double eigenvalue tc0.
// Type 648: a with a double eigenvalue ta, c regular.  Enumeration order as in experiments/round40_en_pgl4rigid.py.
//
// Katz/Dettweiler-Reiter reduction (any choice): ta = an eigenvalue of a (468: any of the 4; 648: the double one), tc0 = an
// eigenvalue of c (468: the double one; 648: any of the 4), sgn in {+1,-1} (the eigenvalue of s that is removed), tc = sgn*tc0,
// lambda = ta*tc.  Rank-3 data e1 = {lambda*x/ta : x != ta} (padded with 1), e2 = {lambda*x/tc : x in sgn*ec, x != tc} (padded),
// Levelt pair A1 = -comp(-1/e1)^-1, A2 = comp(e2); (B1, B2) = MC_{1/lambda}(A1, A2) on V^2 (6x6, block form of DR 2000);
// the rank-4 tuple is a = ta * B1bar, c = tc0 * B2bar on V^2/(K + L).  A choice is VALID if lambda != 1, -1/e1 and e2 are
// disjoint (Levelt irreducibility) and dim K1 + dim K2 + dim L = 2 (quotient of dimension 4).
//
// Invariants (basis free, canonical): eps_{X,h} = tr([g^2, X] h) with g = c^7 a^2 (= mu^11 c^-4 a^2), X in {a, c},
// h in {1, a, c, ac}.  On K + L (invariant, K cap L = 0 for lambda != 1) B1, B2 act by commuting diagonal scalars, so
// [G^2, X]H vanishes there and tr_{V^2}([G^2,X]H) = tr_quotient; eps = (root of unity) * tr_{V^2}([G^2, Bx] H), G = B2^7 B1^2.
// g^2 scalar  <=>  [g^2, a] = [g^2, c] = 0 (absolute irreducibility), so one non-zero eps refutes the fourth relation of T1.
//
// usage:  c1norm TYPE classify                     per-datum choice table and Galois orbits
//         c1norm TYPE verify  NPRIMES              explicit quotient at NPRIMES primes: local data, irreducibility, eps check
//         c1norm TYPE norms   NPRIMES OUT          orbit products of the 8 invariants mod NPRIMES primes p = 1 (mod 616), p < 2^30
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
static const int NN = 616;
static ull P;
static ull pw[NN];

static inline ull mulm(ull a, ull b) { return a * b % P; }
static ull powm(ull a, ull e) { ull r = 1; a %= P; while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; } return r; }
static inline int ex(int e) { e %= NN; if (e < 0) e += NN; return e; }

struct Datum { int a[4], c[4]; int mu; };

static vector<Datum> enumerate_data(int type) {
    vector<Datum> out;
    vector<vector<int>> As, Cs;
    if (type == 468) {
        for (int i0 = 0; i0 < 7; i0++) for (int i1 = i0 + 1; i1 < 7; i1++) for (int i2 = i1 + 1; i2 < 7; i2++) for (int i3 = i2 + 1; i3 < 7; i3++)
            As.push_back({88 * i0, 88 * i1, 88 * i2, 88 * i3});
        for (int j1 = 0; j1 < 11; j1++) {
            vector<int> r; for (int j = 0; j < 11; j++) if (j != j1) r.push_back(j);
            for (size_t x = 0; x < r.size(); x++) for (size_t y = x + 1; y < r.size(); y++) Cs.push_back({56 * j1, 56 * j1, 56 * r[x], 56 * r[y]});
        }
    } else {
        for (int d = 0; d < 7; d++) {
            vector<int> r; for (int i = 0; i < 7; i++) if (i != d) r.push_back(i);
            for (size_t x = 0; x < r.size(); x++) for (size_t y = x + 1; y < r.size(); y++) As.push_back({88 * d, 88 * d, 88 * r[x], 88 * r[y]});
        }
        for (int j0 = 0; j0 < 11; j0++) for (int j1 = j0 + 1; j1 < 11; j1++) for (int j2 = j1 + 1; j2 < 11; j2++) for (int j3 = j2 + 1; j3 < 11; j3++)
            Cs.push_back({56 * j0, 56 * j1, 56 * j2, 56 * j3});
    }
    for (auto &A : As) for (auto &C : Cs) {
        int E = (A[0] + A[1] + A[2] + A[3] + C[0] + C[1] + C[2] + C[3]) % NN;
        if (E % 4) { fprintf(stderr, "det condition not divisible\n"); exit(1); }
        int m0 = ex(-E) / 4;  // 4*m0 = -E mod 616 ; solutions m0 + 154k
        for (int k = 0; k < 4; k++) {
            Datum D; int m = ex(m0 + 154 * k);
            if ((4 * m + E) % NN) { fprintf(stderr, "mu\n"); exit(1); }
            for (int i = 0; i < 4; i++) { D.a[i] = A[i]; D.c[i] = ex(m + C[i]); }
            D.mu = m;
            out.push_back(D);
        }
    }
    return out;
}

struct Choice { int ta, tc0, sgn; int lam; vector<int> e1, e2; bool combo_ok; const char *why; };

static Choice make_choice(const Datum &D, int type, int k, int sgnbit) {
    Choice ch; ch.sgn = sgnbit ? 308 : 0; ch.why = "";
    if (type == 468) { ch.ta = D.a[k]; ch.tc0 = D.c[0]; } else { ch.ta = D.a[0]; ch.tc0 = D.c[k]; }
    int tc = ex(ch.tc0 + ch.sgn);
    ch.lam = ex(ch.ta + tc);
    for (int i = 0; i < 4; i++) if (D.a[i] != ch.ta) ch.e1.push_back(ex(ch.lam + D.a[i] - ch.ta));
    while (ch.e1.size() < 3) ch.e1.push_back(0);
    for (int i = 0; i < 4; i++) { int x = ex(D.c[i] + ch.sgn); if (x != tc) ch.e2.push_back(ex(ch.lam + x - tc)); }
    while (ch.e2.size() < 3) ch.e2.push_back(0);
    ch.combo_ok = true;
    if (ch.e1.size() != 3 || ch.e2.size() != 3) { ch.combo_ok = false; ch.why = "rank-3 size"; return ch; }
    if (ch.lam == 0) { ch.combo_ok = false; ch.why = "lambda = 1"; return ch; }
    for (int x : ch.e1) for (int y : ch.e2) if (ex(308 - x) == y) { ch.combo_ok = false; ch.why = "reducible rank-3 data"; return ch; }
    return ch;
}

typedef vector<vector<ull>> Mat;
static Mat zero(int n, int m) { return Mat(n, vector<ull>(m, 0)); }
static Mat eye(int n) { Mat I = zero(n, n); for (int i = 0; i < n; i++) I[i][i] = 1; return I; }
static Mat mul(const Mat &A, const Mat &B) {
    int n = A.size(), m = B[0].size(), k = B.size();
    Mat C = zero(n, m);
    for (int i = 0; i < n; i++) for (int j = 0; j < m; j++) { ull s = 0; for (int t = 0; t < k; t++) s += A[i][t] * B[t][j]; C[i][j] = s % P; }
    return C;
}
static Mat sub(const Mat &A, const Mat &B) { Mat C = A; for (size_t i = 0; i < A.size(); i++) for (size_t j = 0; j < A[0].size(); j++) C[i][j] = (A[i][j] + P - B[i][j]) % P; return C; }
static Mat scal(const Mat &A, ull s) { Mat C = A; for (auto &r : C) for (auto &x : r) x = mulm(x, s); return C; }
static ull trace(const Mat &A) { ull s = 0; for (size_t i = 0; i < A.size(); i++) s = (s + A[i][i]) % P; return s; }
static ull trmul(const Mat &A, const Mat &B) { ull s = 0; int n = A.size(); for (int i = 0; i < n; i++) { ull t = 0; for (int j = 0; j < n; j++) t += A[i][j] * B[j][i]; s = (s + t % P) % P; } return s; }
static Mat mpow(Mat A, int e) { Mat R = eye(A.size()); while (e) { if (e & 1) R = mul(R, A); A = mul(A, A); e >>= 1; } return R; }

// row echelon; returns rank, and (optionally) a basis of the kernel (columns)
static int rank_kernel(Mat A, vector<vector<ull>> *ker) {
    int n = A.size(), m = A[0].size(), r = 0;
    vector<int> piv;
    for (int col = 0; col < m && r < n; col++) {
        int sel = -1; for (int i = r; i < n; i++) if (A[i][col]) { sel = i; break; }
        if (sel < 0) continue;
        swap(A[sel], A[r]);
        ull inv = powm(A[r][col], P - 2);
        for (int j = 0; j < m; j++) A[r][j] = mulm(A[r][j], inv);
        for (int i = 0; i < n; i++) if (i != r && A[i][col]) { ull f = A[i][col]; for (int j = 0; j < m; j++) A[i][j] = (A[i][j] + P - mulm(f, A[r][j])) % P; }
        piv.push_back(col); r++;
    }
    if (ker) {
        ker->clear();
        vector<int> isp(m, -1); for (int i = 0; i < r; i++) isp[piv[i]] = i;
        for (int f = 0; f < m; f++) if (isp[f] < 0) {
            vector<ull> v(m, 0); v[f] = 1;
            for (int i = 0; i < r; i++) v[piv[i]] = (P - A[i][f]) % P;
            ker->push_back(v);
        }
    }
    return r;
}
static bool inverse(const Mat &A, Mat &Inv) {
    int n = A.size(); Mat M = zero(n, 2 * n);
    for (int i = 0; i < n; i++) { for (int j = 0; j < n; j++) M[i][j] = A[i][j]; M[i][n + i] = 1; }
    for (int col = 0; col < n; col++) {
        int sel = -1; for (int i = col; i < n; i++) if (M[i][col]) { sel = i; break; }
        if (sel < 0) return false;
        swap(M[sel], M[col]);
        ull inv = powm(M[col][col], P - 2);
        for (int j = 0; j < 2 * n; j++) M[col][j] = mulm(M[col][j], inv);
        for (int i = 0; i < n; i++) if (i != col && M[i][col]) { ull f = M[i][col]; for (int j = 0; j < 2 * n; j++) M[i][j] = (M[i][j] + P - mulm(f, M[col][j])) % P; }
    }
    Inv = zero(n, n); for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) Inv[i][j] = M[i][n + j];
    return true;
}
static Mat comp(const vector<int> &roots) {  // companion matrix as in round40_en_pgl4rigid.py
    int n = roots.size(); vector<ull> co(1, 1);
    for (int r : roots) { vector<ull> nc(co.size() + 1, 0); for (size_t i = 0; i < co.size(); i++) { nc[i] = (nc[i] + co[i]) % P; nc[i + 1] = (nc[i + 1] + P - mulm(co[i], pw[r])) % P; } co = nc; }
    Mat M = zero(n, n);
    for (int i = 1; i < n; i++) M[i][i - 1] = 1;
    for (int i = 0; i < n; i++) M[i][n - 1] = (P - co[n - i]) % P;
    return M;
}

struct Built { bool ok; const char *why; Mat B1, B2; int k1, k2, dl; };
static Built build(const Choice &ch) {
    Built b; b.ok = false; b.why = "";
    vector<int> pinv; for (int x : ch.e1) pinv.push_back(ex(308 - x));
    Mat Cp = comp(pinv), Ci;
    if (!inverse(Cp, Ci)) { b.why = "singular"; return b; }
    Mat A1 = scal(Ci, P - 1), A2 = comp(ch.e2), I3 = eye(3);
    ull lp = pw[ex(-ch.lam)];  // MC parameter 1/lambda
    b.B1 = eye(6); b.B2 = eye(6);
    Mat A2m = sub(A2, I3), A1m = sub(A1, I3);
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        b.B1[i][j] = mulm(lp, A1[i][j]); b.B1[i][3 + j] = mulm(lp, A2m[i][j]);
        b.B2[3 + i][j] = A1m[i][j]; b.B2[3 + i][3 + j] = mulm(lp, A2[i][j]);
    }
    b.k1 = 3 - rank_kernel(A1m, nullptr); b.k2 = 3 - rank_kernel(A2m, nullptr);
    Mat S = zero(12, 6); Mat I6 = eye(6);
    Mat d1 = sub(b.B1, I6), d2 = sub(b.B2, I6);
    for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) { S[i][j] = d1[i][j]; S[6 + i][j] = d2[i][j]; }
    b.dl = 6 - rank_kernel(S, nullptr);
    if (b.k1 + b.k2 + b.dl != 2) { b.why = "MC dimension != 4"; return b; }
    b.ok = true; return b;
}

static const int NINV = 8;
static void invariants(const Choice &ch, const Built &b, ull out[NINV]) {
    Mat B1sq = mul(b.B1, b.B1), B2p = mpow(b.B2, 7);
    Mat G = mul(B2p, B1sq), G2 = mul(G, G);
    Mat C1 = sub(mul(G2, b.B1), mul(b.B1, G2)), C2 = sub(mul(G2, b.B2), mul(b.B2, G2));
    Mat H[4] = {eye(6), b.B1, b.B2, mul(b.B1, b.B2)};
    int ha[4] = {0, 1, 0, 1}, hc[4] = {0, 0, 1, 1};
    for (int h = 0; h < 4; h++) {
        out[h] = mulm(pw[ex((14 + hc[h]) * ch.tc0 + (5 + ha[h]) * ch.ta)], trmul(C1, H[h]));
        out[4 + h] = mulm(pw[ex((15 + hc[h]) * ch.tc0 + (4 + ha[h]) * ch.ta)], trmul(C2, H[h]));
    }
}

static bool is_prime(ull n) { if (n < 2) return false; for (ull d = 2; d * d <= n; d++) if (n % d == 0) return false; return true; }
static vector<ull> primes_list(int cnt) {
    vector<ull> v; ull top = (1ULL << 30) - 1; ull p = top - (top - 1) % NN;  // p = 1 mod 616
    while ((int)v.size() < cnt) { if (is_prime(p)) v.push_back(p); p -= NN; }
    return v;
}
static void setup_prime(ull p) {
    P = p;
    for (ull g = 2;; g++) {
        ull w = powm(g, (p - 1) / NN);
        if (powm(w, NN / 2) != 1 && powm(w, NN / 7) != 1 && powm(w, NN / 11) != 1) { pw[0] = 1; for (int i = 1; i < NN; i++) pw[i] = mulm(pw[i - 1], w); return; }
    }
}

static array<int, 8> key_of(const Datum &D, int t) {
    array<int, 8> k; int a[4], c[4];
    for (int i = 0; i < 4; i++) { a[i] = ex(D.a[i] * t); c[i] = ex(D.c[i] * t); }
    sort(a, a + 4); sort(c, c + 4);
    for (int i = 0; i < 4; i++) { k[i] = a[i]; k[4 + i] = c[i]; }
    return k;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
    int type = atoi(argv[1]); string mode = argv[2];
    vector<Datum> raw = enumerate_data(type), data;
    {   // R40's enumeration lists each eigenvalue multiset 11 times (mu*zeta11^j with the base shifted by -j): deduplicate
        set<array<int, 8>> seen;
        for (auto &D : raw) if (seen.insert(key_of(D, 1)).second) data.push_back(D);
    }
    int nd = data.size();
    fprintf(stderr, "type %d: enumerated %zu (R40 count), distinct local data %d\n", type, raw.size(), nd);
    // Galois orbits
    vector<int> units; for (int t = 1; t < NN; t++) if (__gcd(t, NN) == 1) units.push_back(t);
    map<array<int, 8>, int> idx; for (int i = 0; i < nd; i++) idx[key_of(data[i], 1)] = i;
    vector<int> orb(nd, -1); vector<int> orbsize; vector<int> orbrep;
    for (int i = 0; i < nd; i++) if (orb[i] < 0) {
        int o = orbsize.size(); orbsize.push_back(0); orbrep.push_back(i);
        for (int t : units) { auto it = idx.find(key_of(data[i], t)); if (it == idx.end()) { fprintf(stderr, "not closed\n"); return 1; }
            if (orb[it->second] < 0) { orb[it->second] = o; orbsize[o]++; } }
    }
    int no = orbsize.size();
    // choices (combinatorial part)
    vector<vector<Choice>> choices(nd);
    for (int i = 0; i < nd; i++) for (int s = 0; s < 2; s++) for (int k = 0; k < 4; k++) choices[i].push_back(make_choice(data[i], type, k, s));
    if (mode == "classify") {
        setup_prime(primes_list(1)[0]);
        map<string, int> stat; int nodeg = 0; map<int,int> firstvalid;
        vector<int> degorb(no, 0);
        for (int i = 0; i < nd; i++) {
            int fv = -1; string sig;
            for (int c = 0; c < 8; c++) {
                const Choice &ch = choices[i][c]; string w;
                if (!ch.combo_ok) w = ch.why; else { Built b = build(ch); w = b.ok ? "ok" : b.why; if (b.ok && fv < 0) fv = c; }
                sig += (c ? "|" : "") + w;
            }
            firstvalid[fv]++;
            if (fv < 0) { nodeg++; degorb[orb[i]] = 1; stat[sig]++; }
        }
        printf("type %d: data %d, Galois orbits %d (sizes:", type, nd, no);
        map<int,int> sz; for (int s : orbsize) sz[s]++; for (auto &q : sz) printf(" %dx%d", q.second, q.first); printf(")\n");
        printf("  index of first valid choice (c = 4*sgnbit + k; -1 = none):"); for (auto &q : firstvalid) printf(" %d:%d", q.first, q.second); printf("\n");
        int nodo = 0; for (int o = 0; o < no; o++) nodo += degorb[o];
        printf("  data with no valid choice: %d in %d orbits\n", nodeg, nodo);
        for (auto &q : stat) printf("   %6d  %s\n", q.second, q.first.c_str());
        for (int o = 0; o < no; o++) if (degorb[o]) { const Datum &D = data[orbrep[o]];
            printf("  DEG orbit %d size %d rep a=(%d,%d,%d,%d) c=(%d,%d,%d,%d)\n", o, orbsize[o], D.a[0], D.a[1], D.a[2], D.a[3], D.c[0], D.c[1], D.c[2], D.c[3]); }
        return 0;
    }
    if (mode == "verify") {
        int np = atoi(argv[3]); vector<ull> ps = primes_list(np);
        for (ull p : ps) {
            setup_prime(p);
            long checked = 0, bad = 0, epsmismatch = 0, allchoices_agree = 0, multi = 0; map<int, long> whyc;
            for (int i = 0; i < nd; i++) {
                const Datum &D = data[i]; vector<array<ull, NINV>> vals;
                for (int cix = 0; cix < 8; cix++) {
                    const Choice &ch = choices[i][cix]; if (!ch.combo_ok) continue;
                    Built b = build(ch); if (!b.ok) continue;
                    // explicit quotient
                    vector<vector<ull>> K1, K2, L;
                    Mat I3 = eye(3), I6 = eye(6);
                    Mat A1m = zero(3, 3), A2m = zero(3, 3);
                    for (int r = 0; r < 3; r++) for (int q = 0; q < 3; q++) { A1m[r][q] = b.B1[r][q]; A2m[r][q] = b.B2[3 + r][3 + q]; }
                    ull l = pw[ch.lam];  // B1 top-left = A1/lambda, B2 bottom-right = A2/lambda
                    A1m = sub(scal(A1m, l), I3); A2m = sub(scal(A2m, l), I3);
                    rank_kernel(A1m, &K1); rank_kernel(A2m, &K2);
                    Mat S = zero(12, 6); Mat d1 = sub(b.B1, I6), d2 = sub(b.B2, I6);
                    for (int r = 0; r < 6; r++) for (int q = 0; q < 6; q++) { S[r][q] = d1[r][q]; S[6 + r][q] = d2[r][q]; }
                    rank_kernel(S, &L);
                    vector<vector<ull>> W;
                    for (auto &v : K1) { vector<ull> u(6, 0); for (int r = 0; r < 3; r++) u[r] = v[r]; W.push_back(u); }
                    for (auto &v : K2) { vector<ull> u(6, 0); for (int r = 0; r < 3; r++) u[3 + r] = v[r]; W.push_back(u); }
                    for (auto &v : L) W.push_back(v);
                    int wd = W.size();
                    vector<vector<ull>> basis = W;
                    for (int e = 0; e < 6 && (int)basis.size() < 6; e++) {
                        vector<vector<ull>> tr = basis; vector<ull> u(6, 0); u[e] = 1; tr.push_back(u);
                        Mat T = zero(tr.size(), 6); for (size_t r = 0; r < tr.size(); r++) T[r] = tr[r];
                        if (rank_kernel(T, nullptr) == (int)tr.size()) basis = tr;
                    }
                    Mat Pm = zero(6, 6); for (int q = 0; q < 6; q++) for (int r = 0; r < 6; r++) Pm[r][q] = basis[q][r];
                    Mat Pi; if (!inverse(Pm, Pi)) { bad++; continue; }
                    Mat Q1 = mul(Pi, mul(b.B1, Pm)), Q2 = mul(Pi, mul(b.B2, Pm));
                    bool inv_ok = true;
                    for (int r = wd; r < 6; r++) for (int q = 0; q < wd; q++) if (Q1[r][q] || Q2[r][q]) inv_ok = false;
                    Mat a = zero(4, 4), c = zero(4, 4);
                    for (int r = 0; r < 4; r++) for (int q = 0; q < 4; q++) { a[r][q] = mulm(pw[ch.ta], Q1[wd + r][wd + q]); c[r][q] = mulm(pw[ch.tc0], Q2[wd + r][wd + q]); }
                    Mat s = mul(a, c), I4 = eye(4);
                    bool ok = inv_ok && wd == 2;
                    int why = ok ? 0 : 1;
                    if (ok && !(mpow(a, 7) == I4)) { ok = false; why = 2; }
                    if (ok && !(mul(s, s) == I4)) { ok = false; why = 3; }
                    if (ok && !(mpow(c, 11) == scal(I4, pw[ex(11 * D.mu)]))) { ok = false; why = 4; }
                    // eigenvalues with multiplicity: char poly via rank of (M - x) and products
                    auto kerdim = [&](const Mat &M, int e) { return 4 - rank_kernel(sub(M, scal(I4, pw[e])), nullptr); };
                    map<int, int> ma, mc; for (int t = 0; t < 4; t++) { ma[D.a[t]]++; mc[D.c[t]]++; }
                    if (ok) for (auto &q : ma) if (kerdim(a, q.first) != q.second) { ok = false; why = 5; }
                    if (ok) for (auto &q : mc) if (kerdim(c, q.first) != q.second) { ok = false; why = 6; }
                    if (ok && !(kerdim(s, 0) == 2 && kerdim(s, 308) == 2)) { ok = false; why = 7; }
                    // irreducibility: positive words of length <= 6 in a, c span M_4
                    vector<Mat> words = {I4}; vector<Mat> frontier = {I4};
                    for (int len = 0; len < 6; len++) { vector<Mat> nf; for (auto &M : frontier) { nf.push_back(mul(M, a)); nf.push_back(mul(M, c)); } words.insert(words.end(), nf.begin(), nf.end()); frontier = nf; }
                    Mat span = zero(words.size(), 16); for (size_t r = 0; r < words.size(); r++) for (int q = 0; q < 16; q++) span[r][q] = words[r][q / 4][q % 4];
                    if (ok && rank_kernel(span, nullptr) != 16) { ok = false; why = 8; }
                    if (!ok) whyc[why]++;
                    // invariants directly on the quotient
                    Mat g = mul(mpow(c, 7), mul(a, a)), g2 = mul(g, g);
                    Mat Ca = sub(mul(g2, a), mul(a, g2)), Cc = sub(mul(g2, c), mul(c, g2));
                    Mat H[4] = {I4, a, c, mul(a, c)};
                    array<ull, NINV> direct, viaV2;
                    for (int h = 0; h < 4; h++) { direct[h] = trmul(Ca, H[h]); direct[4 + h] = trmul(Cc, H[h]); }
                    ull o[NINV]; invariants(ch, b, o); for (int t = 0; t < NINV; t++) viaV2[t] = o[t];
                    if (direct != viaV2) epsmismatch++;
                    bool nz = false; for (int t = 0; t < NINV; t++) nz = nz || direct[t];
                    if (!ok) bad++; else { checked++; vals.push_back(direct); if (!nz) printf("ZERO invariants: datum %d choice %d\n", i, cix); }
                }
                if (vals.size() > 1) { multi++; bool ag = true; for (auto &v : vals) ag = ag && v == vals[0]; allchoices_agree += ag; }
            }
            printf("p = %llu: verified tuples %ld, failed checks %ld, eps(V^2) != eps(quotient): %ld; data with >= 2 valid choices %ld, all choices agree %ld\n",
                   p, checked, bad, epsmismatch, multi, allchoices_agree);
            for (auto &q : whyc) printf("   failed check %d: %ld\n", q.first, q.second);
            fflush(stdout);
        }
        return 0;
    }
    if (mode == "norms") {
        int np = atoi(argv[3]); FILE *fo = fopen(argv[4], "w");
        vector<ull> ps = primes_list(np);
        fprintf(fo, "# type %d data %d orbits %d\n", type, nd, no);
        for (int o = 0; o < no; o++) { const Datum &D = data[orbrep[o]]; fprintf(fo, "O %d %d %d %d %d %d %d %d %d %d\n", o, orbsize[o], D.a[0], D.a[1], D.a[2], D.a[3], D.c[0], D.c[1], D.c[2], D.c[3]); }
        for (ull p : ps) {
            setup_prime(p);
            vector<array<ull, NINV>> prod(no); vector<int> cnt(no, 0);
            for (auto &a : prod) a.fill(1);
            for (int i = 0; i < nd; i++) {
                int fv = -1; Built b;
                for (int c = 0; c < 8 && fv < 0; c++) { if (!choices[i][c].combo_ok) continue; b = build(choices[i][c]); if (b.ok) fv = c; }
                if (fv < 0) continue;
                ull v[NINV]; invariants(choices[i][fv], b, v);
                int o = orb[i]; cnt[o]++;
                for (int t = 0; t < NINV; t++) prod[o][t] = mulm(prod[o][t], v[t]);
            }
            fprintf(fo, "P %llu\n", p);
            for (int o = 0; o < no; o++) { if (cnt[o] == 0) continue; if (cnt[o] != orbsize[o]) fprintf(fo, "PARTIAL %d %d\n", o, cnt[o]);
                fprintf(fo, "%d", o); for (int t = 0; t < NINV; t++) fprintf(fo, " %llu", prod[o][t]); fprintf(fo, "\n"); }
            fflush(fo);
        }
        fclose(fo);
        return 0;
    }
    return 1;
}
