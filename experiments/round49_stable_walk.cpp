// Round 49 `stable` (research/round-49-stable.md, section 2): searches of candidates' 3-deformation classes for
// special polyhedra P' with Gamma(P') free, steered by exact obstructions.
//
// The move engine (T, N, L and inverses, canonical form) is Round 35's round35_stable_mm.cpp and the face tracer /
// hom counter is Round 36's round36_orbifold_mm.cpp, both included verbatim (inside namespace r36).
//
// Per class P (contractible, tw = k twisted cells), with Gamma = <non-tree edges | untwisted cell words, squared
// twisted cell words> (BFS tree from vertex 0, as Rounds 36-48):
//   TW0    k = 0: no twisted cell (reported separately; Gamma = pi_1(P) = 1, Theorem D does not apply);
//   THMC   k >= 1 and every untwisted cell has even length: Gamma is not free (Round 47 Theorem C);
//   DP     the dihedral defect Delta_p = sum over the 2^k characters chi of (dim Z^1(Gamma; F_p^chi) - |J_chi|),
//          J_chi = twisted cells f with chi(df) = -1, is > 0 for p = 3, 5 or 7: then
//          |Hom(Gamma, D_p)| = sum_chi p^{dim Z^1} > (1 + p)^k = |Hom((Z/2)^{*k}, D_p)|, so Gamma is not free
//          (round-36-orbifold Proposition 5.2: Delta_p = sum_J dim H_2(P_J; F_p));
//   B4     a homomorphism rho: Gamma -> S_4 whose pullback to the Sigma graph has more components than Gamma has
//          orbits on {0,1,2,3} (Theorem D (iv') with a Gamma-set of size <= 4; certificate line in Round 48's BCERT
//          format, --cert FILE, checked by round48_stable_bcheck.py); tested only if the earlier stages pass;
//   SURV   none of these: written to the survivor file ("tw V code") for Theorem D (round48_stable_bdry.py:
//          coset enumeration, index 1 = FREE); SURV_B4LIM: the S_4 enumeration hit --maxleaves.
// Delta_p is computed by exact Gaussian elimination mod p of the affine-hom equations (x -> chi(e) x + c(e)):
// untwisted cells and twisted cells with chi(df) = +1 must have zero translation part.
//
// Modes (FILE NAME as in round35_stable_mm):
//   dsearch FILE NAME CAP MOVES [--maxtw T] [--timelimit S] [--maxstates N] [--out SURV] [--primes 3,5,7]
//           BFS of the pruned graph (V <= CAP, tw <= T); every class with tw <= T is classified.
//   danneal FILE NAME CAP MOVES [--maxtw T --temp t --lam l --mu m --seed s --timelimit S --out SURV]
//           Metropolis walk on E = Delta_3 + Delta_5 + 2 [THMC] + [Delta_7 > 0]/2 + [B4] + mu tw + lam max(0, V - V0), moves with
//           tw > T rejected; every distinct visited class is classified.
//   dtest   LTFILE [--primes 3,5,7]   classify the lines "tw V code"; prints "tw V D3 D5 D7 thmC verdict".
//   hcheck  SAMPLEFILE [--maxtw7 7]   re-check Delta_p > 0 <=> |Hom(Gamma, D_p)| > (1+p)^tw (p = 3, 5, 7) with Round 36's
//           backtracking counter on sample lines (independent of the linear algebra).
// Common options: --cert FILE (B4 certificates), --deg4 0|1 (default 1), --maxleaves N (S_4 leaves, default 3e6),
//   --sample FILE --sampleprob q (each classified class written with probability q: "tw V code verdict D3 D5 D7"),
//   --degn 5|6 (after B4, the boundary test on every Gamma-set of size 5, then 6: verdicts B5, B6),
//   --maxleavesn N (leaf limit of that enumeration, default 3e6).
//
// Build: g++ -O2 -march=native -std=c++17 -I experiments -o walk49 experiments/round49_stable_walk.cpp
#include <bits/stdc++.h>
namespace r36 {  // Round 36's engine (with Round 35's) in its own namespace; its main() becomes r36::main
#include "round36_orbifold_mm.cpp"
}
using namespace std;
using namespace r36;

static long long powmod(long long b, long long e, long long p) { long long r = 1; b %= p; if (b < 0) b += p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }

// rank of a matrix mod p (rows of length n), destructive
static int rank_mod(vector<vector<int>>& M, int n, int p) {
    int r = 0;
    for (int c = 0; c < n && r < (int)M.size(); c++) {
        int piv = -1;
        for (int i = r; i < (int)M.size(); i++) if (M[i][c] % p) { piv = i; break; }
        if (piv < 0) continue;
        swap(M[piv], M[r]);
        long long iv = powmod(M[r][c], p - 2, p);
        for (int j = c; j < n; j++) M[r][j] = (int)(M[r][j] * iv % p);
        for (int i = 0; i < (int)M.size(); i++) {
            if (i == r || M[i][c] % p == 0) continue;
            long long f = M[i][c];
            for (int j = c; j < n; j++) { M[i][j] = (int)((M[i][j] - f * M[r][j]) % p); if (M[i][j] < 0) M[i][j] += p; }
        }
        r++;
    }
    return r;
}

