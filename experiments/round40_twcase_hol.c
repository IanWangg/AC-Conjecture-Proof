/* Round 40 twcase: holonomy separator for (K_adj) pairs (research/round-40-twcase.md section 3).

   Invariant (proved in the report, Lemma H).  Let G = G_W = <x, y | W>, let G act transitively on k points (right action
   i -> i^g, words read left to right), H = Stab(0), and A = H^ab (or H^ab / p).  For g in G and a cycle C of g of length l
   through the point i, the holonomy hol(g, C) = image in A of g_i g^l g_i^-1 (g_i any element with 0^{g_i} = i) does not
   depend on the choice of i in C or of g_i, and the multiset {(l_C, hol(g, C))} over the cycles of g is a conjugacy
   invariant of g in G; g^-1 has the multiset {(l_C, -hol(g, C))}.  With a Schreier tree and Reidemeister-Schreier,
   A/p = F_p^{k+1} / (rows R_i), R_i = abelianised rewrite of W read from point i, and hol(g, C) is the abelianised rewrite
   of g^l read from i.  If the multiset of u differs from those of t and t^-1, then u is conjugate neither to t nor to t^-1.

   Certificate.  For a separated pair a functional lam on A/p (a vector with R lam = 0) is searched such that the degree-k*p
   action of G on the cosets of ker(lam) (point (i, a) -> i*p + a; x: (i, a) -> (i^x, a + lam(edge))) gives u and t
   different cycle types.  It is printed as a PERM line in the format of experiments/round36_coord_sepcheck.py.

   Base actions: (1) all transitive actions of degree 3..NB with non-abelian image (x over cycle-type representatives,
   y over S_n), up to conjugacy; (2) for primes q in QLIST: pairs (a, b) in SL(2,q) with W(a, b) = +-I and tr[a, b] != 2,
   up to the trace triple, acting on the projective line (orbits).  Derived actions: orbits on points, ordered pairs and
   unordered pairs, of degree <= KMAX.

   Input (stdin): lines "W u t" grouped by W.  Output: "PERM twcase40 W u t N ximg yimg" (degree k*p), or
   "HOLSEP W u t ..." (holonomy differs but no functional found), or "OPEN40 W u t".
   Usage: ./hol NB KMAX QLIST PLIST [LMAXDEG] < pairs.txt      e.g. ./hol 7 120 5,7,11,13 2,3,5 20000 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAXW 64
#define MAXPAIR 64
#define MAXK 1300
#define MAXBASE 4000

static int NB = 7, KMAX = 120, LMAXDEG = 20000;
static int QL[32], nq = 0, PL[32], npl = 0;

static char Wd[4096];
static char words[MAXW][4096]; static int nw = 0;
static int pu[MAXPAIR], pt[MAXPAIR], np_ = 0, done[MAXPAIR];
static char pus[MAXPAIR][256], pts[MAXPAIR][256];
static long totsep = 0, totopen = 0, totholsep = 0;

static uint64_t rng = 88172645463325252ULL;
static uint64_t xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }

static int wordidx(const char *w) {
  for (int i = 0; i < nw; i++) if (!strcmp(words[i], w)) return i;
  strcpy(words[nw], w); return nw++;
}

/* ---------------- base actions (stored as permutation pairs) */
typedef struct { int n; short *a, *b; } Act;
static Act base[MAXBASE]; static int nbase = 0;

static void add_base(int n, const int *a, const int *b) {
  if (nbase >= MAXBASE) return;
  base[nbase].n = n; base[nbase].a = malloc(sizeof(short) * n); base[nbase].b = malloc(sizeof(short) * n);
  for (int i = 0; i < n; i++) { base[nbase].a[i] = a[i]; base[nbase].b[i] = b[i]; }
  nbase++;
}

static void evp(const char *w, int n, const int *A, const int *Ai, const int *B, const int *Bi, int *r) {
  for (int i = 0; i < n; i++) r[i] = i;
  for (; *w; w++) { const int *g = *w == 'x' ? A : *w == 'X' ? Ai : *w == 'y' ? B : Bi; for (int i = 0; i < n; i++) r[i] = g[r[i]]; }
}

