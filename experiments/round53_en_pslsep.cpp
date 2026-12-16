// Round 53 en (research/round-53-en.md §1): PSL(2, p) family test for the open frozen-family pairs of Cl(9, 0).
// Input lines:  W s t1 t2 ... tk   (W frozen relator, s node partner, t_i candidate torus partners), as for
// round52_en_permsep.cpp.  For every prime p in the list and every trace triple (x, y, z) in F_p^3 we build one pair
// (A, B) in SL(2, p) with tr A = x, tr B = y, tr AB = z (A = [[0,-1],[1,x]], B solved from a quadratic; triples
// with no solution of this shape are skipped -- they are reducible, see the report) and keep it if W(A, B) = +-I,
// i.e. x -> A, y -> B induces a homomorphism G_W -> PSL(2, p).  If s ~ t^{+-1} in G_W then tr t(A, B) = +- tr s(A, B);
// so tr t(A, B) not in {tr s(A, B), -tr s(A, B)} SEPARATES t from s (the pair (W, t) is not in Fam(W, [s])).
// Output per input line: 'W s homs p:count ...' then per t either '  t psl p a11,a12,a21,a22 b11,b12,b21,b22' or
// '  t OPEN'.  The line checker round53_en_pslcheck.py re-verifies every certificate from scratch.
// Refinement (added in §1.6): if the traces agree up to sign but exactly one of t(A, B), s(A, B) is +-I, the pair is
// also separated (a conjugate of s^{+-1} is +-I iff s is); such lines are written '  t pslc p A B'.
// Convention: words are evaluated left to right as matrix products (x y = A B); W(A,B) = +-I does not depend on the
// convention (reversal = transpose-inverse map) and traces of conjugates agree either way.
// usage: round53_en_pslsep p1,p2,... < input > output
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
#include <sstream>
#include <iostream>
#include <cstdint>
using namespace std;
typedef uint64_t u64;
static u64 P;
struct M { u64 a, b, c, d; };
static inline M mul(const M& m, const M& n) {
    return M{ (m.a * n.a + m.b * n.c) % P, (m.a * n.b + m.b * n.d) % P, (m.c * n.a + m.d * n.c) % P, (m.c * n.b + m.d * n.d) % P };
}
static inline M inv(const M& m) { return M{ m.d, (P - m.b) % P, (P - m.c) % P, m.a }; }
static M evalw(const string& w, const M g[4]) {
    M r{1, 0, 0, 1};
    for (char ch : w) r = mul(r, g[ch == 'x' ? 0 : ch == 'X' ? 1 : ch == 'y' ? 2 : 3]);
    return r;
}
static u64 pw(u64 b, u64 e) { u64 r = 1; b %= P; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return r; }
int main(int argc, char** argv) {
    vector<u64> primes; { stringstream ss(argc > 1 ? argv[1] : "11,13"); string t; while (getline(ss, t, ',')) primes.push_back(atoll(t.c_str())); }
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        stringstream ss(line); string W, s, t; ss >> W >> s; vector<string> T; while (ss >> t) T.push_back(t);
        vector<string> res(T.size(), "OPEN"); vector<long> nh(primes.size(), 0);
        size_t nopen = T.size();
        for (size_t pi = 0; pi < primes.size() && nopen > 0; pi++) {
            P = primes[pi];
            vector<long> sq(P, -1); for (u64 r = 0; r < P; r++) sq[r * r % P] = r;   // a square root of each square
            u64 inv2 = pw(2, P - 2);
            for (u64 x = 0; x < P && nopen > 0; x++)
            for (u64 y = 0; y < P && nopen > 0; y++)
            for (u64 z = 0; z < P && nopen > 0; z++) {
                // A = [[0,-1],[1,x]];  B = [[y-u, b12],[c, u]], b12 = ((y-u)u - 1)/c, need tr AB = b12 - c + x u = z
                // => u^2 - (y + c x) u + (1 + c^2 + c z) = 0
                bool ok = false; M A{0, P - 1, 1, x}, B{0, 0, 0, 0};
                for (u64 c = 1; c < P && !ok; c++) {
                    u64 bb = (y + c * x) % P;
                    u64 disc = (bb * bb % P + 4 * (P - (1 + c * c % P + c * z % P) % P)) % P;
                    if (sq[disc] < 0) continue;
                    u64 u = (bb + (u64)sq[disc]) % P * inv2 % P;
                    u64 b11 = (y + P - u) % P;
                    u64 b12 = ((b11 * u % P) + P - 1) % P * pw(c, P - 2) % P;
                    B = M{b11, b12, c, u}; ok = true;
                }
                if (!ok) continue;
                M g[4] = {A, inv(A), B, inv(B)};
                M Wm = evalw(W, g);
                bool plus = (Wm.a == 1 && Wm.d == 1 && Wm.b == 0 && Wm.c == 0), minus = (Wm.a == P - 1 && Wm.d == P - 1 && Wm.b == 0 && Wm.c == 0);
                if (!plus && !minus) continue;
                nh[pi]++;
                M Sm = evalw(s, g); u64 ts = (Sm.a + Sm.d) % P, tsn = (P - ts) % P;
                bool sc = (Sm.b == 0 && Sm.c == 0 && Sm.a == Sm.d && (Sm.a == 1 || Sm.a == P - 1));
                for (size_t i = 0; i < T.size(); i++) {
                    if (res[i] != "OPEN") continue;
                    M Tm = evalw(T[i], g); u64 tt = (Tm.a + Tm.d) % P;
                    bool tc = (Tm.b == 0 && Tm.c == 0 && Tm.a == Tm.d && (Tm.a == 1 || Tm.a == P - 1));
                    bool sep = (tt != ts && tt != tsn), sepc = (!sep && tc != sc);
                    if (sep || sepc) {
                        char buf[256];
                        snprintf(buf, sizeof buf, "%s %llu %llu,%llu,%llu,%llu %llu,%llu,%llu,%llu", sep ? "psl" : "pslc", (unsigned long long)P,
                                 (unsigned long long)A.a, (unsigned long long)A.b, (unsigned long long)A.c, (unsigned long long)A.d,
                                 (unsigned long long)B.a, (unsigned long long)B.b, (unsigned long long)B.c, (unsigned long long)B.d);
                        res[i] = buf; nopen--;
                    }
                }
            }
        }
        printf("%s %s homs", W.c_str(), s.c_str()); for (size_t pi = 0; pi < primes.size(); pi++) printf(" %llu:%ld", (unsigned long long)primes[pi], nh[pi]); printf("\n");
        for (size_t i = 0; i < T.size(); i++) printf("  %s %s\n", T[i].c_str(), res[i].c_str());
        fflush(stdout);
    }
    return 0;
}
