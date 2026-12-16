/* Round 49 twfam: round48_twfam_fastcert.c generalised to Z/P * Z/2 for P = 5 and P = 7 (research/round-49-twfam.md).
 * Differences to the Round 48 program (everything else is byte-for-byte the same logic):
 *  - a leading option -P7 switches the modulus to 7, the target to rho_7(c7) (c7 = theta_0(s_0) = round38 c0, length 22 in
 *    Z/7 * Z/2), the elliptic window to k = 0..2P-1 (period | 2P) and the finite quotients to five seeded random transitive
 *    actions of Z/7 * Z/2 (a = disjoint 7-cycles, b = disjoint transpositions; a^7 = b^2 = 1 and transitivity checked);
 *    without -P7 the program is the Round 48 program (same quotients, same seeds, same output apart from the header line);
 *  - a new box mode box23: half-plane u with |3n - m| + |m - 2n| <= K (the {2,3}-funnel of P = 7, Theorem R);
 *  - boxchi uses |2m - P n| <= K;
 *  - a leading option -B (base points only; research/round-49-twfam.md section 3): for every u and s only the base
 *    point k = 0 (s = +1) resp. k = 1 (s = -1) is examined (quotient filter, else exact evaluation); no Lemma G*, so
 *    this certifies nothing about other k.  By Lemma B every occurrence of a TYPE I coset is a base point, so this
 *    finds every type I (i)-coset that occurs in the box.  Output lines 'G m n s BASE k K ...'.
 * The iota-pairing (half-plane) needs theta(rho(c)) ~ rho(c)^-1 (theta: a -> a^-1, b -> b); this holds for c5 (R46) and
 * for c7 (checked in experiments/round49_twfam_p7theory.py).
 */
/* Round 48 twfam: fast Lemma G* certificates for EVERY orbit of a Theorem R box (research/round-48-twfam.md, section 2).
 *
 * For a word w (a member of W_t, or w_min of c5) and the basis (gam, dlt) of round46/47 (x = BX, y = BY in gam, dlt),
 * every half-plane primitive u = (m, n) of a box, and s = +-1, the orbit W_k = w'(g, h^s g^k), k in Z
 * (g = rho(gam_u), h = rho(dlt_u), Christoffel basis as in round47_twfam_xorbit.c) is certified as follows.
 *  - loxodromic g: Lemma G* (round-47-twfam.md section 4.1) with one admissible margin M per connector CLASS
 *    (connector type x signs; w' has only a handful of connector types, so the margins are computed once per class,
 *    not once per connector as in round47_twfam_xorbit.c).  This gives thresholds k0+, k0- such that for k >= k0+ and
 *    k <= -k0- the length is exactly sum_j |a_j + k d_j| ell + extra >= 2 ell (#twisted blocks) > TARGET, so there is
 *    no hit outside the window [-k0-, k0+].
 *  - every k of the window (and k = 0..9 for elliptic g, period | 10) is either SEPARATED by a finite quotient
 *    pi: Z/5 * Z/2 -> S_d (the cycle type of pi(W_k) differs from that of pi(rho(c5)), so W_k is not conjugate to
 *    rho(c5)^{+-1}), or evaluated exactly (syllable arithmetic) and tested for a hit (full cyclic comparison).
 *  - every CHK-th orbit is self-checked: all window k evaluated directly (a separated k must not be a hit) and the
 *    Lemma G* formula compared with the exact length at k0 and k0 + 1 in both directions.
 * The -u half-plane is covered by the iota-pairing (round-46-twfam.md section 3.1).
 *
 * usage:
 *   fastcert W BX BY box12  K NMIN NMAX [CHK]   half-plane u with |2n - m| + |m - n| <= K, NMIN <= n <= NMAX
 *   fastcert W BX BY boxchi K NMIN NMAX [CHK]   half-plane u with |2m - 5n| <= K, NMIN <= n <= NMAX
 *   fastcert W BX BY list FILE [CHK]            the u = (m, n) of the 'O m n ...' / 'G m n ...' lines of FILE
 * output: per orbit 'G m n s LOX k0- A k0+ B ell L filtered F direct D hits H' (or ELL / NOCERT), per hit
 * 'H m n s k len eps M=a,b,c,d' (as round47_twfam_xorbit.c), and a summary line.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int P = 5;                    /* Round 49: the modulus of Z/P * Z/2 (5 or 7) */
static const char *TWORD = "YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx";   /* c5 (P = 5) or c7 (P = 7) */

