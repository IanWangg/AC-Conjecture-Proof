/* Round 47 twfam: (1) independent re-check of Theorem R orbit rows printed by round46_twfam_orbits.c, and
 * (2) Lemma G* (an effective Theorem G): an explicit threshold k0 beyond which the length along a twist orbit is
 * exactly affine, hence an explicit, complete list of the (i)-hits of every orbit in a box
 * (research/round-47-twfam.md, sections 1 and 3).
 *
 * Written independently of round46_twfam_orbits.c: own syllable arithmetic in Gbar = Z/5 * Z/2, Christoffel words by
 * the lattice-path rule, the partner word d = c(mL, nL) by the extended Euclidean algorithm, evaluation through the
 * reduced word w' = w(BX, BY) in the basis (gam, dlt), hits by comparing full cyclic syllable sequences.
 *
 * Orbit: for primitive u = (m, n), gam_u = c(|m|,|n|) (letters inverted where m or n < 0), dlt_u = c(mL, nL) likewise,
 * g = rho(gam_u), h = rho(dlt_u), W_k = w'(g, h^s g^k), s = +-1 (the convention of round46_twfam_orbits.c).
 *
 * usage:
 *   xorbit W BX BY check FILE            re-check every row 'O m n s l_-KM .. l_KM ...' of FILE (lengths, entries -1
 *                                        skipped, and the HIT k=.. eps=.. flags); prints mismatches and a summary
 *   xorbit W BX BY cert12 K [L]          Lemma G* on every orbit with ||B u||_1 = |2n - m| + |m - n| <= K (all u)
 *   xorbit W BX BY certchi K NMAX [L]    Lemma G* on every orbit with |2m - 5n| <= K, |n| <= NMAX (all u)
 *   xorbit W BX BY orbit m n s KLO KHI   lengths and hits of one orbit for KLO <= k <= KHI
 *   xorbit W BX BY chif K NMIN NMAX      independent full re-run of a chif box (rows for the W_0-hit orbits)
 *   xorbit W BX BY certlist FILE [L]     Lemma G* on the orbits u = (m, n) of the 'O' rows of FILE (both s)
 *   (L = target length, default 34 = ||rho(c5)||; a hit is W_k ~ rho(c5)^{+-1})
 * cert output: per orbit 'G m n s ELL|LOX k0- k0+ slope minlen nhits' and per hit 'H m n s k len eps M=a,b,c,d'
 * (M = matrix with columns ab psi(x), ab psi(y) of psi_k: gam -> gam_u, dlt -> dlt_u^s gam_u^k, x = BX, y = BY).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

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
        if (s != -1 && t != -1) { int r = (s + t) % 5; if (r) e->v[e->n - 1] = r; else e->n--; return; }
    }
    ereserve(e, e->n + 1);
    e->v[e->n++] = s;
}
static void emul(E *dst, const E *src, int inv) {      /* dst *= src (or src^-1) */
    ereserve(dst, dst->n + src->n + 1);
    if (!inv) for (long i = 0; i < src->n; i++) epush(dst, src->v[i]);
    else for (long i = src->n - 1; i >= 0; i--) epush(dst, src->v[i] == -1 ? -1 : 5 - src->v[i]);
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
            int r = (f + l) % 5;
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
    for (const char *c = w; *c; c++) epush(e, *c == 'x' ? 1 : *c == 'X' ? 4 : -1);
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

