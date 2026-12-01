// Enumerate the labelled signed Nielsen subsequences with integral endpoint exponents.
#include <algorithm>
#include <array>
#include <vector>
#include <cstdint>
#include <string>
#include <iostream>
#if __has_include(<boost/unordered/unordered_flat_map.hpp>)
#include <boost/unordered/unordered_flat_map.hpp>
template<class... T>using FlatMap=boost::unordered_flat_map<T...>;
#else
#include <unordered_map>
template<class... T>using FlatMap=std::unordered_map<T...>;
#endif
using E=std::array<uint64_t,3>;
struct Hash{size_t operator()(E e)const{uint64_t r=0;for(auto v:e){r^=v;r*=0xbf58476d1ce4e5b9ULL;r^=r>>31;}return r;}};
static uint64_t pack(int x,int y,int z){return uint64_t(uint16_t(x))|(uint64_t(uint16_t(y))<<16)|(uint64_t(uint16_t(z))<<32);}
static uint64_t add(uint64_t u,uint64_t v,int sign){return pack(int16_t(u)+sign*int16_t(v),int16_t(u>>16)+sign*int16_t(v>>16),int16_t(u>>32)+sign*int16_t(v>>32));}
using Trace=std::vector<unsigned char>;
struct L{E e;Trace p;};
using Dict=FlatMap<E,std::vector<L>,Hash>;
struct Op{int i,j,sg;};
std::vector<Op> ops;
E next(E t,int k){auto [i,j,s]=ops[k];t[i]=j<0?add(0,t[i],-1):add(t[i],t[j],s);return t;}
void dfs(E s,Trace& p,Dict& dst,int n){
 if(int(p.size())==n){auto t=s;std::sort(t.begin(),t.end());dst[t].push_back({s,p});return;}
 for(int j=0;j<15;j++){p.push_back(j);dfs(next(s,j),p,dst,n);p.pop_back();}
}
int main(int argc,char** argv){
 int n=std::stoi(argv[1]);for(int i=0;i<3;i++){ops.push_back({i,-1,0});for(int j=0;j<3;j++)if(i!=j)for(int sign:{-1,1})ops.push_back({i,j,sign});}
 E a{pack(3,-4,0),pack(1,-1,0),pack(0,0,1)},b{pack(1,0,0),pack(0,1,0),pack(0,0,1)};
 Dict l,r;Trace p;dfs(a,p,l,n/2);dfs(b,p,r,n-n/2);
 uint64_t all=0,sched=0;
 for(auto& [key,fs]:l){
  auto it=r.find(key);if(it==r.end())continue;
  for(auto& f:fs)for(auto& back:it->second){all++;
   std::array<int,3> perm;for(int i=0;i<3;i++)perm[i]=std::find(f.e.begin(),f.e.end(),back.e[i])-f.e.begin();
   std::vector<Op> seq;for(int j:f.p)seq.push_back(ops[j]);
   for(auto u=back.p.rbegin();u!=back.p.rend();u++){
    auto op=ops[*u];op.i=perm[op.i];if(op.j>=0){op.j=perm[op.j];op.sg=-op.sg;}seq.push_back(op);
   }
   int birth=n,death=-1,cross=0;
   for(int i=0;i<n;i++){
    auto op=seq[i];
    if(op.j>=0&&(op.i==2||op.j==2))cross++;
    if(op.i==2||op.j==2)birth=std::min(birth,i);
    if(op.i==perm[2]||op.j==perm[2])death=i;
   }
   bool donor_used=std::any_of(seq.begin(),seq.end(),[](Op o){return o.j==2;});
   if(!donor_used||cross<3||birth>=death||seq[birth].i!=2||seq[birth].j<0||seq[death].i!=perm[2]||seq[death].j<0)continue;
   sched++;
   if(argc>2){for(auto o:seq)std::cout<<o.i<<(o.j<0?3:o.j)<<(o.sg==-1?'m':'p')<<" ";std::cout<<perm[0]<<perm[1]<<perm[2]<<"\n";}
  }
 }
 std::cerr<<"{\"nielsen\":"<<n<<",\"matrix_sequences\":"<<all<<",\"structural\":"<<sched<<"}\n";
}
