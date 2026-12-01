// Bounded orientable genus by separating or nonseparating cancellation arcs.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#include <tuple>
using namespace std;
struct Genus{
 map<pair<int,List>,bool> memo;
 Solver disk;
 bool test(List words,int g){
   Vec sum{};
   for(auto& w:words){w=cycle(w);Word least=w;for(size_t k=1;k<w.size();++k)least=min(least,rot(w,k));w=least;
       auto v=abel(w);sum.first+=v.first;sum.second+=v.second;}
   if(sum!=Vec{})return false;
   words.erase(remove(words.begin(),words.end(),""),words.end());sort(words.begin(),words.end());
   if(words.empty())return true;if(g==0)return disk.solve(words);
   auto k=make_pair(g,words);auto it=memo.find(k);if(it!=memo.end())return it->second;
   bool yes=branch(words,g);if(memo.size()<150000)memo.emplace(k,yes);return yes;
 }
 bool branch(List const& ws,int g){
   int face=0,pos=0,score=1000000;array<int,128> freq{};for(auto&w:ws)for(char c:w)++freq[int(c)];
   for(int i=0;i<int(ws.size());++i)for(int k=0;k<int(ws[i].size());++k){
       int s=freq[int(inv(ws[i][k]))]+int(count(ws[i].begin(),ws[i].end(),inv(ws[i][k])));
       if(s<score){score=s;face=i;pos=k;}}
   Word w=rot(ws[face],pos);List rest=ws;rest.erase(rest.begin()+face);
   for(int j=1;j<int(w.size());++j)if(w[j]==inv(w[0])){
       Word a=w.substr(1,j-1),b=w.substr(j+1);List smaller=rest;smaller.push_back(a);smaller.push_back(b);
       if(test(smaller,g-1))return true;
       for(size_t mask=0;mask<(size_t(1)<<rest.size());++mask){
           List left{a},right{b};Vec net=abel(a);
           for(size_t i=0;i<rest.size();++i){if(mask>>i&1){left.push_back(rest[i]);auto h=abel(rest[i]);net.first+=h.first;net.second+=h.second;}
           else right.push_back(rest[i]);}
           if(net!=Vec{})continue;
           for(int h=0;h<=g;++h)if(test(left,h)&&test(right,g-h))return true;
       }
   }
   set<List> seen;
   for(size_t k=0;k<rest.size();++k)for(size_t j=0;j<rest[k].size();++j)if(rest[k][j]==inv(w[0])){
       List u=rest;u[k]=cycle(w.substr(1)+rest[k].substr(j+1)+rest[k].substr(0,j));
       if(seen.insert(u).second && test(u,g))return true;}
   return false;
 }
};
int main(int argc,char**argv){if(argc!=2)return 2;int g=stoi(argv[1]);string line;
 while(getline(cin,line)){istringstream s(line);string w;List ws;while(s>>w)ws.push_back(w);
    if(ws.size()>20)return 2;Genus G;cout<<int(G.test(ws,g))<<' '<<G.memo.size()<<endl;}}
