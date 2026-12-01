// If two tracks overlap on a pendant interval, its spelling is a periodic extension
// of a path in the pendant component ending at its attachment vertex.
#define main original_traffic_main
#include "round23_ak3_traffic.cpp"
#undef main
#include <queue>
#include <tuple>
struct Filter{int dir=1,start=-1,leaf=-1;bool circle=false;int heading=0;};
struct Leaf : Engine{
 vector<int> comp,first;int n=0;
 void prepare(){
    n=base.size();comp.assign(n,-1);for(int v=0;v<n;++v)if(comp[v]<0){int id=first.size();first.push_back(v);vector<int> q{v};comp[v]=id;
        for(size_t j=0;j<q.size();++j)for(auto& ls:base[q[j]].next)for(auto edge:ls)if(comp[edge.to]<0){comp[edge.to]=id;q.push_back(edge.to);}}
 }
 vector<Filter> choices(Arm const& arm,vector<int>const& deg){
    int a=arm.a,b=arm.b,sign=1;
    if(a==n || deg[comp[a]]!=1){swap(a,b);sign=-1;}
    if(a==n || deg[comp[a]]!=1)throw logic_error("no leaf");
    vector<Filter> ans{{sign,-1,a}};if(arm.r=="."){ans[0].start=-2;return ans;}
    int id=comp[a];bool circle=true;
    for(int v=0;v<n;++v)if(comp[v]==id){int d=0;for(auto& ls:base[v].next)d+=ls.size();if(d!=2)circle=false;}
    for(int u=0;u<n;++u)if(comp[u]==id && u!=a){
        if(circle){for(int c=0;c<4;++c)if(!base[u].next[c].empty())ans.push_back({sign,u,a,true,c});}
        else ans.push_back({sign,u,a,false,0});
    }
    return ans;
 }
 // Partial NFA. The leaf can restart from u at a. On a circle keep the same orientation after every restart.
 using NFA=vector<array<vector<int>,4>>;
 pair<NFA,vector<int>> machine(Filter f){
    NFA a(n);vector<int> state;
    if(f.circle){
        int v=f.start,c=f.heading;
        do{
            state.push_back(v);int t=base[v].next[c][0].to;a[v][c].push_back(t);v=t;
            for(int k=0;k<4;++k)if(k!=(c^1) && !base[v].next[k].empty()){c=k;break;}
        }while(v!=f.start);
    }else for(int v=0;v<n;++v)if(comp[v]==comp[f.start]){
        state.push_back(v);for(int c=0;c<4;++c)for(auto e:base[v].next[c])a[v][c].push_back(e.to);}
    for(int c=0;c<4;++c)for(int t:a[f.start][c])a[f.leaf][c].push_back(t);
    return {a,state};
 }
 bool extend(Chart& dest,Arm const& arm,int j,Filter f){
    if(f.start<0){dest.extend(arm,j);if(f.start==-1)dest.forbidOverlap|=1u<<(j-1);return true;}
    auto [autom,states]=machine(f);
    return intersect(dest,arm,j,f.dir,autom,f.start,states);
 }
 bool intersect(Chart& dest,Arm const& arm,int j,int dir,NFA const& autom,int initial,vector<int> const& states){
    NFA back(autom.size());
    for(int v:states)for(int c=0;c<4;++c)for(int t:autom[v][c])back[t][c^1].push_back(v);
    Chart raw;raw.g=base;while(int(raw.g.size())<=max(arm.a,arm.b))raw.add(raw.g.size(),0);raw.ids=dest.ids;raw.extend(arm,j);dest.ids=raw.ids;
    for(int direction:{1,-1}){
        int start=direction>0?arm.a:arm.b,end=direction>0?arm.b:arm.a,track=j*direction;
        bool forward=direction==dir;NFA const& transitions=forward?autom:back;
        vector<pair<int,int>> nodes;map<pair<int,int>,int> ids;vector<array<vector<int>,4>> arcs;
        vector<vector<int>> pred;vector<int> init;
        auto insert=[&](int v,int p){
            int ix=nodes.size();auto [it,fresh]=ids.emplace(pair{v,p},ix);if(fresh){nodes.emplace_back(v,p);arcs.emplace_back();pred.emplace_back();}return it->second;};
        if(forward)init.push_back(insert(start,initial));else for(int s:states)init.push_back(insert(start,s));
        vector<int> finish;
        for(size_t k=0;k<nodes.size();++k){
            auto [v,p]=nodes[k];if(v==end){if(forward || p==initial)finish.push_back(k);continue;}
            for(int c=0;c<4;++c)for(auto e:raw.g[v].next[c])if(e.track==track)for(int q:transitions[p][c]){
                int index=insert(e.to,q);arcs[k][c].push_back(index);pred[index].push_back(k);}
        }
        if(finish.empty())return false;vector<int> remap(nodes.size(),-1);
        vector<int> todo;for(int h:finish){remap[h]=end;todo.push_back(h);}
        for(size_t k=0;k<todo.size();++k)for(int t:pred[todo[k]])if(remap[t]<0){
            int v=nodes[t].first;remap[t]=v==start?start:dest.add(raw.g[v].identity,track);todo.push_back(t);}
        for(int k:todo)for(int c=0;c<4;++c)for(int v:arcs[k][c])if(remap[v]>=0){
            auto& ls=dest.g[remap[k]].next[c];
            if(none_of(ls.begin(),ls.end(),[&](Arc const&e){return e.track==track && e.to==remap[v];}))ls.push_back({remap[v],track});
        }
    }
    return true;
 }
 unsigned solve(vector<Arm>const& arms,unsigned flags,bool root){
    vector<int> degree(first.size());for(auto&a:arms){if(a.a<n)++degree[comp[a.a]];if(a.b<n)++degree[comp[a.b]];}
    Chart seed;seed.g=base;for(auto&a:arms)if(max(a.a,a.b)==int(seed.g.size()))seed.add(seed.g.size(),0);seed.ids=seed.g.size();
    unsigned total=0;
    auto branch=[&](auto&&self,int j,Chart const& current)->void{
        if(total==flags)return;
        if(j<int(arms.size())){
            auto opts=choices(arms[j],degree);
            if(!root && opts.size()>1 && !opts[1].circle)opts={{1,-2,0}};
            for(auto f:opts){Chart z=current;if(extend(z,arms[j],j+1,f))self(self,j+1,z);if(total==flags)break;}return;
        }
        Chart test=current;vector<int> cache(queries.size(),-1);
        for(int i=0;i<int(trials.size());++i)if((flags&~total)>>i&1)for(auto& r:trials[i]){
            bool ok=true;for(int h:r){if(cache[h]<0)cache[h]=test.reaches(queries[h]);if(!cache[h]){ok=false;break;}}
            if(ok){total|=1<<i;break;}
        }
    };
    branch(branch,0,seed);return total;
 }
};
#ifndef main_leaf_dispatch
int main(int argc,char**argv){
 if(argc<3)return 2;Leaf l;l.cap=stoi(argv[2]);l.read();l.prepare();ifstream input(argv[1]);string line;
 while(getline(input,line)){istringstream in(line);unsigned flags;in>>flags;Arm a;vector<Arm> arms;
    while(in>>a.a>>a.b>>a.l>>a.r)arms.push_back(a);
    cout<<l.solve(arms,flags,argc>3)<<line.substr(line.find(' '))<<endl;}
}

#endif
