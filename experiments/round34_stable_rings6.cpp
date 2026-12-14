// Round 34 `stable`: all multiplicity-free, commutative, self-dual fusion rings of rank r (default 6), by
// backtracking over the triad set, with associativity checked as soon as every triad of an equation is decided.
//
// Labels 0..r-1, 0 the unit, every label self-dual.  N_ab^c = 1 iff the multiset {a,b,c} is (0,a,a) or a chosen
// non-unit triad (so N is totally symmetric).  Equations: sum_e N_ab^e N_ec^d = sum_e N_bc^e N_ae^d for all a,b,c,d;
// non-degeneracy: every product a*b (a != b non-unit) is non-zero.  Output: one line per ring, the triads
// (as digit triples), up to relabelling of the non-unit labels (canonical = lexicographically least sorted list).
//
// Build: g++ -O2 -std=c++17 -o rings6 round34_stable_rings6.cpp ; run: ./rings6 6 > out.txt
#include <bits/stdc++.h>
using namespace std;

int r;
vector<array<int, 3>> TR;   // non-unit triads a<=b<=c
map<array<int, 3>, int> TIDX;
int nT;
// N lookup: returns -1 if unit-type constant 1, -2 constant 0, else triad index
int nref(int a, int b, int c) {
    array<int, 3> s = {a, b, c};
    sort(s.begin(), s.end());
    if (s[0] == 0) return (s[1] == s[2]) ? -1 : -2;
    return TIDX[s];
}
struct Eq { vector<pair<int,int>> L, R; int maxk; };  // products of two N refs
vector<Eq> eqs;
vector<vector<int>> eqAt;  // equations to check when triad k is decided
vector<int> val;            // -1 undecided, 0/1
long long nodes = 0;
set<vector<array<int,3>>> found;

int getv(int ref) { return ref == -1 ? 1 : (ref == -2 ? 0 : val[ref]); }

bool checkEq(const Eq& e) {
    int l = 0, rr = 0;
    for (auto& pr : e.L) l += getv(pr.first) * getv(pr.second);
    for (auto& pr : e.R) rr += getv(pr.first) * getv(pr.second);
    return l == rr;
}

vector<array<int,3>> canonical(const vector<array<int,3>>& T) {
    vector<int> perm(r - 1);
    iota(perm.begin(), perm.end(), 1);
    vector<array<int,3>> best;
    bool have = false;
    do {
        vector<array<int,3>> U;
        for (auto t : T) {
            array<int,3> s = {perm[t[0]-1], perm[t[1]-1], perm[t[2]-1]};
            sort(s.begin(), s.end());
            U.push_back(s);
        }
        sort(U.begin(), U.end());
        if (!have || U < best) { best = U; have = true; }
    } while (next_permutation(perm.begin(), perm.end()));
    return best;
}

void rec(int k) {
    nodes++;
    if (k == nT) {
        // non-degeneracy
        for (int a = 1; a < r; a++) for (int b = a + 1; b < r; b++) {
            bool nz = false;
            for (int c = 1; c < r; c++) if (getv(nref(a, b, c))) nz = true;
            if (!nz) return;
        }
        vector<array<int,3>> T;
        for (int i = 0; i < nT; i++) if (val[i]) T.push_back(TR[i]);
        found.insert(canonical(T));
        return;
    }
    for (int x = 0; x <= 1; x++) {
        val[k] = x;
        bool ok = true;
        for (int ei : eqAt[k]) if (!checkEq(eqs[ei])) { ok = false; break; }
        if (ok) rec(k + 1);
    }
    val[k] = -1;
}

int main(int argc, char** argv) {
    r = argc > 1 ? atoi(argv[1]) : 6;
    for (int a = 1; a < r; a++) for (int b = a; b < r; b++) for (int c = b; c < r; c++) {
        TIDX[{a, b, c}] = TR.size(); TR.push_back({a, b, c});
    }
    nT = TR.size();
    eqAt.assign(nT, {});
    for (int a = 0; a < r; a++) for (int b = 0; b < r; b++) for (int c = 0; c < r; c++) for (int d = 0; d < r; d++) {
        Eq e; e.maxk = -1;
        for (int x = 0; x < r; x++) {
            int p1 = nref(a, b, x), p2 = nref(x, c, d);
            int q1 = nref(b, c, x), q2 = nref(a, x, d);
            if (p1 != -2 && p2 != -2) e.L.push_back({p1, p2});
            if (q1 != -2 && q2 != -2) e.R.push_back({q1, q2});
            for (int z : {p1, p2, q1, q2}) if (z >= 0) e.maxk = max(e.maxk, z);
        }
        if (e.maxk < 0) continue;
        eqAt[e.maxk].push_back(eqs.size());
        eqs.push_back(e);
    }
    val.assign(nT, -1);
    rec(0);
    fprintf(stderr, "rank %d: %d triads, %zu equations, %lld nodes, %zu rings up to relabelling\n", r, nT, eqs.size(), nodes, found.size());
    for (auto& T : found) {
        bool first = true;
        for (auto t : T) { printf("%s%d%d%d", first ? "" : " ", t[0], t[1], t[2]); first = false; }
        printf("\n");
    }
}