/* ---------------------------------------------------------------- Gbar elements: syllable lists, -1 = b, 1..4 = a^e */
typedef struct { int *v; long n, cap; } E;
static void ereserve(E *e, long need) {
    if (need > e->cap) { e->cap = need * 2 + 16; e->v = realloc(e->v, sizeof(int) * e->cap); }
}
static void eclear(E *e) { e->n = 0; }
static void epush(E *e, int s) {           /* right-multiply by one syllable, keeping the normal form */
    if (e->n > 0) {
        int t = e->v[e->n - 1];
        if (s == -1 && t == -1) { e->n--; return; }
        if (s != -1 && t != -1) { int r = (s + t) % P; if (r) e->v[e->n - 1] = r; else e->n--; return; }
    }
    ereserve(e, e->n + 1);
    e->v[e->n++] = s;
}
static void emul(E *dst, const E *src, int inv) {      /* dst *= src (or src^-1) */
    ereserve(dst, dst->n + src->n + 1);
    if (!inv) for (long i = 0; i < src->n; i++) epush(dst, src->v[i]);
    else for (long i = src->n - 1; i >= 0; i--) epush(dst, src->v[i] == -1 ? -1 : P - src->v[i]);
}
static void epow(E *dst, const E *g, long k) {         /* dst *= g^k */
    long a = k < 0 ? -k : k;
    for (long i = 0; i < a; i++) emul(dst, g, k < 0);
}
/* cyclic reduction: returns [lo, hi) of the cyclically reduced core in buf (a copy), possibly merging the ends */
static long ecyc(const E *e, int **out, long *outn) {
    static int *buf = NULL; static long cap = 0;
    if (e->n + 2 > cap) { cap = 2 * e->n + 16; buf = realloc(buf, sizeof(int) * cap); }
    memcpy(buf, e->v, sizeof(int) * e->n);
    long lo = 0, hi = e->n;                             /* [lo, hi) */
    while (hi - lo >= 2) {
        int f = buf[lo], l = buf[hi - 1];
        if (f == -1 && l == -1) { lo++; hi--; continue; }
        if (f != -1 && l != -1) {
            int r = (f + l) % P;
            hi--;
            if (r) { buf[lo] = r; break; }
            lo++;
            continue;
        }
        break;
    }
    *out = buf + lo; *outn = hi - lo;
    return (hi - lo >= 2) ? hi - lo : 0;               /* translation length (0 = elliptic) */
}
static long etlen(const E *e) { int *o; long n; return ecyc(e, &o, &n); }

/* reference: rho(c5) and its inverse as cyclic syllable sequences */
static int R5[64], R5i[64]; static long R5n = 0;
static void rho_str(E *e, const char *w) {
    eclear(e);
    for (const char *c = w; *c; c++) epush(e, *c == 'x' ? 1 : *c == 'X' ? P - 1 : -1);
}
static int is_rot(const int *a, const int *b, long n) {
    for (long r = 0; r < n; r++) {
        long i = 0;
        while (i < n && a[(r + i) % n] == b[i]) i++;
        if (i == n) return 1;
    }
    return 0;
}
static int hit_eps(const E *w) {                       /* +1: ~ rho(c5); -1: ~ rho(c5)^-1; 0: neither */
    int *o; long n;
    long t = ecyc(w, &o, &n);
    if (t != R5n) return 0;
    if (is_rot(o, R5, n)) return 1;
    if (is_rot(o, R5i, n)) return -1;
    return 0;
}

/* ---------------------------------------------------------------- free group words and the basis words */
static char *fred(const char *w) {                     /* free reduction */
    long n = strlen(w); char *s = malloc(n + 1); long t = 0;
    for (long i = 0; i < n; i++) {
        char c = w[i];
        if (t > 0 && s[t - 1] != c && (s[t - 1] ^ 32) == c) t--; else s[t++] = c;
    }
    s[t] = 0; return s;
}
static char *cycred(const char *w) {
    char *s = fred(w); long n = strlen(s), lo = 0, hi = n;
    while (hi - lo >= 2 && (s[lo] ^ 32) == s[hi - 1]) { lo++; hi--; }
    memmove(s, s + lo, hi - lo); s[hi - lo] = 0; return s;
}
static char *subst(const char *w, const char *X, const char *Y) {   /* w(X, Y) */
    long lx = strlen(X), ly = strlen(Y), n = strlen(w);
    char *buf = malloc(n * (lx > ly ? lx : ly) + 1); long t = 0;
    for (long i = 0; i < n; i++) {
        const char *s = (w[i] == 'x' || w[i] == 'X') ? X : Y; long l = (s == X) ? lx : ly;
        if (w[i] == 'x' || w[i] == 'y') { memcpy(buf + t, s, l); t += l; }
        else for (long j = l - 1; j >= 0; j--) buf[t++] = s[j] ^ 32;
    }
    buf[t] = 0;
    char *r = fred(buf); free(buf); return r;
}
/* lower Christoffel word of (p, q) >= 0 coprime by the lattice path below the segment (0,0)-(p,q) */
static char *chris(long p, long q) {
    char *w = malloc(p + q + 2);
    if (p == 1 && q == 0) { strcpy(w, "x"); return w; }
    if (p == 0 && q == 1) { strcpy(w, "y"); return w; }
    long i = 0, j = 0, t = 0;
    while (i + j < p + q) {
        if ((j + 1) * p <= i * q) { w[t++] = 'y'; j++; } else { w[t++] = 'x'; i++; }
    }
    w[t] = 0; return w;
}
static long egcd(long a, long b, long *x, long *y) {
    if (b == 0) { *x = 1; *y = 0; return a; }
    long x1, y1, g = egcd(b, a % b, &x1, &y1);
    *x = y1; *y = x1 - (a / b) * y1; return g;
}
/* basis (gam, dlt) for primitive u, as in round46_twfam_orbits.c: dlt = c(mL, nL), p nL - q mL = 1 */
static void basis(long m, long n, char **gam, char **dlt, long *dm, long *dn) {
    long p = m < 0 ? -m : m, q = n < 0 ? -n : n, mL, nL;
    if (p == 1 && q == 0) { *gam = chris(1, 0); *dlt = chris(0, 1); mL = 0; nL = 1; }
    else if (p == 0 && q == 1) { *gam = chris(0, 1); *dlt = chris(1, 0); mL = 1; nL = 0; }
    else {
        long a, b; egcd(p, q, &a, &b);                  /* a p + b q = 1 */
        /* want nL with p nL = 1 (mod q), 0 < nL <= q */
        nL = ((a % q) + q) % q; if (nL == 0) nL = q;
        mL = (p * nL - 1) / q;
        if (q == 1) { nL = 1; mL = p - 1; }
        *gam = chris(p, q); *dlt = chris(mL, nL);
    }
    *dm = mL; *dn = nL;
    for (int t = 0; t < 2; t++) {
        char *w = t ? *dlt : *gam;
        for (char *c = w; *c; c++) {
            if (m < 0 && (*c == 'x' || *c == 'X')) *c ^= 32;
            if (n < 0 && (*c == 'y' || *c == 'Y')) *c ^= 32;
        }
    }
    if (m < 0) *dm = -*dm;
    if (n < 0) *dn = -*dn;
}

