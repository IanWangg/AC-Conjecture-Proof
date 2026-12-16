/* Round 46 twfam: lengths along the Dehn-twist orbits of Theorem R (research/round-46-twfam.md, section 2).
 *
 * For a cyclic word w with v = ab(w) primitive, fix a basis (gam, dlt) of F2 with ab(gam) = v; BX, BY are the words
 * beta^{-1}(x), beta^{-1}(y) over x, X, y, Y (x = gam, y = dlt), so that x = BX(gam, dlt), y = BY(gam, dlt).
 * For every primitive u with ||B u||_1 = |2n - m| + |m - n| <= K (mode 12) or with |2m - 5n| <= K and |n| <= NMAX
 * (mode chi), take the Christoffel basis (gam_u, dlt_u) (ab gam_u = u), g = rho(gam_u), h = rho(dlt_u), and for
 * s = +1, -1 and k = -KM..KM the automorphism Psi_k: gam -> gam_u, dlt -> dlt_u^s gam_u^k.  The cosets Sigma Psi_k
 * (k in Z, s = +-1) are all cosets with ab Psi(w) = u (Theorem R).  W_k = rho Psi_k (w), printed: its translation length.
 *
 * usage: round46_twfam_orbits WORD BX BY MODE K KM NMAX [NMIN]   (MODE 12, chi, or chih = half-plane certificate mode;
 *        chif = chih box with the fast (i)-hit test: W_0 for every orbit, k in [-KM, KM] only for W_0-hits, printed
 *        as rows 'O m n s l_-KM .. l_KM CONST|VAR ELL|LOX HIT ..' like mode 12)
 * output lines: O m n s len_{-KM} ... len_{KM} CONST|VAR   (CONST = all 2KM+1 lengths equal)
 * Independent of the Round 45 code (own normal forms); cross-checked against round46_twfam_gbar.py.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int *s; int n, cap; } G;   /* syllables: 0 = b, 1..4 = a^e */

static void gpush(G *g, int s) {
    if (s == 0) {
        if (g->n > 0 && g->s[g->n - 1] == 0) { g->n--; return; }
    } else if (g->n > 0 && g->s[g->n - 1] != 0) {
        int e = (g->s[g->n - 1] + s) % 5;
        if (e) g->s[g->n - 1] = e; else g->n--;
        return;
    }
    if (g->n == g->cap) { g->cap = g->cap ? 2 * g->cap : 64; g->s = realloc(g->s, sizeof(int) * g->cap); }
    g->s[g->n++] = s;
}
static void gclear(G *g) { g->n = 0; }
static void gappend(G *dst, const G *src, int inverse) {
    if (!inverse) for (int i = 0; i < src->n; i++) gpush(dst, src->s[i]);
    else for (int i = src->n - 1; i >= 0; i--) gpush(dst, src->s[i] ? 5 - src->s[i] : 0);
}
static void gcopy(G *dst, const G *src) { gclear(dst); gappend(dst, src, 0); }

/* translation length: cyclically reduce a copy */
static long tlen(const G *g) {
    long i = 0, j = g->n - 1;
    static int *buf = NULL; static long bcap = 0;
    if (g->n > bcap) { bcap = 2 * g->n + 16; buf = realloc(buf, sizeof(int) * bcap); }
    memcpy(buf, g->s, sizeof(int) * g->n);
    while (j - i + 1 >= 2) {
        int f = buf[i], l = buf[j];
        if (f == 0 && l == 0) { i++; j--; continue; }
        if (f != 0 && l != 0) {
            int e = (f + l) % 5;
            if (e) { buf[i] = e; j--; break; }   /* a^f ... a^l ~ a^{f+l} ... : rest alternates */
            i++; j--; continue;
        }
        break;
    }
    long len = j - i + 1;
    return len >= 2 ? len : 0;
}

