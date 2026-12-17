/* Round 57 twfam: one fixed escalation for members of W_t, run on a base member and its insertion members.
 *
 * Families, in this order: SL(2,p) / PSL(2,p) for the primes 3 <= p <= PMAX (one (A, B) per trace triple, exactly the
 * pairs of experiments/round55_twfam_sepfast.py, kinds S and P as there), then the finite permutation groups listed in
 * GROUPLIST (files written by experiments/round57_twfam_groups.g: every pair (a, b) with [a, b] != 1 up to simultaneous
 * conjugation; the class of any element is identified exactly from its base images).  A pair (u, v) is separated by a
 * homomorphism rho: G_w -> H when rho(u) is not conjugate in H to rho(v) or rho(v)^-1.
 *
 * Members: w' = cred(w . n) for the insertions n of INSFILE (lines "INS i n", the format of round56_twfam_scale.py), or the
 * base alone (INSFILE = "-").  Since w'(a, b) is conjugate to w(a, b) n(a, b), the base is evaluated once per target pair
 * and each member costs only its insertion.
 *
 * usage: round57_twfam_escal BASEFILE INSFILE GROUPDIR GROUPLIST PMAX OUTPREFIX u1:v1 [u2:v2 ...] [--permall] [--from I]
 *        [--to J]
 *   BASEFILE: the last token of the first non-comment line is the base word; GROUPLIST: comma-separated names ("-": none)
 *   --permall: run the permutation groups on every member (default: only on members with a pair not separated in SL(2))
 * output: OUTPREFIX.tab   MEM i |w'| SL2 <first p and kind per pair> | NAME nhom bits ... (bits: 1 = pair separated)
 *         OUTPREFIX.wit   WIT i k SL p K a00,a01,a10,a11 b00,... (first SL(2) witness of pair k)
 *                         WIT i k PG NAME d a-images b-images     (first witness of pair k in group NAME)
 * build: gcc -O3 -march=native -o round57_twfam_escal experiments/round57_twfam_escal.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define MAXP 8
#define CH 2048

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

static int lcode(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; }

/* free reduction of a code word, in place; returns new length */
static int reduce(uint8_t *w, int n) {
  int k = 0;
  for (int i = 0; i < n; i++) {
    if (k && w[k - 1] == (w[i] ^ 1)) k--; else w[k++] = w[i];
  }
  return k;
}
static int creduce(uint8_t *w, int n, int *off) {
  n = reduce(w, n);
  int a = 0, b = n;
  while (b - a > 1 && w[a] == (w[b - 1] ^ 1)) { a++; b--; }
  *off = a;
  return b - a;
}
static uint8_t *encode(const char *s, int *n) {
  int L = strlen(s);
  uint8_t *w = malloc(L + 1);
  int k = 0;
  for (int i = 0; i < L; i++) { int c = lcode(s[i]); if (c >= 0) w[k++] = c; }
  *n = reduce(w, k);
  return w;
}

/* ---------------- SL(2, p) ---------------- */
typedef struct {
  int p, n;
  int32_t *G[4][4];   /* generator matrices x, X, y, Y: G[c][e][pair] */
  int32_t *W[4];      /* base word value */
  int32_t *tr[2 * MAXP]; /* traces of the pair words */
} SL2;

static uint32_t MAG;
static inline int32_t modp(int32_t x, int32_t p) {
  int32_t q = (int32_t)(((uint32_t)x * MAG) >> 16);
  int32_t r = x - q * p;
  r += (r >> 31) & p;
  return r;
}

static void mul_chunk(int p, int m, int32_t *c0, int32_t *c1, int32_t *c2, int32_t *c3,
                      const int32_t *g0, const int32_t *g1, const int32_t *g2, const int32_t *g3) {
  for (int i = 0; i < m; i++) {
    int32_t a = c0[i], b = c1[i], c = c2[i], d = c3[i];
    int32_t e0 = a * g0[i] + b * g2[i], e1 = a * g1[i] + b * g3[i];
    int32_t e2 = c * g0[i] + d * g2[i], e3 = c * g1[i] + d * g3[i];
    c0[i] = modp(e0, p); c1[i] = modp(e1, p); c2[i] = modp(e2, p); c3[i] = modp(e3, p);
  }
}

