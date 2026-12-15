/* Round 45 twfam: lengths ||rho0 Phi_e eps (w)|| on the funnel of the Nielsen class of (a, b) in Z/5 * Z/2.
 *
 * Funnel edges e (Proposition F, research/round-45-twfam.md section 1): Stern-Brocot edges below the top edges
 * {1,2} (words xy, xxy) and {2,5/2} (words xxy, xxxyxxy); an edge (L, U) has children (L, UL) [path 'L'] and
 * (UL, U) [path 'R'] (c(mediant) = c(U) c(L), lower Christoffel words).  Phi_e = (x -> W_L, y -> W_U).
 * rho0(W) for a positive funnel word W is collapse-free: a^{e1} b ... a^{en} b, stored as the exponent list.
 * For each edge and each of the 8 signed orderings eps the cyclic length of w(eps(G, H)) in Gbar is computed by a
 * syllable stack (b-count of the cyclic normal form; length = 2 * b-count, 0 for elliptic images).
 *
 * usage: round45_twfam_funnel WORD TOP DEPTH MAXLEN [KEYWORD [PREFIX]]
 *   TOP = 12 or 2_52; prints per-depth minima, every (edge, eps) with length <= MAXLEN, and HIT lines when the cyclic
 *   necklace equals that of rho0(KEYWORD)^{+-1} (KEYWORD defaults to c5; "-" = default).
 *   PREFIX (a string over L, R) moves the start of the search from the top edge to the edge top.PREFIX; the printed
 *   paths are then suffixes.  Used for the twist families top.R^k.S around the slope 5/2 (section 3 of the report).
 * Independent of round45_twfam_funnel.py (shared only the definitions); cross-checked against it at depth 8.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXD 64
static const char *C5 = "YXXXYXXXYXXYXXXYXXXYXXYXXXYXXXYxyxxyxxxyxxxyxxyxxxyxxxyxxyx";
static char *W;
static int WL;
static int MAXLEN, DEPTH;
static int *stk;
static long stkcap;
static int key1[64], key2[64], keylen;
static long nedges = 0, nhits = 0;
static int TOP12;                 /* 1 for top {1,2}, 0 for top {2,5/2} */
static long wex, wey, wsign;      /* exponent sums of w and number of sign segments of the cyclic word w */
static long qviol = 0, qtight = 0; /* Proposition Q: violations of the bound, and cases with equality */
static long sgn_eps[8];           /* s(eps w): sign changes of the cyclic word eps(w), eps = signed ordering e */
static long qviol_strong = 0;     /* violations of the stronger (unproved) form with s(w) in place of s(eps w) */
static int mins[MAXD + 1];
static char minpath[MAXD + 1][MAXD + 2];
static int mineps[MAXD + 1];
static long hist[4096];
static const char *EPSN[8] = {"x,y", "X,y", "x,Y", "X,Y", "y,x", "Y,x", "y,X", "Y,X"};

/* syllable codes: 0 = b, 1..4 = a^e */
static long sp;
static inline void push(int s) {
    if (s == 0) {
        if (sp > 0 && stk[sp - 1] == 0) sp--;
        else stk[sp++] = 0;
    } else {
        if (sp > 0 && stk[sp - 1] != 0) {
            int ne = (stk[sp - 1] + s) % 5;
            if (ne == 0) sp--;
            else stk[sp - 1] = ne;
        } else stk[sp++] = s;
    }
}

/* push the image of a positive block word (exponent list) or its inverse */
static inline void push_elem(const int *ex, int n, int inverse) {
    if (!inverse) {
        for (int i = 0; i < n; i++) { push(ex[i]); push(0); }
    } else {
        for (int i = n - 1; i >= 0; i--) { push(0); push(5 - ex[i]); }
    }
}

