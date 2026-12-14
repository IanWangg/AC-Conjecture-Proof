/* Round 39 kadj: SL(2,p) trace separation of (K_adj) pairs, class by class.
   Input (stdin): lines "TP m t0' t0 | ..." (experiments/round39_kadj_transport.py), grouped by class word m.
   For each class m and p in PRIMES (in order, only while pairs remain): all (a, b) with a a conjugacy-class representative of
   SL(2,p) (companion matrices [[0,-1],[1,tau]] for every trace tau, plus +-I and the second unipotent classes +-[[1,nu],[0,1]],
   nu a non-square) and b in SL(2,p), with m(a,b) = I.  A pair (t0', t0) is separated by the first solution with
   tr t0'(a,b) != tr t0(a,b); then t0' is conjugate neither to t0 nor to t0^-1 in G_m (tr g^-1 = tr g in SL(2)).
   Output: "MAT kadj39 m t0' t0 S p a11,a12,a21,a22 b11,b12,b21,b22" (format of round36_coord_sepcheck.py) or "UNSEP m t0' t0".
   Usage: ./sl2sep 5,7,11,13,17,19,23 < tp.txt > out.txt   (words read left to right, matrices multiplied on the right) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int a, b, c, d; } M;
static int P;
static inline M mul(M x, M y) { M r = { (x.a*y.a + x.b*y.c) % P, (x.a*y.b + x.b*y.d) % P, (x.c*y.a + x.d*y.c) % P, (x.c*y.b + x.d*y.d) % P }; return r; }
static inline M inv(M x) { M r = { x.d, (P - x.b) % P, (P - x.c) % P, x.a }; return r; }
static M ev(const char* w, M A, M B, M Ai, M Bi) { M r = {1, 0, 0, 1}; for (; *w; w++) { switch (*w) { case 'x': r = mul(r, A); break; case 'X': r = mul(r, Ai); break; case 'y': r = mul(r, B); break; case 'Y': r = mul(r, Bi); break; } } return r; }
#define MAXP 4096
static char cls[256], tq[MAXP][256], tb[MAXP][256]; static int np = 0, done[MAXP];
static int primes[32], nprimes = 0;
static long nsep = 0, nunsep = 0;
static void process(void) {
  if (np == 0) return;
  memset(done, 0, sizeof(done)); int left = np;
  for (int pi = 0; pi < nprimes && left > 0; pi++) {
    P = primes[pi];
    int nu = 0; for (int z = 2; z < P; z++) { int sq = 0; for (int y = 1; y < P; y++) if (y * y % P == z) { sq = 1; break; } if (!sq) { nu = z; break; } }
    M reps[64]; int nr = 0;
    for (int t = 0; t < P; t++) { M c = {0, P - 1, 1, t}; reps[nr++] = c; }
    { M i1 = {1, 0, 0, 1}, i2 = {P - 1, 0, 0, P - 1}, u1 = {1, nu, 0, 1}, u2 = {P - 1, (P - nu) % P, 0, P - 1}; reps[nr++] = i1; reps[nr++] = i2; reps[nr++] = u1; reps[nr++] = u2; }
    for (int ri = 0; ri < nr && left > 0; ri++) {
      M A = reps[ri], Ai = inv(A);
      for (int b1 = 0; b1 < P && left > 0; b1++) for (int b2 = 0; b2 < P && left > 0; b2++) for (int b3 = 0; b3 < P && left > 0; b3++) for (int b4 = 0; b4 < P && left > 0; b4++) {
        if ((b1 * b4 - b2 * b3 - 1) % P != 0) continue;
        M B = {b1, b2, b3, b4}, Bi = inv(B);
        M r = ev(cls, A, B, Ai, Bi);
        if (!(r.a == 1 && r.b == 0 && r.c == 0 && r.d == 1)) continue;
        for (int k = 0; k < np; k++) if (!done[k]) {
          M u = ev(tq[k], A, B, Ai, Bi), v = ev(tb[k], A, B, Ai, Bi);
          if ((u.a + u.d) % P != (v.a + v.d) % P) { done[k] = 1; left--; nsep++;
            printf("MAT kadj39 %s %s %s S %d %d,%d,%d,%d %d,%d,%d,%d\n", cls, tq[k], tb[k], P, A.a, A.b, A.c, A.d, B.a, B.b, B.c, B.d); }
        }
      }
    }
  }
  for (int k = 0; k < np; k++) if (!done[k]) { printf("UNSEP %s %s %s\n", cls, tq[k], tb[k]); nunsep++; }
  fflush(stdout); np = 0;
}
int main(int argc, char** argv) {
  char* s = strdup(argv[1]); for (char* t = strtok(s, ","); t; t = strtok(NULL, ",")) primes[nprimes++] = atoi(t);
  char line[4096], m[256], a[256], b[256];
  while (fgets(line, sizeof line, stdin)) {
    if (strncmp(line, "TP ", 3) != 0) continue;
    if (sscanf(line + 3, "%255s %255s %255s", m, a, b) != 3) continue;
    if (np > 0 && strcmp(m, cls) != 0) process();
    strcpy(cls, m); strcpy(tq[np], a); strcpy(tb[np], b); np++;
    if (np >= MAXP) { fprintf(stderr, "too many pairs\n"); return 1; }
  }
  process();
  fprintf(stderr, "# separated %ld unseparated %ld\n", nsep, nunsep);
  return 0;
}
