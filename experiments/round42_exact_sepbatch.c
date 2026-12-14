// round42_exact_sepbatch.c -- Round 42, track exact.  Batch version of experiments/round36_coord_sepsearch.c with IDENTICAL output:
// the same groups in the same order (Sp = SL(2,p), Pp = PSL(2,p), Gp = GL(2,p)), the same homomorphisms (a over the class
// representatives, b over the whole group) in the same order, the same conjugacy test, and for every case the first separating
// homomorphism is printed in sepsearch's format ("name grp SEPARATED a=[..] b=[..] W=I|-I", or "name ALL NOTFOUND").
// Difference: the cases are grouped by their relator W, and the solutions (a, b) of W(a, b) = I (resp. +-I) are enumerated once per
// (W, group) instead of once per case; a group is only enumerated for W while some case of W is still unseparated.
// Build: gcc -O2 -o sepbatch experiments/round42_exact_sepbatch.c ; Run: ./sepbatch P5 S5 G5 ... < cases.txt (lines "name X W u v").
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int a, b, c, d; } M;
static int P;
static M mul(M x, M y) { M r; r.a = (x.a * y.a + x.b * y.c) % P; r.b = (x.a * y.b + x.b * y.d) % P; r.c = (x.c * y.a + x.d * y.c) % P; r.d = (x.c * y.b + x.d * y.d) % P; return r; }
static int minv(int a) { for (int i = 1; i < P; i++) if (a * i % P == 1) return i; return 0; }
static M inv(M x) { int dt = ((x.a * x.d - x.b * x.c) % P + P) % P, di = minv(dt); M r; r.a = x.d * di % P; r.b = (P - x.b) % P * di % P; r.c = (P - x.c) % P * di % P; r.d = x.a * di % P; return r; }
static M neg(M x) { M r; r.a = (P - x.a) % P; r.b = (P - x.b) % P; r.c = (P - x.c) % P; r.d = (P - x.d) % P; return r; }
static int eq(M x, M y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }
static M ev(const char *w, M A, M B, M Ai, M Bi) { M r = {1, 0, 0, 1}; for (; *w; w++) { M g = *w == 'x' ? A : *w == 'X' ? Ai : *w == 'y' ? B : Bi; r = mul(r, g); } return r; }
static M *G; static int NG;
static int conjSL(M U, M V) { if ((U.a + U.d) % P != (V.a + V.d) % P) return 0; for (int i = 0; i < NG; i++) { M g = G[i]; if (eq(mul(g, U), mul(V, g))) return 1; } return 0; }
typedef struct { char name[256], W[512], u[512], v[512]; char out[512]; int done; } Case;
typedef struct { M A, B; int minus; } Sol;
static int cmpw(const void *x, const void *y) { const Case *a = *(Case * const *)x, *b = *(Case * const *)y; int c = strcmp(a->W, b->W); return c ? c : (a < b ? -1 : a > b); }
int main(int argc, char **argv) {
  int cap = 1024, n = 0; Case *cs = malloc(sizeof(Case) * cap); char grp[64];
  while (1) { if (n == cap) { cap *= 2; cs = realloc(cs, sizeof(Case) * cap); }
    if (scanf("%255s %63s %511s %511s %511s", cs[n].name, grp, cs[n].W, cs[n].u, cs[n].v) != 5) break; cs[n].done = 0; cs[n].out[0] = 0; n++; }
  Case **ord = malloc(sizeof(Case *) * (n + 1)); for (int i = 0; i < n; i++) ord[i] = &cs[i]; qsort(ord, n, sizeof(Case *), cmpw);
  for (int i0 = 0; i0 < n; ) {
    int i1 = i0; while (i1 < n && strcmp(ord[i1]->W, ord[i0]->W) == 0) i1++;
    const char *W = ord[i0]->W; int left = i1 - i0;
    for (int gi = 1; gi < argc && left > 0; gi++) {
      int psl = 0, p = 0; char kind = argv[gi][0]; p = atoi(argv[gi] + 1); psl = kind == 'P' ? 1 : kind == 'G' ? 2 : 0; sprintf(grp, "%c%d", kind, p);
      int prime = p > 1; for (int q = 2; q * q <= p; q++) if (p % q == 0) prime = 0;
      if (!prime) continue;   // sepsearch prints a SKIP line for such a group; not used with prime-field groups
      P = p; NG = 0; G = malloc(sizeof(M) * p * p * p * p + 16);
      for (int a = 0; a < p; a++) for (int b = 0; b < p; b++) for (int c = 0; c < p; c++) for (int d = 0; d < p; d++)
        if ((psl == 2 && ((a * d - b * c) % p + p) % p != 0) || ((a * d - b * c) % p + p) % p == 1) { M m = {a, b, c, d}; G[NG++] = m; }
      static M reps[64 * 64 + 4 * 64 + 8]; int nr = 0;
      for (int t = 0; t < p; t++) for (int dd = 1; dd < p; dd++) { if (psl != 2 && dd != 1) continue; M m = {0, (p - dd) % p, 1, t}; reps[nr++] = m; }
      if (psl == 2) for (int l = 1; l < p; l++) { M m = {l, 0, 0, l}; reps[nr++] = m; }
      for (int q = 0; q < p; q++) { M m = {1, q, 0, 1}; reps[nr++] = m; reps[nr++] = neg(m); }
      M I = {1, 0, 0, 1}, mI = neg(I);
      int scap = 4096, ns = 0; Sol *S = malloc(sizeof(Sol) * scap);
      for (int r = 0; r < nr; r++) { M A = reps[r], Ai = inv(A);
        for (int j = 0; j < NG; j++) { M B = G[j], Bi = inv(B); M w = ev(W, A, B, Ai, Bi);
          if (!(eq(w, I) || (psl == 1 && eq(w, mI)))) continue;
          if (ns == scap) { scap *= 2; S = realloc(S, sizeof(Sol) * scap); } S[ns].A = A; S[ns].B = B; S[ns].minus = !eq(w, I); ns++; } }
      for (int k = i0; k < i1; k++) { Case *c = ord[k]; if (c->done) continue;
        for (int s = 0; s < ns; s++) { M A = S[s].A, B = S[s].B, Ai = inv(A), Bi = inv(B);
          M U = ev(c->u, A, B, Ai, Bi), V = ev(c->v, A, B, Ai, Bi), Vi = inv(V);
          int cj = conjSL(U, V) || conjSL(U, Vi);
          if (psl == 1) cj = cj || conjSL(U, neg(V)) || conjSL(U, neg(Vi));
          if (!cj) { c->done = 1; left--; snprintf(c->out, sizeof c->out, "%s %s SEPARATED a=[%d,%d,%d,%d] b=[%d,%d,%d,%d] W=%s", c->name, grp, A.a, A.b, A.c, A.d, B.a, B.b, B.c, B.d, S[s].minus ? "-I" : "I"); break; } } }
      free(S); free(G);
    }
    i0 = i1;
  }
  for (int i = 0; i < n; i++) { if (cs[i].done) printf("%s\n", cs[i].out); else printf("%s ALL NOTFOUND\n", cs[i].name); }
  return 0;
}