/* ---------------------------------------------------------------- mode check */
static int mode_check(const char *fn) {
    FILE *f = fopen(fn, "r"); if (!f) { perror(fn); return 1; }
    char line[1 << 16]; long rows = 0, bad = 0, hitsC = 0, hitsMe = 0;
    while (fgets(line, sizeof line, f)) {
        if (line[0] != 'O' || line[1] != ' ') continue;
        long m, n; int s; long L[64]; int nl = 0;
        char *p = line + 2, *q;
        m = strtol(p, &q, 10); p = q; n = strtol(p, &q, 10); p = q; s = (int)strtol(p, &q, 10); p = q;
        for (;;) { long v = strtol(p, &q, 10); if (q == p) break; L[nl++] = v; p = q; }
        int KM = (nl - 1) / 2;
        int hitC[64] = {0};
        for (char *h = strstr(line, "HIT k="); h; h = strstr(h + 1, "HIT k=")) {
            int k, e; if (sscanf(h, "HIT k=%d eps=%d", &k, &e) == 2) { hitC[k + KM] = e; hitsC++; }
        }
        long dm, dn; setup_orbit(m, n, &dm, &dn);
        int ok = 1;
        for (int kk = 0; kk < nl; kk++) {
            if (L[kk] < 0) continue;
            eval_k(kk - KM, s);
            long t = etlen(&Wk); int he = hit_eps(&Wk);
            if (he) hitsMe++;
            if (t != L[kk] || he != hitC[kk]) ok = 0;
        }
        int ell = etlen(&G) == 0;
        if ((strstr(line, " ELL") != NULL) != ell) ok = 0;
        if (strstr(line, "CONST")) { int c = 1; for (int kk = 1; kk < nl; kk++) if (L[kk] != L[0]) c = 0; if (!c) ok = 0; }
        rows++;
        if (!ok) { bad++; printf("MISMATCH %s", line); }
    }
    fclose(f);
    printf("# xorbit check %s: %ld rows re-computed (all printed k), %ld mismatches; hit flags: file %ld, recomputed %ld\n",
           fn, rows, bad, hitsC, hitsMe);
    return bad != 0;
}

