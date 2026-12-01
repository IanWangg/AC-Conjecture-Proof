// Pairwise synchronized paths after projecting each unknown bridge middle to its own rose.
#define main round22_entry
#include "round22_ak3_corridors.cpp"
#undef main
#include <fstream>
#include <sstream>
#include <numeric>
using Nfa=vector<array<vector<int>,4>>;
using Port=pair<int,int>;
void connect(Nfa& g,int a,int c,int b){
    g[a][c].push_back(b);g[b][c^1].push_back(a);
}
struct Pairs{
    int n;
    vector<int> parent;
    Pairs(const Nfa& g):n(g.size()),parent(n*n){
        iota(parent.begin(),parent.end(),0);
        for(int a=0;a<n;++a)for(int b=0;b<n;++b)for(int c:{0,2})
            for(int x:g[a][c])for(int y:g[b][c])join(a*n+b,x*n+y);
    }
    int root(int a){while(a!=parent[a]){parent[a]=parent[parent[a]];a=parent[a];}return a;}
    void join(int a,int b){a=root(a);b=root(b);if(a!=b)parent[a]=b;}
    bool accepts(const Map& m){
        for(size_t i=0;i<m.size();++i)for(size_t j=0;j<i;++j)
            if(root(m[i].first*n+m[j].first)!=root(m[i].second*n+m[j].second))return false;
        return true;
    }
};
int main(int argc,char**argv){
 if(argc!=3)return 2;ifstream sectors(argv[1]);int mid=stoi(argv[2]);
 string name;int nc;cin>>name>>nc;Nfa base;
 for(int i=0;i<nc;++i){int n,l;cin>>n>>l;int off=base.size();base.resize(off+n);
     while(l--){int a,b;char c;cin>>a>>c>>b;connect(base,a+off,code(c),b+off);}}
 int ns;cin>>ns;vector<vector<vector<int>>> trials(ns);map<Map,int> index;vector<Map> moves;
 for(auto& alts:trials){int k;cin>>k;alts.resize(k);for(auto& trial:alts){
     int m;cin>>m;while(m--){int n;cin>>n;Map path(n);for(auto& [a,b]:path)cin>>a>>b;
     auto [it,ins]=index.emplace(path,moves.size());if(ins)moves.push_back(path);trial.push_back(it->second);}}}
 string line;long long count=0,live=0;
 while(getline(sectors,line)){
    istringstream in(line);int slots=mid<0?3:4;vector<Port> ps(slots);
    for(auto& [a,c]:ps){char ch;in>>a>>ch;c=code(ch);}
    auto run=[&](vector<Port> ends,int mask){
        Nfa g=base;int arms=ends.size()/2;
        if(mid<0)g.emplace_back();
        for(int k=0;k<arms;++k){
            auto [a,c]=ends[2*k];auto [b,d]=ends[2*k+1];
            if(mask>>k&1){
                if((c^1)!=d)return;
                connect(g,a,c,b);
            }else{
                int t=g.size();g.emplace_back();connect(g,a,c,t);connect(g,b,d,t);
                connect(g,t,0,t);connect(g,t,2,t);
            }
        }
        ++count;Pairs pairs(g);vector<int> memo(moves.size(),-1);
        int flags=0;
        for(int si=0;si<ns;++si)for(auto& r:trials[si]){
            bool good=true;for(int j:r){
                if(memo[j]<0)memo[j]=pairs.accepts(moves[j]);
                if(!memo[j]){good=false;break;}}
            if(good){flags|=1<<si;break;}
        }
        if(flags){++live;for(auto [v,c]:ends)cout<<v<<' '<<string("xXyY")[c]<<' ';
            cout<<mask<<' '<<flags<<'\n';}
    };
    if(mid>=0){for(int mask=0;mask<4;++mask)run(ps,mask);}
    else{
        int hub=base.size();
        for(int c=0;c<4;++c)for(int d=0;d<4;++d)for(int e=0;e<4;++e)if(c!=d&&d!=e&&e!=c){
            vector<Port> ends{ps[0],{hub,c},ps[1],{hub,d},ps[2],{hub,e}};
            for(int mask=0;mask<8;++mask)run(ends,mask);
        }
    }
 }
 cerr<<name<<' '<<mid<<' '<<count<<' '<<live<<endl;
}
