/* Round 39 kadj: brute-force permutation separation of (K_adj) pairs left by SL(2,p).
   Input (stdin): lines "UNSEP m t0' t0" grouped by class m (output of round39_kadj_sl2sep.c).
   For n = 3..NMAX: a over one permutation of each cycle type of S_n, b over all of S_n, with m(a,b) = id and <a,b> transitive
   (right action i -> i^g, words read left to right, as in round36_coord_sepcheck.py).  A pair is separated when the cycle types of
   t0'(a,b) and t0(a,b) differ (then t0' is conjugate neither to t0 nor to t0^-1 in G_m).
   Output: "PERM kadj39 m t0' t0 n ximg yimg" or "UNSEP2 m t0' t0".  Usage: ./permsep NMAX < unsep.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXP 4096
static int N;
static char cls[256], tq[MAXP][256], tb[MAXP][256]; static int np = 0, done[MAXP];
static int NMAX = 8; static long nsep = 0, nopen = 0;
static void ev(const char* w, const int* A, const int* Ai, const int* B, const int* Bi, int* r) {
  for (int i = 0; i < N; i++) r[i] = i;
  for (; *w; w++) { const int* g = *w == 'x' ? A : *w == 'X' ? Ai : *w == 'y' ? B : Bi; for (int i = 0; i < N; i++) r[i] = g[r[i]]; }
}
static void ctype(const int* p, int* ct) { int seen[16] = {0}; for (int k = 0; k <= N; k++) ct[k] = 0; for (int i = 0; i < N; i++) if (!seen[i]) { int k = 0, j = i; while (!seen[j]) { seen[j] = 1; j = p[j]; k++; } ct[k]++; } }
static int transitive(const int* A, const int* B) { int seen[16] = {0}, st[16], sp = 0, c = 1; seen[0] = 1; st[sp++] = 0;
  while (sp) { int i = st[--sp]; int nb[2] = {A[i], B[i]}; for (int k = 0; k < 2; k++) if (!seen[nb[k]]) { seen[nb[k]] = 1; c++; st[sp++] = nb[k]; } }
  return c == N; }
/* partitions of n -> representative permutation */
static int reps[64][16], nreps;
static void parts(int n, int maxp, int* buf, int len) {
  if (n == 0) { int pos = 0; for (int k = 0; k < len; k++) { for (int j = 0; j < buf[k]; j++) reps[nreps][pos + j] = pos + (j + 1) % buf[k]; pos += buf[k]; } nreps++; return; }
  for (int p = (n < maxp ? n : maxp); p >= 1; p--) { buf[len] = p; parts(n - p, p, buf, len + 1); }
}
static void process(void) {
  if (np == 0) return;
  memset(done, 0, sizeof(done)); int left = np;
  for (N = 3; N <= NMAX && left > 0; N++) {
    int buf[16]; nreps = 0; parts(N, N, buf, 0);
    for (int ri = 0; ri < nreps && left > 0; ri++) {
      int A[16], Ai[16]; memcpy(A, reps[ri], sizeof(int) * N); for (int i = 0; i < N; i++) Ai[A[i]] = i;
      int B[16], Bi[16], r[16]; for (int i = 0; i < N; i++) B[i] = i;
      while (left > 0) {
        for (int i = 0; i < N; i++) Bi[B[i]] = i;
        ev(cls, A, Ai, B, Bi, r);
        int id = 1; for (int i = 0; i < N; i++) if (r[i] != i) { id = 0; break; }
        if (id && transitive(A, B)) {
          for (int k = 0; k < np; k++) if (!done[k]) {
            int u[16], v[16], cu[17], cv[17]; ev(tq[k], A, Ai, B, Bi, u); ev(tb[k], A, Ai, B, Bi, v); ctype(u, cu); ctype(v, cv);
            if (memcmp(cu, cv, sizeof(int) * (N + 1)) != 0) { done[k] = 1; left--; nsep++;
              printf("PERM kadj39 %s %s %s %d ", cls, tq[k], tb[k], N); for (int i = 0; i < N; i++) printf(i ? ",%d" : "%d", A[i]); printf(" "); for (int i = 0; i < N; i++) printf(i ? ",%d" : "%d", B[i]); printf("\n"); }
          }
        }
        /* next permutation of B (lexicographic) */
        int i = N - 2; while (i >= 0 && B[i] > B[i + 1]) i--; if (i < 0) break;
        int j = N - 1; while (B[j] < B[i]) j--; int t = B[i]; B[i] = B[j]; B[j] = t;
        for (int a = i + 1, b = N - 1; a < b; a++, b--) { t = B[a]; B[a] = B[b]; B[b] = t; }
      }
    }
  }
  for (int k = 0; k < np; k++) if (!done[k]) { printf("UNSEP2 %s %s %s\n", cls, tq[k], tb[k]); nopen++; }
  fflush(stdout); np = 0;
}
int main(int argc, char** argv) {
  if (argc > 1) NMAX = atoi(argv[1]);
  char line[4096], m[256], a[256], b[256];
  while (fgets(line, sizeof line, stdin)) {
    if (strncmp(line, "UNSEP ", 6) != 0) continue;
    if (sscanf(line + 6, "%255s %255s %255s", m, a, b) != 3) continue;
    if (np > 0 && strcmp(m, cls) != 0) process();
    strcpy(cls, m); strcpy(tq[np], a); strcpy(tb[np], b); np++;
  }
  process();
  fprintf(stderr, "# permsep: separated %ld, unseparated %ld\n", nsep, nopen);
  return 0;
}