struct DInfo {
    int tw = 0, V = 0;
    bool thmC = false;           // tw >= 1 and all untwisted cells even
    int delta[3] = {0, 0, 0};    // Delta_3, Delta_5, Delta_7 (-1: not computed)
    int nchar = 0;               // number of characters found (must be 2^tw)
    bool bad = false;            // inconsistency (should never happen)
};

static vector<int> PRIMES = {3, 5, 7};

static DInfo dclassify(const Poly& P, bool all_primes = true) {
    DInfo D;
    D.V = P.V;
    int E;
    vector<OFace> F = oface_list(P, E);
    int V = P.V;
    vector<int> eoh(4 * V, -1);
    {
        int k = 0;
        for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) { eoh[h] = k; eoh[P.partner[h]] = k; k++; }
    }
    vector<char> tree(E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[eoh[h]] = 1; q.push_back(u); }
        }
    }
    vector<int> gidx(E, -1);
    int n = 0;
    for (int e = 0; e < E; e++) if (!tree[e]) gidx[e] = n++;
    int tw = 0;
    bool anyodd = false;
    for (auto& f : F) { if (f.tw) tw++; else if (f.bd.size() % 2) anyodd = true; }
    D.tw = tw;
    D.thmC = tw >= 1 && !anyodd;
    if (tw == 0) return D;
    // characters: x in F_2^n with sum over untwisted cells = 0
    vector<vector<int>> A;
    for (auto& f : F) {
        if (f.tw) continue;
        vector<int> row(n, 0);
        for (auto& [e, s] : f.bd) if (gidx[e] >= 0) row[gidx[e]] ^= 1;
        A.push_back(row);
    }
    // null space over F_2
    vector<vector<int>> M = A;
    int r = 0;
    vector<int> pivcol;
    for (int c = 0; c < n && r < (int)M.size(); c++) {
        int piv = -1;
        for (int i = r; i < (int)M.size(); i++) if (M[i][c]) { piv = i; break; }
        if (piv < 0) continue;
        swap(M[piv], M[r]);
        for (int i = 0; i < (int)M.size(); i++) if (i != r && M[i][c]) for (int j = c; j < n; j++) M[i][j] ^= M[r][j];
        pivcol.push_back(c);
        r++;
    }
    vector<char> ispiv(n, 0);
    for (int c : pivcol) ispiv[c] = 1;
    vector<vector<int>> basis;
    for (int fc = 0; fc < n; fc++) {
        if (ispiv[fc]) continue;
        vector<int> x(n, 0);
        x[fc] = 1;
        for (int i = 0; i < r; i++) if (M[i][fc]) x[pivcol[i]] = 1;
        basis.push_back(x);
    }
    int k = basis.size();
    D.nchar = 1 << k;
    if (k != tw || k > 16) { D.bad = true; return D; }
    vector<int> chi(n);
    for (int pi = 0; pi < (all_primes ? (int)PRIMES.size() : 1); pi++) {
        int p = PRIMES[pi];
        long long total = 0;
        for (int mask = 0; mask < (1 << k); mask++) {
            fill(chi.begin(), chi.end(), 0);
            for (int b = 0; b < k; b++) if (mask >> b & 1) for (int j = 0; j < n; j++) chi[j] ^= basis[b][j];
            // rows
            vector<vector<int>> R;
            int J = 0;
            for (auto& f : F) {
                int lin = 0;  // parity of chi along the word
                vector<int> row(n, 0);
                for (auto& [e, s] : f.bd) {
                    int g = gidx[e];
                    if (g < 0) continue;
                    int sg = lin ? -1 : 1;                 // prefix linear part
                    int ce = (s > 0) ? 1 : (chi[g] ? 1 : -1);  // forward: +c_e; backward: -chi_e c_e
                    row[g] = ((row[g] + sg * ce) % p + p) % p;
                    lin ^= chi[g];
                }
                if (f.tw && lin) { J++; continue; }       // involution automatically
                if (!f.tw && lin) { D.bad = true; return D; }  // chi not a character
                R.push_back(row);
            }
            int rk = rank_mod(R, n, p);
            int dimZ = n - rk;
            int h = dimZ - J;
            if (h < 0) { D.bad = true; return D; }
            total += h;
        }
        D.delta[pi] = (int)total;
    }
    return D;
}

// ------------------------------------------------------------------------------------------------
// Degree-<=4 boundary test (Theorem D, (iv'), on every Gamma-set of size <= 4): enumerate all homomorphisms
// rho: Gamma -> S_4 (tree edges -> 1, untwisted cells trivial, twisted cells involutions) and stop at the first one
// whose pullback to the Sigma graph has more components than Gamma has orbits on {0,1,2,3}.  The certificate is
// written in Round 48's BCERT format (checked by round48_stable_bcheck.py).  Returns 1 (certificate), 0 (no
// action of degree <= 4 obstructs), -1 (leaf limit hit).
struct S4Tab {
    vector<array<int, 4>> el;
    int mul[24][24], inv[24];
    bool sq1[24];
    void init() {
        array<int, 4> a = {0, 1, 2, 3};
        do el.push_back(a); while (next_permutation(a.begin(), a.end()));
        auto idx = [&](const array<int, 4>& p) { return (int)(find(el.begin(), el.end(), p) - el.begin()); };
        for (int i = 0; i < 24; i++)
            for (int j = 0; j < 24; j++) {
                array<int, 4> p;
                for (int x = 0; x < 4; x++) p[x] = el[j][el[i][x]];   // i first, then j (right action)
                mul[i][j] = idx(p);
            }
        for (int i = 0; i < 24; i++) for (int j = 0; j < 24; j++) if (mul[i][j] == 0) inv[i] = j;
        for (int i = 0; i < 24; i++) sq1[i] = mul[i][i] == 0;
    }
};
static S4Tab S4T;
static long long DEG4_MAXLEAVES = 3000000LL;

