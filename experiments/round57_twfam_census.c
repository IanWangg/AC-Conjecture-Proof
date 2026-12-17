/* Round 57 twfam: census of the irreducible SL(2, F_p)-points of members, with a Hensel (smoothness) test.
 *
 * For every prime PMIN <= p <= PMAX and every (A, B) of the trace-triple list of round55_twfam_sepfast.py (one pair per
 * triple (x, y, z) = (tr A, tr B, tr AB)), a member w' = w n (base word w, insertion n) has a point when w'(A, B) = +-I.
 * The point is irreducible iff kappa = x^2 + y^2 + z^2 - xyz - 4 != 0 and of dihedral type iff x = y = 0 (Lemma M': then the
 * image is binary dihedral and separates nothing).  For every irreducible non-dihedral point the program also computes
 *   rank: the rank over F_p of the differential of (A, B) -> w'(A, B) on the tangent space {(AX, BY) : X, Y in sl2} of
 *         SL(2)^2, read in sl2 (dual numbers F_p[e]/e^2, six directions).  rank = 3 means that the point is a smooth point of
 *         the representation variety of the expected dimension 3, i.e. H^2 = H^1 = 0 (Hensel: it lifts to SL(2, Z_p));
 *   the traces of the pair words, and which pairs it separates (kind S: w' = I and tr u != tr v; kind P: tr u != +-tr v).
 * usage: round57_twfam_census BASEFILE INSFILE|- PMIN PMAX MODE OUTFILE u1:v1 [u2:v2 ...] [--from I] [--to J]
 *        MODE = scan (one line per member and prime: counts) or detail (also one PT line per irreducible point)
 * output lines: CEN i p nred ndih nnd nsmooth sepmask   (nred: reducible points; nnd: irreducible non-dihedral; nsmooth: of
 *               these, rank 3; sepmask: pairs separated by some non-dihedral point, as a bit string)
 *               PT i p sign x y z kappa dih rank tr... sep...
 * build: gcc -O3 -march=native -o round57_twfam_census experiments/round57_twfam_census.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define CH 2048
#define MAXP 8

static int lcode(char c) { return c == 'x' ? 0 : c == 'X' ? 1 : c == 'y' ? 2 : c == 'Y' ? 3 : -1; }
static int reduce(uint8_t *w, int n) {
  int k = 0;
  for (int i = 0; i < n; i++) { if (k && w[k - 1] == (w[i] ^ 1)) k--; else w[k++] = w[i]; }
  return k;
}
static uint8_t *encode(const char *s, int *n) {
  int L = strlen(s); uint8_t *w = malloc(L + 1); int k = 0;
  for (int i = 0; i < L; i++) { int c = lcode(s[i]); if (c >= 0) w[k++] = c; }
  *n = reduce(w, k); return w;
}

static uint32_t MAG;
static inline int32_t modp(int32_t x, int32_t p) {
  int32_t q = (int32_t)(((uint32_t)x * MAG) >> 16); int32_t r = x - q * p; r += (r >> 31) & p; return r;
}
typedef struct { int p, n; int32_t *G[4][4]; } SL2;
static void make_sl2(SL2 *S, int p) {
  S->p = p;
  int *sq = malloc(p * sizeof(int));
  for (int i = 0; i < p; i++) sq[i] = -1;
  for (int z = 0; z < p; z++) if (sq[z * z % p] < 0) sq[z * z % p] = z;
  int inv2 = (p + 1) / 2, cap = p * p * p, n = 0;
  for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) S->G[c][e] = malloc(cap * sizeof(int32_t));
  for (int s = 0; s < p; s++) for (int tb = 0; tb < p; tb++) for (int z = 0; z < p; z++) for (int u = 0; u < p; u++) {
    int c1 = ((z - s * u) % p + p) % p, c0 = ((1 - ((tb - u + p) % p) * u) % p + p) % p;
    int disc = ((c1 * c1 - 4 * c0) % p + p) % p;
    if (sq[disc] >= 0) {
      int r = ((p - c1 + sq[disc]) % p) * inv2 % p, q = (r + c1) % p;
      int A[4] = {0, p - 1, 1, s}, B[4] = {(tb - u + p) % p, q, r, u};
      int Ai[4] = {A[3], (p - A[1]) % p, (p - A[2]) % p, A[0]}, Bi[4] = {B[3], (p - B[1]) % p, (p - B[2]) % p, B[0]};
      for (int e = 0; e < 4; e++) { S->G[0][e][n] = A[e]; S->G[1][e][n] = Ai[e]; S->G[2][e][n] = B[e]; S->G[3][e][n] = Bi[e]; }
      n++; break;
    }
  }
  S->n = n; free(sq);
}
static void eval_chunk(SL2 *S, int lo, int m, int32_t *cur[4], const uint8_t *w, int L) {
  int p = S->p;
  for (int k = 0; k < L; k++) {
    int c = w[k];
    const int32_t *g0 = S->G[c][0] + lo, *g1 = S->G[c][1] + lo, *g2 = S->G[c][2] + lo, *g3 = S->G[c][3] + lo;
    int32_t *c0 = cur[0], *c1 = cur[1], *c2 = cur[2], *c3 = cur[3];
    for (int i = 0; i < m; i++) {
      int32_t a = c0[i], b = c1[i], c_ = c2[i], d = c3[i];
      c0[i] = modp(a * g0[i] + b * g2[i], p); c1[i] = modp(a * g1[i] + b * g3[i], p);
      c2[i] = modp(c_ * g0[i] + d * g2[i], p); c3[i] = modp(c_ * g1[i] + d * g3[i], p);
    }
  }
}
/* scalar helpers (64-bit) */
typedef struct { int64_t a[4]; } M2;
static M2 mmul(M2 x, M2 y, int64_t p) {
  M2 r; r.a[0] = (x.a[0] * y.a[0] + x.a[1] * y.a[2]) % p; r.a[1] = (x.a[0] * y.a[1] + x.a[1] * y.a[3]) % p;
  r.a[2] = (x.a[2] * y.a[0] + x.a[3] * y.a[2]) % p; r.a[3] = (x.a[2] * y.a[1] + x.a[3] * y.a[3]) % p; return r;
}
static M2 madd(M2 x, M2 y, int64_t p) { M2 r; for (int e = 0; e < 4; e++) r.a[e] = (x.a[e] + y.a[e]) % p; return r; }
static M2 mev(const uint8_t *w, int L, M2 g[4], int64_t p) {
  M2 r = {{1, 0, 0, 1}};
  for (int k = 0; k < L; k++) r = mmul(r, g[w[k]], p);
  return r;
}
/* rank of the differential of (A, B) -> w(A, B) at a point, in sl2 coordinates */
static int fox_rank(const uint8_t *w, int L, M2 g[4], int64_t p) {
  M2 basis[3] = {{{0, 1, 0, 0}}, {{0, 0, 1, 0}}, {{1, 0, 0, p - 1}}};
  int64_t rows[6][3];
  for (int dir = 0; dir < 6; dir++) {
    int gen = dir / 3; M2 X = basis[dir % 3];
    /* derivative of each letter: x -> A X, X -> -X A^-1, y -> B Y, Y -> -Y B^-1 */
    M2 dl[4]; for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) dl[c].a[e] = 0;
    if (gen == 0) { dl[0] = mmul(g[0], X, p); M2 t = mmul(X, g[1], p); for (int e = 0; e < 4; e++) dl[1].a[e] = (p - t.a[e]) % p; }
    else { dl[2] = mmul(g[2], X, p); M2 t = mmul(X, g[3], p); for (int e = 0; e < 4; e++) dl[3].a[e] = (p - t.a[e]) % p; }
    M2 M = {{1, 0, 0, 1}}, D = {{0, 0, 0, 0}};
    for (int k = 0; k < L; k++) {
      int c = w[k];
      D = madd(mmul(M, dl[c], p), mmul(D, g[c], p), p);
      M = mmul(M, g[c], p);
    }
    /* M = +-I: W^-1 D = +-D */
    int64_t s = M.a[0] == 1 ? 1 : p - 1;
    rows[dir][0] = D.a[0] * s % p; rows[dir][1] = D.a[1] * s % p; rows[dir][2] = D.a[2] * s % p;
  }
  /* rank of the 6 x 3 matrix */
  int rank = 0;
  for (int col = 0; col < 3 && rank < 3; col++) {
    int piv = -1;
    for (int r = rank; r < 6; r++) if (rows[r][col]) { piv = r; break; }
    if (piv < 0) continue;
    for (int e = 0; e < 3; e++) { int64_t t = rows[piv][e]; rows[piv][e] = rows[rank][e]; rows[rank][e] = t; }
    int64_t iv = 1, b = rows[rank][col], ex = p - 2;
    while (ex) { if (ex & 1) iv = iv * b % p; b = b * b % p; ex >>= 1; }
    for (int r = 0; r < 6; r++) if (r != rank && rows[r][col]) {
      int64_t f = rows[r][col] * iv % p;
      for (int e = 0; e < 3; e++) rows[r][e] = ((rows[r][e] - f * rows[rank][e]) % p + p) % p;
    }
    rank++;
  }
  return rank;
}

