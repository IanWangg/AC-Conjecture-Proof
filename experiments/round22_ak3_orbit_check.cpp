// Independently fold based loops, project cycles of the fibre square to chord coordinates,
// and exhaust the permutations of the marked boundary homology classes.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using Bits=uint64_t;
struct UF{vector<int> p;int add(){p.push_back(p.size());return p.size()-1;}int find(int a){return p[a]==a?a:p[a]=find(p[a]);}void join(int a,int b){p[find(a)]=find(b);}};
struct Span{
    array<Bits,64> a{};
    Bits rem(Bits z)const{for(int j=63;j>=0;--j)if((z>>j)&1)z^=a[j];return z;}
    void add(Bits v){v=rem(v);if(v)a[63-__builtin_clzll(v)]=v;}
};
struct Loops{
    struct Edge{int a,b;char label;Bits chord=0;};
    map<pair<int,char>,pair<int,Bits>> move;
    vector<Edge> pos;vector<Bits> chains;vector<Span> spaces;int rank=0,n=0;
    Loops(const vector<string>& terms,bool fibre=true){
        UF uf;uf.add();vector<Edge> tmp;
        for(string s:terms){int v=0;for(size_t i=0;i<s.size();++i){char c=s[i];int j=i+1==s.size()?0:uf.add();
            if(islower(c))tmp.push_back({v,j,c});else tmp.push_back({j,v,char(tolower(c))});v=j;}}
        for(;;){map<pair<int,char>,int> seen;bool did=false;
            for(auto e:tmp)for(auto [a,b,c]:{tuple{e.a,e.b,e.label},tuple{e.b,e.a,char(toupper(e.label))}}){
                a=uf.find(a);b=uf.find(b);auto [it,fresh]=seen.emplace(pair{a,c},b);
                if(!fresh && uf.find(it->second)!=b){uf.join(b,it->second);did=true;}
            }if(!did)break;
        }
        map<int,int> ids;ids[uf.find(0)]=0;for(size_t j=0;j<uf.p.size();++j)ids.emplace(uf.find(j),ids.size());n=ids.size();
        set<tuple<int,char,int>> sorted;for(auto e:tmp)sorted.emplace(ids.at(uf.find(e.a)),e.label,ids.at(uf.find(e.b)));
        UF tree;for(int j=0;j<n;++j)tree.add();
        for(auto [a,c,b]:sorted){Bits k=0;if(tree.find(a)==tree.find(b)){if(rank>=31)throw logic_error("chord width");k=Bits(1)<<rank++;}
            else tree.join(a,b);pos.push_back({a,b,c,k});move[{a,c}]={b,k};move[{b,char(toupper(c))}]={a,k};}
        for(string s:terms){int v=0;Bits t=0;for(char c:s){auto q=move.at({v,c});v=q.first;t^=q.second;}
            if(v)throw logic_error("nonclosed generator");chains.push_back(t);}
        if(!fibre)return;
        vector<vector<pair<int,Bits>>> adj(n*n);for(auto e:pos)for(auto f:pos)if(e.label==f.label){
            int a=e.a*n+f.a,b=e.b*n+f.b;Bits t=e.chord|(f.chord<<rank);adj[a].emplace_back(b,t);adj[b].emplace_back(a,t);}
        vector<bool> seen(n*n);vector<Bits> path(n*n);
        for(int i=0;i<n*n;++i)if(!seen[i]){Span sp;vector<int> stack{i};seen[i]=true;
            while(!stack.empty()){int a=stack.back();stack.pop_back();for(auto [b,z]:adj[a]){
                if(seen[b])sp.add(path[a]^z^path[b]);else{seen[b]=true;path[b]=path[a]^z;stack.push_back(b);}
            }}spaces.push_back(sp);}
    }
    map<pair<Bits,Bits>,bool> cache;
    bool agree(Bits a,Bits b){if(a==b)return true;if(a>b)swap(a,b);auto [i,k]=cache.emplace(pair{a,b},false);
        if(k){auto z=a|(b<<rank);for(auto& s:spaces)if(!s.rem(z)){i->second=true;break;}}return i->second;}
};
bool compatible(Loops& h,string m,int f,string s,string labels){
    struct Row{int type,l,r,sg;};vector<Row> nodes{{0,-1,-1,1},{1,-1,-1,1}};
    int r[2]={0,1},last=0;
    for(size_t j=0;j<s.size();++j){last=m[min(j,m.size()-1)]=='A'?f:1-f;
        int v=nodes.size();nodes.push_back({int(j)+2,r[last],r[1-last],s[j]=='+'?1:-1});r[last]=v;}
    string word;vector<vector<pair<int,int>>> ends(labels.size()+1);
    auto flatten=[&](auto&& fn,int id,int sg)->void{
        auto t=nodes[id];int start=word.size();
        if(t.type<2){word+=sg==1?"xy"[t.type]:"XY"[t.type];return;}
        if(sg==1){fn(fn,t.l,1);fn(fn,t.r,t.sg);}else{fn(fn,t.r,-t.sg);fn(fn,t.l,-1);}
        ends[word.size()].emplace_back(t.type,start);
    };flatten(flatten,r[last],1);
    map<char,map<Bits,int>> pool;for(size_t i=0;i<labels.size();++i)++pool[labels[i]][h.chains[i]];
    vector<vector<Bits>> groups(nodes.size());vector<Bits> sum{0};
    auto enumerate=[&](auto&& fn,size_t j)->bool{
        if(j==word.size())return true;
        for(auto& [z,count]:pool[word[j]])if(count){--count;sum.push_back(sum.back()^z);vector<int> changed;bool ok=true;
            for(auto [k,start]:ends[j+1]){
                Bits val=sum.back()^sum[start];for(auto b:groups[k])if(!h.agree(val,b)){ok=false;break;}
                if(!ok)break;groups[k].push_back(val);changed.push_back(k);
            }
            if(ok && fn(fn,j+1))return true;sum.pop_back();++count;for(int k:changed)groups[k].pop_back();
        }return false;
    };return enumerate(enumerate,0);
}
#ifndef ROUND22_ORBIT_LIBRARY
int main(){string line;while(getline(cin,line)){istringstream in(line);string m,s,labels,w;int f;in>>m>>f>>s>>labels;
    vector<string> t;while(in>>w)t.push_back(w);Loops h(t);cout<<h.n<<' '<<h.rank<<' '<<compatible(h,m,f,s,labels)<<endl;}}

#endif