/* cyclic reduction of stk[0..sp); returns b-count, fills neck with a-exponents (cyclic order), *nl its length */
static int cyc(int *neck, int *nl, int maxneck) {
    long i = 0, j = sp - 1;
    while (j > i) {
        if (stk[i] == 0 && stk[j] == 0) { i++; j--; continue; }
        if (stk[i] != 0 && stk[j] != 0) {
            int e = (stk[i] + stk[j]) % 5;
            if (e == 0) { i++; j--; continue; }
            stk[i] = e; j--;
            break;
        }
        break;
    }
    if (j - i + 1 <= 1) { *nl = 0; return 0; }
    int nb = 0, k = 0;
    for (long t = i; t <= j; t++) {
        if (stk[t] == 0) nb++;
        else if (k < maxneck) neck[k++] = stk[t];
    }
    *nl = k;
    return nb;
}

static void canon(const int *s, int n, int *out) {
    int best = 0;
    for (int r = 1; r < n; r++) {
        for (int t = 0; t < n; t++) {
            int a = s[(r + t) % n], b = s[(best + t) % n];
            if (a != b) { if (a < b) best = r; break; }
        }
    }
    for (int t = 0; t < n; t++) out[t] = s[(best + t) % n];
}

static int eval_word(const char *w, int wl, const int *G, int ng, int gi, const int *H, int nh, int hi,
                     int *neck, int *nl) {
    sp = 0;
    for (int c = 0; c < wl; c++) {
        switch (w[c]) {
            case 'x': push_elem(G, ng, gi); break;
            case 'X': push_elem(G, ng, !gi); break;
            case 'y': push_elem(H, nh, hi); break;
            case 'Y': push_elem(H, nh, !hi); break;
        }
    }
    return cyc(neck, nl, 64);
}

static int *bufs[MAXD + 2][2];
static int lens[MAXD + 2][2];
static char path[MAXD + 2];

static void visit(int d) {
    int *L = bufs[d][0], *U = bufs[d][1];
    int nL = lens[d][0], nU = lens[d][1];
    nedges++;
    int neck[64], nl, cn[64];
    for (int e = 0; e < 8; e++) {
        const int *G, *H; int ng, nh, gi, hi;
        if (e < 4) { G = L; ng = nL; H = U; nh = nU; gi = (e == 1 || e == 3); hi = (e == 2 || e == 3); }
        else { G = U; ng = nU; H = L; nh = nL; gi = (e == 5 || e == 7); hi = (e == 6 || e == 7); }
        int nb = eval_word(W, WL, G, ng, gi, H, nh, hi, neck, &nl);
        int len = 2 * nb;
        /* u = ab(Phi_e eps (w)) = e_x(w) (+-col of G) + e_y(w) (+-col of H); col = (#x, #y) = (sum of exps, #blocks) */
        long gx = 0, hx = 0;
        for (int i = 0; i < ng; i++) gx += G[i];
        for (int i = 0; i < nh; i++) hx += H[i];
        long sg = gi ? -1 : 1, sh = hi ? -1 : 1;
        long um = wex * sg * gx + wey * sh * hx, un = wex * sg * ng + wey * sh * nh;
        /* Proposition Q bound: 2 (|2n - m| + |m - n| - 3 s - 1) on {1,2}; 2 (|2m - 5n| - 3 s - 1) on {2,5/2} */
        long qn = TOP12 ? (labs(2 * un - um) + labs(um - un)) : labs(2 * um - 5 * un);
        long qb = 2 * (qn - 3 * sgn_eps[e] - 1);   /* proved bound (s of eps w) */
        if (len < qb) qviol++;
        if (len == qb) qtight++;
        if (len < 2 * (qn - 3 * wsign - 1)) qviol_strong++;
        if (len < mins[d]) { mins[d] = len; memcpy(minpath[d], path, d); minpath[d][d] = 0; mineps[d] = e; }
        if (len < 4096) hist[len]++;
        if (len <= MAXLEN) {
            int hit = 0;
            if (nb == keylen && nl == keylen) {
                canon(neck, nl, cn);
                if (!memcmp(cn, key1, keylen * sizeof(int))) hit = 1;
                else if (!memcmp(cn, key2, keylen * sizeof(int))) hit = -1;
            }
            path[d] = 0;
            printf("E %d %s %s %d%s u %ld %ld Q %ld\n", d, d ? path : "-", EPSN[e], len,
                   hit ? (hit > 0 ? " HIT+" : " HIT-") : "", um, un, qn);
            if (hit) nhits++;
        }
    }
    if (d == DEPTH) return;
    /* children: L-child (L, U L), R-child (U L, U) */
    int nM = nU + nL;
    int *M0 = bufs[d + 1][0], *M1 = bufs[d + 1][1];
    /* L child */
    memcpy(M0, L, nL * sizeof(int)); lens[d + 1][0] = nL;
    memcpy(M1, U, nU * sizeof(int)); memcpy(M1 + nU, L, nL * sizeof(int)); lens[d + 1][1] = nM;
    path[d] = 'L'; visit(d + 1);
    /* R child */
    memcpy(M0, U, nU * sizeof(int)); memcpy(M0 + nU, L, nL * sizeof(int)); lens[d + 1][0] = nM;
    memcpy(M1, U, nU * sizeof(int)); lens[d + 1][1] = nU;
    path[d] = 'R'; visit(d + 1);
}

