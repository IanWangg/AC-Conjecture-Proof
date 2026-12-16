// Round 54 en (research/round-54-en.md §3): SL(3, p) family test for the pairs that every PSL(2, q) misses.
// Input lines: W s t1 t2 ... (as round53_en_pslsep.cpp).  For a prime p, x -> A runs over GL(3, p)-class representatives
// of SL(3, p) (companion matrices of all x^3 - a x^2 + b x - 1, plus the non-cyclic diag(al, al, al^-2) and
// [[al,1,0],[0,al,0],[0,0,al]], al^3 = 1), y -> B over all of SL(3, p).  If W(A, B) = w I is scalar (w^3 = 1), x -> A, y -> B
// is a homomorphism G_W -> PSL(3, p) = SL(3, p)/Z.  If t = c s^e c^-1 n with n in <<W>>, then T = t(A, B) is a conjugate of
// w^k S^e (S = s(A, B), some k), so (tr T, tr T^-1) = (w^k tr S^e, w^-k tr S^-e) for some cube root of unity w^k and e = +-1
// (traces of conjugates agree; tr (zM) = z tr M; tr M^-1 = second coefficient of the characteristic polynomial for det 1).
// If no (k, e) matches, t is SEPARATED from s: (W, t) is not in Fam(W, [s]).  Output per t: '  t sl3 p A B' (row-major,
// 9 entries each) or '  t OPEN'.  Checker: round54_en_sl3check.py.
// usage: round54_en_sl3sep p [maxB] < input > output
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>
#include <sstream>
#include <iostream>
#include <cstdint>
using namespace std;
static int P;
struct M3 { int m[9]; };
static inline M3 mul(const M3& a, const M3& b) {
    M3 r;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        int s = a.m[3*i] * b.m[j] + a.m[3*i+1] * b.m[3+j] + a.m[3*i+2] * b.m[6+j];
        r.m[3*i+j] = s % P;
    }
    return r;
}
static int det(const M3& a) {
    long d = (long)a.m[0] * (a.m[4] * a.m[8] - a.m[5] * a.m[7]) - (long)a.m[1] * (a.m[3] * a.m[8] - a.m[5] * a.m[6]) + (long)a.m[2] * (a.m[3] * a.m[7] - a.m[4] * a.m[6]);
    d %= P; if (d < 0) d += P; return (int)d;
}
static M3 inv(const M3& a) {   // adjugate (det = 1)
    M3 r; const int* m = a.m;
    long c[9] = { (long)m[4]*m[8]-(long)m[5]*m[7], -((long)m[1]*m[8]-(long)m[2]*m[7]), (long)m[1]*m[5]-(long)m[2]*m[4],
                 -((long)m[3]*m[8]-(long)m[5]*m[6]), (long)m[0]*m[8]-(long)m[2]*m[6], -((long)m[0]*m[5]-(long)m[2]*m[3]),
                  (long)m[3]*m[7]-(long)m[4]*m[6], -((long)m[0]*m[7]-(long)m[1]*m[6]), (long)m[0]*m[4]-(long)m[1]*m[3] };
    for (int i = 0; i < 9; i++) { long v = c[i] % P; if (v < 0) v += P; r.m[i] = (int)v; }
    return r;
}
static inline int tr(const M3& a) { return (a.m[0] + a.m[4] + a.m[8]) % P; }
static int tr2(const M3& a) { // sum of principal 2x2 minors = tr(a^-1) for det 1
    long v = (long)a.m[0]*a.m[4]-(long)a.m[1]*a.m[3] + (long)a.m[0]*a.m[8]-(long)a.m[2]*a.m[6] + (long)a.m[4]*a.m[8]-(long)a.m[5]*a.m[7];
    v %= P; if (v < 0) v += P; return (int)v;
}
static M3 evalw(const string& w, const M3 g[4]) {
    M3 r = {{1,0,0,0,1,0,0,0,1}};
    for (char ch : w) r = mul(r, g[ch == 'x' ? 0 : ch == 'X' ? 1 : ch == 'y' ? 2 : 3]);
    return r;
}
static int scalar(const M3& a) { // returns w if a = w I, else -1
    if (a.m[1] || a.m[2] || a.m[3] || a.m[5] || a.m[6] || a.m[7]) return -1;
    if (a.m[0] != a.m[4] || a.m[0] != a.m[8]) return -1;
    return a.m[0];
}
int main(int argc, char** argv) {
    P = atoi(argv[1]);
    vector<int> cube; for (int w = 1; w < P; w++) if ((long)w * w % P * w % P == 1) cube.push_back(w);
    // class representatives for x
    vector<M3> reps;
    for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) { // companion of l^3 - a l^2 + b l - 1
        M3 C = {{0,0,1, 1,0,(P-b)%P, 0,1,a}}; reps.push_back(C);
    }
    for (int al = 1; al < P; al++) {
        long al3 = (long)al * al % P * al % P;
        int ali = 1; for (int k = 1; k < P; k++) if ((long)al * k % P == 1) ali = k;
        int be = (int)((long)ali * ali % P);
        if (al3 != 1) { M3 D = {{al,0,0, 0,al,0, 0,0,be}}; reps.push_back(D); }
        else { M3 J = {{al,1,0, 0,al,0, 0,0,al}}; reps.push_back(J); }
    }
    // all of SL(3, p)
    vector<M3> SL;
    { M3 B; long N = 1; for (int i = 0; i < 9; i++) N *= P;
      for (long n = 0; n < N; n++) { long v = n; for (int i = 0; i < 9; i++) { B.m[i] = v % P; v /= P; } if (det(B) == 1) SL.push_back(B); } }
    fprintf(stderr, "# p %d reps %zu |SL| %zu cube roots %zu\n", P, reps.size(), SL.size(), cube.size());
    string line;
    while (getline(cin, line)) {
        if (line.empty() || line[0] == '#') continue;
        stringstream ss(line); string W, s, t; ss >> W >> s; vector<string> T; while (ss >> t) T.push_back(t);
        vector<string> res(T.size(), "OPEN"); size_t nopen = T.size(); long nh = 0;
        for (size_t ai = 0; ai < reps.size() && nopen; ai++) {
            const M3& A = reps[ai]; M3 Ai = inv(A);
            for (size_t bi = 0; bi < SL.size() && nopen; bi++) {
                const M3& B = SL[bi];
                M3 g[4] = {A, Ai, B, inv(B)};
                M3 Wm = evalw(W, g); int w = scalar(Wm); if (w < 0) continue;
                nh++;
                M3 S = evalw(s, g); int ts = tr(S), ts2 = tr2(S);   // tr S, tr S^-1
                for (size_t i = 0; i < T.size(); i++) {
                    if (res[i] != "OPEN") continue;
                    M3 Tm = evalw(T[i], g); int tt = tr(Tm), tt2 = tr2(Tm);
                    bool match = false;
                    for (int z : cube) {
                        int z2 = (int)((long)z * z % P);   // z^-1 = z^2
                        // e = +1: (tt, tt2) = (z ts, z^-1 ts2); e = -1: (tt, tt2) = (z ts2, z^-1 ts)
                        if (tt == (long)z * ts % P && tt2 == (long)z2 * ts2 % P) match = true;
                        if (tt == (long)z * ts2 % P && tt2 == (long)z2 * ts % P) match = true;
                    }
                    if (!match) {
                        char buf[512]; int o = snprintf(buf, sizeof buf, "sl3 %d ", P);
                        for (int k = 0; k < 9; k++) o += snprintf(buf + o, sizeof buf - o, "%d%c", A.m[k], k < 8 ? ',' : ' ');
                        for (int k = 0; k < 9; k++) o += snprintf(buf + o, sizeof buf - o, "%d%c", B.m[k], k < 8 ? ',' : '\0');
                        res[i] = buf; nopen--;
                    }
                }
            }
        }
        printf("%s %s homs %d:%ld\n", W.c_str(), s.c_str(), P, nh);
        for (size_t i = 0; i < T.size(); i++) printf("  %s %s\n", T[i].c_str(), res[i].c_str());
        fflush(stdout);
    }
}
