/* Round 39 kadj: permutation separation of (K_adj) pairs by a backtrack search for transitive actions of degree n <= NMAX.
   Input (stdin): lines "UNSEP m t0' t0" or "UNSEP2 m t0' t0", grouped by class word m.
   For n = 3..NMAX and a over one permutation of each cycle type of S_n, the image b of y is built point by point; every partial b is
   checked against the relator m read from every point (forward and backward scans; a scan with exactly one missing step forces that
   value, as in coset enumeration).  Every complete b with m(a,b) = id and <a,b> transitive is a homomorphism G_m -> S_n (right action,
   words read left to right).  A pair is separated when the cycle types of t0'(a,b) and t0(a,b) differ.
   Output: "PERM kadj39 m t0' t0 n ximg yimg" or "UNSEP3 m t0' t0".  A per-class node limit keeps the run bounded.
   Usage: ./permbt NMAX NODELIMIT < unsep.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXP 4096
#define MAXN 16
static int N, NMAX = 10; static long NODELIM = 20000000, nodes;
static char cls[256], tq[MAXP][256], tb[MAXP][256]; static int np = 0, done[MAXP], left;
static int Wl[256], Wn; static int A[MAXN], Ai[MAXN], B[MAXN], Bi[MAXN];
static long nsep = 0, nopen = 0;
static int stk[4 * MAXN * 256][2], sp;
static inline int ap(int l, int i) { return l == 0 ? A[i] : l == 1 ? Ai[i] : l == 2 ? B[i] : Bi[i]; }
static int setb(int i, int j) { if (B[i] == j && Bi[j] == i) return 1; if (B[i] >= 0 || Bi[j] >= 0) return 0; B[i] = j; Bi[j] = i; stk[sp][0] = i; stk[sp][1] = j; sp++; return 1; }
static void undo(int to) { while (sp > to) { sp--; int i = stk[sp][0], j = stk[sp][1]; B[i] = -1; Bi[j] = -1; } }
static int propagate(void) {
  int changed = 1;
  while (changed) { changed = 0;
    for (int i = 0; i < N; i++) {
      int cur = i, j = 0; while (j < Wn) { int nx = ap(Wl[j], cur); if (nx < 0) break; cur = nx; j++; }
      if (j == Wn) { if (cur != i) return 0; continue; }
      int cur2 = i, k = Wn - 1; while (k > j) { int l = Wl[k] ^ 1; int nx = ap(l, cur2); if (nx < 0) break; cur2 = nx; k--; }
      if (k == j) { /* only step j missing: W[j] maps cur -> cur2 */
        int ok = Wl[j] == 2 ? setb(cur, cur2) : setb(cur2, cur);
        if (!ok) return 0; changed = 1; }
    }
  }
  return 1;
}
static int transitive(void) { int seen[MAXN] = {0}, st[MAXN], s = 0, c = 1; seen[0] = 1; st[s++] = 0;
  while (s) { int i = st[--s]; int nb[2] = {A[i], B[i]}; for (int k = 0; k < 2; k++) if (!seen[nb[k]]) { seen[nb[k]] = 1; c++; st[s++] = nb[k]; } } return c == N; }
static void ev(const char* w, int* r) { for (int i = 0; i < N; i++) r[i] = i; for (; *w; w++) { int l = *w == 'x' ? 0 : *w == 'X' ? 1 : *w == 'y' ? 2 : 3; for (int i = 0; i < N; i++) r[i] = ap(l, r[i]); } }
static void ctype(const int* p, int* ct) { int seen[MAXN] = {0}; for (int k = 0; k <= N; k++) ct[k] = 0; for (int i = 0; i < N; i++) if (!seen[i]) { int k = 0, j = i; while (!seen[j]) { seen[j] = 1; j = p[j]; k++; } ct[k]++; } }
static void leaf(void) {
  if (!transitive()) return;
  for (int k = 0; k < np; k++) if (!done[k]) {
    int u[MAXN], v[MAXN], cu[MAXN + 1], cv[MAXN + 1]; ev(tq[k], u); ev(tb[k], v); ctype(u, cu); ctype(v, cv);
    if (memcmp(cu, cv, sizeof(int) * (N + 1)) != 0) { done[k] = 1; left--; nsep++;
      printf("PERM kadj39 %s %s %s %d ", cls, tq[k], tb[k], N); for (int i = 0; i < N; i++) printf(i ? ",%d" : "%d", A[i]); printf(" ");
      for (int i = 0; i < N; i++) printf(i ? ",%d" : "%d", B[i]); printf("\n"); }
  }
}
static void search(void) {
  if (left == 0 || nodes > NODELIM) return; nodes++;
  int save = sp; if (!propagate()) { undo(save); return; }
  int i = 0; while (i < N && B[i] >= 0) i++;
  if (i == N) { leaf(); undo(save); return; }
  for (int j = 0; j < N && left > 0; j++) if (Bi[j] < 0) { int s2 = sp; setb(i, j); search(); undo(s2); }
  undo(save);
}
static int reps[256][MAXN], nreps;
static void parts(int n, int maxp, int* buf, int len) {
  if (n == 0) { int pos = 0; for (int k = 0; k < len; k++) { for (int j = 0; j < buf[k]; j++) reps[nreps][pos + j] = pos + (j + 1) % buf[k]; pos += buf[k]; } nreps++; return; }
  for (int p = (n < maxp ? n : maxp); p >= 1; p--) { buf[len] = p; parts(n - p, p, buf, len + 1); }
}
static void process(void) {
  if (np == 0) return;
  Wn = 0; for (char* c = cls; *c; c++) Wl[Wn++] = *c == 'x' ? 0 : *c == 'X' ? 1 : *c == 'y' ? 2 : 3;
  memset(done, 0, sizeof(done)); left = np; nodes = 0;
  for (N = 2; N <= NMAX && left > 0 && nodes <= NODELIM; N++) {
    int buf[MAXN]; nreps = 0; parts(N, N, buf, 0);
    for (int ri = 0; ri < nreps && left > 0 && nodes <= NODELIM; ri++) {
      for (int i = 0; i < N; i++) { A[i] = reps[ri][i]; Ai[A[i]] = i; B[i] = -1; Bi[i] = -1; } sp = 0;
      search();
    }
  }
  for (int k = 0; k < np; k++) if (!done[k]) { printf("UNSEP3 %s %s %s\n", cls, tq[k], tb[k]); nopen++; }
  fflush(stdout); np = 0;
}
int main(int argc, char** argv) {
  if (argc > 1) NMAX = atoi(argv[1]); if (argc > 2) NODELIM = atol(argv[2]);
  char line[4096], m[256], a[256], b[256];
  while (fgets(line, sizeof line, stdin)) {
    char* q = NULL; if (!strncmp(line, "UNSEP ", 6)) q = line + 6; else if (!strncmp(line, "UNSEP2 ", 7)) q = line + 7; if (!q) continue;
    if (sscanf(q, "%255s %255s %255s", m, a, b) != 3) continue;
    if (np > 0 && strcmp(m, cls) != 0) process();
    strcpy(cls, m); strcpy(tq[np], a); strcpy(tb[np], b); np++;
  }
  process();
  fprintf(stderr, "# permbt: separated %ld, unseparated %ld\n", nsep, nopen);
  return 0;
}
