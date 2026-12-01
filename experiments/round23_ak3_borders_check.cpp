// Complete one-interval two-track test in the semigroup of partial maps.
// Build middle signatures from a left-extension automaton; border powers are finite in that semigroup.
#define main round22_entry
#include "round22_ak3_corridors.cpp"
#undef main
#include <fstream>
#include <numeric>
#include <sstream>
using Fn=vector<signed char>;
Fn then(const Fn& a,const Fn& b){Fn ans(a.size(),-1);for(size_t i=0;i<a.size();++i)if(a[i]>=0)ans[i]=b[a[i]];return ans;}
Fn trans(const Fn& a){Fn b(a.size(),-1);for(size_t i=0;i<a.size();++i)if(a[i]>=0)b[a[i]]=i;return b;}
int rankof(const Fn& a){return count_if(a.begin(),a.end(),[](int v){return v>=0;});}
struct Union{vector<int> parent;Union(int n):parent(n){iota(parent.begin(),parent.end(),0);}
 int root(int v){while(parent[v]!=v){parent[v]=parent[parent[v]];v=parent[v];}return v;}
 void link(int a,int b){parent[root(a)]=root(b);}};
struct Test{
 int n,cut;Graph g;Fn id;array<Fn,4> letters;
 vector<vector<Rule>> signs;vector<Fn> monoid;
 Fn word(string s){Fn z=id;for(char c:s)z=then(z,letters[code(c)]);return z;}
 void read(){
    string name;int nc;cin>>name>>nc;if(nc!=2)throw logic_error("two cores");
    for(int j=0;j<2;++j){int m,l;cin>>m>>l;int off=g.size();if(j)cut=off;
        g.resize(off+m,{-1,-1,-1,-1});while(l--){int a,b;char c;cin>>a>>c>>b;edge(g,off+a,code(c),off+b);}}
    n=g.size();if(n>=127)throw logic_error("vertex width");
    for(int j=0;j<n;++j){id.push_back(j);for(int c=0;c<4;++c)letters[c].push_back(g[j][c]);}
    int ns;cin>>ns;signs.resize(ns);
    for(auto& al:signs){int k;cin>>k;al.resize(k);for(auto& r:al){int m;cin>>m;r.resize(m);for(auto& op:r){
        int t;cin>>t;op.resize(t);for(auto&[a,b]:op)cin>>a>>b;}}}
    set<Fn> known{id};monoid={id};for(size_t i=0;i<monoid.size();++i)for(auto& l:letters){
        Fn u=then(l,monoid[i]);if(known.insert(u).second)monoid.push_back(u);}
 }
 bool prefix(int v,int root,string p){
    if(v==root)return false;for(char c:p){v=g[v][code(c)];if(v<0)return false;if(v==root)return true;}return true;
 }
 using Over=set<pair<int,int>>;
 virtual unsigned allows(int a,int b,Fn const& f,Over const& over,Union prior,unsigned flags){
    auto join=[&](int i,int j,int x,int y){prior.link(i*n+j,x*n+y);prior.link(j*n+i,y*n+x);};
    for(int i=0;i<n;++i)if(f[i]>=0 && i!=a && f[i]!=b)join(a,i,b,f[i]);
    for(auto [u,v]:over)join(a,u,v,b);
    unsigned yes=0;
    for(int j=0;j<int(signs.size());++j)if(flags>>j&1)for(auto& r:signs[j]){
        bool ok=true;for(auto& m:r)for(int i=0;i<int(m.size()) && ok;++i)for(int k=0;k<i;++k)
           if(prior.root(m[i].first*n+m[k].first)!=prior.root(m[i].second*n+m[k].second)){ok=false;break;}
        if(ok){yes|=1u<<j;break;}}
    return yes;
 }
 void run(int a,int b,string p,string q,unsigned flags){
    Union base(n*n);for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(i!=j)
        for(int c:{0,2})if(g[i][c]>=0 && g[j][c]>=0)base.link(i*n+j,g[i][c]*n+g[j][c]);
    string suffix=q;reverse(suffix.begin(),suffix.end());for(char& c:suffix)c^=32;
    Fn P=word(p),Q=word(suffix);
    // Prepend the unknown middle to the prescribed suffix, retaining the first letter.
    set<pair<Fn,int>> seen;vector<pair<Fn,int>> todo{{Q,code(suffix[0])}};seen.insert(todo[0]);
    set<Fn> signatures;
    for(size_t i=0;i<todo.size();++i){auto [t,c]=todo[i];
        if((code(p.back())^1)!=c)signatures.insert(then(P,t));
        for(int d=0;d<4;++d)if(d!=(c^1)){auto v=make_pair(then(letters[d],t),d);if(seen.insert(v).second)todo.push_back(v);}}
    Over broad;for(int u=0;u<cut;++u)if(prefix(u,a,p))for(int v=cut;v<n;++v)if(prefix(v,b,q))broad.emplace(u,v);
    map<Fn,unsigned> trials;int minrank=n+1;
    for(auto& f:signatures){auto yes=allows(a,b,f,broad,base,flags);if(yes){trials[f]=yes;minrank=min(minrank,rankof(f));}}
    map<Fn,Over> choices;
    vector<Fn> acts;for(auto& f:monoid)if(rankof(f)>=minrank)acts.push_back(f);
    for(auto& u:acts){auto U=trans(u);for(auto& v:acts){
        if(v[b]<0 || u[v[b]]<0)continue;int dst=u[v[b]];
        auto V=trans(v);if(V[a]<0 || U[V[a]]<0)continue;int src=U[V[a]];
        if(!broad.count({src,dst}))continue;
        auto h=then(v,u);Fn state=then(u,h); // U (V U)^k, k >= 1
        set<Fn> powers;
        while(rankof(state)>=minrank && powers.insert(state).second){
            if(trials.count(state))choices[state].emplace(src,dst);
            state=then(state,h);
        }
    }}
    unsigned live=0;int surviving=0;
    for(auto& [f,mask]:trials){unsigned v=allows(a,b,f,choices[f],base,mask);live|=v;surviving+=(v!=0);}
    cout<<a<<' '<<b<<' '<<p<<' '<<q<<' '<<signatures.size()<<' '<<trials.size()<<' '<<surviving<<' '<<live<<endl;
 }
};
#ifndef ROUND23_SWITCH_BORDER
int main(int argc,char**argv){
 if(argc!=2)return 2;Test t;t.read();ifstream in(argv[1]);int a,b;string p,q;unsigned flags;
 while(in>>a>>b>>p>>q>>flags)t.run(a,b,p,q,flags);
}

#endif
