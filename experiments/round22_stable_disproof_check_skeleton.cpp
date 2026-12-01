// Verify each reported modular hole using exact-time half paths and reversible pruning.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#if __has_include(<boost/unordered/unordered_flat_set.hpp>)
#include <boost/unordered/unordered_flat_set.hpp>
template<class... T>using FlatSet=boost::unordered_flat_set<T...>;
#else
#include <unordered_set>
template<class... T>using FlatSet=std::unordered_set<T...>;
#endif
using M=uint64_t;
using State=std::array<M,4>; // three labelled matrices and the Nielsen program counter
struct Mix{
 size_t operator()(const State& s)const{
  uint64_t h=0x517cc1b727220a95ULL;
  for(auto v:s){h^=v+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);h^=h>>31;h*=0x94d049bb133111ebULL;}
  return h^(h>>29);
 }
};
using Set=FlatSet<State,Mix>;
using Half=std::vector<Set>;
struct Instruction{int receiver,donor;bool negative;};
class Ring{
 unsigned m;
 M make(uint64_t a,uint64_t b,uint64_t c,uint64_t d)const{
  return ((a%m)<<48)|((c%m)<<32)|((b%m)<<16)|(d%m);
 }
public:
 M low_mask;
 std::array<M,4> letters;
 M identity,z;
 M multiply(M p,M q)const{
  auto column=[&](M t,unsigned offset){return std::array<uint64_t,2>{(t>>(offset+16))&65535,(t>>offset)&65535};};
  auto a=column(p,32),b=column(p,0),x=column(q,32),y=column(q,0);
  return make(x[0]*a[0]+x[1]*b[0],y[0]*a[0]+y[1]*b[0],x[0]*a[1]+x[1]*b[1],y[0]*a[1]+y[1]*b[1]);
 }
 M inverse(M p)const{return make(p&65535,m-((p>>16)&65535),m-((p>>32)&65535),p>>48);}
 Ring(unsigned modulus,int mode):m(modulus){
  low_mask=0x0001000100010001ULL*(m/2-1);
  identity=make(1,0,0,1);
  auto x=make(1,1,0,1),y=make(1,0,m-1,1);z=identity;
  if(mode==1)z=make(3,4,2,3);
  if(mode==2){
   x=make(1,7,0,1);
   // Conjugation of [1,7;0,1] by [1,0;t,1], at t=1 and t=2.
   y=make(uint64_t(1)-7,7,uint64_t(0)-7,8);
   z=make(uint64_t(1)-14,7,uint64_t(0)-28,15);
  }
  if(mode==3){y=make(1,0,5,1);z=make(2,1,1,1);}
  letters={x,inverse(x),y,inverse(y)};
 }
 M word(std::string s)const{M w=identity;for(char c:s)w=multiply(w,letters[std::string("xXyY").find(c)]);return w;}
};
class Check{
 std::vector<Instruction> ops;
 std::array<int,3> permutation{};
 int total,mode;size_t cap;
 bool control,basis_control;
 template<class F>void steps(const Ring& g,State s,bool reverse,F emit)const{
  emit(s); // An extra wait makes the cost test a closed bound.
  for(int i=0;i<3;i++)for(int k=0;k<4;k++){
   auto t=s;t[i]=g.multiply(g.letters[k],g.multiply(s[i],g.letters[k^1]));
   if(t[i]!=s[i])emit(t);
  }
  auto j=s[3];
  if((!reverse&&j==ops.size())||(reverse&&!j))return;
  auto op=ops[reverse?j-1:j];
  if(op.donor==3)s[op.receiver]=g.inverse(s[op.receiver]);
  else s[op.receiver]=g.multiply(s[op.receiver],op.negative!=reverse?g.inverse(s[op.donor]):s[op.donor]);
  s[3]=reverse?j-1:j+1;emit(s);
 }
 static State lower(const Ring& g,State s){for(int i=0;i<3;i++)s[i]&=g.low_mask;return s;}
 Half expand(const Ring& g,int side,const Half& prior)const{
  int radius=side?total-total/2:total/2;
  Half h(radius+1);State start{};
  if(!side)start={g.word(basis_control?"xy":"xxxYYYY"),g.word(basis_control?"y":"xyxYXY"),g.z,0};
  else{
   start[permutation[0]]=control?g.inverse(g.word("xxxYYYY")):g.letters[0];
   start[permutation[1]]=control?g.word("xyxYXY"):g.letters[2];
   start[permutation[2]]=g.z;start[3]=ops.size();
  }
  h[0].insert(start);
  for(int d=1;d<=radius;d++){
   for(auto s:h[d-1])steps(g,s,side,[&](State t){
    int left=side?int(t[3]):int(ops.size()-t[3]);if(left>total-d)return;
    if(prior.empty()||prior[d].count(lower(g,t)))h[d].insert(t);
   });
   if(h[d].size()>cap)throw std::length_error("audit cap");
  }
  return h;
 }
 void trim(const Ring& g,Half& h,bool side)const{
  for(int d=h.size()-1;d>0;d--){
   Set parents;for(auto s:h[d])steps(g,s,!side,[&](State t){if(h[d-1].count(t))parents.insert(t);});
   h[d-1].swap(parents);
  }
 }
public:
 Check(std::string line,int c,int variant,size_t limit,bool positive=false,bool from_basis_marking=false):mode(variant),cap(limit),control(positive),basis_control(from_basis_marking){
  std::istringstream in(line);std::vector<std::string> parts;std::string w;while(in>>w)parts.push_back(w);
  for(int i=0;i<3;i++)permutation[i]=parts.back()[i]-'0';parts.pop_back();
  for(auto& v:parts)ops.push_back({v[0]-'0',v[1]-'0',v[2]=='m'});total=ops.size()+c;
 }
 int solve(int last){
  Half previous[2];
  for(int m=2;m<=last;m*=2){
   Ring g(m,mode);auto a=expand(g,0,previous[0]),b=expand(g,1,previous[1]);
   Set common;for(auto s:a.back())if(b.back().count(s))common.insert(s);
   if(common.empty())return m;
   if(m==last)return 0;
   a.back()=common;b.back().swap(common);trim(g,a,false);trim(g,b,true);previous[0]=std::move(a);previous[1]=std::move(b);
  }
  return 0;
 }
};
int main(int argc,char** argv){
 if(argc==2&&std::string(argv[1])=="--control"){
  if(Check("20p 12p 03p 12m 20p 012",4,2,100000,true).solve(65536))return 2;
  if(Check("01m 012",0,2,100000,false,true).solve(65536))return 2;
  std::cout<<"{\"accepted\":1,\"basis_marking\":1}\n";return 0;
 }
 if(argc!=4)return 1;
 int c=std::stoi(argv[1]),mode=std::stoi(argv[2]),cap=std::stoi(argv[3]);std::string line;
 while(std::getline(std::cin,line)){
  std::istringstream in(line);int limit,finished;size_t peak;in>>limit>>finished>>peak;std::string prog;std::getline(in,prog);
  if(!finished||!limit)return 3;
  int stop=Check(prog,c,mode,cap).solve(limit);
  if(stop!=limit)throw std::runtime_error("independent modulus mismatch");
  std::cout<<stop<<" "<<1<<" "<<peak<<prog<<std::endl;
 }
}