static int word_exps(const char *wd, int *ex) {
    /* positive word with single y's: exponent list of x-runs before each y */
    int n = 0, run = 0;
    for (const char *p = wd; *p; p++) {
        if (*p == 'x') run++;
        else { ex[n++] = run % 5; run = 0; }
    }
    return n;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: %s WORD TOP DEPTH MAXLEN [KEYWORD]\n", argv[0]); return 1; }
    W = argv[1]; WL = strlen(W);
    const char *top = argv[2];
    DEPTH = atoi(argv[3]); MAXLEN = atoi(argv[4]);
    const char *kw = (argc > 5 && strcmp(argv[5], "-")) ? argv[5] : C5;
    const char *prefix = argc > 6 ? argv[6] : "";
    int plen = strlen(prefix);
    if (DEPTH > MAXD) { fprintf(stderr, "depth too large\n"); return 1; }
    /* max block length: Fibonacci-type bound (prefix steps count as extra depth) */
    long cap = 8;
    { long a = 2, b = 3; for (int i = 0; i < DEPTH + plen + 2; i++) { long c = a + b; a = b; b = c; } cap = b * 4 + 16; }
    for (int d = 0; d <= DEPTH + 1; d++) for (int s = 0; s < 2; s++) bufs[d][s] = malloc(cap * sizeof(int));
    stkcap = (long)WL * 2 * cap + 16;
    stk = malloc(stkcap * sizeof(int));
    if (!stk) { fprintf(stderr, "alloc\n"); return 1; }
    /* key of rho0(KEYWORD)^{+-1} */
    {
        int A[1] = {1}; int neck[64], nl;
        /* G = a: exponent list for 'a' alone is not a block; evaluate KEYWORD letter by letter */
        sp = 0;
        for (const char *p = kw; *p; p++) {
            if (*p == 'x') push(1); else if (*p == 'X') push(4); else push(0);
        }
        int nb = cyc(neck, &nl, 64);
        keylen = nb;
        canon(neck, nl, key1);
        int rv[64];
        for (int i = 0; i < nl; i++) rv[i] = 5 - neck[nl - 1 - i];
        canon(rv, nl, key2);
        (void)A;
        printf("# key word |%d| b-count %d key+", (int)strlen(kw), nb);
        for (int i = 0; i < nl; i++) printf(" %d", key1[i]);
        printf(" key-");
        for (int i = 0; i < nl; i++) printf(" %d", key2[i]);
        printf("\n");
    }
    const char *wl_, *wu_;
    if (!strcmp(top, "12")) { wl_ = "xy"; wu_ = "xxy"; TOP12 = 1; }
    else if (!strcmp(top, "2_52")) { wl_ = "xxy"; wu_ = "xxxyxxy"; TOP12 = 0; }
    else { fprintf(stderr, "top must be 12 or 2_52\n"); return 1; }
    lens[0][0] = word_exps(wl_, bufs[0][0]);
    lens[0][1] = word_exps(wu_, bufs[0][1]);
    for (int i = 0; i < plen; i++) {
        /* apply one prefix step in place at level 0, using level 1 as scratch */
        int *L = bufs[0][0], *U = bufs[0][1], nL = lens[0][0], nU = lens[0][1];
        int *T = bufs[1][0];
        memcpy(T, U, nU * sizeof(int)); memcpy(T + nU, L, nL * sizeof(int));   /* T = U L */
        if (prefix[i] == 'L') { memcpy(U, T, (nU + nL) * sizeof(int)); lens[0][1] = nU + nL; }
        else if (prefix[i] == 'R') { memcpy(L, T, (nU + nL) * sizeof(int)); lens[0][0] = nU + nL; }
        else { fprintf(stderr, "prefix must be over L, R\n"); return 1; }
    }
    for (int d = 0; d <= DEPTH; d++) mins[d] = 1 << 30;
    /* exponent sums and number of sign segments of the cyclic word w (w assumed cyclically reduced) */
    wex = wey = wsign = 0;
    for (int c = 0; c < WL; c++) {
        char ch = W[c];
        if (ch == 'x') wex++; else if (ch == 'X') wex--; else if (ch == 'y') wey++; else if (ch == 'Y') wey--;
        int pos = (ch == 'x' || ch == 'y'), pos2 = (W[(c + 1) % WL] == 'x' || W[(c + 1) % WL] == 'y');
        if (pos != pos2) wsign++;
    }
    for (int e = 0; e < 8; e++) {
        /* sign of the image of each letter under eps: x -> G^{gi}, y -> H^{hi} (gi, hi as in visit) */
        int gi = (e < 4) ? (e == 1 || e == 3) : (e == 5 || e == 7);
        int hi = (e < 4) ? (e == 2 || e == 3) : (e == 6 || e == 7);
        sgn_eps[e] = 0;
        for (int c = 0; c < WL; c++) {
            char c1 = W[c], c2 = W[(c + 1) % WL];
            int s1 = (c1 == 'x') ? !gi : (c1 == 'X') ? gi : (c1 == 'y') ? !hi : hi;
            int s2 = (c2 == 'x') ? !gi : (c2 == 'X') ? gi : (c2 == 'y') ? !hi : hi;
            if (s1 != s2) sgn_eps[e]++;
        }
    }
    printf("# |w| = %d e_x %ld e_y %ld sign changes s %ld top %s prefix %s depth %d maxlen %d\n", WL, wex, wey, wsign,
           top, plen ? prefix : "-", DEPTH, MAXLEN);
    printf("# s(eps w) for eps =");
    for (int e = 0; e < 8; e++) printf(" %s:%ld", EPSN[e], sgn_eps[e]);
    printf("\n");
    visit(0);
    for (int d = 0; d <= DEPTH; d++)
        printf("MIN depth %d len %d path %s eps %s\n", d, mins[d], d ? minpath[d] : "-", EPSN[mineps[d]]);
    printf("# edges %ld, (edge,eps) pairs %ld, HIT %ld\n", nedges, nedges * 8, nhits);
    printf("# Proposition Q bound len >= 2(Q - 3 s(eps w) - 1): violations %ld, equality cases %ld; "
           "stronger form with s(w): violations %ld\n", qviol, qtight, qviol_strong);
    printf("# histogram (len: count) for len <= 60:");
    for (int l = 0; l <= 60; l += 2) if (hist[l]) printf(" %d:%ld", l, hist[l]);
    printf("\n");
    return 0;
}