/* ---------------------------------------------------------------- the orbit */
static char *WP;                     /* w' = w(BX, BY), cyclically reduced, letters x = gam, y = dlt */
static long pBX, qBX, pBY, qBY;      /* abelianisations of BX, BY in (gam, dlt) coordinates */
static E G, H, D, T, Wk;
static void eval_k(long k, int s) {  /* Wk = w'(G, H^s G^k) */
    eclear(&D); emul(&D, &H, s < 0); epow(&D, &G, k);
    eclear(&Wk);
    for (const char *c = WP; *c; c++) {
        if (*c == 'x') emul(&Wk, &G, 0); else if (*c == 'X') emul(&Wk, &G, 1);
        else if (*c == 'y') emul(&Wk, &D, 0); else emul(&Wk, &D, 1);
    }
}
static void setup_orbit(long m, long n, long *dm, long *dn) {
    char *gw, *dw; basis(m, n, &gw, &dw, dm, dn);
    rho_str(&G, gw); rho_str(&H, dw); free(gw); free(dw);
}

static int starts_with(const E *e, const E *p, long off) {   /* e[off .. off + |p|) == p */
    if (off < 0 || off + p->n > e->n) return 0;
    for (long i = 0; i < p->n; i++) if (e->v[off + i] != p->v[i]) return 0;
    return 1;
}
/* ================================================================ Round 48 additions */
/* twisted structure of w' (as in round47_twfam_xorbit.c): cyclically w' = prod_i gam^{A_i} dlt^{EP_i}, so that
 * W_k = prod_i g^{A_i + k DD_i} h^{s EP_i} with DD_i = [EP_{i-1} = 1] - [EP_i = -1] */
static long NB; static long *A_, *DD; static int *EP;
static long NT; static long *TW; static int *TYP; static long NTYPE; static long *TREP;
static void twisted_structure(void) {
    long n = strlen(WP), st = -1;
    for (long i = 0; i < n; i++) if (WP[i] == 'y' || WP[i] == 'Y') { st = i; break; }
    if (st < 0) { NB = 0; return; }
    A_ = malloc(sizeof(long) * n); DD = malloc(sizeof(long) * n); EP = malloc(sizeof(int) * n); NB = 0;
    long a = 0;
    for (long t = 1; t <= n; t++) {
        char c = WP[(st + t) % n];
        if (c == 'x') a++; else if (c == 'X') a--;
        else { A_[NB] = a; EP[NB] = (c == 'y') ? 1 : -1; NB++; a = 0; }
    }
    for (long i = 0; i < NB; i++) { int prev = EP[(i + NB - 1) % NB]; DD[i] = (prev == 1) - (EP[i] == -1); }
    NT = 0; TW = malloc(sizeof(long) * NB);
    for (long i = 0; i < NB; i++) if (DD[i]) TW[NT++] = i;
    /* connector types: connector j = h^{s EP[TW[j]]} prod_{TW[j] < t < TW[j+1]} g^{A_t} h^{s EP_t}; key = that sequence */
    TYP = malloc(sizeof(int) * (NT ? NT : 1)); TREP = malloc(sizeof(long) * (NT ? NT : 1)); NTYPE = 0;
    for (long j = 0; j < NT; j++) {
        long i = TW[j], inx = TW[(j + 1) % NT];
        int found = -1;
        for (long q = 0; q < NTYPE && found < 0; q++) {
            long jj = TREP[q], ii = TW[jj], iinx = TW[(jj + 1) % NT];
            long len1 = (inx - i + NB) % NB, len2 = (iinx - ii + NB) % NB;
            if (NT == 1) len1 = len2 = NB;
            if (len1 != len2 || EP[i] != EP[ii]) continue;
            int same = 1;
            for (long r = 1; r < len1 && same; r++) {
                long t1 = (i + r) % NB, t2 = (ii + r) % NB;
                if (A_[t1] != A_[t2] || EP[t1] != EP[t2]) same = 0;
            }
            if (same) found = (int)q;
        }
        if (found < 0) { TREP[NTYPE] = j; found = (int)NTYPE++; }
        TYP[j] = found;
    }
}