/* cyclic normal form core of g into out (as syllables); returns length */
static long cyccore(const G *g, int *out) {
    long i = 0, j = g->n - 1;
    int *buf = out; memcpy(buf, g->s, sizeof(int) * g->n);
    while (j - i + 1 >= 2) {
        int f = buf[i], l = buf[j];
        if (f == 0 && l == 0) { i++; j--; continue; }
        if (f != 0 && l != 0) { int e = (f + l) % 5; if (e) { buf[i] = e; j--; break; } i++; j--; continue; }
        break;
    }
    long len = j - i + 1;
    memmove(buf, buf + i, sizeof(int) * (len > 0 ? len : 0));
    return len;
}
static int key1[64], key2[64], keyn = 0;   /* a-exponent necklaces of rho(c5) and rho(c5)^-1 */
static int hitkey(const G *g) {           /* +1 if g ~ rho(c5), -1 if g ~ rho(c5)^-1, 0 otherwise */
    static int *buf = NULL; static long cap = 0;
    if (g->n + 4 > cap) { cap = 2 * g->n + 64; buf = realloc(buf, sizeof(int) * cap); }
    long len = cyccore(g, buf);
    if (len != 2 * keyn) return 0;
    int ex[64], k = 0;
    for (long t = 0; t < len; t++) if (buf[t]) ex[k++] = buf[t];
    if (k != keyn) return 0;
    for (int r = 0; r < k; r++) {
        int ok1 = 1, ok2 = 1;
        for (int t = 0; t < k; t++) { if (ex[(r + t) % k] != key1[t]) ok1 = 0; if (ex[(r + t) % k] != key2[t]) ok2 = 0; }
        if (ok1) return 1; if (ok2) return -1;
    }
    return 0;
}
static void rho_word(G *g, const char *w, int len) {
    gclear(g);
    for (int i = 0; i < len; i++) gpush(g, (w[i] == 'x') ? 1 : (w[i] == 'X') ? 4 : 0);
}

/* evaluate word over x,X,y,Y at (A, B) */
static void evalw(G *out, const char *w, const G *A, const G *B) {
    gclear(out);
    for (const char *c = w; *c; c++) {
        if (*c == 'x') gappend(out, A, 0); else if (*c == 'X') gappend(out, A, 1);
        else if (*c == 'y') gappend(out, B, 0); else gappend(out, B, 1);
    }
}

/* Christoffel pair for m, n >= 0 coprime: c (ab = (m,n)) and d, basis; c(mediant) = c(U) c(L) */
static char *cw, *dw; static int cwcap = 0;
static void christoffel_pair(long m, long n, int *clen, int *dlen) {
    if (cwcap < m + n + 4) { cwcap = 2 * (m + n) + 16; cw = realloc(cw, cwcap); dw = realloc(dw, cwcap); }
    if (m == 1 && n == 0) { strcpy(cw, "x"); strcpy(dw, "y"); *clen = *dlen = 1; return; }
    if (m == 0 && n == 1) { strcpy(cw, "y"); strcpy(dw, "x"); *clen = *dlen = 1; return; }
    static char *Lw, *Uw, *Mw; static int lcap = 0;
    if (lcap < m + n + 4) { lcap = 2 * (m + n) + 16; Lw = realloc(Lw, lcap); Uw = realloc(Uw, lcap); Mw = realloc(Mw, lcap); }
    long Lm = 0, Ln = 1, Um = 1, Un = 0;
    strcpy(Lw, "y"); strcpy(Uw, "x");
    for (;;) {
        long Mm = Lm + Um, Mn = Ln + Un;
        strcpy(Mw, Uw); strcat(Mw, Lw);
        if (Mm == m && Mn == n) { strcpy(cw, Mw); strcpy(dw, Lw); *clen = strlen(cw); *dlen = strlen(dw); return; }
        if (m * Mn > Mm * n) { Lm = Mm; Ln = Mn; strcpy(Lw, Mw); }
        else { Um = Mm; Un = Mn; strcpy(Uw, Mw); }
    }
}
/* direct construction (mode chih): c(m,n)_i = y iff floor(i n/N) > floor((i-1) n/N), N = m + n; the left parent
 * (mL, nL) solves m nL - n mL = 1 (nL = m^-1 mod n); d = c(mL, nL).  Same words as christoffel_pair (checked at start). */