/* canonical form of a transitive pair up to conjugacy: BFS relabelling from each start, lexicographic minimum */
static void canon(int n, const int *A, const int *B, int *cA, int *cB) {
  int best = 0; int bA[16], bB[16];
  for (int s = 0; s < n; s++) {
    int lab[16], ord[16], m = 0; for (int i = 0; i < n; i++) lab[i] = -1;
    lab[s] = 0; ord[m++] = s;
    for (int h = 0; h < m; h++) { int i = ord[h]; int nb[2] = {A[i], B[i]}; for (int t = 0; t < 2; t++) if (lab[nb[t]] < 0) { lab[nb[t]] = m; ord[m++] = nb[t]; } }
    if (m < n) continue;
    int tA[16], tB[16]; for (int i = 0; i < n; i++) { tA[lab[i]] = lab[A[i]]; tB[lab[i]] = lab[B[i]]; }
    int better = !best;
    if (best) { for (int i = 0; i < n && !better; i++) { if (tA[i] != bA[i]) { better = tA[i] < bA[i]; goto dec; } } for (int i = 0; i < n; i++) { if (tB[i] != bB[i]) { better = tB[i] < bB[i]; break; } } }
  dec:
    if (better) { memcpy(bA, tA, sizeof(int) * n); memcpy(bB, tB, sizeof(int) * n); best = 1; }
  }
  memcpy(cA, bA, sizeof(int) * n); memcpy(cB, bB, sizeof(int) * n);
}

/* simple hash set of canonical forms */
#define HS (1 << 16)
static uint64_t hset[HS]; static int hused = 0;
static int hs_add(uint64_t h) {
  if (!h) h = 1; uint32_t i = (uint32_t)(h * 0x9E3779B97F4A7C15ULL >> 48);
  while (hset[i]) { if (hset[i] == h) return 0; i = (i + 1) & (HS - 1); }
  hset[i] = h; hused++; return 1;
}

static int reps[64][16], nreps;
static void parts(int n, int maxp, int *buf, int len) {
  if (n == 0) { int pos = 0; for (int k = 0; k < len; k++) { for (int j = 0; j < buf[k]; j++) reps[nreps][pos + j] = pos + (j + 1) % buf[k]; pos += buf[k]; } nreps++; return; }
  for (int p = (n < maxp ? n : maxp); p >= 1; p--) { buf[len] = p; parts(n - p, p, buf, len + 1); }
}

static void brute_bases(void) {
  for (int n = 3; n <= NB; n++) {
    int buf[16]; nreps = 0; parts(n, n, buf, 0);
    for (int ri = 0; ri < nreps; ri++) {
      int A[16], Ai[16]; memcpy(A, reps[ri], sizeof(int) * n); for (int i = 0; i < n; i++) Ai[A[i]] = i;
      int B[16], Bi[16], r[16]; for (int i = 0; i < n; i++) B[i] = i;
      for (;;) {
        for (int i = 0; i < n; i++) Bi[B[i]] = i;
        evp(Wd, n, A, Ai, B, Bi, r);
        int id = 1; for (int i = 0; i < n; i++) if (r[i] != i) { id = 0; break; }
        if (id) {
          /* transitive and non-abelian */
          int seen[16] = {0}, st[16], sp = 0, c = 1; seen[0] = 1; st[sp++] = 0;
          while (sp) { int i = st[--sp]; int nb[4] = {A[i], B[i], Ai[i], Bi[i]}; for (int t = 0; t < 4; t++) if (!seen[nb[t]]) { seen[nb[t]] = 1; c++; st[sp++] = nb[t]; } }
          int ab = 1; for (int i = 0; i < n; i++) if (A[B[i]] != B[A[i]]) { ab = 0; break; }
          if (c == n && !ab) {
            int cA[16], cB[16]; canon(n, A, B, cA, cB);
            uint64_t h = 1469598103934665603ULL ^ (uint64_t)n; for (int i = 0; i < n; i++) { h = (h ^ cA[i]) * 1099511628211ULL; h = (h ^ (cB[i] + 31)) * 1099511628211ULL; }
            if (hs_add(h)) add_base(n, cA, cB);
          }
        }
        int i = n - 2; while (i >= 0 && B[i] > B[i + 1]) i--; if (i < 0) break;
        int j = n - 1; while (B[j] < B[i]) j--; int t = B[i]; B[i] = B[j]; B[j] = t;
        for (int a = i + 1, b = n - 1; a < b; a++, b--) { t = B[a]; B[a] = B[b]; B[b] = t; }
      }
    }
  }
}

