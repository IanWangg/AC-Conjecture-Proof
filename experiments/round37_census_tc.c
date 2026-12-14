/*
 * Round 37, track census: an own Todd-Coxeter coset enumerator (Felsch strategy or HLT + lookahead).
 *
 * Usage:
 *   round37_census_tc [--felsch|--hlt] [--max N] [--dump FILE] [--quiet] REL1,REL2,... [SUBGEN1,SUBGEN2,...]
 * Words: lower-case letters are generators, upper-case letters their inverses ("XXXyXXXy" = x^-3 y x^-3 y).
 * The second argument (optional, "-" or "1" for the trivial subgroup) lists the subgroup generators.
 *
 * Output: the index of the subgroup (if the enumeration completes within N cosets), statistics, and on
 * --dump the complete coset table as permutations (one line per generator: images of 1..index), which can
 * be checked independently (round37_census_tccheck.py / GAP).
 *
 * Correctness notes:
 *  - coincidences are processed with Holt-Eick-O'Brien's COINCIDENCE (union-find with a parent array);
 *  - in Felsch mode every new or changed table entry is pushed on a deduction stack and all relator
 *    cycles through it are scanned; if the stack overflows a full lookahead pass is scheduled;
 *  - when the table looks complete, a full pass scans every relator at every live coset (and the
 *    subgroup generators at coset 1); the enumeration only stops if this pass changes nothing, so the
 *    final table is complete, consistent, and every relator closes at every coset.
 *
 * Compile: gcc -O2 -o round37_census_tc round37_census_tc.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef int32_t cs;

static int ncol = 0;                 /* number of columns = 2 * number of generators */
static int inv[64];
static char colname[64];
static int letter2col[128];
static cs *T = NULL;                 /* (maxc + 1) * ncol */
static cs *P = NULL;                 /* parent array for coincidences */
static cs maxc = 0, nextfree = 1;
static long long nlive = 0, maxlive = 0, totaldef = 0, ncoinc = 0;
static int quiet = 0;

#define TB(c, g) T[(size_t)(c) * ncol + (g)]

/* relators */
#define MAXREL 64
static int nrel = 0, *rel[MAXREL], rellen[MAXREL];
static int nsub = 0, *sub[MAXREL], sublen[MAXREL];
/* conjugates (of relators and inverses) starting with a given column */
static int nconj[64], *conjw[64][4 * 1024], conjl[64][4 * 1024];

/* deduction stack */
static cs *dstk_c = NULL; static int *dstk_g = NULL; static long dtop = 0, dcap = 0; static int dover = 0;
static int use_ded = 1;
/* coincidence queue */
static cs *Q = NULL; static long qcap = 0, qhead = 0, qtail = 0;

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static double t0;

static void push_ded(cs c, int g) {
  if (!use_ded) return;
  if (dtop >= dcap) { dover = 1; return; }
  dstk_c[dtop] = c; dstk_g[dtop] = g; dtop++;
}

static inline cs rep(cs c) {
  cs r = c;
  while (P[r] != r) r = P[r];
  while (P[c] != r) { cs n = P[c]; P[c] = r; c = n; }
  return r;
}

static void qpush(cs v) {
  if (qtail >= qcap) {
    qcap = qcap ? 2 * qcap : (1 << 20);
    Q = realloc(Q, qcap * sizeof(cs));
    if (!Q) { fprintf(stderr, "out of memory (queue)\n"); exit(2); }
  }
  Q[qtail++] = v;
}

static void merge(cs k, cs l) {
  cs a = rep(k), b = rep(l);
  if (a == b) return;
  if (a > b) { cs t = a; a = b; b = t; }
  P[b] = a; qpush(b); nlive--; ncoinc++;
}

static void coinc(cs a, cs b) {
  if (a == b) return;
  qhead = qtail = 0;
  merge(a, b);
  while (qhead < qtail) {
    cs g = Q[qhead++];
    for (int x = 0; x < ncol; x++) {
      cs d = TB(g, x);
      if (!d) continue;
      TB(g, x) = 0;
      if (TB(d, inv[x]) == g) TB(d, inv[x]) = 0;
      cs mu = rep(g), nu = rep(d);
      cs e = TB(mu, x);
      if (e) merge(nu, e);
      else {
        cs f = TB(nu, inv[x]);
        if (f) merge(mu, f);
        else { TB(mu, x) = nu; TB(nu, inv[x]) = mu; push_ded(mu, x); }
      }
    }
  }
  qhead = qtail = 0;
}

