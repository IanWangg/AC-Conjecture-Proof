// Round 39, track collapse: SL(2,p) trace separations of K-uniform template questions, residue by residue in K.
// Words are K-free token strings over x X z Z t T (z = x^K, t = y), in the canonical shape frame.
// For a prime p and every A in a list of conjugacy-class representatives of SL(2,p) (companion matrices [[0,-1],[1,a]]
// for a in F_p, and +-[[1,1],[0,1]]), with n = ord(A): for every B in SL(2,p) and every residue r mod n, put Z = A^r.
// If W(A, B, Z) = I and tr u(A,B,Z) != tr v(A,B,Z), the residue r is covered: for every K = r (mod n), the map
// x -> A, y -> B is a homomorphism G_{W_K} -> SL(2,p) (since A^K = A^r) in which u_K and v_K have different traces, so
// u_K is conjugate to neither v_K nor v_K^-1 (tr V^-1 = tr V in SL(2)).
// Input (stdin): p, then the three words W u v.   Output: one line per (A, r) covered: COV p a n r B=(b00 b01 b10 b11).
// Build: gcc -O2 -o sl2res experiments/round39_collapse_sl2res.c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef struct { long a, b, c, d; } M;
static long P;
static M mul(M x, M y) {
  M r = { (x.a * y.a + x.b * y.c) % P, (x.a * y.b + x.b * y.d) % P, (x.c * y.a + x.d * y.c) % P, (x.c * y.b + x.d * y.d) % P };
  return r;
}
static M inv(M x) { M r = { x.d, (P - x.b) % P, (P - x.c) % P, x.a }; return r; }
static int isI(M x) { return x.a == 1 && x.b == 0 && x.c == 0 && x.d == 1; }
static char W[512], U[512], V[512];
static M ev(const char *w, M A, M Ai, M B, M Bi, M Z, M Zi) {
  M r = { 1, 0, 0, 1 };
  for (const char *c = w; *c; c++) {
    switch (*c) {
      case 'x': r = mul(r, A); break; case 'X': r = mul(r, Ai); break;
      case 'z': r = mul(r, Z); break; case 'Z': r = mul(r, Zi); break;
      case 't': r = mul(r, B); break; case 'T': r = mul(r, Bi); break;
    }
  }
  return r;
}
int main(void) {
  if (scanf("%ld %511s %511s %511s", &P, W, U, V) != 4) return 1;
  // conjugacy class representatives (enough for traces): companion matrices and the two unipotent-type classes
  int nrep = 0;
  M reps[1024];
  for (long a = 0; a < P; a++) { M m = { 0, P - 1, 1, a }; reps[nrep++] = m; }
  { M m = { 1, 1, 0, 1 }; reps[nrep++] = m; }
  { M m = { P - 1, 1, 0, P - 1 }; reps[nrep++] = m; }
  // all B in SL(2,p)
  long nb = 0, cap = P * (P * P - 1) + 8;
  M *Bs = malloc(sizeof(M) * cap);
  for (long a = 0; a < P; a++) for (long b = 0; b < P; b++) for (long c = 0; c < P; c++) for (long d = 0; d < P; d++)
    if (((a * d - b * c) % P + P) % P == 1) { M m = { a, b, c, d }; Bs[nb++] = m; }
  for (int i = 0; i < nrep; i++) {
    M A = reps[i], Ai = inv(A);
    // order of A
    M pw[4096];
    pw[0] = (M){ 1, 0, 0, 1 };
    int n = 0;
    M cur = A;
    for (int k = 1; k < 4096; k++) { pw[k] = cur; if (isI(cur)) { n = k; break; } cur = mul(cur, A); }
    if (n == 0) continue;
    for (int r = 0; r < n; r++) {
      M Z = pw[r], Zi = inv(Z);
      for (long j = 0; j < nb; j++) {
        M B = Bs[j], Bi = inv(B);
        M w = ev(W, A, Ai, B, Bi, Z, Zi);
        if (!isI(w)) continue;
        M u = ev(U, A, Ai, B, Bi, Z, Zi), v = ev(V, A, Ai, B, Bi, Z, Zi);
        if ((u.a + u.d) % P != (v.a + v.d) % P) {
          printf("COV %ld %ld %d %d B=%ld,%ld,%ld,%ld A=%ld,%ld,%ld,%ld\n", P, (A.a + A.d) % P, n, r, B.a, B.b, B.c, B.d, A.a, A.b, A.c, A.d);
          break;
        }
      }
    }
  }
  return 0;
}