/* SL(2,q) */
typedef struct { int a, b, c, d; } M2;
static int Q;
static M2 mm(M2 x, M2 y) { M2 r = {(x.a * y.a + x.b * y.c) % Q, (x.a * y.b + x.b * y.d) % Q, (x.c * y.a + x.d * y.c) % Q, (x.c * y.b + x.d * y.d) % Q}; return r; }
static M2 mi(M2 x) { M2 r = {x.d, (Q - x.b) % Q, (Q - x.c) % Q, x.a}; return r; }  /* det 1 */
static M2 mev(const char *w, M2 A, M2 B) { M2 Ai = mi(A), Bi = mi(B), r = {1, 0, 0, 1}; for (; *w; w++) r = mm(r, *w == 'x' ? A : *w == 'X' ? Ai : *w == 'y' ? B : Bi); return r; }
static int tr(M2 x) { return (x.a + x.d) % Q; }

static void sl2_bases(int q) {
  Q = q;
  /* representatives of a: one matrix per trace (companion form) plus the non-identity unipotent classes */
  M2 areps[128]; int na = 0;
  for (int t = 0; t < q; t++) { M2 m = {0, q - 1, 1, t}; areps[na++] = m; }
  { M2 m = {1, 1, 0, 1}; areps[na++] = m; } { M2 m = {1, 2 % q, 0, 1}; areps[na++] = m; }
  int nfound = 0; static int seen_tt[64][64][64];
  memset(seen_tt, 0, sizeof(seen_tt));
  for (int ia = 0; ia < na; ia++) {
    M2 A = areps[ia];
    for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) for (int c = 0; c < q; c++) {
      /* d from det = 1 when a != 0; else need b*c = -1 */
      int ds[64], nd = 0;
      if (a) { int inv = 1; for (int e = 0; e < q - 2; e++) inv = inv * a % q; ds[nd++] = (1 + b * c) % q * inv % q; }
      else { if ((b * c) % q == q - 1) for (int d = 0; d < q; d++) ds[nd++] = d; }
      for (int id = 0; id < nd; id++) {
        M2 B = {a, b, c, ds[id]};
        M2 w = mev(Wd, A, B);
        int isI = (w.a == 1 && w.b == 0 && w.c == 0 && w.d == 1), isM = (w.a == q - 1 && w.b == 0 && w.c == 0 && w.d == q - 1);
        if (!isI && !isM) continue;
        M2 com = mm(mm(A, B), mm(mi(A), mi(B)));
        if (tr(com) == 2 % q) continue;   /* reducible */
        int ta = tr(A), tb = tr(B), tab = tr(mm(A, B));
        /* PSL: normalise signs (a -> -a: ta, tab change sign; b -> -b: tb, tab change sign) */
        int best[3] = {99, 99, 99};
        for (int sa = 0; sa < 2; sa++) for (int sb = 0; sb < 2; sb++) {
          int x1 = sa ? (q - ta) % q : ta, x2 = sb ? (q - tb) % q : tb, x3 = (sa ^ sb) ? (q - tab) % q : tab;
          if (x1 < best[0] || (x1 == best[0] && (x2 < best[1] || (x2 == best[1] && x3 < best[2])))) { best[0] = x1; best[1] = x2; best[2] = x3; }
        }
        if (seen_tt[best[0]][best[1]][best[2]]) continue;
        seen_tt[best[0]][best[1]][best[2]] = 1;
        /* action on the projective line, row vectors: [v] -> [v M] */
        int n = q + 1; int PA[64], PB[64];
        for (int pidx = 0; pidx < n; pidx++) {
          int v0, v1; if (pidx < q) { v0 = pidx; v1 = 1; } else { v0 = 1; v1 = 0; }
          for (int g = 0; g < 2; g++) {
            M2 M = g ? B : A; int w0 = (v0 * M.a + v1 * M.c) % q, w1 = (v0 * M.b + v1 * M.d) % q; int img;
            if (w1) { int inv = 1; for (int e = 0; e < q - 2; e++) inv = inv * w1 % q; img = w0 * inv % q; } else img = q;
            if (g) PB[pidx] = img; else PA[pidx] = img;
          }
        }
        add_base(n, PA, PB); nfound++;
      }
    }
  }
  fprintf(stderr, "#   SL(2,%d): %d irreducible trace classes\n", q, nfound);
}

