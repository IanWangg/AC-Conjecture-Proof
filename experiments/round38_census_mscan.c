/* Round 38, track census: matrix screen for homomorphisms of the census group C1 (and, with other parameters, of
 * the whole two-syllable census family) into a finite matrix group S <= GL(n, p), p prime.
 *
 *   C1 = < x, y | x^4 y x^-3 y, x y^7 x y^-4 >,  and every homomorphism of C1 onto a non-abelian simple group (more
 *   generally into a group in which x^7 and y^11 die) factors through
 *   H = < x, y | x^7, y^q, (x^-b y)^2, (y^-d x)^2 >      (C1: b = 3, q = 11, d = 4;  C2: b = 2, q = 13, d = 6).
 *
 * As in experiments/round37_census_scan.c: x runs over representatives of the classes of elements of order 7 of S,
 * s over involutions of S, and y := x^b s (so x^-b y = s); the test is y^q = 1 and (y^-d x)^2 = 1.  Every
 * homomorphism with x of order 7 is conjugate to one with x a class representative and s = x^-b y an involution.
 * In projective mode ("proj 1", S a subgroup of PGL(n,p) given by matrices) every "= 1" means "= scalar matrix",
 * and involutions are matrices whose square is scalar.
 *
 * Modes (one line of output per (x class, s class)):
 *   bfs   exhaustive: breadth-first search of the conjugation action of the generators on each involution class
 *         (Schreier tree with parent pointers, elements rebuilt along the cached ancestor chain, 64-bit hash set);
 *         the number of elements found is compared with the class size given in the input (equality certifies
 *         that the whole class was scanned; a hash collision could only lower the count).
 *   walk  randomized: a random walk s <- g^-1 s g on each involution class, g from a pool of 32 random elements
 *         (random words in the generators, refreshed by product replacement); N steps per class.
 *   gl    randomized, exactly uniform on the GL(n,p)-class of the involution representative: s = g^-1 s0 g with
 *         g uniform in GL(n,p).  Valid for S = SL(n,p) or PSL(n,p) only (the GL-class must lie in S).
 *   fast  randomized, for large representations (sporadic groups): one involution s1 walks as in mode walk; for
 *         K = 256 fixed random conjugators h_k (with Z_k = h_k x^b h_k^-1, X_k = h_k x h_k^-1 precomputed) the element
 *         y_k = Z_k s1 (= conjugate of x^b s with s = h_k^-1 s1 h_k) is filtered by (1) its trace (must lie in the
 *         list of traces of elements of order q, optional last input line "ntr t1 ... t_ntr"), (2) v y_k^q
 *         proportional to v for a random vector v, (3) v (y_k^(q-d) X_k)^2 proportional to v; survivors get the
 *         full exact test.  The K samples per walk step are correlated: uniformity is a heuristic.
 * In the randomized modes a non-hit is NOT exhaustive: if the solutions with x fixed form at least one orbit of
 * C(x) of size c inside a class of size M, one sample hits with probability c/M (uniform sampling, mode gl), so
 * N samples miss with probability <= exp(-N c / M); for mode walk this is a heuristic (mixing assumed).
 *
 * Every hit is re-checked on the ORIGINAL relators of the census class (x^a y x^-b y and x y^c x y^-d with
 * a = 7 - b, c = q - d) and printed in full (HITX / HITY lines, row-major entries).
 *
 * Input (text):  p n proj ngens  /  ngens matrices (n*n entries 0..p-1, row-major, rows act on row vectors as in
 *                GAP/MeatAxe)  /  k7  /  k7 matrices (x representatives)  /  k2  /  k2 times: classsize matrix
 *                /  optional: ntr t1 ... t_ntr (traces of the elements of order q, used by mode fast only).
 * Usage: mscan FILE b q d MODE N [seed]       (N = steps per involution class; ignored in mode bfs)
 * Build: gcc -O3 -march=native -o mscan experiments/round38_census_mscan.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint8_t u8;
static int P, n, nn, proj, ng;
static u8 **G, **GI;           /* generators and inverses */
static int k7, k2;
static u8 **X7, **S2; static double *csize;
static int inv_p[256];

