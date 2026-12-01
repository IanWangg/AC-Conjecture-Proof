// Fold the unknown middle of a separating bridge into a labelled rose.
// A loop in the original graph has zero parity on its connector edges.
#include <algorithm>
#include <array>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
struct Basis{array<U,64> pivot{};
    bool add(U a,bool put){while(a){int j=63-__builtin_clzll(a);if(!pivot[j]){if(put)pivot[j]=a;return false;}a^=pivot[j];}return true;}};
int cv(char c){return c=='x'?0:c=='X'?1:c=='y'?2:3;}
using Graph=vector<array<vector<pair<int,U>>,4>>;
void edge(Graph& g,int a,int c,int b,U charge){g[a][c].push_back({b,charge});g[b][c^1].push_back({a,charge});}
struct Product{
    const Graph& g;int k,width;unordered_map<U,pair<int,U>> seen;vector<Basis> spaces;
    U encode(const vector<int>& v){U key=0;for(int a:v)key=key*g.size()+a;return key;}
    pair<int,U> component(U key){
        auto it=seen.find(key);if(it!=seen.end())return it->second;
        int id=spaces.size();spaces.emplace_back();seen[key]={id,0};vector<U> todo{key};
        for(size_t j=0;j<todo.size();++j){U from=todo[j],at=from,path=seen.at(from).second;array<int,5> v{};
            for(int z=k-1;z>=0;--z){v[z]=at%g.size();at/=g.size();}
            for(int c=0;c<4;++c){
                auto step=[&](auto&& next,int i,U dest,U wt)->void{
                    if(i==k){auto [it,add]=seen.emplace(dest,pair{id,path^wt});if(add)todo.push_back(dest);else spaces[id].add(path^wt^it->second.second,true);return;}
                    for(auto [b,u]:g[v[i]][c])next(next,i+1,dest*g.size()+b,wt^(u<<(i*width)));
                };step(step,0,0,0);
            }
        }return seen.at(key);
    }
    bool test(const vector<int>& v,U want){auto [id,p]=component(encode(v));return spaces[id].add(want,false);}
};
using Rule=vector<vector<pair<int,int>>>;
struct Trial{Rule moves,loops;};

int main(int argc,char**argv){int cap=argc>1?stoi(argv[1]):2;if(cap<1 || cap>3)return 2;string name;int n,l;
while(cin>>name>>n>>l){Graph base(n);for(int i=0;i<l;++i){int a,b;U t;char c;cin>>a>>c>>b>>t;edge(base,a,cv(c),b,t);}
int rank,ns;cin>>rank>>ns;vector<vector<Trial>> choices(ns);for(auto& al:choices){int k;cin>>k;al.resize(k);
 for(auto& t:al)for(auto* rule:{&t.moves,&t.loops}){int k;cin>>k;rule->resize(k);for(auto& m:*rule){int k;cin>>k;m.resize(k);for(auto& [a,b]:m)cin>>a>>b;}}}
int count;cin>>count;vector<int> passed(ns);for(int i=0;i<count;++i){int a,b;string p,q;cin>>a>>b>>p>>q;Graph g=base;int hub=g.size();g.emplace_back();
auto attach=[&](int a,string w){for(size_t j=0;j<w.size();++j){int b=hub;if(j+1<w.size()){b=g.size();g.emplace_back();}edge(g,a,cv(w[j]),b,0);a=b;}};attach(a,p);attach(b,q);
for(int j=0;j<2;++j)edge(g,hub,2*j,hub,U(1)<<(rank+j));
vector<Product> pr;for(int j=1;j<=cap;++j)pr.push_back(Product{g,j,rank+2});if((rank+2)*cap>=64)return 3;
for(int si=0;si<ns;++si){for(auto& t:choices[si]){bool ok=true;
for(int mode=0;mode<2 && ok;++mode)for(auto& m:mode?t.loops:t.moves){for(unsigned z=1;z<(1u<<m.size()) && ok;++z){int k=__builtin_popcount(z);if(k>cap)continue;
vector<int>a,b;U d=0;for(size_t j=0;j<m.size();++j)if(z>>j&1){d^=U(m[j].second)<<((rank+2)*a.size());a.push_back(m[j].first);b.push_back(m[j].second);}
auto& P=pr[k-1];if(mode)ok=P.test(a,d);else ok=P.component(P.encode(a)).first==P.component(P.encode(b)).first;
}if(!ok)break;}if(ok){++passed[si];break;}}}
}cout<<name<<' '<<count;for(int v:passed)cout<<' '<<v;cout<<endl;}}
