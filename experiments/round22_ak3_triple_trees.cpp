// Enumerate the labelled connecting tree of three pairwise disjoint immersed cores.
#define main round22_corridor_entry
#include "round22_ak3_corridors.cpp"
#undef main
#include <sstream>
struct Trees {
    Graph base;
    vector<vector<int>> verts;
    vector<vector<Rule>> trials;
    vector<long long> count;
    using Mask=__uint128_t;
    vector<pair<int,int>> ports;
    map<pair<int,int>,Mask> bit;
    map<vector<int>,int> discovered;
    vector<vector<Mask>> exits;
    vector<vector<int>> filters;
    int region(vector<int> seed) {
        auto old=discovered.find(seed);if(old!=discovered.end())return old->second;
        int id=exits.size();vector<vector<int>> todo{seed};discovered[seed]=id;set<Mask> ways;
        for(size_t j=0;j<todo.size();++j)for(int c=0;c<4;++c) {
            Mask mask=0;vector<int> dest;
            for(int v:todo[j]){int b=base[v][c];if(b<0)mask|=bit.at({v,c});else dest.push_back(b);}
            if(mask)ways.insert(mask);
            else if(discovered.emplace(dest,id).second)todo.push_back(dest);
        }
        exits.emplace_back(ways.begin(),ways.end());return id;
    }
    void prepare() {
        for(int v=0;v<int(base.size());++v)for(int c=0;c<4;++c)if(base[v][c]<0){
            if(ports.size()>=128)throw logic_error("port mask width");
            bit[{v,c}]=Mask(1)<<ports.size();ports.emplace_back(v,c);
        }
        set<vector<int>> distinct;
        for(auto& alternatives:trials)for(auto& rule:alternatives){set<int> needs;
            for(auto& move:rule){vector<int>a,b;for(auto [i,j]:move){a.push_back(i);b.push_back(j);}
                int x=region(a),y=region(b);if(x!=y){needs.insert(x);needs.insert(y);}}
            distinct.emplace(needs.begin(),needs.end());}
        filters.assign(distinct.begin(),distinct.end());
    }
    bool possible(Mask mask){
        for(auto& rule:filters){bool good=true;for(auto r:rule){
            if(none_of(exits[r].begin(),exits[r].end(),[&](Mask m){return (m&mask)==m;})){good=false;break;}}
            if(good)return true;}
        return false;
    }
    void test(Graph const& g) {
        ++count[0];Mask mask=0;
        for(size_t i=0;i<ports.size();++i){auto [v,c]=ports[i];if(g[v][c]>=0)mask|=Mask(1)<<i;}
        if(!possible(mask))return;
        Ends current;current.g=g;
        for(size_t i=0;i<trials.size();++i) if(current.any(trials[i])) ++count[i+1];
    }
    void join(Graph const& g,int a,int b,int len,function<void(Graph const&)> done) {
        for(int c=0;c<4;++c) if(g[a][c]<0) {
            Graph next=g;
            if(len==1) {
                if(g[b][c^1]>=0) continue;
                edge(next,a,c,b);done(next);
            } else {
                int t=next.size();next.push_back({-1,-1,-1,-1});edge(next,a,c,t);
                join(next,t,b,len-1,done);
            }
        }
    }
    void run(int mid,vector<int> len){
        count.assign(1+trials.size(),0);
        if(mid>=0) {
            int j=(mid+1)%3,k=(mid+2)%3;
            for(int a:verts[mid])for(int b:verts[j])join(base,a,b,len[0],[&](Graph const& partial){
                for(int c:verts[mid])for(int d:verts[k])join(partial,c,d,len[1],[&](Graph const& g){test(g);});
            });
        } else {
            Graph g=base;int hub=g.size();g.push_back({-1,-1,-1,-1});
            function<void(int,Graph const&)> branch=[&](int t,Graph const& cur){
                if(t==3){test(cur);return;}
                for(int v:verts[t])join(cur,v,hub,len[t],[&](Graph const& n){branch(t+1,n);});
            }; branch(0,g);
        }
    }
};
int main(int argc,char** argv){
    if(argc<4)return 2;int mid=stoi(argv[1]);vector<int> lens;
    for(int j=2;j<argc;++j)lens.push_back(stoi(argv[j]));
    if(mid < -1 || mid>2 || lens.size()!=(mid<0?3u:2u) || *min_element(lens.begin(),lens.end())<1)return 2;
    for(string name;cin>>name;){
        Trees s;int nc;cin>>nc;if(nc!=3)return 2;
        for(int i=0;i<3;++i){int n,l,off=s.base.size();cin>>n>>l;s.base.resize(off+n,{-1,-1,-1,-1});s.verts.emplace_back();
            for(int v=0;v<n;++v)s.verts.back().push_back(v+off);
            for(int t=0;t<l;++t){int a,b;char c;cin>>a>>c>>b;edge(s.base,off+a,code(c),off+b);}}
        int n;cin>>n;s.trials.resize(n);
        for(auto& opts:s.trials){int k;cin>>k;opts.resize(k);for(auto& r:opts){int k;cin>>k;r.resize(k);
            for(auto& move:r){int k;cin>>k;move.resize(k);for(auto& [a,b]:move)cin>>a>>b;}}}
        s.prepare();s.run(mid,lens);cout<<name;for(auto c:s.count)cout<<' '<<c;cout<<endl;
    }
}
