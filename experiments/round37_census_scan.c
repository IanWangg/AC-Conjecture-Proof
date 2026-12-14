/* Round 37, track census: compiled exhaustive involution screen (same mathematics as
 * experiments/round37_census_invscreen.g, for groups too large for the GAP loop).
 *   H = < x, y | x^7, y^q, (x^-b y)^2, (y^-d x)^2 >   (C1: b=3, q=11, d=4;  C2: b=2, q=13, d=6)
 * For every order-7 class representative x and EVERY involution s of S, put y = x^b s and test y^q = 1 and
 * (y^-d x)^2 = 1.  Every homomorphism C -> S onto a non-abelian simple S with x |-> order 7 is conjugate to one
 * found this way (see the GAP file).  Involution classes are enumerated by breadth-first search of the conjugation
 * action of the generators (Schreier tree with parent pointers; elements are rebuilt from the class representative
 * along the tree path, reusing the cached ancestor chain); a 64-bit hash set detects repeats, and the number of elements found
 * is compared with the class size computed by GAP: equality certifies that the whole class was scanned (a hash
 * collision could only lower the count).  Permutations act on the right as in GAP: i^(p*q) = q[p[i]].
 * Input: file written by experiments/round37_census_invscreen_run2.g (Export).
 * usage: scan EXPORTFILE b q d            (prints per-class counts, hits, and a summary line)
 * build: gcc -O2 -march=native -o scan experiments/round37_census_scan.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint16_t pt;
#define MAXD 2048
static int n, ng;
static pt **G;           /* generators and inverses: 2*ng */
static int k7, k2;
static pt **X7;
static pt **S2; static long long *csize;

static pt *newp(void) { pt *p = malloc(sizeof(pt) * n); if (!p) { fprintf(stderr, "oom\n"); exit(1); } return p; }
static char *buf, *bp;      /* whole input, with GAP's line continuations (backslash-newline) removed */
static long long rd(void) { char *e; long long v = strtoll(bp, &e, 10); if (e == bp) { fprintf(stderr, "read error\n"); exit(1); } bp = e; return v; }
static void readp(pt *p) { for (int i = 0; i < n; i++) p[i] = (pt)rd(); }
static void mul(const pt *a, const pt *b, pt *c) { for (int i = 0; i < n; i++) c[i] = b[a[i]]; }      /* c = a*b */
static void inv(const pt *a, pt *c) { for (int i = 0; i < n; i++) c[a[i]] = (pt)i; }
static void conjp(const pt *s, const pt *g, pt *t) { for (int j = 0; j < n; j++) t[g[j]] = g[s[j]]; } /* t = g^-1 s g */
static int isid(const pt *a) { for (int i = 0; i < n; i++) if (a[i] != i) return 0; return 1; }
static uint64_t hsh(const pt *a) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < n; i++) { h ^= a[i]; h *= 1099511628211ULL; h ^= h >> 29; } return h ? h : 1; }

