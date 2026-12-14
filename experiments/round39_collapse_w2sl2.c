/* Round 39, track collapse, question 3: SL(2,p) representations of G_k = <x, y | W2_k> for every k at once.

   W2_k = x^k y x^-1 y^-3 x y x^-k y^2,   P(m,+) = x^k y x^-1 y^m x^-k y  ~  y^m Q,   Q = x^-k y x^k y x^-1.

   For a prime p, B runs over conjugacy-class representatives of SL(2,p) with ord(B) not dividing 30 (companion
   matrices (0,-1;1,t) for every t, and the two classes +-(1,nu;0,1) with nu a non-square).  A runs over SL(2,p),
   keeping one A per character (s, u) = (tr A, tr AB) with tr[A,B] = s^2 + t^2 + u^2 - s t u - 2 != 2 (irreducible
   pairs; all traces of words are functions of (s, t, u)).  W2_k(A,B) = I  <=>  A^k X A^-k = B^-2 with
   X = B A^-1 B^-3 A B, so tr X = tr B^-2 is a k-free necessary condition.  For each k0 in [0, N), N = ord(A), with
   W2_k0(A,B) = I, print
     REP p k0 N n s t u sym nU U...  A=a,b,c,d B=a,b,c,d
   where n = ord(B), U = { m mod n : tr(B^m Q) == tr(B^(m+30) Q) } (the residues m for which this rep does NOT
   separate P(m,+) from P(m+30,+)^{+-1}, for every k = k0 mod N), nU = |U| (U printed when nU <= 8), and sym = 1 iff
   tr(B^m Q) == tr(B^(-3-m) Q) for every m.
   Usage: w2sl2 p                                                                                                */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { long a, b, c, d; } M;
static long P;
static long md(long v) { v %= P; return v < 0 ? v + P : v; }
static M mul(M x, M y) {
    M r = { md(x.a * y.a + x.b * y.c), md(x.a * y.b + x.b * y.d), md(x.c * y.a + x.d * y.c), md(x.c * y.b + x.d * y.d) };
    return r;
}
static M inv(M x) { M r = { x.d, md(-x.b), md(-x.c), x.a }; return r; }
static int eq(M x, M y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static long tr(M x) { return md(x.a + x.d); }
static long trmul(M x, M y) { return md(x.a * y.a + x.b * y.c + x.c * y.b + x.d * y.d); }
static int order(M x) {
    M I = { 1, 0, 0, 1 }, y = x; int n = 1;
    while (!eq(y, I)) { y = mul(y, x); n++; if (n > 4 * P + 8) return -1; }
    return n;
}
static long pw(long b, long e) { long r = 1; b = md(b); while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return r; }

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: w2sl2 p\n"); return 1; }
    P = atol(argv[1]);
    long *invt = malloc(sizeof(long) * P);
    for (long i = 1; i < P; i++) invt[i] = pw(i, P - 2);
    long nu = 2; while (pw(nu, (P - 1) / 2) == 1) nu++;
    /* class representatives */
    M reps[4096]; int nr = 0;
    for (long t = 0; t < P; t++) { M c = { 0, P - 1, 1, t }; reps[nr++] = c; }
    { M j1 = { 1, nu, 0, 1 }; reps[nr++] = j1; M j2 = { P - 1, nu, 0, P - 1 }; reps[nr++] = j2; }
    char *seen = malloc(P * P);
    M *Bp = malloc(sizeof(M) * (4 * P + 16));
    long *trs = malloc(sizeof(long) * (4 * P + 16));
    M *Ap = malloc(sizeof(M) * (4 * P + 16));
    long nrep = 0;
    for (int ib = 0; ib < nr; ib++) {
        M B = reps[ib];
        int n = order(B);
        if (n <= 0 || 30 % n == 0) continue;
        Bp[0] = (M){ 1, 0, 0, 1 };
        for (int i = 1; i <= n; i++) Bp[i] = mul(Bp[i - 1], B);
        M B2 = Bp[2 % n], B2i = Bp[(n - 2 % n) % n], B3i = Bp[(3 * n - 3) % n];
        long t = tr(B), trB2 = tr(B2);
        memset(seen, 0, P * P);
        for (long a1 = 0; a1 < P; a1++)
            for (long a2 = 0; a2 < P; a2++)
                for (long a3 = 0; a3 < P; a3++) {
                    long a4lo, a4hi;
                    if (a1 != 0) { a4lo = md((1 + a2 * a3) % P * invt[a1]); a4hi = a4lo; }
                    else { if (md(a2 * a3) != P - 1) continue; a4lo = 0; a4hi = P - 1; }
                    for (long a4 = a4lo; a4 <= a4hi; a4++) {
                        M A = { a1, a2, a3, a4 };
                        long s = md(a1 + a4), u = trmul(A, B);
                        if (seen[s * P + u]) continue;
                        seen[s * P + u] = 1;
                        if (md(s * s + t * t + u * u - s * t * u - 2) == 2) continue;   /* reducible */
                        M Ai = inv(A);
                        M M2 = mul(mul(Ai, B3i), A);            /* A^-1 B^-3 A */
                        if (trmul(B2, M2) != trB2) continue;    /* tr X = tr(B^2 A^-1 B^-3 A) vs tr B^-2 = tr B^2 */
                        M X = mul(mul(B, M2), B);
                        int N = order(A);
                        Ap[0] = (M){ 1, 0, 0, 1 };
                        for (int i = 1; i <= N; i++) Ap[i] = mul(Ap[i - 1], A);
                        for (int k0 = 0; k0 < N; k0++) {
                            M Ak = Ap[k0], Aki = Ap[(N - k0) % N];
                            if (!eq(mul(mul(Ak, X), Aki), B2i)) continue;
                            M Q = mul(mul(mul(mul(Aki, B), Ak), B), Ai);
                            for (int m = 0; m < n; m++) trs[m] = trmul(Bp[m], Q);
                            int sym = 1, nU = 0; int U[8];
                            for (int m = 0; m < n; m++) {
                                if (trs[m] != trs[(((-3 - m) % n) + n) % n]) sym = 0;
                                if (trs[m] == trs[(m + 30) % n]) { if (nU < 8) U[nU] = m; nU++; }
                            }
                            printf("REP %ld %d %d %d %ld %ld %ld %d %d", P, k0, N, n, s, t, u, sym, nU);
                            if (nU <= 8) for (int i = 0; i < nU; i++) printf(" %d", U[i]);
                            printf(" A=%ld,%ld,%ld,%ld B=%ld,%ld,%ld,%ld\n", A.a, A.b, A.c, A.d, B.a, B.b, B.c, B.d);
                            nrep++;
                        }
                    }
                }
    }
    fprintf(stderr, "p=%ld reps=%ld\n", P, nrep);
    return 0;
}