/* ---------------- derived transitive actions */
static int dA[MAXK], dB[MAXK];
static int nderived = 0;

/* ---------------- holonomy machinery for one transitive action (k, dA, dB) */
static int K_, Ai_[MAXK], Bi_[MAXK], gid[2][MAXK], NG;
static unsigned short Rm[MAXK][MAXK + 1];   /* RREF rows mod p */
static int rank_, pivcol[MAXK], ispiv[MAXK + 2];
static int P_;

static int schreier(void) {
  int k = K_;
  for (int i = 0; i < k; i++) { Ai_[dA[i]] = i; Bi_[dB[i]] = i; }
  static int par[MAXK], seen[MAXK], q[MAXK]; int h = 0, m = 0;
  for (int i = 0; i < k; i++) { seen[i] = 0; gid[0][i] = gid[1][i] = -2; }
  seen[0] = 1; q[m++] = 0;
  while (h < m) {
    int i = q[h++];
    int nbs[4] = {dA[i], dB[i], Ai_[i], Bi_[i]};
    for (int t = 0; t < 4; t++) { int j = nbs[t]; if (seen[j]) continue; seen[j] = 1; q[m++] = j; par[j] = t;
      if (t == 0) gid[0][i] = -1; else if (t == 1) gid[1][i] = -1; else if (t == 2) gid[0][j] = -1; else gid[1][j] = -1; }
  }
  if (m < k) return 0;
  NG = 0; for (int g = 0; g < 2; g++) for (int i = 0; i < k; i++) if (gid[g][i] == -2) gid[g][i] = NG++;
  return 1;   /* NG = k + 1 */
}

/* read word w from point i, add (mult * contributions) mod p into vec, return end point */
static int readw(const char *w, int i, int *vec) {
  for (; *w; w++) {
    switch (*w) {
      case 'x': if (gid[0][i] >= 0) vec[gid[0][i]] += 1; i = dA[i]; break;
      case 'X': i = Ai_[i]; if (gid[0][i] >= 0) vec[gid[0][i]] -= 1; break;
      case 'y': if (gid[1][i] >= 0) vec[gid[1][i]] += 1; i = dB[i]; break;
      default: i = Bi_[i]; if (gid[1][i] >= 0) vec[gid[1][i]] -= 1; break;
    }
  }
  return i;
}

static int modinv(int a, int p) { int r = 1, e = p - 2; a %= p; while (e) { if (e & 1) r = (long)r * a % p; a = (long)a * a % p; e >>= 1; } return r; }

