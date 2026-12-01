// Count maximal zero-sum blocks of syllables; reserve a short block whose affine slope is nonzero.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
using Bag=vector<int>;
map<Bag,int> table;
int groups(Bag a){
 if(a.empty())return 0;sort(a.begin(),a.end());
 auto it=table.find(a);if(it!=table.end())return it->second;
 // An opposite pair in different blocks can replace both blocks by that pair and their union minus the pair.
 for(size_t i=0;i<a.size();++i)if(a[i]<0){
    auto it=lower_bound(a.begin()+i+1,a.end(),-a[i]);if(it!=a.end() && *it==-a[i]){
       auto b=a;b.erase(b.begin()+(it-a.begin()));b.erase(b.begin()+i);return table[a]=1+groups(b);}
 }
 map<int,int> counts;for(int x:a)++counts[x];
 int lead=a.back();--counts[lead];vector<pair<int,int>> choices(counts.begin(),counts.end());Bag outside;
 int best=0;
 auto make=[&](auto&&self,size_t j,int sum)->void{
    if(j==choices.size()){if(!sum)best=max(best,1+groups(outside));return;}
    auto [v,n]=choices[j];auto size=outside.size();
    for(int leave=0;leave<=n;++leave){self(self,j+1,sum+(n-leave)*v);outside.push_back(v);}outside.resize(size);
 };
 make(make,0,lead);return table[a]=best;
}
int main(){string line;while(getline(cin,line)){
 istringstream s(line);int degree,needed,n,m; s>>degree>>needed>>n>>m;
 map<pair<int,int>,int> f;int e,d;
 for(int i=0;i<n;++i){s>>e>>d;++f[{e,e*degree+d}];}
 Bag y(m);for(int& z:y)s>>z;int ybest=groups(y),best=0;
 vector<pair<pair<int,int>,int>> types(f.begin(),f.end());Bag rest;
 auto decide=[&](auto&&self,size_t j,int sum,int slope,int size)->void{
    if(j==types.size()){
        if(sum || !slope)return;best=max(best,1+groups(rest)+ybest);return;
    }
    auto [type,count]=types[j];auto [a,b]=type;size_t start=rest.size();
    for(int k=0;k<count;++k)rest.push_back(b);
    for(int k=0;k<=min(count,9-size);++k){
        self(self,j+1,sum+k*b,slope+k*a,size+k);if(k<count)rest.pop_back();
    }rest.resize(start);
 };
 decide(decide,0,0,0,0);cout<<(best>=needed)<<' '<<best<<'\n';
}}