struct Deg4 {
    const Poly* P;
    vector<OFace> F;
    int E;
    vector<int> order, lab, forced;
    vector<vector<int>> check_at;
    vector<int> eoh;
    long long leaves = 0;
    bool found = false, aborted = false;
    int first_free = -1;
    int classrep[5];
    vector<int> cert;  // S4 element per edge
    int hol(const OFace& f) const {
        int h = 0;
        for (auto& [e, s] : f.bd) h = S4T.mul[h][s > 0 ? lab[e] : S4T.inv[lab[e]]];
        return h;
    }
    bool ok_face(int fi) const { int h = hol(F[fi]); return F[fi].tw ? S4T.sq1[h] : h == 0; }
    int find(vector<int>& p, int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
    bool leaf_obstructs() {
        int V = P->V;
        // orbits of Gamma on {0..3}
        vector<int> po(4);
        iota(po.begin(), po.end(), 0);
        for (int e = 0; e < E; e++) for (int x = 0; x < 4; x++) { int a = find(po, x), b = find(po, S4T.el[lab[e]][x]); if (a != b) po[a] = b; }
        int orbits = 0;
        for (int x = 0; x < 4; x++) if (find(po, x) == x) orbits++;
        vector<int> pp(16 * V);
        iota(pp.begin(), pp.end(), 0);
        for (int h = 0; h < 4 * V; h++) {
            int h2 = P->partner[h];
            if (h2 < h) continue;  // each edge once: both directions give the same unions
            int v = h >> 2, j = h & 3, w = h2 >> 2;
            const array<int, 4>& g = S4T.el[lab[eoh[h]]];
            for (int i = 0; i < 4; i++) {
                if (i == j) continue;
                int i2 = P->perm[h][i];
                for (int x = 0; x < 4; x++) {
                    int a = find(pp, (4 * v + i) * 4 + x), b = find(pp, (4 * w + i2) * 4 + g[x]);
                    if (a != b) pp[a] = b;
                }
            }
        }
        int comps = 0;
        for (int x = 0; x < 16 * V; x++) if (find(pp, x) == x) comps++;
        return comps > orbits;
    }
    void rec(size_t i) {
        if (found || aborted) return;
        if (i == order.size()) {
            if (++leaves > DEG4_MAXLEAVES) { aborted = true; return; }
            if (leaf_obstructs()) { found = true; cert = lab; }
            return;
        }
        int e = order[i];
        if (forced[i] >= 0) {
            const OFace& f = F[forced[i]];
            int A = 0, B = 0, s = 0;
            bool after = false;
            for (auto& [e2, s2] : f.bd) {
                if (e2 == e) { s = s2; after = true; continue; }
                int y = s2 > 0 ? lab[e2] : S4T.inv[lab[e2]];
                if (!after) A = S4T.mul[A][y]; else B = S4T.mul[B][y];
            }
            int xs = S4T.mul[S4T.inv[A]][S4T.inv[B]];
            lab[e] = s > 0 ? xs : S4T.inv[xs];
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
            lab[e] = -1;
            return;
        }
        // the first free generator only needs one image per S_4-conjugacy class (the obstruction is invariant under
        // relabelling {0,1,2,3}); CLASSREP lists id, (01), (01)(23), (012), (0123)
        bool firstfree = (int)i == first_free;
        int nx = firstfree ? 5 : 24;
        for (int xi = 0; xi < nx && !found && !aborted; xi++) {
            int x = firstfree ? classrep[xi] : xi;
            lab[e] = x;
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
        }
        lab[e] = -1;
    }
};

static int bdry_deg4(const Poly& P, string* certline, const string& codestr) {
    int V = P.V;
    Deg4 C;
    C.P = &P;
    C.F = oface_list(P, C.E);
    int E = C.E;
    C.eoh.assign(4 * V, -1);
    {
        int k = 0;
        for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) { C.eoh[h] = k; C.eoh[P.partner[h]] = k; k++; }
    }
    vector<char> tree(E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[C.eoh[h]] = 1; q.push_back(u); }
        }
    }
    C.lab.assign(E, -1);
    vector<int> freee;
    for (int e = 0; e < E; e++) { if (tree[e]) C.lab[e] = 0; else freee.push_back(e); }
    vector<char> placed(E, 0);
    for (int e = 0; e < E; e++) placed[e] = tree[e];
    while (C.order.size() < freee.size()) {
        vector<long> score(E, LONG_MIN);
        for (int e : freee) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < C.F.size(); i++) {
            map<int, int> un;
            for (auto& [e, s] : C.F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                if (un.size() == 1) { score[kv.first] += 100; if (!C.F[i].tw && kv.second == 1) score[kv.first] += 100000; }
                score[kv.first] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : freee) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    vector<int> pos(E, -1);
    for (size_t i = 0; i < C.order.size(); i++) pos[C.order[i]] = i;
    C.check_at.assign(C.order.size(), {});
    C.forced.assign(C.order.size(), -1);
    for (size_t fi = 0; fi < C.F.size(); fi++) {
        int last = -1;
        for (auto& [e, s] : C.F[fi].bd) last = max(last, pos[e]);
        if (last < 0) { if (!C.ok_face(fi)) return 0; continue; }
        C.check_at[last].push_back(fi);
        if (!C.F[fi].tw && C.forced[last] < 0) {
            int occ = 0;
            for (auto& [e, s] : C.F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced[last] = fi;
        }
    }
    for (size_t i = 0; i < C.order.size(); i++) if (C.forced[i] < 0) { C.first_free = i; break; }
    {
        const int reps[5][4] = {{0, 1, 2, 3}, {1, 0, 2, 3}, {1, 0, 3, 2}, {1, 2, 0, 3}, {1, 2, 3, 0}};
        for (int r = 0; r < 5; r++) {
            array<int, 4> p = {reps[r][0], reps[r][1], reps[r][2], reps[r][3]};
            C.classrep[r] = (int)(find(S4T.el.begin(), S4T.el.end(), p) - S4T.el.begin());
        }
    }
    if (C.order.empty()) { if (C.leaf_obstructs()) { C.found = true; C.cert = C.lab; } }
    else C.rec(0);
    if (C.found) {
        if (certline) {
            string r;
            for (int e = 0; e < E; e++) {
                if (e) r += ";";
                const array<int, 4>& g = S4T.el[C.cert[e]];
                for (int x = 0; x < 4; x++) { if (x) r += "."; r += to_string(g[x]); }
            }
            *certline = "BCERT deg4 n=4 rho=" + r + " code=" + codestr;
        }
        return 1;
    }
    return C.aborted ? -1 : 0;
}

// ------------------------------------------------------------------------------------------------
// The same boundary test on every Gamma-set of size <= n for n = 5, 6 (homomorphisms Gamma -> S_n), used on the
// survivors of the degree-4 stage (--degn N).  Certificates: "BCERT degN n=N ...".
struct SymTab {
    int d = 0, N = 0;
    vector<vector<int>> el;
    vector<int> mul, inv;   // mul[i*N+j]: i first, then j
    vector<char> sq1;
    vector<int> classrep;
    void init(int dd) {
        d = dd;
        vector<int> a(d);
        iota(a.begin(), a.end(), 0);
        do el.push_back(a); while (next_permutation(a.begin(), a.end()));
        N = el.size();
        map<vector<int>, int> idx;
        for (int i = 0; i < N; i++) idx[el[i]] = i;
        mul.assign(N * N, 0);
        inv.assign(N, 0);
        sq1.assign(N, 0);
        vector<int> p(d);
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++) {
                for (int x = 0; x < d; x++) p[x] = el[j][el[i][x]];
                mul[i * N + j] = idx[p];
            }
        for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) if (mul[i * N + j] == 0) inv[i] = j;
        for (int i = 0; i < N; i++) sq1[i] = mul[i * N + i] == 0;
        // conjugacy class representatives: one per cycle type
        set<vector<int>> types;
        for (int i = 0; i < N; i++) {
            vector<int> seen(d, 0), ct;
            for (int x = 0; x < d; x++) {
                if (seen[x]) continue;
                int l = 0, y = x;
                while (!seen[y]) { seen[y] = 1; y = el[i][y]; l++; }
                ct.push_back(l);
            }
            sort(ct.begin(), ct.end());
            if (types.insert(ct).second) classrep.push_back(i);
        }
    }
};
static SymTab SYMT[7];
static long long DEGN_MAXLEAVES = 3000000LL;