static int build_R(int p) {
  int k = K_; P_ = p; rank_ = 0;
  static int vec[MAXK + 2];
  for (int c = 0; c < NG; c++) ispiv[c] = -1;
  for (int i = 0; i < k; i++) {
    for (int c = 0; c < NG; c++) vec[c] = 0;
    int e = readw(Wd, i, vec);
    if (e != i) return 0;
    /* reduce against existing rows */
    for (int c = 0; c < NG; c++) { vec[c] %= p; if (vec[c] < 0) vec[c] += p; }
    for (int r = 0; r < rank_; r++) { int c = pivcol[r]; if (vec[c]) { int f = vec[c]; for (int cc = c; cc < NG; cc++) if (Rm[r][cc]) vec[cc] = (vec[cc] - f * Rm[r][cc]) % p; for (int cc = c; cc < NG; cc++) if (vec[cc] < 0) vec[cc] += p; } }
    int c0 = -1; for (int c = 0; c < NG; c++) if (vec[c]) { c0 = c; break; }
    if (c0 < 0) continue;
    int iv = modinv(vec[c0], p);
    for (int c = 0; c < NG; c++) Rm[rank_][c] = (unsigned short)((long)vec[c] * iv % p);
    /* back-substitute into earlier rows to keep RREF */
    for (int r = 0; r < rank_; r++) if (Rm[r][c0]) { int f = Rm[r][c0]; for (int cc = 0; cc < NG; cc++) { int v = (Rm[r][cc] - f * Rm[rank_][cc]) % p; if (v < 0) v += p; Rm[r][cc] = v; } }
    pivcol[rank_] = c0; rank_++;
  }
  for (int r = 0; r < rank_; r++) ispiv[pivcol[r]] = r;
  return 1;
}

/* normal form of vec modulo the row space (in place, entries in [0, p)) */
static void nform(int *vec) {
  int p = P_;
  for (int c = 0; c < NG; c++) { vec[c] %= p; if (vec[c] < 0) vec[c] += p; }
  for (int r = 0; r < rank_; r++) { int c = pivcol[r]; if (vec[c]) { int f = vec[c]; for (int cc = 0; cc < NG; cc++) if (Rm[r][cc]) { int v = (vec[cc] - f * Rm[r][cc]) % p; if (v < 0) v += p; vec[cc] = v; } } }
}

/* invariant of a word: sorted list of hashes of (l, nf(h)); inverse: (l, nf(-h)) */
#define MAXCYC MAXK
#define DMAX 96
typedef struct { int ncyc; uint64_t hp[MAXCYC], hm[MAXCYC]; int len[MAXCYC]; unsigned short hol[MAXCYC][DMAX]; } Inv;
static Inv inv_[MAXW];
static int freecol[MAXK + 2], nfree;   /* non-pivot columns: coordinates of H^ab/p */

static uint64_t hvec(int l, const int *v, int sign) {
  uint64_t h = 1469598103934665603ULL ^ (uint64_t)l * 0x9E37ULL;
  for (int c = 0; c < NG; c++) { int x = v[c]; if (sign < 0 && x) x = P_ - x; h = (h ^ (uint64_t)(x + 1) * (c + 7)) * 1099511628211ULL; }
  return h;
}
static int cmpu64(const void *a, const void *b) { uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }

static void compute_inv(int wi) {
  int k = K_; const char *w = words[wi]; Inv *I = &inv_[wi]; I->ncyc = 0;
  static int perm[MAXK], seen[MAXK], vec[MAXK + 2];
  for (int i = 0; i < k; i++) { int dummy[MAXK + 2]; (void)dummy; }
  /* permutation image */
  for (int i = 0; i < k; i++) { int j = i; for (const char *c = w; *c; c++) j = *c == 'x' ? dA[j] : *c == 'X' ? Ai_[j] : *c == 'y' ? dB[j] : Bi_[j]; perm[i] = j; seen[i] = 0; }
  for (int i = 0; i < k; i++) if (!seen[i]) {
    int l = 0, j = i; while (!seen[j]) { seen[j] = 1; j = perm[j]; l++; }
    for (int c = 0; c < NG; c++) vec[c] = 0;
    j = i; for (int t = 0; t < l; t++) j = readw(w, j, vec);
    nform(vec);
    int ci = I->ncyc++;
    I->len[ci] = l; I->hp[ci] = hvec(l, vec, 1); I->hm[ci] = hvec(l, vec, -1);
    for (int f = 0; f < nfree && f < DMAX; f++) I->hol[ci][f] = (unsigned short)vec[freecol[f]];
  }
}

