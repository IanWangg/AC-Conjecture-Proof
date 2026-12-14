/* Round 41 twfam: greedy shortening of a member w of W_t inside its coset w (N1 cap N2).
   Insertable elements: all cyclic rotations of the words given on stdin after w (elements of N1 cap N2).
   Inserting a conjugate of an element of N1 cap N2 keeps w in W_t (W_t is a union of (N1 cap N2)-cosets and
   conjugation-invariant).  Prints the shortest cyclic word found.
   Usage: gcc -O2 -o shorten round41_twfam_shorten.c; ./shorten MAXSTEP [MAXLOSS [SEED [BESTFILE]]] < in
   (first line w, then the insertables; MAXLOSS > 0 accepts random moves that lengthen w by at most MAXLOSS letters, an
   annealing-type walk; BESTFILE receives the shortest word whenever it improves) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXL 20000
static int inv(char c) { return c == 'x' ? 'X' : c == 'X' ? 'x' : c == 'y' ? 'Y' : 'y'; }
static char W[MAXL], TMP[MAXL * 2];
static char *N[200000]; static int nn = 0;
static int cred(char *s) { /* free + cyclic reduction in place, returns length */
  int m = 0; for (int i = 0; s[i]; i++) { if (m && TMP[m - 1] == inv(s[i])) m--; else TMP[m++] = s[i]; }
  int a = 0, b = m; while (b - a >= 2 && TMP[a] == inv(TMP[b - 1])) { a++; b--; }
  memcpy(s, TMP + a, b - a); s[b - a] = 0; return b - a;
}
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static char BEST[MAXL];
int main(int argc, char **argv) {
  int maxstep = argc > 1 ? atoi(argv[1]) : 1000; int maxloss = argc > 2 ? atoi(argv[2]) : 0; if (argc > 3) rs += atoi(argv[3]);
  char line[4096];
  if (!fgets(W, MAXL, stdin)) return 1; W[strcspn(W, "\n")] = 0; cred(W);
  while (fgets(line, sizeof line, stdin)) {
    line[strcspn(line, "\n")] = 0; int L = strlen(line); if (!L) continue;
    for (int r = 0; r < L; r++) { char *s = malloc(L + 1); for (int i = 0; i < L; i++) s[i] = line[(r + i) % L]; s[L] = 0; N[nn++] = s; }
  }
  fprintf(stderr, "start |w| = %d, %d insertables\n", (int)strlen(W), nn);
  for (int step = 0; step < maxstep; step++) {
    int lw = strlen(W), best = 0, bk = -1, bn = -1;
    for (int k = 0; k < lw; k++) {
      for (int j = 0; j < nn; j++) {
        const char *n = N[j]; int ln = strlen(n);
        /* insert n between W[k-1] and W[k] (cyclic): cancel n's start with W[k-1], W[k-2], ... and n's end with W[k], W[k+1]... */
        int c1 = 0; while (c1 < ln && c1 < lw && n[c1] == inv(W[(k - 1 - c1 + lw * 4) % lw])) c1++;
        int c2 = 0; while (c2 < ln - c1 && c2 < lw - c1 && n[ln - 1 - c2] == inv(W[(k + c2) % lw])) c2++;
        int gain = 2 * (c1 + c2) - ln;
        if (gain > best) { best = gain; bk = k; bn = j; }
      }
    }
    if (best <= 0) {
      if (!maxloss) break;
      /* random move with loss <= maxloss */
      int tries = 0;
      while (tries++ < 100000) {
        int k = xr() % lw, j = xr() % nn; const char *n = N[j]; int ln = strlen(n);
        int c1 = 0; while (c1 < ln && c1 < lw && n[c1] == inv(W[(k - 1 - c1 + lw * 4) % lw])) c1++;
        int c2 = 0; while (c2 < ln - c1 && c2 < lw - c1 && n[ln - 1 - c2] == inv(W[(k + c2) % lw])) c2++;
        int gain = 2 * (c1 + c2) - ln;
        if (gain >= -maxloss && gain <= 0) { bk = k; bn = j; best = gain; break; }
      }
      if (bk < 0) break;
    }
    /* build rotated w starting at bk, then n prepended: cyclic word n + W[bk..] + W[..bk) */
    int ln = strlen(N[bn]); char *s = malloc(lw + ln + 1);
    memcpy(s, N[bn], ln); for (int i = 0; i < lw; i++) s[ln + i] = W[(bk + i) % lw]; s[ln + lw] = 0;
    int nl = cred(s); strcpy(W, s); free(s);
    if (!BEST[0] || nl < (int)strlen(BEST)) { strcpy(BEST, W); fprintf(stderr, "step %d |w| = %d\n", step, nl); if (argc > 4) { FILE *f = fopen(argv[4], "w"); fprintf(f, "%s\n", BEST); fclose(f); } }
  }
  printf("%s\n", BEST[0] ? BEST : W);
  return 0;
}
