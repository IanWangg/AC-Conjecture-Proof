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
    void run(int mid){
        vector<int> pieces = mid<0?vector<int>{0,1,2}:vector<int>{(mid+1)%3,mid,(mid+2)%3,mid};
        vector<pair<int,int>> chosen;long long total=0, eligible=0, live=0;
        function<void(size_t,Mask)> visit=[&](size_t j,Mask mask){
            if(j<pieces.size()){
                for(int v:verts[pieces[j]])for(int c=0;c<4;++c){
                    if(base[v][c]>=0)continue;
                    Mask z=bit.at({v,c});if(mask&z)continue;
                    chosen.emplace_back(v,c);visit(j+1,mask|z);chosen.pop_back();
                }
                return;
            }
            ++total;if(!possible(mask))return;++eligible;
            Ends graph;graph.g=base;
            for(auto [v,c]:chosen){
                int tip=graph.g.size();graph.g.push_back({-1,-1,-1,-1});
                edge(graph.g,v,c,tip);graph.frontier.insert(tip);
            }
            vector<int> yes;
            for(int t=0;t<int(trials.size());++t)if(graph.any(trials[t]))yes.push_back(t);
            if(yes.empty())return;++live;
            for(auto [v,c]:chosen)cout<<v<<' '<<string("xXyY")[c]<<' ';
            cout<<"|";for(int t:yes)cout<<' '<<t;cout<<'\n';
        };
        visit(0,0);cerr<<mid<<' '<<total<<' '<<eligible<<' '<<live<<endl;
    }
};
int main(int argc,char** argv){
    if(argc!=2)return 2;int mid=stoi(argv[1]);if(mid< -1 || mid>2)return 2;
    for(string name;cin>>name;){Trees s;int nc;cin>>nc;if(nc!=3)return 2;
        for(int i=0;i<3;++i){int n,l,off=s.base.size();cin>>n>>l;s.base.resize(off+n,{-1,-1,-1,-1});s.verts.emplace_back();
            for(int v=0;v<n;++v)s.verts.back().push_back(v+off);
            for(int t=0;t<l;++t){int a,b;char c;cin>>a>>c>>b;edge(s.base,off+a,code(c),off+b);}}
        int n;cin>>n;s.trials.resize(n);
        for(auto& opts:s.trials){int k;cin>>k;opts.resize(k);for(auto& r:opts){int k;cin>>k;r.resize(k);
            for(auto& move:r){int k;cin>>k;move.resize(k);for(auto& [a,b]:move)cin>>a>>b;}}}
        s.prepare();s.run(mid);
    }
}
