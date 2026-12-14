// Round 40 `stable`: brute-force check of the class counts of round40_stable_enum.cpp for V = 1, 2
// (research/round-40-stable.md, Section 1.1).  Enumerates every labelled connected special polyhedron with V
// vertices in the slot encoding of Rounds 25/33 (all pairings of the 4V half-edges, all 6 sheet bijections per
// pair; validate() rejects disconnected structures) and counts the distinct round35 canonical forms canon(P).
// Expected output: V=1 labelled connected=108 classes=11; V=2 labelled connected=124416 classes=173.
// Build (round35_mm_lib.cpp = round35_stable_mm.cpp with "int main(" renamed to "int round35_main("):
//   sed 's/^int main(int argc, char\*\* argv) {/int round35_main(int argc, char** argv) {/' \
//       experiments/round35_stable_mm.cpp > round35_mm_lib.cpp
//   g++ -O2 -std=c++17 -I . -I experiments -o bruteval experiments/round40_stable_bruteval.cpp && ./bruteval 1 && ./bruteval 2
#include "round35_mm_lib.cpp"
int NV; int part[16]; int8_t pm[16][4]; set<string> S; long long lab = 0;
void rec_perm(vector<pair<int,int>>& prs, size_t i) {
    if (i == prs.size()) {
        Poly P; P.V = NV; P.partner.assign(4*NV,-1); P.perm.assign(4*NV, array<int8_t,4>{-1,-1,-1,-1});
        for (int h=0;h<4*NV;h++){P.partner[h]=part[h]; for(int t=0;t<4;t++) P.perm[h][t]=(t==(h&3))?-1:pm[h][t];}
        if (!validate(P)) return;  // disconnected
        lab++; S.insert(canon(P)); return;
    }
    int h = prs[i].first, h2 = prs[i].second;
    int o[3],k=0; for(int t=0;t<4;t++) if(t!=(h&3)) o[k++]=t;
    int g[3]; k=0; for(int t=0;t<4;t++) if(t!=(h2&3)) g[k++]=t;
    int p[3]={0,1,2};
    do { for(int a=0;a<3;a++){pm[h][o[a]]=g[p[a]]; pm[h2][g[p[a]]]=o[a];} rec_perm(prs,i+1);} while(next_permutation(p,p+3));
}
void rec_pair(vector<int>& freeh, vector<pair<int,int>>& prs) {
    if (freeh.empty()) { for (auto& pr: prs){part[pr.first]=pr.second; part[pr.second]=pr.first;} rec_perm(prs,0); return; }
    int h = freeh[0];
    for (size_t j=1;j<freeh.size();j++){ int h2=freeh[j]; vector<int> rest; for(size_t t=1;t<freeh.size();t++) if(t!=j) rest.push_back(freeh[t]);
        prs.push_back({h,h2}); rec_pair(rest,prs); prs.pop_back(); }
}
int main(int argc,char**argv){ init_perms(); NV=atoi(argv[1]); vector<int> fh; for(int h=0;h<4*NV;h++) fh.push_back(h); vector<pair<int,int>> prs; rec_pair(fh,prs);
 printf("V=%d labelled connected=%lld classes=%zu\n",NV,lab,S.size()); }