/* ---------------------------------------------------------------- Lemma G* */
/* twisted structure of w' = prod_i gam^{a_i} dlt^{e_i} (cyclic): block i = g^{a_i + k d_i}, then connector h^{s e_i} */
static long NB; static long *A_, *DD; static int *EP;
static void twisted_structure(void) {
    long n = strlen(WP), st = -1;
    for (long i = 0; i < n; i++) if (WP[i] == 'y' || WP[i] == 'Y') { st = i; break; }
    if (st < 0) { NB = 0; return; }
    A_ = malloc(sizeof(long) * n); DD = malloc(sizeof(long) * n); EP = malloc(sizeof(int) * n); NB = 0;
    long a = 0;
    for (long t = 1; t <= n; t++) {                     /* start just after the dlt-letter at st */
        char c = WP[(st + t) % n];
        if (c == 'x') a++; else if (c == 'X') a--;
        else { A_[NB] = a; EP[NB] = (c == 'y') ? 1 : -1; NB++; a = 0; }
    }
    for (long i = 0; i < NB; i++) {
        int prev = EP[(i + NB - 1) % NB];
        DD[i] = (prev == 1) - (EP[i] == -1);
    }
}
static int starts_with(const E *e, const E *p, long off) {   /* e[off .. off + |p|) == p */
    if (off + p->n > e->n) return 0;
    for (long i = 0; i < p->n; i++) if (e->v[off + i] != p->v[i]) return 0;
    return 1;
}
static long TARGET = 34;
static long nhit_total = 0;
static void report_hit(long m, long n, int s, long k, long len, int eps, long dm, long dn) {
    /* ab psi(x) = pBX u + qBX (s d + k u), ab psi(y) = pBY u + qBY (s d + k u) */
    long vx = s * dm + k * m, vy = s * dn + k * n;
    long xm = pBX * m + qBX * vx, xn = pBX * n + qBX * vy, ym = pBY * m + qBY * vx, yn = pBY * n + qBY * vy;
    printf("H %ld %ld %d %ld %ld %d M=%ld,%ld,%ld,%ld\n", m, n, s, k, len, eps, xm, ym, xn, yn);
    nhit_total++;
}
static long nell = 0, ncert = 0, nnocert = 0, nconst = 0;
static void cert_orbit(long m, long n) {
    long dm, dn; setup_orbit(m, n, &dm, &dn);
    for (int s = 1; s >= -1; s -= 2) {
        if (etlen(&G) == 0) {                            /* elliptic: g^r = 1, r | 10; W_{k+10} = W_k */
            long minl = -1; int nh = 0;
            for (long k = 0; k < 10; k++) {
                eval_k(k, s); long t = etlen(&Wk); int he = hit_eps(&Wk);
                if (minl < 0 || t < minl) minl = t;
                if (he) { report_hit(m, n, s, k, t, he, dm, dn); nh++; }
            }
            printf("G %ld %ld %d ELL period<=10 minlen %ld hits(k mod 10) %d\n", m, n, s, minl, nh);
            nell++;
            continue;
        }
        /* conjugate g to a cyclically reduced g~ = r^-1 g r: then W_k(g, h) ~ W_k(g~, r^-1 h r) */
        E Gc = {0}, Hc = {0}, Rr = {0};
        {
            long lo = 0, hi = G.n;                     /* strip matching ends: g = r g~ r^-1 (no merging needed?) */
            while (hi - lo >= 2) {
                int f = G.v[lo], l = G.v[hi - 1];
                if (f == -1 && l == -1) { lo++; hi--; continue; }
                if (f != -1 && l != -1 && (f + l) % 5 == 0) { lo++; hi--; continue; }
                break;
            }
            for (long i = 0; i < lo; i++) epush(&Rr, G.v[i]);   /* r = prefix */
            /* g~ = r^-1 g r */
            eclear(&Gc); emul(&Gc, &Rr, 1); emul(&Gc, &G, 0); emul(&Gc, &Rr, 0);
            /* if ends still merge (a^f ... a^l with f + l != 0), conjugate once more by the last syllable */
            if (Gc.n >= 2 && Gc.v[0] != -1 && Gc.v[Gc.n - 1] != -1) {
                E t1 = {0}; epush(&t1, 5 - Gc.v[Gc.n - 1]);   /* conjugate by a^-l: a^l (a^f X a^l) a^-l */
                emul(&Rr, &t1, 0);
                eclear(&Gc); emul(&Gc, &Rr, 1); emul(&Gc, &G, 0); emul(&Gc, &Rr, 0);
                free(t1.v);
            }
            eclear(&Hc); emul(&Hc, &Rr, 1); emul(&Hc, &H, 0); emul(&Hc, &Rr, 0);
        }
        long ell = Gc.n;                                 /* = ||g|| */
        if (NB == 0) { printf("G %ld %ld %d CONST (no dlt-letter)\n", m, n, s); nconst++; continue; }
        long nt = 0; for (long i = 0; i < NB; i++) if (DD[i]) nt++;
        if (nt == 0) { printf("G %ld %ld %d CONST (no twisted block)\n", m, n, s); nconst++; continue; }
        /* twisted block indices and connectors */
        long *tw = malloc(sizeof(long) * nt); long c = 0;
        for (long i = 0; i < NB; i++) if (DD[i]) tw[c++] = i;
        E *Cn = calloc(nt, sizeof(E));
        for (long j = 0; j < nt; j++) {                 /* connector after twisted block tw[j] */
            long i = tw[j];
            emul(&Cn[j], &Hc, (s * EP[i]) < 0);
            for (long t = (i + 1) % NB; t != tw[(j + 1) % nt]; t = (t + 1) % NB) {
                epow(&Cn[j], &Gc, A_[t]);
                emul(&Cn[j], &Hc, (s * EP[t]) < 0);
            }
        }
        long k0[2] = {0, 0}, extra[2] = {0, 0}, slope = 0; int okdir[2] = {1, 1};
        for (long j = 0; j < nt; j++) slope += labs(DD[tw[j]]) * ell;
        long *Mj = malloc(sizeof(long) * nt);
        for (int di = 0; di < 2; di++) {
            int sd = di == 0 ? 1 : -1;
            extra[di] = 0;
            for (long j = 0; j < nt && okdir[di]; j++) {
                long jn = (j + 1) % nt;
                int sl = (DD[tw[j]] > 0 ? 1 : -1) * sd, sr = (DD[tw[jn]] > 0 ? 1 : -1) * sd;
                E pl = {0}, pr = {0}; epow(&pl, &Gc, sl); epow(&pr, &Gc, sr);
                long M = Cn[j].n / ell + 2, found = 0;
                for (; M <= Cn[j].n / ell + 12; M++) {
                    eclear(&T); epow(&T, &Gc, sl * M); emul(&T, &Cn[j], 0); epow(&T, &Gc, sr * M);
                    if (T.n >= 2 * ell && starts_with(&T, &pl, 0) && starts_with(&T, &pr, T.n - ell)) { found = 1; break; }
                }
                free(pl.v); free(pr.v);
                if (!found) { okdir[di] = 0; break; }
                Mj[j] = M;
                extra[di] += T.n - 2 * M * ell;
            }
            if (!okdir[di]) continue;
            /* block tw[j] needs sign sj and |m_j| >= M_{j-1} + M_j: t >= (M_{j-1} + M_j - sj a_j) / |d_j| */
            long kk = 0;
            for (long j = 0; j < nt; j++) {
                long i = tw[j]; long jp = (j + nt - 1) % nt;
                int sj = (DD[i] > 0 ? 1 : -1) * sd;
                long need = Mj[jp] + Mj[j] - sj * A_[i], dd = labs(DD[i]);
                long t = need <= 0 ? 0 : (need + dd - 1) / dd;
                if (t > kk) kk = t;
            }
            k0[di] = kk;
        }
        free(Mj);
        if (!okdir[0] || !okdir[1]) {
            printf("G %ld %ld %d LOX NOCERT dir+ %d dir- %d\n", m, n, s, okdir[0], okdir[1]);
            nnocert++;
            for (long j = 0; j < nt; j++) free(Cn[j].v);
            free(Cn); free(tw); free(Gc.v); free(Hc.v); free(Rr.v);
            continue;
        }
        /* formula: ||W_k|| = sum_j |a_j + k d_j| ell + extra, for k >= k0+ (dir +) and k <= -k0- (dir -) */
        long minl = -1; int nh = 0; int fbad = 0;
        long klo = -k0[1], khi = k0[0];
        for (long k = klo; k <= khi; k++) {
            eval_k(k, s); long t = etlen(&Wk); int he = hit_eps(&Wk);
            if (minl < 0 || t < minl) minl = t;
            if (he) { report_hit(m, n, s, k, t, he, dm, dn); nh++; }
        }
        for (int di = 0; di < 2; di++) {                 /* formula check at the threshold and one step beyond, then
                                                            scan the affine range while the formula is <= TARGET */
            int sd = di == 0 ? 1 : -1;
            for (long t = k0[di]; ; t++) {
                long k = sd * t, f = extra[di];
                for (long j = 0; j < nt; j++) f += labs(A_[tw[j]] + k * DD[tw[j]]) * ell;
                if (t <= k0[di] + 1) { eval_k(k, s); if (etlen(&Wk) != f) fbad = 1; }
                if (f > TARGET && t > k0[di] + 1) break;
                if (f <= TARGET) {
                    eval_k(k, s); long tl = etlen(&Wk); int he = hit_eps(&Wk);
                    if (tl != f) fbad = 1;
                    if (minl < 0 || tl < minl) minl = tl;
                    if (he && t > k0[di]) { report_hit(m, n, s, k, tl, he, dm, dn); nh++; }
                }
            }
        }
        printf("G %ld %ld %d LOX k0- %ld k0+ %ld slope %ld minlen %ld hits %d%s\n", m, n, s, k0[1], k0[0], slope, minl, nh,
               fbad ? " FORMULA-MISMATCH" : "");
        if (fbad) nnocert++; else ncert++;
        for (long j = 0; j < nt; j++) free(Cn[j].v);
        free(Cn); free(tw); free(Gc.v); free(Hc.v); free(Rr.v);
    }
}
static long gcdl(long a, long b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { long t = a % b; a = b; b = t; } return a; }

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: see header\n"); return 1; }
    const char *W = argv[1], *BX = argv[2], *BY = argv[3], *mode = argv[4];
    {   E c = {0}; rho_str(&c, "YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx");
        int *o; long n; ecyc(&c, &o, &n); R5n = n;
        for (long i = 0; i < n; i++) R5[i] = o[i];
        for (long i = 0; i < n; i++) { int v = R5[n - 1 - i]; R5i[i] = v == -1 ? -1 : 5 - v; }
        /* canonical rotation of R5i is irrelevant: is_rot tries all rotations */ }
    char *w0 = subst(W, BX, BY); WP = cycred(w0); free(w0);
    pBX = qBX = pBY = qBY = 0;
    for (const char *c = BX; *c; c++) { if (*c == 'x') pBX++; if (*c == 'X') pBX--; if (*c == 'y') qBX++; if (*c == 'Y') qBX--; }
    for (const char *c = BY; *c; c++) { if (*c == 'x') pBY++; if (*c == 'X') pBY--; if (*c == 'y') qBY++; if (*c == 'Y') qBY--; }
    /* self-check of the lattice-path Christoffel words: c(p,q) = c(U) c(L) along the Stern-Brocot tree, p, q <= 60 */
    for (long p = 1; p <= 60; p++) for (long q = 1; q <= 60; q++) {
        if (gcdl(p, q) != 1 || (p == 1 && q == 1)) continue;
        char *gw, *dw; long a, b; basis(p, q, &gw, &dw, &a, &b);
        if (p * b - q * a != 1 || (long)strlen(gw) != p + q) { fprintf(stderr, "basis self-check failed %ld %ld\n", p, q); return 2; }
        long ua = p - a, ub = q - b;                  /* right parent U = u - L */
        char *uw = chris(ua, ub); char *cat = malloc(strlen(uw) + strlen(dw) + 1);
        strcpy(cat, uw); strcat(cat, dw);
        if (strcmp(cat, gw)) { fprintf(stderr, "Christoffel self-check failed %ld %ld\n", p, q); return 2; }
        free(gw); free(dw); free(uw); free(cat);
    }
    if (!strcmp(mode, "check")) return mode_check(argv[5]);
    twisted_structure();
    if (!strcmp(mode, "certlist")) {     /* Lemma G* on the orbits u = (m, n) of the 'O m n s ...' rows of FILE (both s) */
        FILE *f = fopen(argv[5], "r");
        if (!f) { perror(argv[5]); return 1; }
        if (argc > 6) TARGET = atol(argv[6]);
        printf("# |w'| = %ld (w in the basis gam, dlt), dlt-letters %ld; target length %ld; orbits from %s\n",
               (long)strlen(WP), NB, TARGET, argv[5]);
        char line[8192]; long nrow = 0, nseen = 0, cap = 1024; long *seen = malloc(sizeof(long) * 2 * cap);
        while (fgets(line, sizeof line, f)) {
            if (line[0] != 'O') continue;
            long m, n; int s;
            if (sscanf(line + 1, "%ld %ld %d", &m, &n, &s) != 3) continue;
            nrow++;
            int dup = 0;
            for (long i = 0; i < nseen; i++) if (seen[2 * i] == m && seen[2 * i + 1] == n) { dup = 1; break; }
            if (dup) continue;
            if (nseen == cap) { cap *= 2; seen = realloc(seen, sizeof(long) * 2 * cap); }
            seen[2 * nseen] = m; seen[2 * nseen + 1] = n; nseen++;
            cert_orbit(m, n);
        }
        fclose(f); free(seen);
        printf("# certlist: %ld rows, %ld distinct u (orbits s = +-1 each): elliptic %ld, certified loxodromic %ld, NOCERT %ld, "
               "constant %ld; hits (length %ld, ~ rho(c5)^{+-1}) %ld\n", nrow, nseen, nell, ncert, nnocert, nconst, TARGET,
               nhit_total);
        return 0;
    }
    if (!strcmp(mode, "orbit")) {
        long m = atol(argv[5]), n = atol(argv[6]); int s = atoi(argv[7]); long klo = atol(argv[8]), khi = atol(argv[9]);
        long dm, dn; setup_orbit(m, n, &dm, &dn);
        printf("# |w'| = %ld, blocks %ld, ||g|| = %ld\n", (long)strlen(WP), NB, etlen(&G));
        for (long k = klo; k <= khi; k++) { eval_k(k, s); printf("k %ld len %ld hit %d\n", k, etlen(&Wk), hit_eps(&Wk)); }
        return 0;
    }
    if (!strcmp(mode, "chif")) {      /* independent full re-run of a chif box: every half-plane u with |2m - 5n| <= K,
                                         NMIN <= n <= NMAX; elliptic skipped; rows for W_0-hits as in orbits.c */
        long K = atol(argv[5]), NMIN = atol(argv[6]), NMAX = atol(argv[7]);
        long nu = 0, nel = 0, nnon = 0, nvar = 0, ncst = 0;
        for (long n = NMIN; n <= NMAX; n++) for (long m = (5 * n - K) / 2 - 1; m <= (5 * n + K) / 2 + 1; m++) {
            if (labs(2 * m - 5 * n) > K || (n == 0 && m <= 0) || gcdl(m, n) != 1) continue;
            nu++;
            long dm, dn; setup_orbit(m, n, &dm, &dn);
            if (etlen(&G) == 0) { nel++; continue; }
            for (int s = 1; s >= -1; s -= 2) {
                eval_k(0, s);
                if (!hit_eps(&Wk)) { nnon++; continue; }
                long L3[3]; int h3[3];
                for (int kk = 0; kk < 3; kk++) { eval_k(kk - 1, s); L3[kk] = etlen(&Wk); h3[kk] = hit_eps(&Wk); }
                int cst = L3[0] == L3[1] && L3[1] == L3[2];
                if (cst) ncst++; else nvar++;
                printf("O %ld %ld %d %ld %ld %ld %s LOX", m, n, s, L3[0], L3[1], L3[2], cst ? "CONST" : "VAR");
                for (int kk = 0; kk < 3; kk++) if (h3[kk]) printf(" HIT k=%d eps=%d", kk - 1, h3[kk]);
                printf("\n");
            }
        }
        printf("# xorbit chif K=%ld n=%ld..%ld: primitive u (half-plane) %ld, elliptic %ld, loxodromic orbits with W_0 not ~ "
               "rho(c5)^{+-1}: %ld; W_0-hit orbits non-constant on [-1, 1]: %ld, constant: %ld\n", K, NMIN, NMAX, nu, nel, nnon,
               nvar, ncst);
        return 0;
    }
    int is12 = !strcmp(mode, "cert12");
    long K = atol(argv[5]), NMAX = is12 ? K : atol(argv[6]);
    if (argc > (is12 ? 6 : 7)) TARGET = atol(argv[is12 ? 6 : 7]);
    printf("# |w'| = %ld (w in the basis gam, dlt), dlt-letters %ld, twisted:", (long)strlen(WP), NB);
    for (long i = 0; i < NB; i++) if (DD[i]) printf(" %ld", DD[i]);
    printf("; target length %ld\n", TARGET);
    long nu = 0;
    long RM = is12 ? 2 * K : (K + 5 * NMAX) / 2 + 1;
    for (long m = -RM; m <= RM; m++) for (long n = -NMAX; n <= NMAX; n++) {
        if (gcdl(m, n) != 1) continue;
        if (is12) { if (labs(2 * n - m) + labs(m - n) > K) continue; }
        else if (labs(2 * m - 5 * n) > K) continue;
        nu++;
        cert_orbit(m, n);
    }
    printf("# cert %s K=%ld NMAX=%ld: primitive u %ld, orbits: elliptic %ld, certified loxodromic %ld, NOCERT %ld, "
           "constant %ld; hits (length %ld, ~ rho(c5)^{+-1}) %ld\n", mode, K, NMAX, nu, nell, ncert, nnocert, nconst,
           TARGET, nhit_total);
    return 0;
}