/* cur[pairs lo..lo+m) := cur * word(A, B) */
static void eval_sl2(SL2 *S, int lo, int m, int32_t *cur[4], const uint8_t *w, int L) {
  for (int k = 0; k < L; k++) {
    int c = w[k];
    mul_chunk(S->p, m, cur[0], cur[1], cur[2], cur[3], S->G[c][0] + lo, S->G[c][1] + lo, S->G[c][2] + lo, S->G[c][3] + lo);
  }
}

static void make_sl2(SL2 *S, int p) {
  S->p = p;
  int *sq = malloc(p * sizeof(int));
  for (int i = 0; i < p; i++) sq[i] = -1;
  for (int z = 0; z < p; z++) if (sq[z * z % p] < 0) sq[z * z % p] = z;
  int inv2 = (p + 1) / 2;
  int cap = p * p * p;
  for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) S->G[c][e] = malloc(cap * sizeof(int32_t));
  int n = 0;
  for (int s = 0; s < p; s++)
    for (int tb = 0; tb < p; tb++)
      for (int z = 0; z < p; z++)
        for (int u = 0; u < p; u++) {
          int c1 = ((z - s * u) % p + p) % p;
          int c0 = ((1 - ((tb - u + p) % p) * u) % p + p) % p;
          int disc = ((c1 * c1 - 4 * c0) % p + p) % p;
          if (sq[disc] >= 0) {
            int r = ((p - c1 + sq[disc]) % p) * inv2 % p;
            int q = (r + c1) % p;
            int A[4] = {0, p - 1, 1, s}, B[4] = {(tb - u + p) % p, q, r, u};
            int Ai[4] = {A[3], (p - A[1]) % p, (p - A[2]) % p, A[0]}, Bi[4] = {B[3], (p - B[1]) % p, (p - B[2]) % p, B[0]};
            for (int e = 0; e < 4; e++) {
              S->G[0][e][n] = A[e]; S->G[1][e][n] = Ai[e]; S->G[2][e][n] = B[e]; S->G[3][e][n] = Bi[e];
            }
            n++;
            break;
          }
        }
  S->n = n;
  free(sq);
}

static void free_sl2(SL2 *S, int nw) {
  for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) free(S->G[c][e]);
  for (int e = 0; e < 4; e++) free(S->W[e]);
  for (int k = 0; k < nw; k++) free(S->tr[k]);
}

static void sl2_eval_all(SL2 *S, const uint8_t *w, int L, int32_t *out[4]) {
  int32_t *cur[4];
  for (int e = 0; e < 4; e++) cur[e] = malloc(CH * sizeof(int32_t));
  for (int lo = 0; lo < S->n; lo += CH) {
    int m = S->n - lo < CH ? S->n - lo : CH;
    for (int i = 0; i < m; i++) { cur[0][i] = 1; cur[1][i] = 0; cur[2][i] = 0; cur[3][i] = 1; }
    eval_sl2(S, lo, m, cur, w, L);
    for (int e = 0; e < 4; e++) memcpy(out[e] + lo, cur[e], m * sizeof(int32_t));
  }
  for (int e = 0; e < 4; e++) free(cur[e]);
}

/* ---------------- permutation groups ---------------- */
typedef struct {
  char name[64];
  int d, nb, ncls, nel, np;
  int base[16];
  int *invcls, *ord;
  uint64_t *hkey; int16_t *hcls; uint64_t hmask;
  uint8_t *tab;      /* np * 4 * d */
  uint8_t *wimg;     /* np * nb : base images under the base word */
  int16_t *ucls;     /* np * nwords */
} PG;

static inline uint64_t hmix(uint64_t k) { k ^= k >> 33; k *= 0xff51afd7ed558ccdULL; k ^= k >> 33; return k; }
static void hput(PG *g, uint64_t key, int c) {
  uint64_t h = hmix(key) & g->hmask;
  while (g->hcls[h] >= 0) h = (h + 1) & g->hmask;
  g->hkey[h] = key; g->hcls[h] = c;
}
static int hget(PG *g, uint64_t key) {
  uint64_t h = hmix(key) & g->hmask;
  while (g->hcls[h] >= 0) { if (g->hkey[h] == key) return g->hcls[h]; h = (h + 1) & g->hmask; }
  return -1;
}

