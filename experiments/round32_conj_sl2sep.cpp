// Round 32, track conj: exact SL2(F_p) separator for one-relator conjugacy questions.
//
// Question (Lemma D(a), research/round-30-bridgelemma.md §4.1): is u conjugate to t^{+-1} in G_W = <x,y | W>?
// Method: enumerate, for every prime p in [pmin, pmax], all absolutely irreducible SL2(F_p)-characters of G_W,
// i.e. all trace triples (s,u,v) = (tr X, tr Y, tr XY) in F_p^3 with tr[X,Y] = s^2+u^2+v^2-suv-2 != 2 for which the
// pair (X,Y) realising them satisfies W(X,Y) = I.  A pair realising (s,u,v) over F_p always exists for an irreducible
// character (finite fields have trivial Brauer group); we construct it as X = [[s,-1],[1,0]], Y = [[a,b],[c,d]]
// with d = u-a, c = s a + b - v, a(u-a) - b(s a + b - v) = 1 (a conic in (a,b), solved by trying a = 0,1,...).
// If tr u(X,Y) != tr t(X,Y), then u is NOT conjugate to t^{+-1} in G_W: conjugate elements have equal traces and
// tr A^{-1} = tr A in SL2.  Each separation is printed as a certificate line, to be re-checked independently by
// experiments/round32_conj_sl2check.py (pure Python) and experiments/round32_conj_sl2check.g (GAP).
//
// Words: letters x, X = x^-1, y, Y = y^-1; a word is evaluated as the matrix product of its letters from left to
// right (a homomorphism F_2 -> SL2(F_p)).  Reducible characters (tr[X,Y] = 2) never separate here: their traces
// are those of the diagonal (abelian) part, which factors through G_W^ab.
//
// Input lines: any line containing at least three tokens made of the letters xXyY; the first three such tokens are
// W u t (so "W u t", "NOSEP W u t idx", ... are all accepted).  Lines starting with '#' are ignored.
// Output:  SEP W u t p X=a,b,c,d Y=e,f,g,h tru=.. trt=..       (X = [[a,b],[c,d]])
//          NOSEP2 W u t pmax=.. chars=..   (no irreducible SL2(F_p) character, p <= pmax, separates; chars = number
//                                           of irreducible characters of G_W seen in the whole prime range)
//          CHARS W p n                      (with --chars: number of irreducible characters of G_W over F_p)
// usage: round32_conj_sl2sep [--pmin 3] [--pmax 61] [--all] [--chars] FILE
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef array<ll, 4> M;  // a b c d  =  [[a,b],[c,d]]
static ll P;
static inline M mul(const M& A, const M& B) {
    return {(A[0] * B[0] + A[1] * B[2]) % P, (A[0] * B[1] + A[1] * B[3]) % P,
            (A[2] * B[0] + A[3] * B[2]) % P, (A[2] * B[1] + A[3] * B[3]) % P};
}
static inline M inv(const M& A) { return {A[3], (P - A[1]) % P, (P - A[2]) % P, A[0]}; }
static M ev(const string& w, const M& X, const M& Xi, const M& Y, const M& Yi) {
    M R = {1, 0, 0, 1};
    for (char ch : w) R = mul(R, ch == 'x' ? X : ch == 'X' ? Xi : ch == 'y' ? Y : Yi);
    return R;
}
static ll pw(ll b, ll e) { ll r = 1; b %= P; if (b < 0) b += P; while (e) { if (e & 1) r = r * b % P; b = b * b % P; e >>= 1; } return r; }
static ll sqrtmod(ll a) {  // Tonelli-Shanks; -1 if a is a non-residue
    a %= P; if (a < 0) a += P; if (a == 0) return 0;
    if (pw(a, (P - 1) / 2) != 1) return -1;
    ll q = P - 1, s = 0; while (q % 2 == 0) { q /= 2; s++; }
    ll z = 2; while (pw(z, (P - 1) / 2) != P - 1) z++;
    ll m = s, c = pw(z, q), t = pw(a, q), r = pw(a, (q + 1) / 2);
    while (t != 1) { ll i = 0, tt = t; while (tt != 1) { tt = tt * tt % P; i++; }
        ll b = c; for (ll j = 0; j < m - i - 1; j++) b = b * b % P; m = i; c = b * b % P; t = t * c % P; r = r * b % P; }
    return r;
}
static bool isprime(ll n) { if (n < 2) return false; for (ll d = 2; d * d <= n; d++) if (n % d == 0) return false; return true; }
static bool isword(const string& s) { if (s.empty()) return false; for (char c : s) if (c != 'x' && c != 'X' && c != 'y' && c != 'Y') return false; return true; }