/* ---------------------------------------------------------------- finite quotients (filters) */
#define MAXD 40
typedef struct { int d; unsigned char a[MAXD], b[MAXD]; int ct[MAXD + 1]; } Rep;
static Rep REP[8]; static int NREP = 0;
typedef struct { unsigned char p[MAXD]; } Perm;
static inline void pmul(Perm *r, const Perm *x, const Perm *y, int d) { /* r = x then y (right action) */
    unsigned char t[MAXD]; for (int i = 0; i < d; i++) t[i] = y->p[x->p[i]]; memcpy(r->p, t, d);
}
static void pid(Perm *r, int d) { for (int i = 0; i < d; i++) r->p[i] = (unsigned char)i; }
static void pinv(Perm *r, const Perm *x, int d) { unsigned char t[MAXD]; for (int i = 0; i < d; i++) t[x->p[i]] = (unsigned char)i; memcpy(r->p, t, d); }
static void ctype(const Perm *x, int d, int *ct) {
    unsigned char seen[MAXD] = {0}; for (int i = 0; i <= d; i++) ct[i] = 0;
    for (int i = 0; i < d; i++) if (!seen[i]) { int l = 0, j = i; while (!seen[j]) { seen[j] = 1; j = x->p[j]; l++; } ct[l]++; }
}
static void pimage(Perm *r, const E *e, const Rep *R) {   /* image of a Gbar element given by its syllables */
    int d = R->d; Perm A, B, A2; pid(r, d);
    memcpy(A.p, R->a, d); memcpy(B.p, R->b, d);
    for (long i = 0; i < e->n; i++) {
        int s = e->v[i];
        if (s == -1) pmul(r, r, &B, d);
        else { pid(&A2, d); for (int t = 0; t < s; t++) pmul(&A2, &A2, &A, d); pmul(r, r, &A2, d); }
    }
}
static unsigned long long rng = 88172645463325252ULL;
static unsigned long long xr(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
/* random action: a = product of q disjoint 5-cycles, b = product of t disjoint transpositions, transitive check */
static int make_rep(Rep *R, int d, int q, int t) {
    int perm[MAXD]; R->d = d;
    for (int i = 0; i < d; i++) perm[i] = i;
    for (int i = d - 1; i > 0; i--) { int j = (int)(xr() % (unsigned long long)(i + 1)); int z = perm[i]; perm[i] = perm[j]; perm[j] = z; }
    for (int i = 0; i < d; i++) { R->a[i] = (unsigned char)i; R->b[i] = (unsigned char)i; }
    for (int c = 0; c < q; c++) for (int r = 0; r < P; r++) R->a[perm[P * c + r]] = (unsigned char)perm[P * c + (r + 1) % P];
    for (int i = d - 1; i > 0; i--) { int j = (int)(xr() % (unsigned long long)(i + 1)); int z = perm[i]; perm[i] = perm[j]; perm[j] = z; }
    for (int c = 0; c < t; c++) { R->b[perm[2 * c]] = (unsigned char)perm[2 * c + 1]; R->b[perm[2 * c + 1]] = (unsigned char)perm[2 * c]; }
    /* transitivity */
    unsigned char seen[MAXD] = {0}; int stack[MAXD], sp = 0, cnt = 1; seen[0] = 1; stack[sp++] = 0;
    while (sp) { int v = stack[--sp]; int nb[2] = {R->a[v], R->b[v]};
        for (int z = 0; z < 2; z++) if (!seen[nb[z]]) { seen[nb[z]] = 1; cnt++; stack[sp++] = nb[z]; } }
    return cnt == d;
}
static void rep_target(Rep *R) {            /* cycle type of pi(rho(c5)) */
    E c = {0}; rho_str(&c, TWORD);
    Perm Q; pimage(&Q, &c, R); ctype(&Q, R->d, R->ct); free(c.v);
}
static int rep_check(const Rep *R) {        /* a^5 = 1, b^2 = 1 */
    Perm A, B, X; int d = R->d; memcpy(A.p, R->a, d); memcpy(B.p, R->b, d);
    pid(&X, d); for (int t = 0; t < P; t++) pmul(&X, &X, &A, d);
    for (int i = 0; i < d; i++) if (X.p[i] != i) return 0;
    pmul(&X, &B, &B, d); for (int i = 0; i < d; i++) if (X.p[i] != i) return 0;
    return 1;
}

/* ---------------------------------------------------------------- the fast orbit certificate */
#define PMAX 64
static long TARGET = 34;
static long CHK = 0;                         /* self-check every CHK-th orbit (0 = never) */
static int BASEONLY = 0;                     /* Round 49: -B, base points only */
static long norb = 0, nell = 0, ncert = 0, nnocert = 0, nhit_total = 0, nwin_total = 0, nfilt_total = 0, ndirect_total = 0;
static long nchk = 0, nchkbad = 0, maxk0 = 0;
static long filt_by[8];
static void report_hit(long m, long n, int s, long k, long len, int eps, long dm, long dn) {
    long vx = s * dm + k * m, vy = s * dn + k * n;
    long xm = pBX * m + qBX * vx, xn = pBX * n + qBX * vy, ym = pBY * m + qBY * vx, yn = pBY * n + qBY * vy;
    printf("H %ld %ld %d %ld %ld %d M=%ld,%ld,%ld,%ld\n", m, n, s, k, len, eps, xm, ym, xn, yn);
    nhit_total++;
}
/* filter: returns -1 if some quotient separates W_k from rho(c5)^{+-1} (index of the first such quotient + 0..), else
 * NREP (no quotient separates) */
static Perm PG[8][2 * PMAX + 1], PH[8], PHi[8];
static int filter_k(long k, int s) {
    for (int r = 0; r < NREP; r++) {
        int d = REP[r].d; Perm X; pid(&X, d);
        for (long i = 0; i < NB; i++) {
            long e = A_[i] + k * DD[i];
            if (e > PMAX || e < -PMAX) return NREP + 1;     /* out of table: caller treats as 'not filtered' */
            pmul(&X, &X, &PG[r][e + PMAX], d);
            pmul(&X, &X, (s * EP[i] > 0) ? &PH[r] : &PHi[r], d);
        }
        int ct[MAXD + 1]; ctype(&X, d, ct);
        if (memcmp(ct, REP[r].ct, sizeof(int) * (d + 1))) { filt_by[r]++; return r; }
    }
    return NREP;
}
static void fast_orbit(long m, long n) {
    long dm, dn; setup_orbit(m, n, &dm, &dn);
    for (int s = 1; s >= -1; s -= 2) {
        norb++;
        int chk = CHK > 0 && (norb % CHK) == 0;
        /* conjugate g to a cyclically reduced Gc = r^-1 g r and h to Hc = r^-1 h r */
        E Gc = {0}, Hc = {0}, Rr = {0};
        {
            long lo = 0, hi = G.n;
            while (hi - lo >= 2) {
                int f = G.v[lo], l = G.v[hi - 1];
                if (f == -1 && l == -1) { lo++; hi--; continue; }
                if (f != -1 && l != -1 && (f + l) % P == 0) { lo++; hi--; continue; }
                break;
            }
            for (long i = 0; i < lo; i++) epush(&Rr, G.v[i]);
            eclear(&Gc); emul(&Gc, &Rr, 1); emul(&Gc, &G, 0); emul(&Gc, &Rr, 0);
            if (Gc.n >= 2 && Gc.v[0] != -1 && Gc.v[Gc.n - 1] != -1) {
                E t1 = {0}; epush(&t1, P - Gc.v[Gc.n - 1]);
                emul(&Rr, &t1, 0);
                eclear(&Gc); emul(&Gc, &Rr, 1); emul(&Gc, &G, 0); emul(&Gc, &Rr, 0);
                free(t1.v);
            }
            eclear(&Hc); emul(&Hc, &Rr, 1); emul(&Hc, &H, 0); emul(&Hc, &Rr, 0);
        }
        long ell = etlen(&Gc);
        int elliptic = (ell == 0);
        /* quotient images of Gc (all powers in [-PMAX, PMAX]) and Hc */
        for (int r = 0; r < NREP; r++) {
            int d = REP[r].d; Perm g1, gi;
            pimage(&g1, &Gc, &REP[r]); pinv(&gi, &g1, d);
            pid(&PG[r][PMAX], d);
            for (int e = 1; e <= PMAX; e++) { pmul(&PG[r][PMAX + e], &PG[r][PMAX + e - 1], &g1, d); pmul(&PG[r][PMAX - e], &PG[r][PMAX - e + 1], &gi, d); }
            pimage(&PH[r], &Hc, &REP[r]); pinv(&PHi[r], &PH[r], d);
        }
        if (BASEONLY) {                              /* Round 49: base point only (k = 0 for s = +1, k = 1 for s = -1) */
            long kb = (s == 1) ? 0 : 1; int nh = 0;
            int r = filter_k(kb, s);
            int direct = (r >= NREP) || chk;
            nwin_total++;
            if (r < NREP) nfilt_total++;
            if (elliptic) nell++;
            if (direct) {
                eval_k(kb, s); long t = etlen(&Wk); int he = hit_eps(&Wk);
                if (r >= NREP) ndirect_total++;
                if (he && r < NREP) { printf("FILTER-BUG %ld %ld %d k %ld\n", m, n, s, kb); nchkbad++; }
                if (he && r >= NREP) { report_hit(m, n, s, kb, t, he, dm, dn); nh++; }
                if (chk) nchk++;
            }
            printf("G %ld %ld %d BASE k %ld %s ell %ld filtered %d direct %d hits %d\n", m, n, s, kb, elliptic ? "ELL" : "LOX",
                   ell, r < NREP, (r >= NREP), nh);
            free(Gc.v); free(Hc.v); free(Rr.v);
            continue;
        }
        long klo, khi, k0[2] = {0, 0}, extra[2] = {0, 0}; int okdir[2] = {1, 1};
        long *Mj = NULL, *Tl = NULL;
        if (elliptic) { klo = 0; khi = 2 * P - 1; nell++; }
        else {
            /* connector elements, one per type */
            E *Cn = calloc(NTYPE, sizeof(E));
            for (long q = 0; q < NTYPE; q++) {
                long j = TREP[q], i = TW[j];
                emul(&Cn[q], &Hc, (s * EP[i]) < 0);
                for (long t = (i + 1) % NB; t != TW[(j + 1) % NT]; t = (t + 1) % NB) {
                    epow(&Cn[q], &Gc, A_[t]);
                    emul(&Cn[q], &Hc, (s * EP[t]) < 0);
                }
            }
            Mj = malloc(sizeof(long) * NT); Tl = malloc(sizeof(long) * NT);
            for (int di = 0; di < 2; di++) {
                int sd = di == 0 ? 1 : -1;
                long cM[64][2][2], cT[64][2][2]; /* cache by (type, sl, sr) */
                for (long q = 0; q < NTYPE && q < 64; q++) for (int a1 = 0; a1 < 2; a1++) for (int a2 = 0; a2 < 2; a2++) cM[q][a1][a2] = -2;
                extra[di] = 0;
                for (long j = 0; j < NT && okdir[di]; j++) {
                    long jn = (j + 1) % NT; int q = TYP[j];
                    int sl = (DD[TW[j]] > 0 ? 1 : -1) * sd, sr = (DD[TW[jn]] > 0 ? 1 : -1) * sd;
                    int il = sl > 0, ir = sr > 0;
                    if (q >= 64) { okdir[di] = 0; break; }
                    if (cM[q][il][ir] == -2) {
                        E pl = {0}, pr = {0}; epow(&pl, &Gc, sl); epow(&pr, &Gc, sr);
                        long M, found = 0;
                        for (M = 1; M <= Cn[q].n / ell + 12; M++) {
                            eclear(&T); epow(&T, &Gc, sl * M); emul(&T, &Cn[q], 0); epow(&T, &Gc, sr * M);
                            if (T.n >= 2 * ell && starts_with(&T, &pl, 0) && starts_with(&T, &pr, T.n - ell)) { found = 1; break; }
                        }
                        free(pl.v); free(pr.v);
                        cM[q][il][ir] = found ? M : -1; cT[q][il][ir] = found ? T.n : 0;
                    }
                    if (cM[q][il][ir] < 0) { okdir[di] = 0; break; }
                    Mj[j] = cM[q][il][ir]; Tl[j] = cT[q][il][ir];
                    extra[di] += Tl[j] - 2 * Mj[j] * ell;
                }
                if (!okdir[di]) continue;
                long kk = 0;
                for (long j = 0; j < NT; j++) {
                    long i = TW[j]; long jp = (j + NT - 1) % NT;
                    int sj = (DD[i] > 0 ? 1 : -1) * sd;
                    long need = Mj[jp] + Mj[j] - sj * A_[i], dd = labs(DD[i]);
                    long t = need <= 0 ? 0 : (need + dd - 1) / dd;
                    if (t > kk) kk = t;
                }
                k0[di] = kk;
            }
            for (long q = 0; q < NTYPE; q++) free(Cn[q].v);
            free(Cn);
            if (!okdir[0] || !okdir[1]) {
                printf("G %ld %ld %d LOX NOCERT dir+ %d dir- %d\n", m, n, s, okdir[0], okdir[1]);
                nnocert++; free(Mj); free(Tl); free(Gc.v); free(Hc.v); free(Rr.v);
                continue;
            }
            klo = -k0[1]; khi = k0[0];
            if (k0[0] > maxk0) maxk0 = k0[0];
            if (k0[1] > maxk0) maxk0 = k0[1];
        }
        /* the window: every k in [klo, khi] is either separated by a finite quotient or evaluated directly */
        int nh = 0; long nwin = 0, nf = 0, nd = 0;
        for (long k = klo; k <= khi; k++) {
            nwin++;
            int r = filter_k(k, s);
            int direct = (r >= NREP) || chk;
            if (r < NREP) nf++;
            if (direct) {
                eval_k(k, s); long t = etlen(&Wk); int he = hit_eps(&Wk);
                if (r >= NREP) nd++;
                if (he && r < NREP) { printf("FILTER-BUG %ld %ld %d k %ld\n", m, n, s, k); nchkbad++; }
                if (he && r >= NREP) { report_hit(m, n, s, k, t, he, dm, dn); nh++; }
            }
        }
        nwin_total += nwin; nfilt_total += nf; ndirect_total += nd;
        if (elliptic) {
            printf("G %ld %ld %d ELL win 0..%d filtered %ld direct %ld hits %d\n", m, n, s, 2 * P - 1, nf, nd, nh);
        } else {
            if (chk) {                               /* Lemma G* formula at and one beyond the threshold, both directions */
                nchk++;
                for (int di = 0; di < 2; di++) {
                    int sd = di == 0 ? 1 : -1;
                    for (long t = k0[di]; t <= k0[di] + 1; t++) {
                        long k = sd * t, f = extra[di];
                        for (long j = 0; j < NT; j++) f += labs(A_[TW[j]] + k * DD[TW[j]]) * ell;
                        eval_k(k, s); long tl = etlen(&Wk);
                        if (tl != f) { nchkbad++; printf("FORMULA-MISMATCH %ld %ld %d k %ld %ld %ld\n", m, n, s, k, tl, f); }
                    }
                }
            }
            printf("G %ld %ld %d LOX k0- %ld k0+ %ld ell %ld filtered %ld direct %ld hits %d\n", m, n, s, k0[1], k0[0], ell,
                   nf, nd, nh);
            ncert++;
        }
        free(Mj); free(Tl); free(Gc.v); free(Hc.v); free(Rr.v);
    }
}
static long gcdl(long a, long b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { long t = a % b; a = b; b = t; } return a; }
static void print_perm(const unsigned char *p, int d) { for (int i = 0; i < d; i++) printf("%s%d", i ? "," : "", p[i]); }
int main(int argc, char **argv) {
    /* Round 49: optional leading '-P7' (default P = 5, which reproduces round48_twfam_fastcert.c exactly) */
    while (argc > 1 && argv[1][0] == '-' && (argv[1][1] == 'P' || argv[1][1] == 'B')) {
        if (argv[1][1] == 'B') { BASEONLY = 1; argv++; argc--; continue; }
        P = atoi(argv[1] + 2); argv++; argc--;
        if (P != 5 && P != 7) { fprintf(stderr, "P must be 5 or 7\n"); return 1; }
        if (P == 7) TWORD = "xyXYXXXYXXXYXXXXYXXXYXXXYXyxxxxyxxxyxxxyxxx";   /* c7 = theta_0(s_0), round38 c0 */
    }
    if (argc < 6) { fprintf(stderr, "usage: see header\n"); return 1; }
    const char *W = argv[1], *BX = argv[2], *BY = argv[3], *mode = argv[4];
    {   E c = {0}; rho_str(&c, TWORD);
        int *o; long n; ecyc(&c, &o, &n); R5n = n;
        for (long i = 0; i < n; i++) R5[i] = o[i];
        for (long i = 0; i < n; i++) { int v = R5[n - 1 - i]; R5i[i] = v == -1 ? -1 : P - v; } }
    TARGET = R5n;
    char *w0 = subst(W, BX, BY); WP = cycred(w0); free(w0);
    pBX = qBX = pBY = qBY = 0;
    for (const char *c = BX; *c; c++) { if (*c == 'x') pBX++; if (*c == 'X') pBX--; if (*c == 'y') qBX++; if (*c == 'Y') qBX--; }
    for (const char *c = BY; *c; c++) { if (*c == 'x') pBY++; if (*c == 'X') pBY--; if (*c == 'y') qBY++; if (*c == 'Y') qBY--; }
    for (long p = 1; p <= 60; p++) for (long q = 1; q <= 60; q++) {      /* Christoffel self-check (as in xorbit) */
        if (gcdl(p, q) != 1 || (p == 1 && q == 1)) continue;
        char *gw, *dw; long a, b; basis(p, q, &gw, &dw, &a, &b);
        if (p * b - q * a != 1 || (long)strlen(gw) != p + q) { fprintf(stderr, "basis self-check failed %ld %ld\n", p, q); return 2; }
        long ua = p - a, ub = q - b; char *uw = chris(ua, ub); char *cat = malloc(strlen(uw) + strlen(dw) + 1);
        strcpy(cat, uw); strcat(cat, dw);
        if (strcmp(cat, gw)) { fprintf(stderr, "Christoffel self-check failed %ld %ld\n", p, q); return 2; }
        free(gw); free(dw); free(uw); free(cat);
    }
    twisted_structure();
    if (P == 5) {
        /* finite quotients: R44's degree-15 action (certificates/round44_twfam_hp0_fill.txt) and seeded random actions */
        int X15[15] = {1,2,3,11,5,6,12,8,9,13,4,0,10,14,7}, Y15[15] = {9,1,10,4,3,5,7,6,8,0,2,11,12,14,13};
        REP[0].d = 15; for (int i = 0; i < 15; i++) { REP[0].a[i] = (unsigned char)X15[i]; REP[0].b[i] = (unsigned char)Y15[i]; }
        NREP = 1;
        int spec[][3] = {{16, 3, 7}, {21, 4, 9}, {12, 2, 5}, {25, 5, 11}};
        for (int z = 0; z < 4; z++) { while (!make_rep(&REP[NREP], spec[z][0], spec[z][1], spec[z][2])) ; NREP++; }
    } else {
        /* P = 7: five seeded random transitive actions of Z/7 * Z/2 (a = disjoint 7-cycles, b = disjoint transpositions) */
        NREP = 0;
        int spec[][3] = {{14, 2, 6}, {21, 3, 9}, {15, 2, 7}, {28, 4, 13}, {22, 3, 10}};
        for (int z = 0; z < 5; z++) { while (!make_rep(&REP[NREP], spec[z][0], spec[z][1], spec[z][2])) ; NREP++; }
    }
    for (int r = 0; r < NREP; r++) { if (!rep_check(&REP[r])) { fprintf(stderr, "rep %d fails a^P = b^2 = 1\n", r); return 3; } rep_target(&REP[r]); }
    printf("# round49 pcert (P = %d): |w'| = %ld (w in the basis gam, dlt), dlt-letters %ld, twisted blocks %ld, connector types %ld; "
           "target length %ld\n", P, (long)strlen(WP), NB, NT, NTYPE, TARGET);
    for (int r = 0; r < NREP; r++) {
        printf("# Q%d degree %d a=", r, REP[r].d); print_perm(REP[r].a, REP[r].d); printf(" b="); print_perm(REP[r].b, REP[r].d);
        printf(" ct(c%d)=", P); for (int l = 1; l <= REP[r].d; l++) if (REP[r].ct[l]) printf("%d^%d.", l, REP[r].ct[l]); printf("\n");
    }
    int argi = 5;
    if (!strcmp(mode, "list")) {
        const char *fn = argv[argi++]; if (argc > argi) CHK = atol(argv[argi++]);
        FILE *f = fopen(fn, "r"); if (!f) { perror(fn); return 1; }
        char line[1 << 16]; long nseen = 0, cap = 1024; long *seen = malloc(sizeof(long) * 2 * cap);
        while (fgets(line, sizeof line, f)) {
            if (line[0] != 'O' && line[0] != 'G') continue;
            long m, n; if (sscanf(line + 1, "%ld %ld", &m, &n) != 2) continue;
            int dup = 0; for (long i = 0; i < nseen; i++) if (seen[2 * i] == m && seen[2 * i + 1] == n) { dup = 1; break; }
            if (dup) continue;
            if (nseen == cap) { cap *= 2; seen = realloc(seen, sizeof(long) * 2 * cap); }
            seen[2 * nseen] = m; seen[2 * nseen + 1] = n; nseen++;
            fast_orbit(m, n);
        }
        fclose(f);
    } else {
        int is12 = !strcmp(mode, "box12"), is23 = !strcmp(mode, "box23");
        if (!is12 && !is23 && strcmp(mode, "boxchi")) { fprintf(stderr, "unknown mode\n"); return 1; }
        long K = atol(argv[argi]), NMIN = atol(argv[argi + 1]), NMAX = atol(argv[argi + 2]); argi += 3;
        if (argc > argi) CHK = atol(argv[argi++]);
        long nu = 0;
        for (long n = NMIN; n <= NMAX; n++) {
            long mlo, mhi;
            if (is12) { mlo = -2 * K - 2; mhi = 2 * K + 2; }
            else if (is23) { mlo = 2 * n - K - 2; mhi = 3 * n + K + 2; }
            else { mlo = (P * n - K) / 2 - 2; mhi = (P * n + K) / 2 + 2; }
            for (long m = mlo; m <= mhi; m++) {
                if (n < 0 || (n == 0 && m <= 0) || gcdl(m, n) != 1) continue;
                if (is12) { if (labs(2 * n - m) + labs(m - n) > K) continue; }
                else if (is23) { if (labs(3 * n - m) + labs(m - 2 * n) > K) continue; }
                else if (labs(2 * m - P * n) > K) continue;
                nu++;
                fast_orbit(m, n);
            }
        }
        printf("# box %s K=%ld n=%ld..%ld: primitive u (half-plane) %ld\n", mode, K, NMIN, NMAX, nu);
    }
    if (BASEONLY) printf("# BASE POINTS ONLY (-B): no orbit is certified; only k = 0 (s = +1) and k = 1 (s = -1) were examined\n");
    printf("# summary: orbits %ld (elliptic %ld, certified loxodromic %ld, NOCERT %ld); window k-values %ld, separated by a "
           "quotient %ld (", norb, nell, ncert, nnocert, nwin_total, nfilt_total);
    for (int r = 0; r < NREP; r++) printf("%sQ%d %ld", r ? ", " : "", r, filt_by[r]);
    printf("), evaluated directly %ld; max k0 %ld; hits (length %ld, ~ rho(c%d)^{+-1}) %ld; self-checks %ld orbits, %ld failures\n",
           ndirect_total, maxk0, TARGET, P, nhit_total, nchk, nchkbad);
    return 0;
}