static int same_ms(const uint64_t *a, const uint64_t *b, int n) {
  static uint64_t x[MAXCYC], y[MAXCYC]; memcpy(x, a, 8 * n); memcpy(y, b, 8 * n);
  qsort(x, n, 8, cmpu64); qsort(y, n, 8, cmpu64);
  return memcmp(x, y, 8 * n) == 0;
}

/* cycle type in the lam-layer: list of cycle lengths (l if lam(h)=0, repeated p times, else l*p once), compared as multisets */
static int layer_ct_differs(int wu, int wt, const int *cf) {
  static int cu[MAXK * 2], ct[MAXK * 2]; int nu = 0, nt = 0; int p = P_;
  Inv *U = &inv_[wu], *T = &inv_[wt];
  for (int c = 0; c < U->ncyc; c++) { long s = 0; for (int f = 0; f < nfree; f++) s += (long)cf[f] * U->hol[c][f]; cu[nu++] = (s % p) ? U->len[c] * p : -U->len[c]; }
  for (int c = 0; c < T->ncyc; c++) { long s = 0; for (int f = 0; f < nfree; f++) s += (long)cf[f] * T->hol[c][f]; ct[nt++] = (s % p) ? T->len[c] * p : -T->len[c]; }
  /* compare multisets of cycle lengths: a negative entry -l stands for p cycles of length l */
  static long hu[1 << 12], ht[1 << 12];
  int maxl = 0; for (int i = 0; i < nu; i++) { int l = abs(cu[i]); if (l > maxl) maxl = l; } for (int i = 0; i < nt; i++) { int l = abs(ct[i]); if (l > maxl) maxl = l; }
  if (maxl >= (1 << 12)) return 0;
  for (int l = 0; l <= maxl; l++) hu[l] = ht[l] = 0;
  for (int i = 0; i < nu; i++) { if (cu[i] < 0) hu[-cu[i]] += p; else hu[cu[i]] += 1; }
  for (int i = 0; i < nt; i++) { if (ct[i] < 0) ht[-ct[i]] += p; else ht[ct[i]] += 1; }
  for (int l = 0; l <= maxl; l++) if (hu[l] != ht[l]) return 1;
  return 0;
}

static int nnull;
/* full functional lam (R lam = 0) with lam = cf on the free columns */
static void lam_from_cf(const int *cf, int *lam) {
  int p = P_;
  for (int c = 0; c < NG; c++) lam[c] = 0;
  for (int f = 0; f < nfree; f++) lam[freecol[f]] = cf[f];
  for (int r = 0; r < rank_; r++) { long s = 0; for (int f = 0; f < nfree; f++) s += (long)Rm[r][freecol[f]] * cf[f]; lam[pivcol[r]] = (int)((p - s % p) % p); }
}

static void print_layer(int pi, const int *lam) {
  int k = K_, p = P_, N = k * p;
  printf("PERM twcase40 %s %s %s %d ", Wd, pus[pi], pts[pi], N);
  for (int i = 0; i < k; i++) for (int a = 0; a < p; a++) { int e = gid[0][i] >= 0 ? lam[gid[0][i]] : 0; printf((i || a) ? ",%d" : "%d", dA[i] * p + (a + e) % p); }
  printf(" ");
  for (int i = 0; i < k; i++) for (int a = 0; a < p; a++) { int e = gid[1][i] >= 0 ? lam[gid[1][i]] : 0; printf((i || a) ? ",%d" : "%d", dB[i] * p + (a + e) % p); }
  printf("  # base degree %d, p = %d, dim H^ab/p = %d\n", k, p, nnull);
}

