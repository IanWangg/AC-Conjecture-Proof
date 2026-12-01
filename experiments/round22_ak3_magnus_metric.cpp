// A finite quotient of <x,y | xxyXYY>, with x=ut,y=t. Its fibre has
// shift (u,v)->(v,uv). Write word-reading tables and minimum lengths truncated at 3.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Bits=uint64_t;
struct Fibre22{
 int D;vector<Bits> elem{0};unordered_map<Bits,int> id{{0,0}};vector<pair<int,int>> parent{{0,-1}};
 vector<int> shift;
 // Nonconstant coefficient i corresponds to the heap index 2^k+binary(word).
 Bits mul(Bits a,Bits b)const{
  Bits z=a^b;
  for(Bits p=a;p;p&=p-1){int i=__builtin_ctzll(p),di=31-__builtin_clz(i);
   for(Bits q=b;q;q&=q-1){int j=__builtin_ctzll(q),dj=31-__builtin_clz(j);
    if(di+dj<=D)z^=Bits(1)<<((i<<dj)+(j^(1<<dj)));}}
  return z;
 }
 explicit Fibre22(int d):D(d){
  for(size_t i=0;i<elem.size();++i)for(int k:{2,3}){
   auto v=mul(elem[i],Bits(1)<<k);if(id.emplace(v,elem.size()).second){elem.push_back(v);parent.emplace_back(i,k);}}
  shift.resize(elem.size());for(size_t i=1;i<elem.size();++i){
   auto [prev,k]=parent[i];auto w=k==2?Bits(8):mul(4,8);shift[i]=id.at(mul(elem[shift[prev]],w));}
 }
};
int main(int argc,char**argv){
 if(argc!=3)return 1;Fibre22 f(stoi(argv[1]));const int n=f.elem.size();int ord=1;
 for(int k:{2,3}){int a=f.id.at(1ull<<k),v=f.shift[a],h=1;while(v!=a){v=f.shift[v];++h;}ord=lcm(ord,h);}
 const int N=n*ord;vector<array<int,4>> rt(N),lt(N);int u=f.id.at(4);vector<int> uh{u};
 for(int i=1;i<ord;++i)uh.push_back(f.shift[uh.back()]);
 auto idx=[&](int h,int v){return h*n+v;};
 for(int h=0;h<ord;++h)for(int v=0;v<n;++v){auto k=idx(h,v),j=(h+1)%ord;
  rt[k][0]=idx(j,f.id.at(f.mul(f.elem[v],f.elem[uh[h]])));rt[k][2]=idx(j,v);
  lt[k][0]=idx(j,f.id.at(f.mul(4,f.elem[f.shift[v]])));lt[k][2]=idx(j,f.shift[v]);
 }
 for(int i=0;i<N;++i)for(int c:{0,2}){rt[rt[i][c]][c^1]=i;lt[lt[i][c]][c^1]=i;}
 vector<int> cls(N,-1),represent;vector<vector<int>> group;
 for(int i=0;i<N;++i)if(cls[i]<0){int j=group.size();vector<int> todo{i};cls[i]=j;
  for(size_t t=0;t<todo.size();++t)for(int c:{0,2}){int v=rt[lt[todo[t]][c]][c^1];if(cls[v]<0){cls[v]=j;todo.push_back(v);}}
  group.push_back(std::move(todo));represent.push_back(i);
 }
 auto read=[&](string w,int z=0){for(char c:w)z=rt[z][c=='x'?0:c=='X'?1:c=='y'?2:3];return z;};
 auto inv=[](string w){reverse(w.begin(),w.end());for(char& c:w)c^=32;return w;};
 ofstream file(argv[2],ios::binary);auto write=[&](int x){file.write(reinterpret_cast<char*>(&x),4);};
 write(N);file.write(reinterpret_cast<char*>(rt.data()),N*sizeof(rt[0]));
 string a,b;while(cin>>a>>b){
  if(read(a))return 2;vector<unsigned char> dist(group.size(),3);dist[0]=0;
  for(auto w:{b,inv(b)})dist[cls[read(w)]]=min<int>(1,dist[cls[read(w)]]);
  for(auto w:{b,inv(b)})for(auto t:{b,inv(b)})for(int v:group[cls[read(t)]]){
    int dest=cls[read(w,v)];dist[dest]=min<int>(2,dist[dest]);}
  for(auto w:{a,b}){write(w.size());file.write(w.data(),w.size());}
  int totals[4]={};for(int i=0;i<N;++i){unsigned char d=dist[cls[i]];file.put(d);++totals[d];}
  cout<<a<<" "<<b<<" "<<N<<" "<<group.size();for(int i:totals)cout<<" "<<i;cout<<endl;
 }
}