static void chw_direct(char *out, long m, long n) {
    long N = m + n;
    for (long i = 1; i <= N; i++) out[i - 1] = ((i * n) / N > ((i - 1) * n) / N) ? 'y' : 'x';
    out[N] = 0;
}
static long modinv(long a, long mod) {   /* a^-1 mod mod, gcd = 1, mod >= 2 */
    long t = 0, nt = 1, r = mod, nr = a % mod;
    while (nr) { long q = r / nr, tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; }
    return t < 0 ? t + mod : t;
}
static void christoffel_fast(long m, long n, int *clen, int *dlen) {
    if (cwcap < m + n + 4) { cwcap = 2 * (m + n) + 16; cw = realloc(cw, cwcap); dw = realloc(dw, cwcap); }
    if (m == 1 && n == 0) { strcpy(cw, "x"); strcpy(dw, "y"); *clen = *dlen = 1; return; }
    if (m == 0 && n == 1) { strcpy(cw, "y"); strcpy(dw, "x"); *clen = *dlen = 1; return; }
    long mL, nL;
    if (n == 1) { mL = m - 1; nL = 1; }
    else { nL = modinv(m, n); mL = (m * nL - 1) / n; }
    chw_direct(cw, m, n); chw_direct(dw, mL, nL);
    *clen = (int)(m + n); *dlen = (int)(mL + nL);
}
static void signw(char *w, int len, int sm, int sn) {
    for (int i = 0; i < len; i++) {
        if (sm < 0 && (w[i] == 'x' || w[i] == 'X')) w[i] = (w[i] == 'x') ? 'X' : 'x';
        if (sn < 0 && (w[i] == 'y' || w[i] == 'Y')) w[i] = (w[i] == 'y') ? 'Y' : 'y';
    }
}
static long gcdl(long a, long b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { long t = a % b; a = b; b = t; } return a; }

