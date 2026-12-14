/* Round 36, track fthree: fast exhaustive SL(2,F_p) trace-separation search (C version of round36_fthree_sl2search.py).
   For primes 5 <= p <= PMAX: X = [[0,-1],[1,t]] (t in F_p; every non-scalar class of SL(2,p) is GL(2,p)-conjugate to one),
   Y over all of SL(2,F_p); report the first (p, X, Y) with W(X,Y) = I and tr u(X,Y) != tr v(X,Y).
   Output: "SEP W u v p=P X=a,b,c,d Y=e,f,g,h" (format of experiments/round32_conj_sl2check.py), or "NOSL2 W u v PMAX".
   Usage: round36_fthree_sl2fast PMAX W u v       Build: gcc -O2 -o sl2fast round36_fthree_sl2fast.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll P;
typedef struct { ll a, b, c, d; } M;
static M mul(M x, M y) { M r = { (x.a*y.a + x.b*y.c) % P, (x.a*y.b + x.b*y.d) % P, (x.c*y.a + x.d*y.c) % P, (x.c*y.b + x.d*y.d) % P }; return r; }
static M inv(M x) { M r = { x.d, (P - x.b) % P, (P - x.c) % P, x.a }; return r; }
static M ev(const char *w, M X, M Xi, M Y, M Yi) {
  M r = {1, 0, 0, 1};
  for (; *w; w++) r = mul(r, *w == 'x' ? X : *w == 'X' ? Xi : *w == 'y' ? Y : Yi);
  return r;
}
static int isprime(ll n) { for (ll d = 2; d * d <= n; d++) if (n % d == 0) return 0; return n > 1; }
static ll pinv(ll a) { ll r = 1, e = P - 2; a %= P; while (e) { if (e & 1) r = r * a % P; a = a * a % P; e >>= 1; } return r; }
int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: %s PMAX W u v\n", argv[0]); return 1; }
  ll pmax = atoll(argv[1]); const char *W = argv[2], *u = argv[3], *v = argv[4];
  for (P = 5; P <= pmax; P++) {
    if (!isprime(P)) continue;
    for (ll t = 0; t < P; t++) {
      M X = {0, P - 1, 1, t}; M Xi = inv(X);
      for (ll a = 0; a < P; a++) for (ll b = 0; b < P; b++) for (ll c = 0; c < P; c++) {
        ll dlist[1]; ll nd = 0; ll d0 = 0;
        if (a) { d0 = (1 + b * c) % P * pinv(a) % P; dlist[0] = d0; nd = 1; }
        for (ll k = 0; k < (a ? 1 : P); k++) {
          ll d = a ? dlist[0] : k;
          if (!a && (b * c) % P != P - 1) break;
          M Y = {a, b, c, d}; M Yi = inv(Y);
          M R = ev(W, X, Xi, Y, Yi);
          if (!(R.a == 1 && R.b == 0 && R.c == 0 && R.d == 1)) continue;
          M U = ev(u, X, Xi, Y, Yi), V = ev(v, X, Xi, Y, Yi);
          if ((U.a + U.d) % P != (V.a + V.d) % P) {
            printf("SEP %s %s %s p=%lld X=%lld,%lld,%lld,%lld Y=%lld,%lld,%lld,%lld\n", W, u, v, P, X.a, X.b, X.c, X.d, Y.a, Y.b, Y.c, Y.d);
            return 0;
          }
        }
        (void)nd;
      }
    }
  }
  printf("NOSL2 %s %s %s %lld\n", W, u, v, pmax);
  return 0;
}