/* scan without filling: deduce on a single gap, coincidence on closure mismatch */
static void scan(cs c, const int *w, int n) {
  cs f = c; int i = 0;
  while (i < n) { cs t = TB(f, w[i]); if (!t) break; f = t; i++; }
  if (i == n) { if (f != c) coinc(f, c); return; }
  cs b = c; int j = n - 1;
  while (j >= i) { cs t = TB(b, inv[w[j]]); if (!t) break; b = t; j--; }
  if (j < i) { coinc(f, b); return; }
  if (j == i) { TB(f, w[i]) = b; TB(b, inv[w[i]]) = f; push_ded(f, w[i]); return; }
}

static int compact(cs *fillptr);

static cs newcoset(void) {
  if (nextfree > maxc) return 0;
  cs d = nextfree++;
  P[d] = d;
  memset(&TB(d, 0), 0, ncol * sizeof(cs));
  nlive++; totaldef++;
  if (nlive > maxlive) maxlive = nlive;
  return d;
}

/* scan and fill (HLT / subgroup generators); returns 0 if out of space */
static int scan_and_fill(cs c, const int *w, int n) {
  cs f = c, b = c; int i = 0, j = n - 1;
  for (;;) {
    while (i <= j) { cs t = TB(f, w[i]); if (!t) break; f = t; i++; }
    if (i > j) { if (f != b) coinc(f, b); return 1; }
    while (j >= i) { cs t = TB(b, inv[w[j]]); if (!t) break; b = t; j--; }
    if (j < i) { coinc(f, b); return 1; }
    if (j == i) { TB(f, w[i]) = b; TB(b, inv[w[i]]) = f; push_ded(f, w[i]); return 1; }
    cs d = newcoset();
    if (!d) return 0;
    TB(f, w[i]) = d; TB(d, inv[w[i]]) = f; push_ded(f, w[i]);
  }
}

static void process_deductions(void) {
  while (dtop > 0) {
    dtop--;
    cs c = dstk_c[dtop]; int g = dstk_g[dtop];
    if (P[c] != c) continue;
    if (!TB(c, g)) continue;
    for (int k = 0; k < nconj[g]; k++) {
      scan(c, conjw[g][k], conjl[g][k]);
      if (P[c] != c) break;
    }
  }
}

/* full pass: scan all relators at all live cosets and subgroup gens at 1; returns number of changes */
static long long full_pass(void) {
  long long before_def = totaldef, before_co = ncoinc;
  long long changes = 0;
  int save = use_ded;
  for (int k = 0; k < nsub; k++) scan(1, sub[k], sublen[k]);
  for (cs c = 1; c < nextfree; c++) {
    if (P[c] != c) continue;
    for (int r = 0; r < nrel; r++) {
      long long d0 = dtop;
      scan(c, rel[r], rellen[r]);
      if (dtop != d0) changes++;
      if (P[c] != c) break;
    }
    if (use_ded) process_deductions();
  }
  use_ded = save;
  changes += (ncoinc - before_co) + (totaldef - before_def);
  return changes;
}

/* renumber live cosets 1..nlive preserving order; remap *fillptr */
static int compact(cs *fillptr) {
  if (dtop > 0) process_deductions();
  cs k = 0;
  cs newfill = 0;
  for (cs c = 1; c < nextfree; c++) {
    if (P[c] == c) { k++; if (!newfill && c >= *fillptr) newfill = k; P[c] = -k; }
  }
  if (!newfill) newfill = k + 1;
  /* P[c] = -newindex for live cosets; dead cosets have P[c] > 0 (pointing to smaller) -- entries never point to dead ones */
  for (cs c = 1; c < nextfree; c++) {
    if (P[c] >= 0) continue;
    cs nc = -P[c];
    for (int g = 0; g < ncol; g++) {
      cs e = TB(c, g);
      if (e) {
        if (P[e] >= 0) { fprintf(stderr, "compact: entry points to dead coset\n"); exit(3); }
        e = -P[e];
      }
      TB(nc, g) = e;   /* nc <= c, so in-place forward copy is safe */
    }
  }
  for (cs c = 1; c <= k; c++) P[c] = c;
  nextfree = k + 1;
  *fillptr = newfill;
  if (!quiet) fprintf(stderr, "  compact: live %lld (t=%.1fs)\n", (long long)k, now() - t0);
  return 1;
}

static int parse_word(const char *s, int len, int *out) {
  int n = 0;
  for (int i = 0; i < len; i++) {
    unsigned char ch = s[i];
    if (letter2col[ch] < 0) { fprintf(stderr, "bad letter '%c'\n", ch); exit(1); }
    out[n++] = letter2col[ch];
  }
  /* free and cyclic reduction is not applied: words are taken as given */
  return n;
}

static void add_words(const char *list, int *cnt, int **arr, int *lens) {
  const char *p = list;
  while (*p) {
    const char *q = strchr(p, ',');
    int len = q ? (int)(q - p) : (int)strlen(p);
    if (len > 0) {
      arr[*cnt] = malloc(sizeof(int) * (len + 1));
      lens[*cnt] = parse_word(p, len, arr[*cnt]);
      (*cnt)++;
    }
    if (!q) break;
    p = q + 1;
  }
}