int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: %s WORD BX BY MODE K KM NMAX\n", argv[0]); return 1; }
    const char *W = argv[1], *BX = argv[2], *BY = argv[3];
    int mode12 = !strcmp(argv[4], "12");
    long K = atol(argv[5]); int KM = atoi(argv[6]); long NMAX = atol(argv[7]);
    int fast = 0;
    if (KM < 0) { fast = 1; KM = 1; }   /* FAST: k = 0, and k = +-1 only when W_0 ~ rho(c5)^{+-1}; half-plane of u */
    long nfastvar = 0, nfastskip = 0;
    G g = {0}, h = {0}, hs = {0}, gk = {0}, D = {0}, X = {0}, Y = {0}, Wk = {0};
    {   /* keys of rho(c5)^{+-1} */
        const char *c5 = "YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx";
        G c = {0}; rho_word(&c, c5, strlen(c5));
        int *buf = malloc(sizeof(int) * (c.n + 4)); long len = cyccore(&c, buf);
        for (long t = 0; t < len; t++) if (buf[t]) key1[keyn++] = buf[t];
        /* canonical: store as is; inverse necklace: reversed, negated */
        for (int t = 0; t < keyn; t++) key2[t] = 5 - key1[keyn - 1 - t];
        free(buf);
    }
    int chif = !strcmp(argv[4], "chif");
    if (!strcmp(argv[4], "chih") || chif) {
        /* mode chih: half-plane (n > 0, or n = 0 and m > 0), NMIN <= n <= NMAX, |2m - 5n| <= K.  Elliptic g: orbit has
         * <= 5 cosets, skipped.  Loxodromic: lengths at k = 0, 1, -1, 2, -2, ... (|k| <= KM) until two differ
         * (certifies alternative (B) of Theorem G); orbits equal on the whole window are printed "C ... CONSTWIN". */
        long NMIN = argc > 8 ? atol(argv[8]) : 0;
        for (long mm = 0; mm <= 400; mm++) for (long nn = 0; nn <= 60; nn++) {   /* self-check of christoffel_fast */
            if ((mm == 0 && nn == 0) || gcdl(mm, nn) != 1) continue;
            int a1, b1, a2, b2; christoffel_pair(mm, nn, &a1, &b1);
            char *c1 = strdup(cw), *d1 = strdup(dw);
            christoffel_fast(mm, nn, &a2, &b2);
            if (strcmp(c1, cw) || strcmp(d1, dw)) { fprintf(stderr, "christoffel_fast mismatch %ld %ld\n", mm, nn); return 2; }
            free(c1); free(d1);
        }
        long nu = 0, nel = 0, nvar = 0, ncw = 0, maxk = 0;
        for (long n = NMIN; n <= NMAX; n++) {
            long mlo = (5 * n - K + 1) / 2 - 1, mhi = (5 * n + K) / 2 + 1;
            for (long m = mlo; m <= mhi; m++) {
                if (labs(2 * m - 5 * n) > K) continue;
                if (n == 0 && m <= 0) continue;
                if (gcdl(m, n) != 1) continue;
                nu++;
                int cl, dl;
                christoffel_fast(labs(m), labs(n), &cl, &dl);
                signw(cw, cl, m < 0 ? -1 : 1, n < 0 ? -1 : 1);
                signw(dw, dl, m < 0 ? -1 : 1, n < 0 ? -1 : 1);
                rho_word(&g, cw, cl); rho_word(&h, dw, dl);
                if (tlen(&g) == 0) { nel++; continue; }
                if (chif) {   /* fast (i)-hit test; elliptic orbits (<= 5 cosets) were skipped above */
                    for (int s = 1; s >= -1; s -= 2) {
                        gclear(&D); gappend(&D, &h, s < 0);                      /* k = 0: D = h^s */
                        evalw(&X, BX, &g, &D); evalw(&Y, BY, &g, &D); evalw(&Wk, W, &X, &Y);
                        long l00 = tlen(&Wk);
                        if (!((l00 == 2 * keyn) && hitkey(&Wk))) { nvar++; continue; }   /* not a W_0-hit */
                        long lens[201]; int hits[201];
                        for (int kk = 0; kk <= 2 * KM; kk++) {
                            int k = kk - KM;
                            gclear(&D); gappend(&D, &h, s < 0);
                            for (int t = 0; t < abs(k); t++) gappend(&D, &g, k < 0);
                            evalw(&X, BX, &g, &D); evalw(&Y, BY, &g, &D);
                            evalw(&Wk, W, &X, &Y);
                            lens[kk] = tlen(&Wk);
                            hits[kk] = (lens[kk] == 2 * keyn) ? hitkey(&Wk) : 0;
                        }
                        int cst = 1;
                        for (int kk = 1; kk <= 2 * KM; kk++) if (lens[kk] != lens[0]) cst = 0;
                        if (cst) ncw++; else maxk++;
                        printf("O %ld %ld %d", m, n, s);
                        for (int kk = 0; kk <= 2 * KM; kk++) printf(" %ld", lens[kk]);
                        printf(" %s LOX", cst ? "CONST" : "VAR");
                        for (int kk = 0; kk <= 2 * KM; kk++) if (hits[kk]) printf(" HIT k=%d eps=%d", kk - KM, hits[kk]);
                        printf("\n");
                    }
                    continue;
                }
                for (int s = 1; s >= -1; s -= 2) {
                    long l0 = -1; int varied = 0; long kused = 0;
                    for (int kk = 0; kk <= 2 * KM && !varied; kk++) {
                        int k = (kk == 0) ? 0 : ((kk % 2) ? (kk + 1) / 2 : -(kk / 2));   /* 0, 1, -1, 2, -2, ... */
                        gclear(&D); gappend(&D, &h, s < 0);
                        for (int t = 0; t < abs(k); t++) gappend(&D, &g, k < 0);
                        evalw(&X, BX, &g, &D); evalw(&Y, BY, &g, &D);
                        evalw(&Wk, W, &X, &Y);
                        long l = tlen(&Wk);
                        if (kk == 0) l0 = l; else if (l != l0) { varied = 1; kused = abs(k); }
                    }
                    if (varied) { nvar++; if (kused > maxk) maxk = kused; }
                    else { ncw++; printf("C %ld %ld %d %ld CONSTWIN\n", m, n, s, l0); }
                }
            }
            if (n % 500 == 0) { printf("# progress n=%ld u=%ld ell=%ld var=%ld constwin=%ld\n", n, nu, nel, nvar, ncw); fflush(stdout); }
        }
        if (chif)
            printf("# chif K=%ld n=%ld..%ld KM=%d: primitive u (half-plane) %ld, elliptic %ld, loxodromic orbits with W_0 not ~ "
                   "rho(c5)^{+-1}: %ld; W_0-hit orbits non-constant on [-KM, KM]: %ld, constant on [-KM, KM]: %ld\n",
                   K, NMIN, NMAX, KM, nu, nel, nvar, maxk, ncw);
        else
        printf("# chih K=%ld n=%ld..%ld KM=%d: primitive u (half-plane) %ld, elliptic %ld, loxodromic orbits non-constant %ld "
               "(max |k| needed %ld), constant on the window %ld\n", K, NMIN, NMAX, KM, nu, nel, nvar, maxk, ncw);
        return 0;
    }
    long nell = 0, nhit = 0;
    long norb = 0, nconst = 0;
    /* mode 12: u = B^{-1}(p, q) = (p + 2q, p + q) with |p| + |q| <= K, so |m| <= 2K and |n| <= K */
    long RM = mode12 ? 2 * K : (K + 5 * NMAX), RN = mode12 ? K : NMAX;
    for (long m = -RM; m <= RM; m++) for (long n = -RN; n <= RN; n++) {
        if (gcdl(m, n) != 1) continue;
        if (fast && (n < 0 || (n == 0 && m < 0))) continue;   /* iota-pairing: u and -u give the same lengths and hits */
        if (mode12) { if (labs(2 * n - m) + labs(m - n) > K) continue; }
        else { if (labs(2 * m - 5 * n) > K || labs(n) > NMAX) continue; }
        int cl, dl;
        christoffel_pair(labs(m), labs(n), &cl, &dl);
        signw(cw, cl, m < 0 ? -1 : 1, n < 0 ? -1 : 1);
        signw(dw, dl, m < 0 ? -1 : 1, n < 0 ? -1 : 1);
        rho_word(&g, cw, cl); rho_word(&h, dw, dl);
        int ell = (tlen(&g) == 0);
        for (int s = 1; s >= -1; s -= 2) {
            long lens[201]; int hits[201];
            for (int t = 0; t < 201; t++) { lens[t] = -2; hits[t] = 0; }
            for (int kk = 0; kk <= 2 * KM; kk++) {
                int k = (kk == 0) ? 0 : ((kk % 2) ? (kk + 1) / 2 : -(kk / 2));   /* 0, 1, -1, 2, -2, ... */
                if (fast && k != 0 && !hits[KM]) { lens[k + KM] = -1; hits[k + KM] = 0; continue; }
                /* D = h^s g^k */
                gclear(&D); gappend(&D, &h, s < 0);
                for (int t = 0; t < abs(k); t++) gappend(&D, &g, k < 0);
                evalw(&X, BX, &g, &D); evalw(&Y, BY, &g, &D);
                evalw(&Wk, W, &X, &Y);
                lens[k + KM] = tlen(&Wk);
                hits[k + KM] = (lens[k + KM] == 2 * keyn) ? hitkey(&Wk) : 0;
            }
            int cst = 1;
            for (int k = 1; k <= 2 * KM; k++) if (lens[k] != lens[0]) cst = 0;
            if (fast) {   /* in fast mode only W_0-hits are tested for constancy */
                if (!hits[KM]) { cst = 0; nfastskip++; }
                else if (!cst) nfastvar++;
                if (!hits[KM]) continue;   /* do not print non-hit orbits in fast mode */
            }
            norb++; if (cst) nconst++; if (ell) nell++;
            printf("O %ld %ld %d", m, n, s);
            for (int k = 0; k <= 2 * KM; k++) printf(" %ld", lens[k]);
            printf(" %s %s", cst ? "CONST" : "VAR", ell ? "ELL" : "LOX");
            for (int k = 0; k <= 2 * KM; k++) if (hits[k]) { printf(" HIT k=%d eps=%d", k - KM, hits[k]); nhit++; }
            printf("\n");
        }
    }
    printf("# orbits %ld const %ld elliptic %ld necklace-hits %ld\n", norb, nconst, nell, nhit);
    if (fast) printf("# FAST: orbits with W_0 not ~ rho(c5)^{+-1}: %ld; W_0-hit orbits non-constant on k in {-1,0,1}: %ld\n", nfastskip, nfastvar);
    return 0;
}
