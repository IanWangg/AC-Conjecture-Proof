// Lift a fixed Nielsen instruction sequence with a bounded number of original-letter conjugations.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#if __has_include(<boost/unordered/unordered_flat_map.hpp>)
#include <boost/unordered/unordered_flat_map.hpp>
template<class... T>using FlatMap=boost::unordered_flat_map<T...>;
#else
#include <unordered_map>
template<class... T>using FlatMap=std::unordered_map<T...>;
#endif
using Mat=uint64_t;using S=std::array<Mat,3>;
struct Hash{size_t operator()(S s)const{uint64_t h=1;for(auto a:s){a^=a>>30;a*=0xbf58476d1ce4e5b9ULL;a^=a>>27;a*=0x94d049bb133111ebULL;h=(h^a)*0x9e3779b185ebca87ULL;}return h^(h>>31);}};
using Layer=FlatMap<S,uint8_t,Hash>;
using Layers=std::vector<Layer>;
struct Op{int i,j,sg;};
struct Tier{
 int mod;Mat mask,lowmask,I=1+(1ULL<<48),X,Y,Z;
 std::array<Mat,4> letters;
 Mat pack(int a,int b,int c,int d)const{
  return (uint64_t(uint16_t(a)) | uint64_t(uint16_t(b))<<16 | uint64_t(uint16_t(c))<<32 | uint64_t(uint16_t(d))<<48)&mask;
 }
 Mat mul(Mat a,Mat b)const{
  uint32_t x=uint16_t(a),y=uint16_t(a>>16),z=uint16_t(a>>32),w=a>>48;
  uint32_t e=uint16_t(b),f=uint16_t(b>>16),g=uint16_t(b>>32),h=b>>48;
  return pack(x*e+y*g,x*f+y*h,z*e+w*g,z*f+w*h);
 }
 Mat inv(Mat a)const{return pack(a>>48,-int(uint16_t(a>>16)),-int(uint16_t(a>>32)),a);}
 Tier(int m,int mode):mod(m){mask=0x0001000100010001ULL*(m-1);lowmask=0x0001000100010001ULL*(m/2-1);
  X=pack(1,1,0,1);Y=pack(1,0,-1,1);Z=I;
  if(mode==1)Z=pack(3,4,2,3);
  if(mode==2){X=pack(1,7,0,1);auto t=pack(1,0,1,1);Y=mul(mul(t,X),inv(t));Z=mul(mul(t,Y),inv(t));}
  if(mode==3){X=pack(1,1,0,1);Y=pack(1,0,5,1);Z=pack(2,1,1,1);}
  letters={X,inv(X),Y,inv(Y)};
 }
 Mat word(std::string s)const{Mat a=I;for(char c:s)a=mul(a,letters[std::string("xXyY").find(c)]);return a;}
};
struct Result{int stop;bool complete;size_t peak;};
class Search{
 std::vector<Op> ops;std::array<int,3> perm;
 bool control=false, basis_control=false;
 int budget,mode;size_t cap,peak=0;
 Layers half(const Tier& g,int side,const Layers& prev){
  int n=ops.size();Layers layers(n+1);
  S state;
  if(!side)state={g.word(basis_control?"xy":"xxxYYYY"),g.word(basis_control?"y":"xyxYXY"),g.Z};
  else{state[perm[0]]=control?g.inv(g.word("xxxYYYY")):g.X;state[perm[1]]=control?g.word("xyxYXY"):g.Y;state[perm[2]]=g.Z;}
  for(int j=0;j<=n;j++){
   int t=side?n-j:j;auto& cur=layers[t];
   std::vector<std::vector<S>> buckets(budget+1);
   auto put=[&](S s,int cost){
    if(!prev.empty()){
     S u{s[0]&g.lowmask,s[1]&g.lowmask,s[2]&g.lowmask};
     auto it=prev[t].find(u);if(it==prev[t].end()||it->second+cost>budget)return;
    }
    auto [it,fresh]=cur.emplace(s,cost);
    if(fresh||cost<it->second){it->second=cost;buckets[cost].push_back(s);}
    if(cur.size()>cap)throw std::length_error("layer cap");
   };
   if(j==0)put(state,0);
   else{
    Op o=ops[side?t:t-1];if(side)o.sg=-o.sg;
    for(auto& [s,c]:layers[side?t+1:t-1]){
     auto u=s;u[o.i]=o.j==3?g.inv(s[o.i]):g.mul(s[o.i],o.sg<0?g.inv(s[o.j]):s[o.j]);put(u,c);
    }
   }
   for(int k=0;k<budget;k++)for(S s:buckets[k])if(cur.at(s)==k){
    for(int i=0;i<3;i++)for(int c=0;c<4;c++){auto u=s;u[i]=g.mul(g.mul(g.letters[c],s[i]),g.letters[c^1]);
     if(u[i]!=s[i])put(u,k+1);}
   }
   peak=std::max(peak,cur.size());if(cur.empty())break;
  }
  return layers;
 }
public:
 Search(std::string line,int c,int m,int limit,bool positive=false,bool from_basis_marking=false):control(positive),basis_control(from_basis_marking),budget(c),mode(m),cap(limit){
  std::istringstream in(line);std::string s;std::vector<std::string> parts;while(in>>s)parts.push_back(s);
  for(int i=0;i<3;i++)perm[i]=parts.back()[i]-'0';parts.pop_back();
  for(auto& s:parts)ops.push_back({s[0]-'0',s[1]-'0',s[2]=='p'?1:-1});
 }
 Result solve(){
  Layers f,b;for(int m=2;m<=65536;m*=2){
   Tier t(m,mode);
   try{
    auto forward=half(t,0,b);
    if(forward.back().empty())return {m,true,peak};
    auto back=half(t,1,f);
    for(size_t i=0;i<forward.size();i++){
     Layer p,q;for(auto& [s,c]:forward[i]){
      auto it=back[i].find(s);if(it!=back[i].end()&&it->second+c<=budget){p.emplace(s,c);q.emplace(s,it->second);}
     }
     if(p.empty())return {m,true,peak};
     forward[i].swap(p);back[i].swap(q);
    }
    f=std::move(forward);b=std::move(back);
   }catch(std::length_error&){return {m,false,peak};}
  }return {0,false,peak};
 }
};
int main(int argc,char** argv){if(argc==2&&std::string(argv[1])=="--control"){
 auto r=Search("20p 12p 03p 12m 20p 012",4,2,100000,true).solve();
 if(r.stop!=0||Search("01m 012",0,2,100000,false,true).solve().stop!=0)return 2;
 std::cout<<"{\"accepted\":1,\"basis_marking\":1}\n";return 0;
 }
 if(argc!=4)return 1;std::string line;while(std::getline(std::cin,line)){
 auto r=Search(line,std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3])).solve();
 std::cout<<r.stop<<" "<<r.complete<<" "<<r.peak<<" "<<line<<std::endl;
}}