int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage: see source\n"); return 1; }
  const char *basefile = argv[1], *insfile = argv[2];
  int pmin = atoi(argv[3]), pmax = atoi(argv[4]);
  int detail = !strcmp(argv[5], "detail");
  const char *outf = argv[6];
  int from = 0, to = 1 << 30;
  char *pu[MAXP], *pv[MAXP]; int npairs = 0;
  for (int a = 7; a < argc; a++) {
    if (!strcmp(argv[a], "--from")) from = atoi(argv[++a]);
    else if (!strcmp(argv[a], "--to")) to = atoi(argv[++a]);
    else { char *s = strdup(argv[a]); char *c = strchr(s, ':'); *c = 0; pu[npairs] = s; pv[npairs] = c + 1; npairs++; }
  }
  static char line[1 << 24];
  FILE *f = fopen(basefile, "r"); char *bw = NULL;
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '#' || line[0] == '\n') continue;
    char *tok = strtok(line, " \t\r\n"), *last = NULL;
    while (tok) { last = tok; tok = strtok(NULL, " \t\r\n"); }
    if (last) { bw = strdup(last); break; }
  }
  fclose(f);
  int L; uint8_t *w = encode(bw, &L);
  int nm = 0, capm = 1024;
  uint8_t **ins = malloc(capm * sizeof(uint8_t *)); int *insl = malloc(capm * sizeof(int)), *insid = malloc(capm * sizeof(int));
  if (strcmp(insfile, "-")) {
    f = fopen(insfile, "r");
    while (fgets(line, sizeof line, f)) {
      int id; char *s = malloc(strlen(line) + 1);
      int r = sscanf(line, "INS %d %s", &id, s);
      if (r < 1) { free(s); continue; }
      if (r == 1) s[0] = 0;
      if (id < from || id >= to) { free(s); continue; }
      if (nm == capm) { capm *= 2; ins = realloc(ins, capm * sizeof(uint8_t *)); insl = realloc(insl, capm * sizeof(int)); insid = realloc(insid, capm * sizeof(int)); }
      ins[nm] = encode(s, &insl[nm]); insid[nm] = id; nm++; free(s);
    }
    fclose(f);
  } else { ins[0] = encode("", &insl[0]); insid[0] = 0; nm = 1; }
  uint8_t *uc[MAXP], *vc[MAXP]; int ul[MAXP], vl[MAXP];
  for (int k = 0; k < npairs; k++) { uc[k] = encode(pu[k], &ul[k]); vc[k] = encode(pv[k], &vl[k]); }
  FILE *fo = fopen(outf, "w");
  for (int p = pmin; p <= pmax; p++) {
    int isp = p > 2; for (int q = 2; q * q <= p; q++) if (p % q == 0) isp = 0;
    if (!isp) continue;
    if (p > 127) { fprintf(stderr, "p <= 127\n"); break; }
    MAG = 65536 / p + 1;
    SL2 S; make_sl2(&S, p);
    int32_t *Wb[4], *cur[4];
    for (int e = 0; e < 4; e++) { Wb[e] = malloc(S.n * sizeof(int32_t)); cur[e] = malloc(CH * sizeof(int32_t)); }
    for (int lo = 0; lo < S.n; lo += CH) {
      int m = S.n - lo < CH ? S.n - lo : CH;
      for (int i = 0; i < m; i++) { cur[0][i] = 1; cur[1][i] = 0; cur[2][i] = 0; cur[3][i] = 1; }
      eval_chunk(&S, lo, m, cur, w, L);
      for (int e = 0; e < 4; e++) memcpy(Wb[e] + lo, cur[e], m * sizeof(int32_t));
    }
    for (int i = 0; i < nm; i++) {
      int nred = 0, ndih = 0, nnd = 0, nsm = 0; unsigned sep = 0;
      uint8_t *full = NULL; int fl = 0;
      for (int lo = 0; lo < S.n; lo += CH) {
        int m = S.n - lo < CH ? S.n - lo : CH;
        for (int e = 0; e < 4; e++) memcpy(cur[e], Wb[e] + lo, m * sizeof(int32_t));
        eval_chunk(&S, lo, m, cur, ins[i], insl[i]);
        for (int j = 0; j < m; j++) {
          int isI = cur[0][j] == 1 && cur[1][j] == 0 && cur[2][j] == 0 && cur[3][j] == 1;
          int ismI = cur[0][j] == p - 1 && cur[1][j] == 0 && cur[2][j] == 0 && cur[3][j] == p - 1;
          if (!isI && !ismI) continue;
          int g = lo + j;
          M2 gm[4];
          for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) gm[c].a[e] = S.G[c][e][g];
          int64_t x = (gm[0].a[0] + gm[0].a[3]) % p, y = (gm[2].a[0] + gm[2].a[3]) % p;
          M2 AB = mmul(gm[0], gm[2], p);
          int64_t z = (AB.a[0] + AB.a[3]) % p;
          int64_t kap = ((x * x + y * y + z * z - x * y % p * z - 4) % p + 2 * p) % p;
          if (!kap) { nred++; continue; }
          int dih = x == 0 && y == 0;
          if (dih) ndih++; else nnd++;
          if (!dih || detail) {
            if (!full) {
              full = malloc(L + insl[i] + 1); memcpy(full, w, L); memcpy(full + L, ins[i], insl[i]); fl = L + insl[i];
            }
            int rk = fox_rank(full, fl, gm, p);
            if (!dih && rk == 3) nsm++;
            unsigned ps = 0; int64_t tu[MAXP], tv[MAXP];
            for (int k = 0; k < npairs; k++) {
              M2 U = mev(uc[k], ul[k], gm, p), V = mev(vc[k], vl[k], gm, p);
              tu[k] = (U.a[0] + U.a[3]) % p; tv[k] = (V.a[0] + V.a[3]) % p;
              int sS = isI && tu[k] != tv[k], sP = tu[k] != tv[k] && tu[k] != (p - tv[k]) % p;
              if (sS || sP) ps |= 1u << k;
            }
            if (!dih) sep |= ps;
            if (detail) {
              fprintf(fo, "PT %d %d %c %ld %ld %ld %ld %s rank %d A %ld,%ld,%ld,%ld B %ld,%ld,%ld,%ld tr", insid[i], p, isI ? '+' : '-',
                      (long)x, (long)y, (long)z, (long)kap, dih ? "dih" : "nondih", rk,
                      (long)gm[0].a[0], (long)gm[0].a[1], (long)gm[0].a[2], (long)gm[0].a[3], (long)gm[2].a[0], (long)gm[2].a[1], (long)gm[2].a[2], (long)gm[2].a[3]);
              for (int k = 0; k < npairs; k++) fprintf(fo, " %ld/%ld", (long)tu[k], (long)tv[k]);
              fprintf(fo, " sep ");
              for (int k = 0; k < npairs; k++) fputc(ps >> k & 1 ? '1' : '0', fo);
              fprintf(fo, "\n");
            }
          }
        }
      }
      free(full);
      fprintf(fo, "CEN %d %d %d %d %d %d ", insid[i], p, nred, ndih, nnd, nsm);
      for (int k = 0; k < npairs; k++) fputc(sep >> k & 1 ? '1' : '0', fo);
      fprintf(fo, "\n");
      fflush(fo);
    }
    for (int e = 0; e < 4; e++) { free(Wb[e]); free(cur[e]); }
    for (int c = 0; c < 4; c++) for (int e = 0; e < 4; e++) free(S.G[c][e]);
  }
  fclose(fo);
  return 0;
}