static int base_ct_differs(Inv *U, Inv *T) {
  if (U->ncyc != T->ncyc) return 1;
  static int a[MAXCYC], b[MAXCYC]; int n = U->ncyc;
  for (int i = 0; i < n; i++) { a[i] = U->len[i]; b[i] = T->len[i]; }
  for (int i = 1; i < n; i++) for (int j = i; j > 0 && a[j] < a[j - 1]; j--) { int z = a[j]; a[j] = a[j - 1]; a[j - 1] = z; }
  for (int i = 1; i < n; i++) for (int j = i; j > 0 && b[j] < b[j - 1]; j--) { int z = b[j]; b[j] = b[j - 1]; b[j - 1] = z; }
  return memcmp(a, b, sizeof(int) * n) != 0;
}
static void print_base(int pi) {
  int k = K_;
  printf("PERM twcase40 %s %s %s %d ", Wd, pus[pi], pts[pi], k);
  for (int i = 0; i < k; i++) printf(i ? ",%d" : "%d", dA[i]);
  printf(" ");
  for (int i = 0; i < k; i++) printf(i ? ",%d" : "%d", dB[i]);
  printf("  # derived action, cycle types differ\n");
}
static int left;
static void process_action(void) {
  if (!schreier()) return;
  nderived++;
  for (int ip = 0; ip < npl && left > 0; ip++) {
    int p = PL[ip];
    if (K_ * p > LMAXDEG) continue;
    if (!build_R(p)) { fprintf(stderr, "relator does not close\n"); exit(1); }
    if (NG - rank_ <= 1) continue;   /* H^ab/p = F_p only: the degree map, nothing new beyond the base action */
    nfree = 0; for (int c = 0; c < NG; c++) if (ispiv[c] < 0) freecol[nfree++] = c;
    if (nfree > DMAX) continue;
    nnull = nfree;
    /* invariants of all words in this class */
    int need[MAXW] = {0};
    for (int q = 0; q < np_; q++) if (!done[q]) { need[pu[q]] = need[pt[q]] = 1; }
    for (int wi = 0; wi < nw; wi++) if (need[wi]) compute_inv(wi);
    for (int q = 0; q < np_; q++) if (!done[q]) {
      Inv *U = &inv_[pu[q]], *T = &inv_[pt[q]];
      if (base_ct_differs(U, T)) { print_base(q); done[q] = 1; left--; totsep++; continue; }
      int sp = same_ms(U->hp, T->hp, U->ncyc), sm = same_ms(U->hp, T->hm, U->ncyc);
      if (sp || sm) continue;
      /* search a functional (coefficients on the free columns) */
      static int cf[DMAX], lam[MAXK + 2]; int found = 0;
      for (int b = 0; b < nfree && !found; b++) { for (int f = 0; f < nfree; f++) cf[f] = (f == b); if (layer_ct_differs(pu[q], pt[q], cf)) found = 1; }
      for (int tries = 0; tries < 300 && !found; tries++) {
        int nz = 0; for (int f = 0; f < nfree; f++) { cf[f] = xr() % p; nz |= cf[f]; }
        if (nz && layer_ct_differs(pu[q], pt[q], cf)) found = 1;
      }
      if (found) { lam_from_cf(cf, lam); print_layer(q, lam); done[q] = 1; left--; totsep++; }
      else if (done[q] == 0) { printf("HOLSEP %s %s %s k=%d p=%d\n", Wd, pus[q], pts[q], K_, p); done[q] = 2; totholsep++; }
    }
  }
  fflush(stdout);
}