int main(int argc, char** argv) {
    ll pmin = 3, pmax = 61; bool all = false, chars = false; string file;
    for (int i = 1; i < argc; i++) {
        string a = argv[i];
        if (a == "--pmin") pmin = atoll(argv[++i]);
        else if (a == "--pmax") pmax = atoll(argv[++i]);
        else if (a == "--all") all = true;
        else if (a == "--chars") chars = true;
        else file = a;
    }
    ifstream in(file);
    if (!in) { fprintf(stderr, "cannot open %s\n", file.c_str()); return 1; }
    // questions grouped by W, deduplicated
    map<string, vector<pair<string, string>>> byW;
    set<tuple<string, string, string>> seen;
    vector<tuple<string, string, string>> order;
    string line;
    while (getline(in, line)) {
        if (line.empty() || line[0] == '#') continue;
        istringstream ss(line); string tok; vector<string> w;
        while (ss >> tok && w.size() < 3) if (isword(tok)) w.push_back(tok);
        if (w.size() < 3) continue;
        auto key = make_tuple(w[0], w[1], w[2]);
        if (seen.count(key)) continue;
        seen.insert(key); order.push_back(key); byW[w[0]].push_back({w[1], w[2]});
    }
    printf("# round32_conj_sl2sep file=%s pmin=%lld pmax=%lld questions=%zu relators=%zu\n", file.c_str(), pmin, pmax, order.size(), byW.size());
    map<tuple<string, string, string>, int> nsep;
    map<string, ll> nchar;
    for (auto& kv : byW) {
        const string& W = kv.first; auto& qs = kv.second;
        vector<char> done(qs.size(), 0); size_t ndone = 0;
        for (P = max(pmin, 3LL); P <= pmax; P++) {
            if (!isprime(P)) continue;
            if (!all && ndone == qs.size()) break;
            ll nirr = 0; ll inv2 = pw(2, P - 2);
            for (ll s = 0; s < P; s++) {
                M X = {s, P - 1, 1, 0}, Xi = inv(X);
                for (ll u = 0; u < P; u++) for (ll v = 0; v < P; v++) {
                    ll kap = ((s * s + u * u + v * v - s * u % P * v - 2) % P + 2 * P) % P;
                    if (kap == 2) continue;  // reducible
                    M Y; bool ok = false;
                    for (ll a = 0; a < P && !ok; a++) {
                        ll B = ((s * a - v) % P + P) % P, C = ((a * a - a * u + 1) % P + P) % P;
                        ll D = ((B * B - 4 * C) % P + P) % P; ll r = sqrtmod(D); if (r < 0) continue;
                        ll b = ((P - B + r) % P) * inv2 % P; ll d = ((u - a) % P + P) % P; ll c = ((s * a + b - v) % P + P) % P;
                        Y = {a, b, c, d}; ok = true;
                    }
                    if (!ok) { fprintf(stderr, "# no realisation p=%lld (%lld,%lld,%lld)\n", P, s, u, v); continue; }
                    M Yi = inv(Y);
                    M Wm = ev(W, X, Xi, Y, Yi);
                    if (!(Wm[0] == 1 && Wm[1] == 0 && Wm[2] == 0 && Wm[3] == 1)) continue;
                    nirr++;
                    for (size_t i = 0; i < qs.size(); i++) {
                        if (done[i] && !all) continue;
                        M A = ev(qs[i].first, X, Xi, Y, Yi), Bm = ev(qs[i].second, X, Xi, Y, Yi);
                        ll ta = (A[0] + A[3]) % P, tb = (Bm[0] + Bm[3]) % P;
                        if (ta == tb) continue;
                        auto key = make_tuple(W, qs[i].first, qs[i].second);
                        nsep[key]++;
                        if (!done[i] || all) {
                            printf("SEP %s %s %s p=%lld X=%lld,%lld,%lld,%lld Y=%lld,%lld,%lld,%lld tru=%lld trt=%lld\n", W.c_str(),
                                   qs[i].first.c_str(), qs[i].second.c_str(), P, X[0], X[1], X[2], X[3], Y[0], Y[1], Y[2], Y[3], ta, tb);
                        }
                        if (!done[i]) { done[i] = 1; ndone++; }
                    }
                }
            }
            nchar[W] += nirr;
            if (chars) printf("CHARS %s %lld %lld\n", W.c_str(), P, nirr);
            fflush(stdout);
        }
    }
    size_t nsepq = 0;
    for (auto& key : order) {
        if (nsep.count(key)) { nsepq++; continue; }
        printf("NOSEP2 %s %s %s pmax=%lld chars=%lld\n", get<0>(key).c_str(), get<1>(key).c_str(), get<2>(key).c_str(), pmax, nchar[get<0>(key)]);
    }
    printf("# summary: questions %zu separated %zu not separated %zu\n", order.size(), nsepq, order.size() - nsepq);
    return 0;
}