static int load_pg(PG *g, const char *path) {
  FILE *f = fopen(path, "r");
  if (!f) { fprintf(stderr, "cannot open %s\n", path); return 0; }
  if (fscanf(f, "%63s %d %d %d %d %d", g->name, &g->d, &g->nb, &g->ncls, &g->nel, &g->np) != 6) return 0;
  if (g->nb > 16) { fprintf(stderr, "base too long\n"); return 0; }
  for (int j = 0; j < g->nb; j++) if (fscanf(f, "%d", &g->base[j]) != 1) return 0;
  g->invcls = malloc(g->ncls * sizeof(int)); g->ord = malloc(g->ncls * sizeof(int));
  for (int c = 0; c < g->ncls; c++) if (fscanf(f, "%d", &g->invcls[c]) != 1) return 0;
  for (int c = 0; c < g->ncls; c++) if (fscanf(f, "%d", &g->ord[c]) != 1) return 0;
  uint64_t hs = 1;
  while (hs < 2 * (uint64_t)g->nel) hs <<= 1;
  g->hmask = hs - 1;
  g->hkey = malloc(hs * sizeof(uint64_t)); g->hcls = malloc(hs * sizeof(int16_t));
  for (uint64_t i = 0; i < hs; i++) g->hcls[i] = -1;
  for (int e = 0; e < g->nel; e++) {
    uint64_t key = 0;
    for (int j = 0; j < g->nb; j++) { int v; if (fscanf(f, "%d", &v) != 1) return 0; key = key * g->d + v; }
    int c; if (fscanf(f, "%d", &c) != 1) return 0;
    hput(g, key, c);
  }
  int d = g->d;
  g->tab = malloc((size_t)g->np * 4 * d);
  for (int i = 0; i < g->np; i++) {
    uint8_t *t = g->tab + (size_t)i * 4 * d;
    for (int k = 0; k < d; k++) { int v; if (fscanf(f, "%d", &v) != 1) return 0; t[k] = v; }
    for (int k = 0; k < d; k++) { int v; if (fscanf(f, "%d", &v) != 1) return 0; t[2 * d + k] = v; }
    for (int k = 0; k < d; k++) { t[d + t[k]] = k; t[3 * d + t[2 * d + k]] = k; }
  }
  fclose(f);
  return 1;
}

static uint64_t pg_key(PG *g, int i, const uint8_t *w, int L) {
  const uint8_t *t = g->tab + (size_t)i * 4 * g->d;
  uint64_t key = 0;
  for (int j = 0; j < g->nb; j++) {
    int pt = g->base[j];
    for (int k = 0; k < L; k++) pt = t[w[k] * g->d + pt];
    key = key * g->d + pt;
  }
  return key;
}

static void pg_base(PG *g, const uint8_t *w, int L) {
  int d = g->d, nb = g->nb;
  g->wimg = malloc((size_t)g->np * nb);
  for (int i = 0; i < g->np; i++) {
    const uint8_t *t = g->tab + (size_t)i * 4 * d;
    uint8_t pts[16];
    for (int j = 0; j < nb; j++) pts[j] = g->base[j];
    for (int k = 0; k < L; k++) {
      const uint8_t *tc = t + w[k] * d;
      for (int j = 0; j < nb; j++) pts[j] = tc[pts[j]];
    }
    memcpy(g->wimg + (size_t)i * nb, pts, nb);
  }
}

/* does w(a,b) n(a,b) = 1 hold at pair i ? */
static inline int pg_hom(PG *g, int i, const uint8_t *n, int Ln) {
  const uint8_t *t = g->tab + (size_t)i * 4 * g->d;
  const uint8_t *wi = g->wimg + (size_t)i * g->nb;
  int d = g->d;
  for (int j = 0; j < g->nb; j++) {
    int pt = wi[j];
    for (int k = 0; k < Ln; k++) pt = t[n[k] * d + pt];
    if (pt != g->base[j]) return 0;
  }
  return 1;
}