static u8 *newm(void) { u8 *m = aligned_alloc(64, ((size_t)nn + 63) / 64 * 64); if (!m) { fprintf(stderr, "oom\n"); exit(1); } return m; }
static FILE *fin;
static long rdl(void) { long v; if (fscanf(fin, "%ld", &v) != 1) { fprintf(stderr, "read error\n"); exit(1); } return v; }
static void readm(u8 *m) { for (int i = 0; i < nn; i++) { long v = rdl(); m[i] = (u8)(((v % P) + P) % P); } }

/* C = A*B (row-major).  16-bit accumulators: n*(p-1)^2 must be < 65536 (checked at start). */
static void mul(const u8 *A, const u8 *B, u8 *C) {
  uint16_t acc[512];
  for (int i = 0; i < n; i++) {
    memset(acc, 0, sizeof(uint16_t) * n);
    const u8 *Ai = A + (size_t)i * n;
    for (int k = 0; k < n; k++) {
      uint16_t a = Ai[k]; if (!a) continue;
      const u8 *Bk = B + (size_t)k * n;
      for (int j = 0; j < n; j++) acc[j] += a * Bk[j];
    }
    u8 *Ci = C + (size_t)i * n;
    for (int j = 0; j < n; j++) Ci[j] = (u8)(acc[j] % P);
  }
}
/* w = v*A */
static void vmul(const u8 *v, const u8 *A, u8 *w) {
  uint32_t acc[512]; memset(acc, 0, sizeof(uint32_t) * n);
  for (int k = 0; k < n; k++) { uint32_t a = v[k]; if (!a) continue; const u8 *Ak = A + (size_t)k * n; for (int j = 0; j < n; j++) acc[j] += a * Ak[j]; }
  for (int j = 0; j < n; j++) w[j] = (u8)(acc[j] % P);
}
static int isscalar(const u8 *A) {     /* A = c*I with c != 0 (proj) or c = 1 (exact) */
  u8 c = A[0]; if (!c) return 0; if (!proj && c != 1) return 0;
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (A[(size_t)i * n + j] != (i == j ? c : 0)) return 0;
  return 1;
}
static int vprop(const u8 *w, const u8 *v) {   /* w = c v, c != 0 (proj) or c = 1 */
  int c = -1;
  for (int j = 0; j < n; j++) {
    if (v[j] == 0) { if (w[j]) return 0; continue; }
    int cj = (w[j] * inv_p[v[j]]) % P;
    if (c < 0) c = cj; else if (c != cj) return 0;
  }
  if (c <= 0) return 0; if (!proj && c != 1) return 0; return 1;
}
static int minv(const u8 *A, u8 *R) {     /* Gauss-Jordan; returns 0 if singular */
  static u8 M[512 * 1024];
  int w2 = 2 * n;
  for (int i = 0; i < n; i++) { for (int j = 0; j < n; j++) { M[i * w2 + j] = A[(size_t)i * n + j]; M[i * w2 + n + j] = (i == j); } }
  for (int c = 0; c < n; c++) {
    int r = c; while (r < n && !M[r * w2 + c]) r++;
    if (r == n) return 0;
    if (r != c) for (int j = 0; j < w2; j++) { u8 t = M[r * w2 + j]; M[r * w2 + j] = M[c * w2 + j]; M[c * w2 + j] = t; }
    int iv = inv_p[M[c * w2 + c]];
    for (int j = 0; j < w2; j++) M[c * w2 + j] = (u8)((M[c * w2 + j] * iv) % P);
    for (int r2 = 0; r2 < n; r2++) if (r2 != c && M[r2 * w2 + c]) {
      int f = P - M[r2 * w2 + c];
      for (int j = 0; j < w2; j++) M[r2 * w2 + j] = (u8)((M[r2 * w2 + j] + f * M[c * w2 + j]) % P);
    }
  }
  for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) R[(size_t)i * n + j] = M[i * w2 + n + j];
  return 1;
}
static uint64_t rs = 88172645463325252ULL;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static uint64_t hsh(const u8 *a) { uint64_t h = 1469598103934665603ULL; for (int i = 0; i < nn; i++) { h ^= a[i]; h *= 1099511628211ULL; h ^= h >> 29; } return h ? h : 1; }
static void printm(const char *tag, const u8 *A) { printf("%s", tag); for (int i = 0; i < nn; i++) printf(" %d", A[i]); printf("\n"); }