struct DegN {
    const SymTab* T;
    const Poly* P;
    vector<OFace> F;
    int E;
    vector<int> order, lab, forced, eoh;
    vector<vector<int>> check_at;
    long long leaves = 0;
    bool found = false, aborted = false;
    int first_free = -1;
    vector<int> cert;
    int hol(const OFace& f) const {
        int h = 0, N = T->N;
        for (auto& [e, s] : f.bd) h = T->mul[h * N + (s > 0 ? lab[e] : T->inv[lab[e]])];
        return h;
    }
    bool ok_face(int fi) const { int h = hol(F[fi]); return F[fi].tw ? T->sq1[h] : h == 0; }
    static int fnd(vector<int>& p, int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
    bool leaf_obstructs() {
        int V = P->V, d = T->d;
        vector<int> po(d);
        iota(po.begin(), po.end(), 0);
        for (int e = 0; e < E; e++) for (int x = 0; x < d; x++) { int a = fnd(po, x), b = fnd(po, T->el[lab[e]][x]); if (a != b) po[a] = b; }
        int orbits = 0;
        for (int x = 0; x < d; x++) if (fnd(po, x) == x) orbits++;
        vector<int> pp(4 * V * d);
        iota(pp.begin(), pp.end(), 0);
        for (int h = 0; h < 4 * V; h++) {
            int h2 = P->partner[h];
            if (h2 < h) continue;
            int v = h >> 2, j = h & 3, w = h2 >> 2;
            const vector<int>& g = T->el[lab[eoh[h]]];
            for (int i = 0; i < 4; i++) {
                if (i == j) continue;
                int i2 = P->perm[h][i];
                for (int x = 0; x < d; x++) {
                    int a = fnd(pp, (4 * v + i) * d + x), b = fnd(pp, (4 * w + i2) * d + g[x]);
                    if (a != b) pp[a] = b;
                }
            }
        }
        int comps = 0;
        for (int x = 0; x < 4 * V * d; x++) if (fnd(pp, x) == x) comps++;
        return comps > orbits;
    }
    void rec(size_t i) {
        if (found || aborted) return;
        if (i == order.size()) {
            if (++leaves > DEGN_MAXLEAVES) { aborted = true; return; }
            if (leaf_obstructs()) { found = true; cert = lab; }
            return;
        }
        int e = order[i], N = T->N;
        if (forced[i] >= 0) {
            const OFace& f = F[forced[i]];
            int A = 0, B = 0, s = 0;
            bool after = false;
            for (auto& [e2, s2] : f.bd) {
                if (e2 == e) { s = s2; after = true; continue; }
                int y = s2 > 0 ? lab[e2] : T->inv[lab[e2]];
                if (!after) A = T->mul[A * N + y]; else B = T->mul[B * N + y];
            }
            int xs = T->mul[T->inv[A] * N + T->inv[B]];
            lab[e] = s > 0 ? xs : T->inv[xs];
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
            lab[e] = -1;
            return;
        }
        bool firstfree = (int)i == first_free;
        int nx = firstfree ? (int)T->classrep.size() : N;
        for (int xi = 0; xi < nx && !found && !aborted; xi++) {
            int x = firstfree ? T->classrep[xi] : xi;
            lab[e] = x;
            bool ok = true;
            for (int fi : check_at[i]) if (!ok_face(fi)) { ok = false; break; }
            if (ok) rec(i + 1);
        }
        lab[e] = -1;
    }
};

static int bdry_degn(const Poly& P, int d, string* certline, const string& codestr) {
    if (SYMT[d].d != d) SYMT[d].init(d);
    int V = P.V;
    DegN C;
    C.T = &SYMT[d];
    C.P = &P;
    C.F = oface_list(P, C.E);
    int E = C.E;
    C.eoh.assign(4 * V, -1);
    {
        int k = 0;
        for (int h = 0; h < 4 * V; h++) if (h < P.partner[h]) { C.eoh[h] = k; C.eoh[P.partner[h]] = k; k++; }
    }
    vector<char> tree(E, 0);
    vector<int> par(V, -2);
    par[0] = -1;
    deque<int> q = {0};
    while (!q.empty()) {
        int v = q.front(); q.pop_front();
        for (int s = 0; s < 4; s++) {
            int h = 4 * v + s, u = P.partner[h] >> 2;
            if (par[u] == -2) { par[u] = v; tree[C.eoh[h]] = 1; q.push_back(u); }
        }
    }
    C.lab.assign(E, -1);
    vector<int> freee;
    for (int e = 0; e < E; e++) { if (tree[e]) C.lab[e] = 0; else freee.push_back(e); }
    vector<char> placed(E, 0);
    for (int e = 0; e < E; e++) placed[e] = tree[e];
    while (C.order.size() < freee.size()) {
        vector<long> score(E, LONG_MIN);
        for (int e : freee) if (!placed[e]) score[e] = 0;
        for (size_t i = 0; i < C.F.size(); i++) {
            map<int, int> un;
            for (auto& [e, s] : C.F[i].bd) if (!placed[e]) un[e]++;
            if (un.empty()) continue;
            int nun = 0;
            for (auto& kv : un) nun += kv.second;
            for (auto& kv : un) {
                if (un.size() == 1) { score[kv.first] += 100; if (!C.F[i].tw && kv.second == 1) score[kv.first] += 100000; }
                score[kv.first] += 10 - min(nun, 10);
            }
        }
        int best = -1;
        for (int e : freee) if (!placed[e] && (best < 0 || score[e] > score[best])) best = e;
        C.order.push_back(best);
        placed[best] = 1;
    }
    vector<int> pos(E, -1);
    for (size_t i = 0; i < C.order.size(); i++) pos[C.order[i]] = i;
    C.check_at.assign(C.order.size(), {});
    C.forced.assign(C.order.size(), -1);
    for (size_t fi = 0; fi < C.F.size(); fi++) {
        int last = -1;
        for (auto& [e, s] : C.F[fi].bd) last = max(last, pos[e]);
        if (last < 0) { if (!C.ok_face(fi)) return 0; continue; }
        C.check_at[last].push_back(fi);
        if (!C.F[fi].tw && C.forced[last] < 0) {
            int occ = 0;
            for (auto& [e, s] : C.F[fi].bd) if (pos[e] == last) occ++;
            if (occ == 1) C.forced[last] = fi;
        }
    }
    for (size_t i = 0; i < C.order.size(); i++) if (C.forced[i] < 0) { C.first_free = i; break; }
    if (C.order.empty()) { if (C.leaf_obstructs()) { C.found = true; C.cert = C.lab; } }
    else C.rec(0);
    if (C.found) {
        if (certline) {
            string r;
            for (int e = 0; e < E; e++) {
                if (e) r += ";";
                const vector<int>& g = C.T->el[C.cert[e]];
                for (int x = 0; x < d; x++) { if (x) r += "."; r += to_string(g[x]); }
            }
            *certline = "BCERT deg" + to_string(d) + " n=" + to_string(d) + " rho=" + r + " code=" + codestr;
        }
        return 1;
    }
    return C.aborted ? -1 : 0;
}
static int DEGN = 0;   // --degn 5 or 6: after B4, test every Gamma-set of size <= DEGN

static bool DO_DEG4 = true;
static FILE* CERTF = nullptr;

static const char* dverdict(const DInfo& D) {
    if (D.bad) return "BAD";
    if (D.tw == 0) return "TW0";
    if (D.thmC) return "THMC";
    for (int i = 0; i < 3; i++) if (D.delta[i] > 0) return i == 0 ? "D3" : i == 1 ? "D5" : "D7";
    return "SURV";
}

struct DStats {
    map<pair<int, string>, long> hist;  // (tw, verdict)
    long tested = 0, surv = 0, tw0 = 0;
    FILE* out = nullptr;
    FILE* samplef = nullptr;   // --sample FILE --sampleprob q: a random sample of classified classes with verdicts
    double sampleprob = 0;
    mt19937_64 srng{4949};
    string record(const Poly& P, const DInfo& D, const string& code) {
        tested++;
        string v = dverdict(D);
        if (v == "SURV" && DO_DEG4) {
            Poly Pc = decode(code);   // the canonical polyhedron: certificates refer to the code
            string line;
            int r = bdry_deg4(Pc, &line, code_str(code));
            if (r == 1) { v = "B4"; if (CERTF) { fprintf(CERTF, "%s\n", line.c_str()); fflush(CERTF); } }
            else if (r == -1) v = "SURV_B4LIM";
            for (int dd = 5; dd <= DEGN && v != "B4"; dd++) {
                int r2 = bdry_degn(Pc, dd, &line, code_str(code));
                if (r2 == 1) { v = "B" + to_string(dd); if (CERTF) { fprintf(CERTF, "%s\n", line.c_str()); fflush(CERTF); } break; }
            }
        }
        hist[{D.tw, v}]++;
        if (v == "SURV" || v == "SURV_B4LIM" || v == "TW0" || v == "BAD") {
            if (v != "TW0" && v != "BAD") surv++;
            if (v == "TW0") tw0++;
            if (out) { fprintf(out, "%d %d %s\n", D.tw, P.V, code_str(code).c_str()); fflush(out); }
            fprintf(stderr, "   %s: tw=%d V=%d\n", v.c_str(), D.tw, P.V);
        }
        if (samplef && uniform_real_distribution<double>(0, 1)(srng) < sampleprob) {
            fprintf(samplef, "%d %d %s %s %d %d %d\n", D.tw, P.V, code_str(code).c_str(), v.c_str(), D.delta[0], D.delta[1],
                    D.delta[2]);
            fflush(samplef);
        }
        return v;
    }
    void print() const {
        printf("classified=%ld survivors=%ld tw0=%ld\n  (tw,verdict): ", tested, surv, tw0);
        for (auto& kv : hist) printf("(%d,%s):%ld ", kv.first.first, kv.first.second.c_str(), kv.second);
        printf("\n");
        fflush(stdout);
    }
};

static void dsearch(const Poly& P0, int cap, const vector<int>& kinds, int maxtw, long maxstates, double timelimit,
                    DStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    unordered_map<string, int> index;
    index.reserve(1 << 20);
    vector<const string*> codes;
    map<pair<int, int>, long> byVtw;
    int tw0;
    string c0 = canon(P0, &tw0);
    auto it0 = index.emplace(c0, 0).first;
    codes.push_back(&it0->first);
    byVtw[{P0.V, tw0}]++;
    S.record(P0, dclassify(P0), c0);
    string status = "exhausted";
    size_t head = 0;
    long expanded = 0;
    while (head < codes.size()) {
        if ((long)codes.size() > maxstates) { status = "maxstates"; break; }
        if (elapsed() > timelimit) { status = "timelimit"; break; }
        Poly P = decode(*codes[head++]);
        expanded++;
        for (int k : kinds) {
            if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
            for_moves(P, k, [&](const Poly& Q, int) {
                int twq;
                vector<int> vin0;
                faces_info(Q, vin0, nullptr, &twq);
                if (twq > maxtw) return;
                string cq = canon(Q, &twq);
                auto ins = index.emplace(std::move(cq), (int)codes.size());
                if (!ins.second) return;
                codes.push_back(&ins.first->first);
                byVtw[{Q.V, twq}]++;
                S.record(Q, dclassify(Q), ins.first->first);
            });
        }
        if ((expanded % 100000) == 0)
            fprintf(stderr, "   expanded %ld states %zu (%.0fs)\n", expanded, codes.size(), elapsed());
    }
    printf("status=%s states=%zu expanded=%ld secs=%.1f\n  (V,tw)={", status.c_str(), codes.size(), expanded, elapsed());
    bool first = true;
    for (auto& kv : byVtw) { printf("%s(%d,%d): %ld", first ? "" : ", ", kv.first.first, kv.first.second, kv.second); first = false; }
    printf("}\n");
    S.print();
}

static void danneal(const Poly& P0, int cap, const vector<int>& kinds, int maxtw, double temp, double lam, double mu,
                    unsigned seed, double timelimit, DStats& S) {
    auto t0 = chrono::steady_clock::now();
    auto elapsed = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
    mt19937_64 rng(seed);
    uniform_real_distribution<double> U01(0, 1);
    Poly P = P0;
    int V0 = P0.V;
    auto energy = [&](const DInfo& D, const string& v) {
        double e = mu * D.tw + lam * max(0, D.V - V0);
        if (D.tw == 0) return e - 100.0;       // a tw = 0 member is reported, never expected
        e += D.delta[0] + D.delta[1] + (D.thmC ? 2.0 : 0.0) + (D.delta[2] > 0 ? 0.5 : 0.0) + (v == "B4" ? 1.0 : 0.0);
        return e;
    };
    DInfo D = dclassify(P);
    unordered_map<string, string> seen;  // canonical code -> verdict
    long acc = 0, steps = 0;
    map<int, long> visits;
    vector<Poly> cand;
    double E;
    {
        string c = canon(P);
        string v = S.record(P, D, c);
        seen[c] = v;
        E = energy(D, v);
    }
    double Emin = E;
    while (true) {
        if ((steps & 63) == 0 && elapsed() > timelimit) break;
        steps++;
        int k = kinds[rng() % kinds.size()];
        if (KGROW[k] > 0 && P.V + KGROW[k] > cap) continue;
        cand.clear();
        for_moves(P, k, [&](const Poly& Q, int) { cand.push_back(Q); });
        if (cand.empty()) continue;
        const Poly& Q = cand[rng() % cand.size()];
        int twq;
        vector<int> vin;
        faces_info(Q, vin, nullptr, &twq);
        if (twq > maxtw) continue;
        DInfo Dq = dclassify(Q);
        string cq = canon(Q);
        auto it = seen.find(cq);
        string vq;
        if (it == seen.end()) { vq = S.record(Q, Dq, cq); seen[cq] = vq; } else vq = it->second;
        double Eq = energy(Dq, vq);
        if (Eq <= E || U01(rng) < exp(-(Eq - E) / temp)) {
            P = Q; E = Eq; D = Dq; acc++;
            visits[D.tw]++;
            if (E < Emin) {
                Emin = E;
                fprintf(stderr, "   step %ld: E=%.2f tw=%d V=%d D3=%d D5=%d thmC=%d (%.0fs)\n", steps, E, D.tw, D.V,
                        D.delta[0], D.delta[1], (int)D.thmC, elapsed());
            }
        }
    }
    printf("anneal: steps=%ld accepted=%ld distinct classes=%zu secs=%.0f Emin=%.2f visits by tw={", steps, acc,
           seen.size(), elapsed(), Emin);
    for (auto& kv : visits) printf("%d: %ld, ", kv.first, kv.second);
    printf("}\n");
    S.print();
}

int main(int argc, char** argv) {
    init_perms();
    init_groups();
    if (argc < 3) { fprintf(stderr, "usage: see header\n"); return 1; }
    string mode = argv[1];
    map<string, string> opt;
    vector<string> pos;
    for (int i = 2; i < argc; i++) {
        string a = argv[i];
        if (a.rfind("--", 0) == 0 && i + 1 < argc) opt[a] = argv[++i]; else pos.push_back(a);
    }
    if (opt.count("--primes")) {
        PRIMES.clear();
        stringstream ss(opt["--primes"]);
        string t;
        while (getline(ss, t, ',')) PRIMES.push_back(atoi(t.c_str()));
        while (PRIMES.size() < 3) PRIMES.push_back(PRIMES.back());
    }
    S4T.init();
    DStats S;
    if (opt.count("--out")) S.out = fopen(opt["--out"].c_str(), "w");
    if (opt.count("--cert")) CERTF = fopen(opt["--cert"].c_str(), "w");
    if (opt.count("--sample")) { S.samplef = fopen(opt["--sample"].c_str(), "w"); S.sampleprob = atof(opt["--sampleprob"].c_str()); }
    if (opt.count("--deg4")) DO_DEG4 = opt["--deg4"] == "1";
    if (opt.count("--maxleaves")) DEG4_MAXLEAVES = atoll(opt["--maxleaves"].c_str());
    if (opt.count("--degn")) DEGN = atoi(opt["--degn"].c_str());
    if (opt.count("--maxleavesn")) DEGN_MAXLEAVES = atoll(opt["--maxleavesn"].c_str());
    if (mode == "hcheck") {
        // independent re-check of sampled verdicts: Round 36's backtracking hom counter (not the linear algebra
        // above) with cap = free value; count > free value  <=>  Delta_p > 0.  Lines "tw V code verdict D3 D5 D7".
        FGroup GD7 = make_fgroup("D7", {{1, 2, 3, 4, 5, 6, 0}, {0, 6, 5, 4, 3, 2, 1}});
        int maxtw7 = opt.count("--maxtw7") ? atoi(opt["--maxtw7"].c_str()) : 7;
        ifstream in(pos.at(0));
        string line;
        long n = 0, agree = 0, skipped = 0;
        while (getline(in, line)) {
            stringstream ss(line);
            vector<string> tok;
            string t;
            while (ss >> t) tok.push_back(t);
            if (tok.size() < 8) continue;
            int tw = atoi(tok[0].c_str());
            string code;
            for (size_t k = 2; k + 4 < tok.size(); k++) code.push_back((char)atoi(tok[k].c_str()));
            string verdict = tok[tok.size() - 4];
            int d3 = atoi(tok[tok.size() - 3].c_str()), d5 = atoi(tok[tok.size() - 2].c_str()), d7 = atoi(tok[tok.size() - 1].c_str());
            if (tw == 0) continue;
            Poly P = decode(code);
            long long f3 = ipow(4, tw), f5 = ipow(6, tw), f7 = ipow(8, tw);
            long long c3 = count_gamma_homs(GS3, P, f3);
            long long c5 = count_gamma_homs(GD5, P, f5);
            long long c7 = tw <= maxtw7 ? count_gamma_homs(GD7, P, f7) : -2;
            bool ok = (c3 > f3) == (d3 > 0) && (c5 > f5) == (d5 > 0) && (c7 == -2 || (c7 > f7) == (d7 > 0)) && c3 >= f3 && c5 >= f5;
            if (c3 == -1 || c5 == -1 || c7 == -1) { skipped++; continue; }
            n++;
            agree += ok;
            if (!ok) printf("MISMATCH %s | c3=%lld c5=%lld c7=%lld\n", line.c_str(), c3, c5, c7);
        }
        printf("hcheck %s: %ld lines checked, %ld agree, %ld skipped (node limit)\n", pos.at(0).c_str(), n, agree, skipped);
        return 0;
    }
    if (mode == "dtest") {
        ifstream in(pos.at(0));
        string line;
        while (getline(in, line)) {
            stringstream ss(line);
            vector<int> c;
            int x;
            while (ss >> x) c.push_back(x);
            if (c.size() < 3) continue;
            string code;
            for (size_t k = 2; k < c.size(); k++) code.push_back((char)c[k]);
            Poly P = decode(code);
            DInfo D = dclassify(P);
            if (D.tw != c[0]) { fprintf(stderr, "tw mismatch\n"); return 2; }
            string v = dverdict(D);
            if (DO_DEG4 && v == "SURV") {
                string cs, line;
                for (size_t k2 = 2; k2 < c.size(); k2++) { if (k2 > 2) cs += " "; cs += to_string(c[k2]); }
                int r = bdry_deg4(P, &line, cs);
                if (r == 1) { v = "B4"; if (CERTF) fprintf(CERTF, "%s\n", line.c_str()); }
                else if (r == -1) v = "SURV_B4LIM";
                for (int dd = 5; dd <= DEGN && v != "B4"; dd++) {
                    int r2 = bdry_degn(P, dd, &line, cs);
                    if (r2 == 1) { v = "B" + to_string(dd); if (CERTF) fprintf(CERTF, "%s\n", line.c_str()); break; }
                }
            }
            printf("%d %d %d %d %d %d %s\n", D.tw, D.V, D.delta[0], D.delta[1], D.delta[2], (int)D.thmC, v.c_str());
            S.tested++;
            S.hist[{D.tw, v}]++;
        }
        fflush(stdout);
        fprintf(stderr, "classified %ld\n", S.tested);
        for (auto& kv : S.hist) fprintf(stderr, "  tw=%d %s: %ld\n", kv.first.first, kv.first.second.c_str(), kv.second);
        return 0;
    }
    string file = pos.at(0), name = pos.at(1);
    auto polys = read_polys(file);
    if (!polys.count(name)) { fprintf(stderr, "no polyhedron %s\n", name.c_str()); return 1; }
    Poly P0 = polys[name];
    double tl = opt.count("--timelimit") ? atof(opt["--timelimit"].c_str()) : 3600;
    int cap = atoi(pos.at(2).c_str());
    auto kinds = parse_kinds(pos.at(3));
    int maxtw = opt.count("--maxtw") ? atoi(opt["--maxtw"].c_str()) : 12;
    if (mode == "dsearch") {
        long maxstates = opt.count("--maxstates") ? atol(opt["--maxstates"].c_str()) : 400000000L;
        printf("%s: V=%d dsearch cap=%d moves=%s maxtw=%d primes=%d,%d,%d\n", name.c_str(), P0.V, cap, pos.at(3).c_str(),
               maxtw, PRIMES[0], PRIMES[1], PRIMES[2]);
        fflush(stdout);
        dsearch(P0, cap, kinds, maxtw, maxstates, tl, S);
    } else if (mode == "danneal") {
        double temp = opt.count("--temp") ? atof(opt["--temp"].c_str()) : 1.0;
        double lam = opt.count("--lam") ? atof(opt["--lam"].c_str()) : 0.3;
        double mu = opt.count("--mu") ? atof(opt["--mu"].c_str()) : 0.2;
        unsigned seed = opt.count("--seed") ? atoi(opt["--seed"].c_str()) : 49;
        printf("%s: V=%d danneal cap=%d maxtw=%d temp=%.2f lam=%.2f mu=%.2f seed=%u\n", name.c_str(), P0.V, cap, maxtw,
               temp, lam, mu, seed);
        fflush(stdout);
        danneal(P0, cap, kinds, maxtw, temp, lam, mu, seed, tl, S);
    } else {
        fprintf(stderr, "unknown mode\n");
        return 1;
    }
    if (S.out) fclose(S.out);
    return 0;
}