/* ---------------- main ---------------- */
int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage: see source\n"); return 1; }
  const char *basefile = argv[1], *insfile = argv[2], *gdir = argv[3], *glist = argv[4];
  int pmax = atoi(argv[5]);
  const char *outp = argv[6];
  int permall = 0, from = 0, to = 1 << 30;
  char *pu[MAXP], *pv[MAXP];
  int npairs = 0;
  for (int a = 7; a < argc; a++) {
    if (!strcmp(argv[a], "--permall")) permall = 1;
    else if (!strcmp(argv[a], "--from")) from = atoi(argv[++a]);
    else if (!strcmp(argv[a], "--to")) to = atoi(argv[++a]);
    else {
      char *s = strdup(argv[a]); char *c = strchr(s, ':');
      if (!c) { fprintf(stderr, "bad pair %s\n", s); return 1; }
      *c = 0; pu[npairs] = s; pv[npairs] = c + 1; npairs++;
    }
  }
  /* distinct pair words */
  char *wd[2 * MAXP]; int nw = 0; int pui[MAXP], pvi[MAXP];
  for (int k = 0; k < npairs; k++) {
    char *uv[2] = {pu[k], pv[k]}; int *ix[2] = {&pui[k], &pvi[k]};
    for (int h = 0; h < 2; h++) {
      int f = -1;
      for (int q = 0; q < nw; q++) if (!strcmp(wd[q], uv[h])) f = q;
      if (f < 0) { wd[nw] = uv[h]; f = nw++; }
      *ix[h] = f;
    }
  }
  uint8_t *wc[2 * MAXP]; int wl[2 * MAXP];
  for (int q = 0; q < nw; q++) wc[q] = encode(wd[q], &wl[q]);
  /* base word */
  FILE *f = fopen(basefile, "r");
  if (!f) { fprintf(stderr, "no base\n"); return 1; }
  static char line[1 << 24];
  char *bw = NULL;
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '#' || line[0] == '\n') continue;
    char *tok = strtok(line, " \t\r\n"), *last = NULL;
    while (tok) { last = tok; tok = strtok(NULL, " \t\r\n"); }
    if (last) { bw = strdup(last); break; }
  }
  fclose(f);
  int L, off;
  uint8_t *w = encode(bw, &L);
  L = creduce(w, L, &off); w += off;
  /* insertions */
  int nm = 0, capm = 1024;
  uint8_t **ins = malloc(capm * sizeof(uint8_t *)); int *insl = malloc(capm * sizeof(int)); int *insid = malloc(capm * sizeof(int));
  if (strcmp(insfile, "-")) {
    f = fopen(insfile, "r");
    if (!f) { fprintf(stderr, "no ins\n"); return 1; }
    while (fgets(line, sizeof line, f)) {
      int id; char *s = malloc(strlen(line) + 1);
      int r = sscanf(line, "INS %d %s", &id, s);
      if (r < 1) { free(s); continue; }
      if (r == 1) s[0] = 0;
      if (id < from || id >= to) { free(s); continue; }
      if (nm == capm) { capm *= 2; ins = realloc(ins, capm * sizeof(uint8_t *)); insl = realloc(insl, capm * sizeof(int)); insid = realloc(insid, capm * sizeof(int)); }
      ins[nm] = encode(s, &insl[nm]); insid[nm] = id; nm++;
      free(s);
    }
    fclose(f);
  } else { ins[0] = encode("", &insl[0]); insid[0] = 0; nm = 1; }
  /* member lengths */
  int *mlen = malloc(nm * sizeof(int));
  for (int i = 0; i < nm; i++) {
    uint8_t *t = malloc(L + insl[i] + 1);
    memcpy(t, w, L); memcpy(t + L, ins[i], insl[i]);
    int o; mlen[i] = creduce(t, L + insl[i], &o); free(t);
  }
  char fn[4096];
  snprintf(fn, sizeof fn, "%s.wit", outp); FILE *fw = fopen(fn, "w");
  snprintf(fn, sizeof fn, "%s.log", outp); FILE *fl = fopen(fn, "w");
  fprintf(fl, "# base %s |w| = %d, %d members, pairs:", basefile, L, nm);
  for (int k = 0; k < npairs; k++) fprintf(fl, " %s/%s", pu[k], pv[k]);
  fprintf(fl, "\n"); fflush(fl);
  /* ---- SL(2, p) ---- */
  int *firstp = malloc((size_t)nm * npairs * sizeof(int)); char *firstk = malloc((size_t)nm * npairs);
  for (int i = 0; i < nm * npairs; i++) { firstp[i] = 0; firstk[i] = '-'; }
  int *active = malloc(nm * sizeof(int)); int na = nm;
  for (int i = 0; i < nm; i++) active[i] = i;
  for (int p = 3; p <= pmax && na > 0; p++) {
    int isp = 1;
    for (int q = 2; q * q <= p; q++) if (p % q == 0) isp = 0;
    if (!isp) continue;
    if (p > 127) { fprintf(stderr, "p <= 127 only\n"); break; }
    double t0 = now();
    MAG = 65536 / p + 1;
    SL2 S; make_sl2(&S, p);
    for (int e = 0; e < 4; e++) S.W[e] = malloc(S.n * sizeof(int32_t));
    sl2_eval_all(&S, w, L, S.W);
    int32_t *tmp[4];
    for (int e = 0; e < 4; e++) tmp[e] = malloc(S.n * sizeof(int32_t));
    for (int q = 0; q < nw; q++) {
      sl2_eval_all(&S, wc[q], wl[q], tmp);
      S.tr[q] = malloc(S.n * sizeof(int32_t));
      for (int i = 0; i < S.n; i++) S.tr[q][i] = (tmp[0][i] + tmp[3][i]) % p;
    }
    double tb = now() - t0;
    int32_t *cur[4];
    for (int e = 0; e < 4; e++) cur[e] = malloc(CH * sizeof(int32_t));
    int nst = 0;
    for (int ai = 0; ai < na; ai++) {
      int i = active[ai];
      int done = 1;
      for (int lo = 0; lo < S.n; lo += CH) {
        int m = S.n - lo < CH ? S.n - lo : CH;
        for (int e = 0; e < 4; e++) memcpy(cur[e], S.W[e] + lo, m * sizeof(int32_t));
        eval_sl2(&S, lo, m, cur, ins[i], insl[i]);
        for (int j = 0; j < m; j++) {
          int isI = cur[0][j] == 1 && cur[1][j] == 0 && cur[2][j] == 0 && cur[3][j] == 1;
          int ismI = cur[0][j] == p - 1 && cur[1][j] == 0 && cur[2][j] == 0 && cur[3][j] == p - 1;
          if (!isI && !ismI) continue;
          int g = lo + j;
          for (int k = 0; k < npairs; k++) {
            if (firstp[i * npairs + k]) continue;
            int tu = S.tr[pui[k]][g], tv = S.tr[pvi[k]][g];
            int sS = isI && tu != tv, sP = tu != tv && tu != (p - tv) % p;
            if (sS || sP) {
              firstp[i * npairs + k] = p; firstk[i * npairs + k] = sS ? 'S' : 'P';
              fprintf(fw, "WIT %d %d SL %d %c %d,%d,%d,%d %d,%d,%d,%d\n", insid[i], k, p, sS ? 'S' : 'P',
                      S.G[0][0][g], S.G[0][1][g], S.G[0][2][g], S.G[0][3][g], S.G[2][0][g], S.G[2][1][g], S.G[2][2][g], S.G[2][3][g]);
            }
          }
        }
      }
      for (int k = 0; k < npairs; k++) if (!firstp[i * npairs + k]) done = 0;
      if (!done) active[nst++] = i;
    }
    fprintf(fl, "# SL(2,%d): %d pairs, base %.1fs, %d members tested, %d remain (%.1fs)\n", p, S.n, tb, na, nst, now() - t0);
    fflush(fl);
    na = nst;
    for (int e = 0; e < 4; e++) { free(cur[e]); free(tmp[e]); }
    free_sl2(&S, nw);
  }
  /* ---- permutation groups ---- */
  int ng = 0; PG *G = NULL;
  if (strcmp(glist, "-")) {
    char *gl = strdup(glist); int cnt = 1;
    for (char *c = gl; *c; c++) if (*c == ',') cnt++;
    G = calloc(cnt, sizeof(PG));
    for (char *tok = strtok(gl, ","); tok; tok = strtok(NULL, ",")) {
      snprintf(fn, sizeof fn, "%s/%s.grp", gdir, tok);
      if (!load_pg(&G[ng], fn)) { fprintf(stderr, "bad group %s\n", fn); return 1; }
      ng++;
    }
  }
  int *gsel = malloc(nm * sizeof(int));
  for (int i = 0; i < nm; i++) {
    int open = 0;
    for (int k = 0; k < npairs; k++) if (!firstp[i * npairs + k]) open = 1;
    gsel[i] = permall || open;
  }
  int *nhom = calloc((size_t)nm * (ng ? ng : 1), sizeof(int));
  unsigned *sepb = calloc((size_t)nm * (ng ? ng : 1), sizeof(unsigned));
  for (int gi = 0; gi < ng; gi++) {
    PG *g = &G[gi];
    double t0 = now();
    pg_base(g, w, L);
    g->ucls = malloc((size_t)g->np * nw * sizeof(int16_t));
    for (int i = 0; i < g->np; i++)
      for (int q = 0; q < nw; q++) {
        int c = hget(g, pg_key(g, i, wc[q], wl[q]));
        if (c < 0) { fprintf(stderr, "element not found in %s\n", g->name); return 1; }
        g->ucls[(size_t)i * nw + q] = c;
      }
    double tb = now() - t0;
    int tested = 0;
    for (int i = 0; i < nm; i++) {
      if (!gsel[i]) continue;
      tested++;
      for (int pi = 0; pi < g->np; pi++) {
        if (!pg_hom(g, pi, ins[i], insl[i])) continue;
        nhom[(size_t)i * ng + gi]++;
        for (int k = 0; k < npairs; k++) {
          int cu = g->ucls[(size_t)pi * nw + pui[k]], cv = g->ucls[(size_t)pi * nw + pvi[k]];
          if (cu != cv && cu != g->invcls[cv]) {
            if (!(sepb[(size_t)i * ng + gi] >> k & 1)) {
              sepb[(size_t)i * ng + gi] |= 1u << k;
              fprintf(fw, "WIT %d %d PG %s %d ", insid[i], k, g->name, g->d);
              const uint8_t *t = g->tab + (size_t)pi * 4 * g->d;
              for (int z = 0; z < g->d; z++) fprintf(fw, z ? ",%d" : "%d", t[z]);
              fprintf(fw, " ");
              for (int z = 0; z < g->d; z++) fprintf(fw, z ? ",%d" : "%d", t[2 * g->d + z]);
              fprintf(fw, "\n");
            }
          }
        }
      }
    }
    fprintf(fl, "# %s: %d pairs, base %.1fs, %d members tested (%.1fs)\n", g->name, g->np, tb, tested, now() - t0);
    fflush(fl);
    free(g->wimg); free(g->ucls); free(g->tab); free(g->hkey); free(g->hcls);
  }
  /* ---- table ---- */
  snprintf(fn, sizeof fn, "%s.tab", outp); FILE *ft = fopen(fn, "w");
  int surv = 0;
  for (int i = 0; i < nm; i++) {
    fprintf(ft, "MEM %d %d SL2", insid[i], mlen[i]);
    unsigned any = 0;
    for (int k = 0; k < npairs; k++) {
      if (firstp[i * npairs + k]) { fprintf(ft, " %d%c", firstp[i * npairs + k], firstk[i * npairs + k]); any |= 1u << k; }
      else fprintf(ft, " none");
    }
    if (gsel[i]) {
      fprintf(ft, " |");
      for (int gi = 0; gi < ng; gi++) {
        fprintf(ft, " %s %d ", G[gi].name, nhom[(size_t)i * ng + gi]);
        for (int k = 0; k < npairs; k++) fputc(sepb[(size_t)i * ng + gi] >> k & 1 ? '1' : '0', ft);
        any |= sepb[(size_t)i * ng + gi];
      }
    }
    int full = any == (1u << npairs) - 1;
    if (!full) surv++;
    fprintf(ft, " %s\n", full ? "SEP" : "SURVIVOR");
  }
  fclose(ft);
  fprintf(fl, "# done: %d members, %d with a pair separated by no family\n", nm, surv);
  fclose(fl); fclose(fw);
  return 0;
}