/* precomputed per x representative */
static u8 **XB, **XA;      /* x^b, x^a (a = 7 - b) */
static int B_, Q_, D_;
static u8 *T1, *T2, *T3, *Y, *V, *W1, *W2;
static long long nhit_total = 0;
static int ntr = 0; static int trok[256];

/* test one involution s against x representative xi; returns 1 on a verified hit */
static int test(const u8 *s, int xi) {
  /* prefilter: v * y^q proportional to v, y = x^b s */
  memcpy(W1, V, n);
  for (int k = 0; k < Q_; k++) { vmul(W1, XB[xi], W2); vmul(W2, s, W1); }
  if (!vprop(W1, V)) return 0;
  mul(XB[xi], s, Y);
  /* y^q scalar */
  memcpy(T1, Y, nn);
  for (int k = 1; k < Q_; k++) { mul(T1, Y, T2); memcpy(T1, T2, nn); }
  if (!isscalar(T1)) return 0;
  /* (y^-d x)^2 = (y^(q-d) x)^2 scalar */
  memcpy(T1, Y, nn);
  for (int k = 1; k < Q_ - D_; k++) { mul(T1, Y, T2); memcpy(T1, T2, nn); }
  u8 *YQD = newm(); memcpy(YQD, T1, nn);         /* y^(q-d) = y^-d up to scalar */
  mul(YQD, X7[xi], T2); mul(T2, T2, T3);
  if (!isscalar(T3)) { free(YQD); return 0; }
  /* original relators: x^a y x^-b y  (x^-b = x^a up to scalar), x y^c x y^-d (c = q - d; y^-d = y^(q-d)) */
  mul(XA[xi], Y, T1); mul(T1, XA[xi], T2); mul(T2, Y, T1); int r1 = isscalar(T1);
  mul(X7[xi], YQD, T1); mul(T1, X7[xi], T2); mul(T2, YQD, T1); int r2 = isscalar(T1);
  /* y != scalar (non-trivial image; x is a non-scalar of order 7 by input) */
  int ynontriv = !isscalar(Y);
  free(YQD);
  nhit_total++;
  if (nhit_total <= 5) {
    printf("HIT x-rep %d: original relators scalar/identity %d %d, y non-scalar %d\n", xi, r1, r2, ynontriv);
    printm("HITX", X7[xi]); printm("HITY", Y); printm("HITS", s);
    fflush(stdout);
  }
  return 1;
}