static uint64_t *tab; static uint64_t tmask;
static int insert(uint64_t h) {           /* 1 if new */
  uint64_t i = (h * 0x9E3779B97F4A7C15ULL) & tmask;
  while (tab[i]) { if (tab[i] == h) return 0; i = (i + 1) & tmask; }
  tab[i] = h; return 1;
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: scan EXPORTFILE b q d\n"); return 1; }
  FILE *f = fopen(argv[1], "r"); if (!f) { perror("open"); return 1; }
  int b = atoi(argv[2]), q = atoi(argv[3]), d = atoi(argv[4]);
  fseek(f, 0, SEEK_END); long fl = ftell(f); fseek(f, 0, SEEK_SET);
  buf = malloc(fl + 1); if (fread(buf, 1, fl, f) != (size_t)fl) return 1; buf[fl] = 0; fclose(f);
  { long j = 0; for (long i = 0; i < fl; i++) { if (buf[i] == '\\' && buf[i + 1] == '\n') { i++; continue; } buf[j++] = buf[i]; } buf[j] = 0; }
  bp = buf;
  n = (int)rd(); ng = (int)rd();
  G = malloc(sizeof(pt *) * 2 * ng);
  for (int i = 0; i < ng; i++) { G[i] = newp(); readp(G[i]); G[ng + i] = newp(); inv(G[i], G[ng + i]); }
  k7 = (int)rd();
  X7 = malloc(sizeof(pt *) * k7);
  for (int i = 0; i < k7; i++) { X7[i] = newp(); readp(X7[i]); }
  k2 = (int)rd();
  S2 = malloc(sizeof(pt *) * k2); csize = malloc(sizeof(long long) * k2);
  for (int i = 0; i < k2; i++) { csize[i] = rd(); S2[i] = newp(); readp(S2[i]); }
  int NG = getenv("SCAN_INVERSES") ? 2 * ng : ng;   /* generators suffice (finite group); inverses optional */
  /* x^b, x^-1 for each x rep */
  pt **XB = malloc(sizeof(pt *) * k7), **XI = malloc(sizeof(pt *) * k7);
  pt *tmp = newp(), *tmp2 = newp();
  for (int i = 0; i < k7; i++) {
    XB[i] = newp(); memcpy(XB[i], X7[i], sizeof(pt) * n);
    for (int e = 1; e < b; e++) { mul(XB[i], X7[i], tmp); memcpy(XB[i], tmp, sizeof(pt) * n); }
    XI[i] = newp(); inv(X7[i], XI[i]);
  }
  long long total_inv = 0, total_sol = 0, ok_all = 1;
  pt *s = newp(), *t = newp(), *y = newp(), *yi = newp(), *w = newp(), *w2 = newp();
  for (int c = 0; c < k2; c++) {
    long long N = csize[c];
    uint32_t *par = malloc(sizeof(uint32_t) * (N + 1)); uint8_t *gen = malloc(N + 1);
    uint64_t sz = 1; while (sz < (uint64_t)(2.5 * N) + 16) sz <<= 1;
    tab = calloc(sz, sizeof(uint64_t)); tmask = sz - 1;
    if (!par || !gen || !tab) { fprintf(stderr, "oom (class %d)\n", c); return 1; }
    long long cnt = 1, head = 0, sol = 0;
    par[0] = 0; gen[0] = 255; insert(hsh(S2[c]));
    int *path = malloc(sizeof(int) * MAXD);
    long long *cid = malloc(sizeof(long long) * (MAXD + 1)); pt **cperm = malloc(sizeof(pt *) * (MAXD + 1));
    for (int i = 0; i <= MAXD; i++) cperm[i] = NULL;
    for (int i = 0; i <= MAXD; i++) { cperm[i] = newp(); cid[i] = -1; }
    memcpy(cperm[0], S2[c], sizeof(pt) * n); cid[0] = 0; int cdep = 0;
    while (head < cnt) {
      /* rebuild element head from the cached ancestor chain (consecutive BFS elements share long prefixes) */
      int L = 0; long long e = head;
      while (e != 0) { path[L++] = (int)e; e = par[e]; if (L >= MAXD) { fprintf(stderr, "deep\n"); return 1; } }
      /* ancestors root-first: level i (1..L) is path[L-i] */
      int j = 1;
      while (j <= cdep && j <= L && cid[j] == path[L - j]) j++;
      for (int i = j; i <= L; i++) { long long id = path[L - i]; conjp(cperm[i - 1], G[gen[id]], cperm[i]); cid[i] = id; }
      cdep = L;
      memcpy(s, cperm[L], sizeof(pt) * n);
      /* test */
      for (int xi = 0; xi < k7; xi++) {
        const pt *xb = XB[xi];
        /* cycle length of point 0 under y = xb*s : y[i] = s[xb[i]] */
        int p0 = s[xb[0]], len = 1;
        while (p0 != 0 && len <= q) { p0 = s[xb[p0]]; len++; }
        if (!(len == 1 || len == q)) continue;
        mul(xb, s, y);
        /* y^q = 1 ? */
        int good = 1;
        for (int i = 0; i < n && good; i++) { int pp = y[i], l = 1; while (pp != i && l <= q) { pp = y[pp]; l++; } if (!(l == 1 || l == q)) good = 0; }
        if (!good) continue;
        /* (y^-d x)^2 = 1 ? */
        inv(y, yi); memcpy(w, yi, sizeof(pt) * n);
        for (int k = 1; k < d; k++) { mul(w, yi, tmp); memcpy(w, tmp, sizeof(pt) * n); }
        mul(w, X7[xi], tmp); mul(tmp, tmp, w2);
        if (!isid(w2)) continue;
        sol++;
        if (sol <= 3) {
          /* check the original relators x^a y x^-b y and x y^c x y^-d, a = 7-b, c = q-d */
          int a = 7 - b, cc = q - d;
          memcpy(w, X7[xi], sizeof(pt) * n); for (int k = 1; k < a; k++) { mul(w, X7[xi], tmp); memcpy(w, tmp, sizeof(pt) * n); }
          mul(w, y, tmp); memcpy(w, tmp, sizeof(pt) * n);
          for (int k = 0; k < b; k++) { mul(w, XI[xi], tmp); memcpy(w, tmp, sizeof(pt) * n); }
          mul(w, y, tmp); int r1 = isid(tmp);
          memcpy(w, X7[xi], sizeof(pt) * n);
          for (int k = 0; k < cc; k++) { mul(w, y, tmp); memcpy(w, tmp, sizeof(pt) * n); }
          mul(w, X7[xi], tmp); memcpy(w, tmp, sizeof(pt) * n);
          for (int k = 0; k < d; k++) { mul(w, yi, tmp); memcpy(w, tmp, sizeof(pt) * n); }
          int r2 = isid(w);
          printf("HIT class %d element %lld x-rep %d: original relators trivial %d %d\nHITX", c, head, xi, r1, r2);
          for (int i = 0; i < n; i++) printf(" %d", X7[xi][i]);
          printf("\nHITY"); for (int i = 0; i < n; i++) printf(" %d", y[i]); printf("\n");
          fflush(stdout);
        }
      }
      /* children */
      for (int g = 0; g < NG; g++) {
        conjp(s, G[g], t);
        if (insert(hsh(t))) {
          if (cnt >= N) { fprintf(stderr, "class %d: more elements than the class size (%lld) - input error\n", c, N); return 1; }
          par[cnt] = (uint32_t)head; gen[cnt] = (uint8_t)g; cnt++;
        }
      }
      head++;
    }
    printf("class %d: size %lld, enumerated %lld (%s), solutions %lld\n", c, N, cnt, cnt == N ? "complete" : "INCOMPLETE", sol);
    fflush(stdout);
    if (cnt != N) ok_all = 0;
    total_inv += cnt; total_sol += sol;
    for (int i = 0; i <= MAXD; i++) free(cperm[i]);
    free(par); free(gen); free(tab); free(path); free(cid); free(cperm);
  }
  printf("SUMMARY n=%d k7=%d involution classes %d, involutions scanned %lld, all classes complete: %s, solutions %lld\n",
         n, k7, k2, total_inv, ok_all ? "yes" : "NO", total_sol);
  (void)tmp2;
  return 0;
}
