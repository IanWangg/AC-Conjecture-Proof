// Round 36 coordinator: exhaustive search for a finite quotient SL(2,p), PSL(2,p) or GL(2,p) (p prime) of
// G_W = <x, y | W> in which u is not conjugate to v^{+-1}.
// Build: gcc -O2 -o sepsearch experiments/round36_coord_sepsearch.c
// Run:   ./sepsearch P5 S5 G5 P7 S7 G7 P11 S11 G11 P13 S13 G13 P17 S17 ... < cases.txt
//        group codes: Sp = SL(2,p) (W(a,b) = I), Pp = PSL(2,p) (W(a,b) = +-I, conjugacy up to sign), Gp = GL(2,p) (W(a,b) = I);
//        input lines "name X W u v" (second field ignored); the groups are tried in the given order, first success printed.
// Method: a runs over conjugacy-class representatives of the group (companion matrices of all characteristic
// polynomials, the scalars, and the matrices +-[[1,n],[0,1]]), b over the whole group, so every homomorphism is met up to
// simultaneous conjugation.  Conjugacy of U and T is decided exactly (trace check, then search over the whole group).
// Certificates are re-checked by experiments/round36_coord_sepcheck.py.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int a, b, c, d; } M;
static int P;
static M mul(M x, M y) {
  M r; r.a = (x.a * y.a + x.b * y.c) % P; r.b = (x.a * y.b + x.b * y.d) % P;
  r.c = (x.c * y.a + x.d * y.c) % P; r.d = (x.c * y.b + x.d * y.d) % P; return r;
}
static int minv(int a) { for (int i = 1; i < P; i++) if (a * i % P == 1) return i; return 0; }
static M inv(M x) { int dt = ((x.a * x.d - x.b * x.c) % P + P) % P, di = minv(dt); M r; r.a = x.d * di % P; r.b = (P - x.b) % P * di % P; r.c = (P - x.c) % P * di % P; r.d = x.a * di % P; return r; }
static M neg(M x) { M r; r.a = (P - x.a) % P; r.b = (P - x.b) % P; r.c = (P - x.c) % P; r.d = (P - x.d) % P; return r; }
static int eq(M x, M y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static M ev(const char *w, M A, M B, M Ai, M Bi) {
  M r = {1, 0, 0, 1};
  for (; *w; w++) {
    M g = *w == 'x' ? A : *w == 'X' ? Ai : *w == 'y' ? B : Bi;
    r = mul(r, g);
  }
  return r;
}
static M *G; static int NG;
static int conjSL(M U, M V) { // exists g in SL with g U g^-1 = V ?
  if ((U.a + U.d) % P != (V.a + V.d) % P) return 0;
  for (int i = 0; i < NG; i++) { M g = G[i]; if (eq(mul(g, U), mul(V, g))) return 1; }
  return 0;
}
int main(int argc, char **argv) {
  char name[256], grp[64], W[512], u[512], v[512];
  while (scanf("%255s %63s %511s %511s %511s", name, grp, W, u, v) == 5) {
   int okcase = 0;
   for (int gi = 1; gi < argc && !okcase; gi++) {
    int psl = 0, p = 0;
    char kind = argv[gi][0]; p = atoi(argv[gi] + 1); psl = kind == 'P' ? 1 : kind == 'G' ? 2 : 0; sprintf(grp, "%c%d", kind, p);
    int prime = p > 1; for (int q = 2; q * q <= p; q++) if (p % q == 0) prime = 0;
    if (!prime) { printf("%s %s SKIP (not prime field)\n", name, grp); fflush(stdout); continue; }
    P = p; NG = 0; G = malloc(sizeof(M) * p * p * p * p + 16);
    for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) for (int c = 0; c < p; c++) for (int d = 0; d < p; d++)
      if ((psl == 2 && ((a * d - b * c) % p + p) % p != 0) || ((a * d - b * c) % p + p) % p == 1) { M m = {a, b, c, d}; G[NG++] = m; }
    // class reps: companion matrices for every trace, +-I, +-[[1,n],[0,1]] for all n
    static M reps[64 * 64 + 4 * 64 + 8]; int nr = 0;
    for (int t = 0; t < p; t++) for (int dd = 1; dd < p; dd++) { if (psl != 2 && dd != 1) continue; M m = {0, (p - dd) % p, 1, t}; reps[nr++] = m; }
    if (psl == 2) for (int l = 1; l < p; l++) { M m = {l, 0, 0, l}; reps[nr++] = m; }
    for (int n = 0; n < p; n++) { M m = {1, n, 0, 1}; reps[nr++] = m; reps[nr++] = neg(m); }
    int found = 0; long sols = 0;
    M I = {1, 0, 0, 1}, mI = neg(I);
    for (int r = 0; r < nr && !found; r++) {
      M A = reps[r], Ai = inv(A);
      for (int j = 0; j < NG && !found; j++) {
        M B = G[j], Bi = inv(B);
        M w = ev(W, A, B, Ai, Bi);
        if (!(eq(w, I) || (psl == 1 && eq(w, mI)))) continue;
        sols++;
        M U = ev(u, A, B, Ai, Bi), V = ev(v, A, B, Ai, Bi), Vi = inv(V);
        int c = conjSL(U, V) || conjSL(U, Vi);
        if (psl == 1) c = c || conjSL(U, neg(V)) || conjSL(U, neg(Vi));
        if (!c) {
          found = 1; okcase = 1;
          printf("%s %s SEPARATED a=[%d,%d,%d,%d] b=[%d,%d,%d,%d] W=%s\n", name, grp, A.a, A.b, A.c, A.d, B.a, B.b, B.c, B.d,
                 eq(w, I) ? "I" : "-I");
        }
      }
    }
    fflush(stdout); free(G);
   }
   if (!okcase) { printf("%s ALL NOTFOUND\n", name); fflush(stdout); }
  }
  return 0;
}