/* derived actions from a base action b: orbits on points, ordered pairs, unordered pairs */
static void derive(int bi) {
  int n = base[bi].n; short *a = base[bi].a, *b = base[bi].b;
  static int lab[MAXK * 2], orbit[MAXK * 4];
  /* points */
  {
    int *seen = lab; for (int i = 0; i < n; i++) seen[i] = -1;
    for (int s = 0; s < n && left > 0; s++) if (seen[s] < 0) {
      int m = 0; orbit[m] = s; seen[s] = m++;
      for (int h = 0; h < m; h++) { int i = orbit[h]; int nb[2] = {a[i], b[i]}; for (int t = 0; t < 2; t++) if (seen[nb[t]] < 0) { seen[nb[t]] = m; orbit[m++] = nb[t]; } }
      if (m < 3 || m > KMAX) continue;
      K_ = m; for (int h = 0; h < m; h++) { dA[h] = seen[a[orbit[h]]]; dB[h] = seen[b[orbit[h]]]; }
      process_action();
    }
  }
  if (n > 40) return;
  /* ordered pairs (i, j), i != j: index i*n+j */
  for (int pass = 0; pass < 2 && left > 0; pass++) {
    int N2 = n * n; static int seen2[1700];
    for (int i = 0; i < N2; i++) seen2[i] = -1;
    for (int s = 0; s < N2 && left > 0; s++) {
      int si = s / n, sj = s % n; if (si == sj) continue; if (pass == 1 && si > sj) continue;
      if (seen2[s] >= 0) continue;
      int m = 0; orbit[m] = s; seen2[s] = m++;
      for (int h = 0; h < m; h++) {
        int i = orbit[h] / n, j = orbit[h] % n;
        for (int t = 0; t < 2; t++) {
          int ii = t ? b[i] : a[i], jj = t ? b[j] : a[j];
          if (pass == 1 && ii > jj) { int z = ii; ii = jj; jj = z; }
          int key = ii * n + jj; if (seen2[key] < 0) { seen2[key] = m; orbit[m++] = key; }
        }
      }
      if (m < 3 || m > KMAX) continue;
      K_ = m;
      for (int h = 0; h < m; h++) {
        int i = orbit[h] / n, j = orbit[h] % n;
        for (int t = 0; t < 2; t++) {
          int ii = t ? b[i] : a[i], jj = t ? b[j] : a[j];
          if (pass == 1 && ii > jj) { int z = ii; ii = jj; jj = z; }
          if (t) dB[h] = seen2[ii * n + jj]; else dA[h] = seen2[ii * n + jj];
        }
      }
      process_action();
    }
  }
}

static void process_class(void) {
  if (np_ == 0) return;
  for (int q = 0; q < np_; q++) done[q] = 0;
  left = np_;
  nbase = 0; memset(hset, 0, sizeof(hset)); hused = 0; nderived = 0;
  brute_bases();
  int nb_brute = nbase;
  for (int iq = 0; iq < nq; iq++) sl2_bases(QL[iq]);
  fprintf(stderr, "# class %s: %d pairs, %d brute bases, %d SL2 bases\n", Wd, np_, nb_brute, nbase - nb_brute);
  for (int bi = 0; bi < nbase && left > 0; bi++) derive(bi);
  for (int q = 0; q < np_; q++) if (done[q] != 1) { printf("OPEN40 %s %s %s%s\n", Wd, pus[q], pts[q], done[q] == 2 ? " holsep" : ""); totopen++; }
  fprintf(stderr, "#   derived actions %d, left %d\n", nderived, left);
  for (int bi = 0; bi < nbase; bi++) { free(base[bi].a); free(base[bi].b); }
  fflush(stdout);
  np_ = 0; nw = 0;
}

static int parselist(const char *s, int *out) { int n = 0; const char *p = s; while (*p) { out[n++] = atoi(p); while (*p && *p != ',') p++; if (*p == ',') p++; } return n; }

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: hol NB KMAX QLIST PLIST [LMAXDEG]\n"); return 1; }
  NB = atoi(argv[1]); KMAX = atoi(argv[2]); nq = strcmp(argv[3], "0") ? parselist(argv[3], QL) : 0; npl = parselist(argv[4], PL);
  if (argc > 5) LMAXDEG = atoi(argv[5]);
  if (KMAX > MAXK - 2) KMAX = MAXK - 2;
  char line[16384], m[4096], u[256], t[256];
  while (fgets(line, sizeof line, stdin)) {
    if (line[0] == '#') continue;
    if (sscanf(line, "%4095s %255s %255s", m, u, t) != 3) continue;
    if (np_ > 0 && strcmp(m, Wd) != 0) process_class();
    strcpy(Wd, m);
    pu[np_] = wordidx(u); pt[np_] = wordidx(t); strcpy(pus[np_], u); strcpy(pts[np_], t); np_++;
  }
  process_class();
  fprintf(stderr, "# hol: separated %ld (holonomy-only %ld), open %ld\n", totsep, totholsep, totopen);
  return 0;
}