static void setup_letters(const char *rels, const char *subs) {
  int used[26] = {0};
  for (const char *p = rels; *p; p++) if ((*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z')) used[(*p | 32) - 'a'] = 1;
  if (subs) for (const char *p = subs; *p; p++) if ((*p >= 'a' && *p <= 'z') || (*p >= 'A' && *p <= 'Z')) used[(*p | 32) - 'a'] = 1;
  for (int i = 0; i < 128; i++) letter2col[i] = -1;
  for (int l = 0; l < 26; l++) if (used[l]) {
    letter2col['a' + l] = ncol; letter2col['A' + l] = ncol + 1;
    colname[ncol] = 'a' + l; colname[ncol + 1] = 'A' + l;
    inv[ncol] = ncol + 1; inv[ncol + 1] = ncol; ncol += 2;
  }
}

static void build_conjugates(void) {
  for (int g = 0; g < ncol; g++) nconj[g] = 0;
  for (int r = 0; r < nrel; r++) {
    int n = rellen[r];
    for (int s = 0; s < 2; s++) {
      int *w = malloc(sizeof(int) * n);
      for (int i = 0; i < n; i++) w[i] = s == 0 ? rel[r][i] : inv[rel[r][n - 1 - i]];
      for (int st = 0; st < n; st++) {
        int g = w[st];
        int *cw = malloc(sizeof(int) * n);
        for (int i = 0; i < n; i++) cw[i] = w[(st + i) % n];
        int dup = 0;
        for (int k = 0; k < nconj[g] && !dup; k++)
          if (conjl[g][k] == n && memcmp(conjw[g][k], cw, sizeof(int) * n) == 0) dup = 1;
        if (dup) { free(cw); continue; }
        conjw[g][nconj[g]] = cw; conjl[g][nconj[g]] = n; nconj[g]++;
      }
      free(w);
    }
  }
}

int main(int argc, char **argv) {
  int felsch = 1; long long maxarg = 1000000; const char *dump = NULL;
  const char *rels = NULL, *subs = NULL;
  long long dcaparg = 20000000;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--felsch")) felsch = 1;
    else if (!strcmp(argv[i], "--hlt")) felsch = 0;
    else if (!strcmp(argv[i], "--max")) maxarg = atoll(argv[++i]);
    else if (!strcmp(argv[i], "--dcap")) dcaparg = atoll(argv[++i]);
    else if (!strcmp(argv[i], "--dump")) dump = argv[++i];
    else if (!strcmp(argv[i], "--quiet")) quiet = 1;
    else if (!rels) rels = argv[i];
    else if (!subs) subs = argv[i];
  }
  if (!rels) { fprintf(stderr, "usage: %s [--felsch|--hlt] [--max N] [--dump F] RELS [SUBGENS]\n", argv[0]); return 1; }
  if (subs && (!strcmp(subs, "-") || !strcmp(subs, "1"))) subs = NULL;
  setup_letters(rels, subs);
  add_words(rels, &nrel, rel, rellen);
  if (subs) add_words(subs, &nsub, sub, sublen);
  build_conjugates();
  maxc = (cs)maxarg;
  T = malloc((size_t)(maxc + 1) * ncol * sizeof(cs));
  P = malloc((size_t)(maxc + 1) * sizeof(cs));
  dcap = felsch ? dcaparg : 1000;
  dstk_c = malloc(sizeof(cs) * dcap); dstk_g = malloc(sizeof(int) * dcap);
  if (!T || !P || !dstk_c || !dstk_g) { fprintf(stderr, "out of memory\n"); return 2; }
  use_ded = felsch ? 1 : 0;
  t0 = now();
  /* coset 1 */
  nextfree = 1; cs one = newcoset(); (void)one;
  int ok = 1;
  for (int k = 0; k < nsub && ok; k++) {
    if (!scan_and_fill(1, sub[k], sublen[k])) ok = 0;
    if (felsch) process_deductions();
  }
  cs fill = 1;
  long long iter = 0; double lastrep = now();
  if (felsch) {
    while (ok) {
      /* find first live coset >= fill with an undefined entry */
      while (fill < nextfree) {
        if (P[fill] == fill) { int g; for (g = 0; g < ncol; g++) if (!TB(fill, g)) break; if (g < ncol) break; }
        fill++;
      }
      if (fill >= nextfree) {
        dover = 0;
        long long ch = full_pass();
        if (dover) { /* deductions dropped during the pass: repeat */ dover = 0; ch++; }
        if (ch == 0) break;
        fill = 1; continue;
      }
      if (dover) { dover = 0; full_pass(); fill = 1; continue; }
      int g; for (g = 0; g < ncol; g++) if (!TB(fill, g)) break;
      if (nextfree > maxc) {
        compact(&fill);
        if (nextfree > maxc || (double)nlive > 0.98 * maxc) { ok = 0; break; }
        continue;
      }
      cs d = newcoset();
      TB(fill, g) = d; TB(d, inv[g]) = fill; push_ded(fill, g);
      process_deductions();
      if (!quiet && ++iter % 1000000 == 0 && now() - lastrep > 10) {
        lastrep = now();
        fprintf(stderr, "  felsch: defined %lld live %lld maxlive %lld nextfree %lld fill %lld (t=%.1fs)\n",
                totaldef, nlive, maxlive, (long long)nextfree, (long long)fill, now() - t0);
      }
    }
  } else {
    /* HLT with lookahead */
    cs c = 1;
    while (ok) {
      if (c >= nextfree) {
        /* make sure every row is complete: define missing entries (standard HLT) */
        int changed = 0;
        for (cs e = 1; e < nextfree; e++) if (P[e] == e) {
          for (int g = 0; g < ncol; g++) if (!TB(e, g)) { changed = 1; c = e; break; }
          if (changed) break;
        }
        if (!changed) {
          long long ch = full_pass();
          if (ch == 0) break;
          c = 1; continue;
        }
        /* fill row c */
        for (int g = 0; g < ncol && ok; g++) if (P[c] == c && !TB(c, g)) {
          cs d = newcoset();
          if (!d) { compact(&c); if (nextfree > maxc) ok = 0; break; }
          TB(c, g) = d; TB(d, inv[g]) = c;
        }
        continue;
      }
      if (P[c] != c) { c++; continue; }
      int full = 0;
      for (int r = 0; r < nrel; r++) {
        if (!scan_and_fill(c, rel[r], rellen[r])) { full = 1; break; }
        if (P[c] != c) break;
      }
      if (full) {
        /* lookahead: scan everything without filling, then compact */
        if (!quiet) fprintf(stderr, "  lookahead at live %lld (t=%.1fs)\n", nlive, now() - t0);
        for (cs e = 1; e < nextfree; e++) if (P[e] == e)
          for (int r = 0; r < nrel; r++) { scan(e, rel[r], rellen[r]); if (P[e] != e) break; }
        compact(&c);
        if ((double)nlive > 0.95 * maxc) { ok = 0; break; }
        continue;
      }
      if (P[c] == c) {
        for (int g = 0; g < ncol; g++) if (!TB(c, g)) {
          cs d = newcoset();
          if (!d) { full = 1; break; }
          TB(c, g) = d; TB(d, inv[g]) = c;
        }
        if (full) {
          for (cs e = 1; e < nextfree; e++) if (P[e] == e)
            for (int r = 0; r < nrel; r++) { scan(e, rel[r], rellen[r]); if (P[e] != e) break; }
          compact(&c);
          if ((double)nlive > 0.95 * maxc) { ok = 0; break; }
          continue;
        }
      }
      c++;
    }
  }
  double el = now() - t0;
  if (!ok) {
    printf("RESULT fail max=%lld maxlive=%lld totaldef=%lld live=%lld time=%.1fs\n", (long long)maxc, maxlive, totaldef, nlive, el);
    return 0;
  }
  {
    cs fp = 1; compact(&fp);
  }
  /* final verification: complete, consistent, all relators close everywhere, subgroup gens fix coset 1 */
  long long bad = 0;
  for (cs c = 1; c < nextfree; c++) for (int g = 0; g < ncol; g++) {
    cs d = TB(c, g);
    if (!d || TB(d, inv[g]) != c) bad++;
  }
  for (cs c = 1; c < nextfree && !bad; c++) for (int r = 0; r < nrel; r++) {
    cs f = c; for (int i = 0; i < rellen[r]; i++) f = TB(f, rel[r][i]);
    if (f != c) bad++;
  }
  for (int k = 0; k < nsub && !bad; k++) { cs f = 1; for (int i = 0; i < sublen[k]; i++) f = TB(f, sub[k][i]); if (f != 1) bad++; }
  printf("RESULT index=%lld maxlive=%lld totaldef=%lld time=%.1fs verify_bad=%lld\n", (long long)(nextfree - 1), maxlive, totaldef, el, bad);
  if (dump) {
    FILE *fo = fopen(dump, "w");
    fprintf(fo, "# coset table: index %lld; one line per generator, images of cosets 1..index\n", (long long)(nextfree - 1));
    for (int g = 0; g < ncol; g += 2) {
      fprintf(fo, "%c", colname[g]);
      for (cs c = 1; c < nextfree; c++) fprintf(fo, " %d", TB(c, g));
      fprintf(fo, "\n");
    }
    fclose(fo);
  }
  return 0;
}