int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage: mscan FILE b q d MODE N [seed]\n"); return 1; }
  fin = fopen(argv[1], "r"); if (!fin) { perror("open"); return 1; }
  B_ = atoi(argv[2]); Q_ = atoi(argv[3]); D_ = atoi(argv[4]);
  const char *mode = argv[5]; double Nsteps = atof(argv[6]);
  if (argc > 7) rs = strtoull(argv[7], 0, 10) * 2654435761ULL + 12345;
  P = (int)rdl(); n = (int)rdl(); proj = (int)rdl(); ng = (int)rdl(); nn = n * n;
  if (n > 512 || (long)n * (P - 1) * (P - 1) >= 65536) { fprintf(stderr, "n or p too large for 16-bit accumulation\n"); return 1; }
  for (int a = 1; a < P; a++) for (int b = 1; b < P; b++) if ((a * b) % P == 1) inv_p[a] = b;
  G = malloc(sizeof(u8 *) * ng); GI = malloc(sizeof(u8 *) * ng);
  for (int i = 0; i < ng; i++) { G[i] = newm(); readm(G[i]); GI[i] = newm(); if (!minv(G[i], GI[i])) { fprintf(stderr, "singular generator\n"); return 1; } }
  k7 = (int)rdl(); X7 = malloc(sizeof(u8 *) * k7);
  for (int i = 0; i < k7; i++) { X7[i] = newm(); readm(X7[i]); }
  k2 = (int)rdl(); S2 = malloc(sizeof(u8 *) * k2); csize = malloc(sizeof(double) * k2);
  for (int i = 0; i < k2; i++) { double cs; if (fscanf(fin, "%lf", &cs) != 1) return 1; csize[i] = cs; S2[i] = newm(); readm(S2[i]); }
  /* optional: allowed traces of elements of order q (exact mode only), used as a prefilter in mode fast */
  ntr = 0; { long v; if (fscanf(fin, "%ld", &v) == 1) { ntr = (int)v; for (int i = 0; i < ntr; i++) trok[(int)(((rdl() % P) + P) % P)] = 1; } }
  fclose(fin);
  T1 = newm(); T2 = newm(); T3 = newm(); Y = newm(); V = malloc(n); W1 = malloc(n); W2 = malloc(n);
  for (int j = 0; j < n; j++) V[j] = (u8)(rnd() % P);
  V[0] = 1;
  XB = malloc(sizeof(u8 *) * k7); XA = malloc(sizeof(u8 *) * k7);
  for (int i = 0; i < k7; i++) {
    /* sanity: x^7 scalar, x non-scalar */
    memcpy(T1, X7[i], nn); for (int k = 1; k < 7; k++) { mul(T1, X7[i], T2); memcpy(T1, T2, nn); }
    if (!isscalar(T1) || isscalar(X7[i])) { fprintf(stderr, "x rep %d: x^7 not scalar or x scalar\n", i); return 1; }
    XB[i] = newm(); memcpy(XB[i], X7[i], nn); for (int k = 1; k < B_; k++) { mul(XB[i], X7[i], T2); memcpy(XB[i], T2, nn); }
    XA[i] = newm(); memcpy(XA[i], X7[i], nn); for (int k = 1; k < 7 - B_; k++) { mul(XA[i], X7[i], T2); memcpy(XA[i], T2, nn); }
  }
  for (int c = 0; c < k2; c++) { mul(S2[c], S2[c], T1); if (!isscalar(T1) || isscalar(S2[c])) { fprintf(stderr, "s rep %d is not an involution\n", c); return 1; } }
  printf("mscan p=%d n=%d proj=%d gens=%d x-classes=%d s-classes=%d  H: b=%d q=%d d=%d  mode=%s N=%.0f\n", P, n, proj, ng, k7, k2, B_, Q_, D_, mode, Nsteps);
  fflush(stdout);
  u8 *s = newm(), *t = newm(), *g = newm(), *gi = newm();
  if (!strcmp(mode, "walk") || !strcmp(mode, "gl")) {
    int isgl = !strcmp(mode, "gl");
    enum { NPOOL = 32 };
    u8 *pool[NPOOL], *pooli[NPOOL];
    for (int i = 0; i < NPOOL; i++) {
      pool[i] = newm(); pooli[i] = newm();
      memcpy(pool[i], G[rnd() % ng], nn);
      for (int k = 0; k < 30; k++) { mul(pool[i], G[rnd() % ng], t); memcpy(pool[i], t, nn); }
      minv(pool[i], pooli[i]);
    }
    for (int c = 0; c < k2; c++) {
      long long hits[64] = {0};
      memcpy(s, S2[c], nn);
      long long N = (long long)Nsteps;
      for (long long it = 0; it < N; it++) {
        if (isgl) {
          for (;;) { for (int i = 0; i < nn; i++) g[i] = (u8)(rnd() % P); if (minv(g, gi)) break; }
          mul(gi, S2[c], t); mul(t, g, s);
        } else {
          int r = (int)(rnd() % NPOOL);
          mul(pooli[r], s, t); mul(t, pool[r], s);
          if ((it & 1023) == 1023) {      /* product replacement on the pool */
            int a = (int)(rnd() % NPOOL), b = (int)(rnd() % NPOOL); if (a == b) b = (b + 1) % NPOOL;
            mul(pool[a], pool[b], t); memcpy(pool[a], t, nn); minv(pool[a], pooli[a]);
          }
        }
        for (int xi = 0; xi < k7; xi++) if (test(s, xi)) hits[xi]++;
      }
      for (int xi = 0; xi < k7; xi++)
        printf("RESULT mode=%s x-class %d s-class %d (class size %.6g): samples %lld, hits %lld\n", mode, xi, c, csize[c], N, hits[xi]);
      fflush(stdout);
    }
  } else if (!strcmp(mode, "bfs")) {
    int NG2 = ng;
    for (int c = 0; c < k2; c++) {
      long long N = (long long)csize[c];
      long long hits[64] = {0};
      uint32_t *par = malloc(sizeof(uint32_t) * (N + 1)); u8 *gen = malloc(N + 1);
      uint64_t sz = 1; while (sz < (uint64_t)(2.5 * N) + 16) sz <<= 1;
      uint64_t *tab = calloc(sz, sizeof(uint64_t)); uint64_t tmask = sz - 1;
      if (!par || !gen || !tab) { fprintf(stderr, "oom class %d\n", c); return 1; }
#define INSERT(h, res) do { uint64_t _i = ((h) * 0x9E3779B97F4A7C15ULL) & tmask; res = 1; \
        while (tab[_i]) { if (tab[_i] == (h)) { res = 0; break; } _i = (_i + 1) & tmask; } if (res) tab[_i] = (h); } while (0)
      long long cnt = 1, head = 0; int res;
      par[0] = 0; gen[0] = 255; { uint64_t h0 = hsh(S2[c]); INSERT(h0, res); }
      enum { MAXD = 4096 };
      int *path = malloc(sizeof(int) * MAXD); long long *cid = malloc(sizeof(long long) * (MAXD + 1));
      u8 **cperm = calloc(MAXD + 1, sizeof(u8 *));
      cperm[0] = newm(); memcpy(cperm[0], S2[c], nn); cid[0] = 0; int cdep = 0;
      while (head < cnt) {
        int L = 0; long long e = head;
        while (e != 0) { path[L++] = (int)e; e = par[e]; if (L >= MAXD) { fprintf(stderr, "deep\n"); return 1; } }
        int j = 1; while (j <= cdep && j <= L && cid[j] == path[L - j]) j++;
        for (int i = j; i <= L; i++) {
          long long id = path[L - i]; if (!cperm[i]) cperm[i] = newm();
          mul(GI[gen[id]], cperm[i - 1], t); mul(t, G[gen[id]], cperm[i]); cid[i] = id;
        }
        cdep = L;
        const u8 *cur = cperm[L];
        for (int xi = 0; xi < k7; xi++) if (test(cur, xi)) hits[xi]++;
        for (int gg = 0; gg < NG2; gg++) {
          mul(GI[gg], cur, t); mul(t, G[gg], s);
          uint64_t h = hsh(s); INSERT(h, res);
          if (res) { if (cnt >= N) { fprintf(stderr, "class %d: more elements than the class size %lld\n", c, N); return 1; } par[cnt] = (uint32_t)head; gen[cnt] = (u8)gg; cnt++; }
        }
        head++;
        if ((head & ((1 << 20) - 1)) == 0) { fprintf(stderr, "class %d: %lld / %lld\n", c, head, N); }
      }
      for (int xi = 0; xi < k7; xi++)
        printf("RESULT mode=bfs x-class %d s-class %d: class size %lld, enumerated %lld (%s), solutions %lld\n", xi, c, N, cnt, cnt == N ? "complete" : "INCOMPLETE", hits[xi]);
      fflush(stdout);
      for (int i = 0; i <= MAXD; i++) if (cperm[i]) free(cperm[i]);
      free(par); free(gen); free(tab); free(path); free(cid); free(cperm);
    }
  } else if (!strcmp(mode, "fast")) {
    /* randomized, batched: s1 walks on the involution class (s1 <- r^-1 s1 r, r from a pool), and each batch tests
     * the K conjugates s = h_k^-1 s1 h_k for a fixed random set {h_k}.  Since x^b s = h_k^-1 (Z_k s1) h_k with
     * Z_k = h_k x^b h_k^-1 (precomputed), the prefilter is tr(Z_k s1) in the set of traces of elements of order q
     * (n^2 operations), then v (Z_k s1)^q ~ v, and only then s is formed and passed to the full exact test. */
    if (proj || ntr == 0) { fprintf(stderr, "mode fast needs exact mode and a trace list\n"); return 1; }
    enum { NPOOL = 32, K = 256 };
    u8 *pool[NPOOL], *pooli[NPOOL], *h[K], *hi[K], **Z = malloc(sizeof(u8 *) * k7 * K), **XC = malloc(sizeof(u8 *) * k7 * K);
    for (int i = 0; i < NPOOL; i++) {
      pool[i] = newm(); pooli[i] = newm(); memcpy(pool[i], G[rnd() % ng], nn);
      for (int k = 0; k < 30; k++) { mul(pool[i], G[rnd() % ng], t); memcpy(pool[i], t, nn); }
      minv(pool[i], pooli[i]);
    }
    for (int k = 0; k < K; k++) {
      h[k] = newm(); hi[k] = newm(); memcpy(h[k], G[rnd() % ng], nn);
      for (int j = 0; j < 40; j++) { mul(h[k], G[rnd() % ng], t); memcpy(h[k], t, nn); }
      minv(h[k], hi[k]);
      for (int xi = 0; xi < k7; xi++) { Z[xi * K + k] = newm(); mul(h[k], XB[xi], t); mul(t, hi[k], Z[xi * K + k]);
        XC[xi * K + k] = newm(); mul(h[k], X7[xi], t); mul(t, hi[k], XC[xi * K + k]); }
    }
    u8 *s1t = newm(), *zs = newm();
    for (int c = 0; c < k2; c++) {
      long long hits[64] = {0}, pass1 = 0, pass2 = 0, pass3 = 0;
      memcpy(s, S2[c], nn);
      long long N = (long long)Nsteps, nb = (N + K - 1) / K;
      for (long long b = 0; b < nb; b++) {
        int r = (int)(rnd() % NPOOL);
        mul(pooli[r], s, t); mul(t, pool[r], s);
        if ((b & 63) == 63) {
          int a = (int)(rnd() % NPOOL), bb = (int)(rnd() % NPOOL); if (a == bb) bb = (bb + 1) % NPOOL;
          mul(pool[a], pool[bb], t); memcpy(pool[a], t, nn); minv(pool[a], pooli[a]);
        }
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) s1t[(size_t)i * n + j] = s[(size_t)j * n + i];
        for (int xi = 0; xi < k7; xi++) for (int k = 0; k < K; k++) {
          const u8 *z = Z[xi * K + k];
          uint32_t acc = 0;
          for (int i = 0; i < nn; i++) acc += (uint32_t)z[i] * s1t[i];
          if (!trok[acc % P]) continue;
          pass1++;
          memcpy(W1, V, n);
          for (int e = 0; e < Q_; e++) { vmul(W1, z, W2); vmul(W2, s, W1); }
          if (!vprop(W1, V)) continue;
          pass2++;
          /* second relation on a vector: v ((Z s1)^(q-d) X')^2 ~ v, X' = h x h^-1 */
          memcpy(W1, V, n);
          for (int rep = 0; rep < 2; rep++) {
            for (int e = 0; e < Q_ - D_; e++) { vmul(W1, z, W2); vmul(W2, s, W1); }
            vmul(W1, XC[xi * K + k], W2); memcpy(W1, W2, n);
          }
          if (!vprop(W1, V)) continue;
          pass3++;
          mul(hi[k], s, t); mul(t, h[k], zs);        /* the actual involution h^-1 s1 h */
          if (test(zs, xi)) hits[xi]++;
        }
      }
      for (int xi = 0; xi < k7; xi++)
        printf("RESULT mode=fast x-class %d s-class %d (class size %.6g): samples %lld, hits %lld\n", xi, c, csize[c], nb * K, hits[xi]);
      printf("  prefilter passes: trace %lld, vector (y^q) %lld, vector (second relation) %lld (s-class %d)\n", pass1, pass2, pass3, c);
      fflush(stdout);
    }
  } else { fprintf(stderr, "unknown mode\n"); return 1; }
  printf("DONE total verified hits %lld\n", nhit_total);
  return 0;
}
