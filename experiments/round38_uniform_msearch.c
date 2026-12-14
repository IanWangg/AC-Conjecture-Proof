// Round 38, track uniform: generalised q-window permutation-model search (Round 37 msearch for arbitrary words).
// Model (right action, words read left to right): Omega_s = Z/(q s) + F (f points fixed by x and z);
//   x = shift i -> i+1,  z = x^K with K = s - d, i.e. the shift by s - d (rotation by one block, then shift by -d);
//   t = a permutation supported on the window points {j s + o : 0 <= j < q, o in OFF} and on F.
// The relator and the partners are K-free words over x X t T z Z (z = x^K).  By the locality lemma (Lemma L,
// research/round-38-uniform.md section 2) the relator acts trivially for every s >= w + 2R + 1 as soon as it does for one
// such s; the search checks it at the two block lengths s1, s2 given (both should satisfy that bound).
// Input (stdin):
//   q d f s1 s2
//   noff off_1 ... off_noff
//   REL word
//   NP
//   name word        (NP lines)
// Output: one SOL line per t killing the relator at s1 and s2 (images of the support points), then for each s the cycle
// type (cycles of length > 1, joined by '.') of every partner.
// Build: gcc -O2 -o msearch38 experiments/round38_uniform_msearch.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 1200
#define MAXW 256
#define MAXP 400
int q, d, f, sv[2], noff, off[16], S, n[2], N[2], pos[2][64];
int sh1[2][MAXN], sh1i[2][MAXN], shz[2][MAXN], shzi[2][MAXN];
int t[MAXN], ti[MAXN];
int perm[64];
char rel[MAXW], pw[MAXP][MAXW], pname[MAXP][64];
int np;
static inline int app(char c, int p, int a) {
  switch (c) {
    case 'x': return sh1[a][p]; case 'X': return sh1i[a][p];
    case 'z': return shz[a][p]; case 'Z': return shzi[a][p];
    case 't': return t[p]; default: return ti[p];
  }
}
int ctype(const char *w, int a, int *out) {
  static int img[MAXN], seen[MAXN];
  int M = N[a], L = strlen(w);
  for (int p = 0; p < M; p++) { int c = p; for (int i = 0; i < L; i++) c = app(w[i], c, a); img[p] = c; seen[p] = 0; }
  int nc = 0;
  for (int p = 0; p < M; p++) if (!seen[p]) { int l = 0, c = p; while (!seen[c]) { seen[c] = 1; c = img[c]; l++; } out[nc++] = l; }
  for (int i = 1; i < nc; i++) { int v = out[i], j = i - 1; while (j >= 0 && out[j] > v) { out[j + 1] = out[j]; j--; } out[j + 1] = v; }
  return nc;
}
int main(void) {
  if (scanf("%d %d %d %d %d", &q, &d, &f, &sv[0], &sv[1]) != 5) return 1;
  if (scanf("%d", &noff) != 1) return 1;
  for (int i = 0; i < noff; i++) if (scanf("%d", &off[i]) != 1) return 1;
  char tag[16];
  if (scanf("%15s %255s", tag, rel) != 2) return 1;
  if (scanf("%d", &np) != 1) return 1;
  for (int i = 0; i < np; i++) if (scanf("%63s %255s", pname[i], pw[i]) != 2) return 1;
  S = q * noff + f;
  for (int a = 0; a < 2; a++) {
    int s = sv[a], K = s - d;
    n[a] = q * s; N[a] = n[a] + f;
    if (N[a] > MAXN) { fprintf(stderr, "too large\n"); return 1; }
    int c = 0;
    for (int j = 0; j < q; j++) for (int i = 0; i < noff; i++) pos[a][c++] = ((j * s + off[i]) % n[a] + n[a]) % n[a];
    for (int i = 0; i < f; i++) pos[a][c++] = n[a] + i;
    for (int i = 0; i < c; i++) for (int j = 0; j < i; j++) if (pos[a][i] == pos[a][j]) { fprintf(stderr, "windows overlap at s=%d\n", s); return 1; }
    for (int p = 0; p < N[a]; p++) {
      if (p < n[a]) {
        sh1[a][p] = (p + 1) % n[a]; sh1i[a][p] = (p - 1 + n[a]) % n[a];
        shz[a][p] = ((p + K) % n[a] + n[a]) % n[a]; shzi[a][p] = ((p - K) % n[a] + n[a]) % n[a];
      } else sh1[a][p] = sh1i[a][p] = shz[a][p] = shzi[a][p] = p;
    }
  }
  for (int i = 0; i < S; i++) perm[i] = i;
  long cnt = 0, sols = 0;
  int RL = strlen(rel);
  while (1) {
    cnt++;
    int nontriv = 0;
    for (int i = 0; i < S; i++) if (perm[i] != i) { nontriv = 1; break; }
    if (nontriv) {
      int ok = 1;
      for (int a = 0; a < 2 && ok; a++) {
        for (int p = 0; p < N[a]; p++) { t[p] = p; ti[p] = p; }
        for (int i = 0; i < S; i++) { t[pos[a][i]] = pos[a][perm[i]]; ti[pos[a][perm[i]]] = pos[a][i]; }
        for (int i = 0; i < S && ok; i++) { int p = pos[a][i], c = p; for (int k = 0; k < RL; k++) c = app(rel[k], c, a); if (c != p) ok = 0; }
        for (int p = 0; p < N[a] && ok; p++) { int c = p; for (int k = 0; k < RL; k++) c = app(rel[k], c, a); if (c != p) ok = 0; }
      }
      if (ok) {
        sols++;
        printf("SOL");
        for (int i = 0; i < S; i++) printf(" %d", perm[i]);
        printf("\n");
        for (int a = 0; a < 2; a++) {
          for (int p = 0; p < N[a]; p++) { t[p] = p; ti[p] = p; }
          for (int i = 0; i < S; i++) { t[pos[a][i]] = pos[a][perm[i]]; ti[pos[a][perm[i]]] = pos[a][i]; }
          printf(" S%d", sv[a]);
          for (int w = 0; w < np; w++) {
            static int out[MAXN];
            int nc = ctype(pw[w], a, out);
            printf(" %s:", pname[w]);
            for (int i = 0; i < nc; i++) if (out[i] > 1) printf("%d.", out[i]);
          }
          printf("\n");
        }
      }
    }
    int i = S - 2;
    while (i >= 0 && perm[i] > perm[i + 1]) i--;
    if (i < 0) break;
    int j = S - 1;
    while (perm[j] < perm[i]) j--;
    int tmp = perm[i]; perm[i] = perm[j]; perm[j] = tmp;
    for (int l = i + 1, r = S - 1; l < r; l++, r--) { tmp = perm[l]; perm[l] = perm[r]; perm[r] = tmp; }
  }
  fprintf(stderr, "checked %ld perms, %ld solutions\n", cnt, sols);
  return 0;
}
