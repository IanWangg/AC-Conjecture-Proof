// Round 33, track collins: fast cyclic-cover (wreath) separation search for exponent-+-1 conjugacy questions
// in fibred one-relator groups G = F_r x|_phi Z (data prepared by round33_collins_fbc.py ccdata).
// For random rho: F -> Q (values s_0..s_{r-1} on the basis a_m..a_{M-1}) the sequence s_n = rho(a_{m+n}) obeys
// s_{n+r} = f(s_n..s_{n+r-1}) (f = the word solving R for a_M); it is purely periodic (phi is an automorphism).
// With period p, rho o phi^p = rho and G -> Q wr C_p; the class of h x' is determined by the cycle product
// P(h) = prod_{j<p} rho(phi^j h).  Different cycle types of P(h_u), P(h_t) refute u ~ t^{+-1}.
// Input (stdin): groups block then questions.  Output: CCSEP lines (re-checked by round33_collins_cccheck.py).
#include <bits/stdc++.h>
using namespace std;
struct Grp { string name; int N, n; vector<vector<int>> mul; vector<int> inv; vector<int> cls; vector<vector<int>> el; };
int main(int argc, char** argv){
    long long nmax = argc>1 ? atoll(argv[1]) : 1000000; int trials = argc>2 ? atoi(argv[2]) : 50; unsigned seed = argc>3 ? atoi(argv[3]) : 1;
    int ng; cin >> ng; vector<Grp> G(ng);
    for (auto& g : G){ cin >> g.name >> g.N >> g.n; g.mul.assign(g.N, vector<int>(g.N)); g.inv.resize(g.N); g.cls.resize(g.N); g.el.assign(g.N, vector<int>(g.n));
        for (int a=0;a<g.N;a++) for (int b=0;b<g.N;b++) cin >> g.mul[a][b];
        for (int a=0;a<g.N;a++) cin >> g.inv[a];
        for (int a=0;a<g.N;a++) cin >> g.cls[a];
        for (int a=0;a<g.N;a++) for (int k=0;k<g.n;k++) cin >> g.el[a][k]; }
    int nq; cin >> nq;
    mt19937_64 rng(seed);
    for (int qi=0; qi<nq; qi++){
        string W,u,t; int r, m; cin >> W >> u >> t >> r >> m;
        auto rdl=[&](){ int k; cin >> k; vector<pair<int,int>> L(k); for (auto& x : L) cin >> x.first >> x.second; return L; };
        auto top = rdl(); auto Lu = rdl(); auto Lt = rdl();
        bool found=false;
        for (int gi=0; gi<ng && !found; gi++){
            Grp& g = G[gi];
            for (int tr=0; tr<trials && !found; tr++){
                vector<int> init(r); for (int i=0;i<r;i++) init[i]=rng()%g.N;
                vector<uint16_t> s(init.begin(), init.end()); s.reserve(1<<20);
                long long n=0, p=-1;
                while (n < nmax){
                    int v=0;
                    for (auto& oe : top){ int x=s[n+oe.first]; int e=oe.second; if (e<0){ x=g.inv[x]; e=-e; } for (int k=0;k<e;k++) v=g.mul[v][x]; }
                    s.push_back((uint16_t)v); n++;
                    if (s[n]==init[0]){ bool eq=true; for (int i=0;i<r;i++) if (s[n+i]!=init[i]){ eq=false; break; } if (eq){ p=n; break; } }
                }
                if (p<0) continue;
                auto cyc=[&](const vector<pair<int,int>>& L){ int v=0; for (long long j=0;j<p;j++) for (auto& ie : L){ long long k=((ie.first+j)%p+p)%p; int x=s[k]; int e=ie.second; if (e<0){ x=g.inv[x]; e=-e; } for (int c=0;c<e;c++) v=g.mul[v][x]; } return v; };
                int pu=cyc(Lu), pt=cyc(Lt);
                if (g.cls[pu]!=g.cls[pt]){
                    printf("CCSEP %s %s %s %s init=", W.c_str(), u.c_str(), t.c_str(), g.name.c_str());
                    for (int i=0;i<r;i++) printf("%s%d", i?",":"", init[i]);
                    printf(" p=%lld clsu=%d clst=%d\n", p, g.cls[pu], g.cls[pt]); fflush(stdout); found=true;
                }
            }
        }
        if (!found){ printf("CCNOSEP %s %s %s\n", W.c_str(), u.c_str(), t.c_str()); fflush(stdout); }
    }
}
