// Each compulsory pendant-circle read constrains an entire arm word. Alternate the constraints
// on the two arms, retaining a superset of actual words at every finite iteration.
#define root_pair_dispatch
#include "round23_ak3_restart.cpp"
using DFA=vector<array<int,4>>;
struct Feedback:Restart{
 DFA universal(){return {{{0,0,0,0}}};}
 DFA small(DFA g){
    if(g.empty())return g;vector<int> color(g.size());
    for(;;){map<array<int,4>,int> classes;vector<int> next;
        for(auto& row:g){array<int,4> sig;for(int c=0;c<4;++c)sig[c]=row[c]<0?-1:color[row[c]];
            next.push_back(classes.emplace(sig,classes.size()).first->second);}
        if(next==color)break;color.swap(next);
    }
    DFA z(*max_element(color.begin(),color.end())+1);
    for(int v=0;v<int(g.size());++v)for(int c=0;c<4;++c)z[color[v]][c]=g[v][c]<0?-1:color[g[v][c]];
    return z;
 }
 DFA convert(NFA const& g,int start){
    vector<vector<int>> todo{{start}};map<vector<int>,int> ids{{todo[0],0}};DFA z;
    for(size_t i=0;i<todo.size();++i){vector<int> pos=todo[i];array<int,4> line;
        for(int c=0;c<4;++c){vector<int> vs;for(int v:pos)vs.insert(vs.end(),g[v][c].begin(),g[v][c].end());
            sort(vs.begin(),vs.end());vs.erase(unique(vs.begin(),vs.end()),vs.end());line[c]=-1;if(vs.empty())continue;
            auto [it,fresh]=ids.emplace(vs,todo.size());if(fresh)todo.push_back(vs);line[c]=it->second;}
        z.push_back(line);if(todo.size()>1400)return universal();
    }return small(z);
 }
 DFA meet(DFA a,DFA const& b){
    vector<Pair> todo{{0,0}};map<Pair,int> ids{{todo[0],0}};DFA z;
    for(size_t i=0;i<todo.size();++i){auto [x,y]=todo[i];array<int,4> line;
        for(int c=0;c<4;++c){line[c]=-1;if(a[x][c]<0||b[y][c]<0)continue;
            Pair p={a[x][c],b[y][c]};auto [it,fresh]=ids.emplace(p,todo.size());if(fresh)todo.push_back(p);line[c]=it->second;}
        z.push_back(line);if(todo.size()>1300)return a;
    }return small(z);
 }
 bool add(Chart& g,Arm const& ar,int id,DFA const& d,bool blocked){
    if(blocked)g.forbidOverlap|=1u<<id;NFA M(d.size());vector<int> all(d.size());iota(all.begin(),all.end(),0);
    for(size_t i=0;i<d.size();++i)for(int c=0;c<4;++c)if(d[i][c]>=0)M[i][c].push_back(d[i][c]);
    return intersect(g,ar,id+1,1,M,0,all);
 }
 using Cohorts=vector<vector<int>>;
 Cohorts allco(vector<Move> const& rule,int port){
    set<vector<int>> groups;int side=comp[port];
    for(auto mv:rule)for(int dir=0;dir<2;++dir){
        if(dir)for(auto& [u,v]:mv)swap(u,v);
        for(auto [s,t]:mv)if(comp[s]==side && comp[t]!=side){
            vector<int> lap;int at=s,pre=-1,last=-1;
            do{if(at==port)pre=lap.size();int c=0;while(c<4 && (c==last||base[at].next[c].empty()))++c;
                if(c==4)throw logic_error("circle");lap.push_back(c);at=base[at].next[c][0].to;last=c^1;
            }while(at!=s);vector<int> starts;bool ok=true;
            for(auto [u,v]:mv)if(u!=s){
                if(comp[u]==side){ok=false;break;}int a=u;
                for(int i=0;i<int(lap.size());++i){if(i==pre)starts.push_back(a);auto& es=base[a].next[lap[i]];
                    if(es.empty()){ok=false;break;}a=es[0].to;}if(a!=u)ok=false;
            }
            if(ok&&!starts.empty()){sort(starts.begin(),starts.end());groups.insert(starts);}
        }
    }
    Cohorts out;for(auto& s:groups){bool maximal=true;for(auto& t:groups)if(t.size()>s.size()&&includes(t.begin(),t.end(),s.begin(),s.end()))maximal=false;
        if(maximal)out.push_back(s);}return out;
 }
 struct Option{DFA d;bool blocked;};
 vector<Option> leaf(Arm const& arm,vector<int> const& degree){
    vector<Option> opts;for(auto f:choices(arm,degree)){
        if(f.dir<0)throw logic_error("orientation");if(f.start<0)opts.push_back({universal(),f.start==-1});
        else{auto [g,all]=machine(f);opts.push_back({convert(g,f.start),false});}
    }return opts;
 }
 int iterations=5;
 unsigned run(vector<Arm>const& ar,unsigned flags){
    Chart initial;initial.g=base;initial.ids=n;int total=0;vector<int> dg{2,1,1};
    if(comp[ar[0].a]==0 || comp[ar[1].a]==0)throw logic_error("expected root center");
    auto passes=[&](Chart& g,int k,int j,vector<int>& memo){
        for(int q:trials[k][j]){if(memo[q]<0)memo[q]=g.reaches(queries[q]);if(!memo[q])return false;}return true;
    };
    auto aa=leaf(ar[0],dg),bb=leaf(ar[1],dg);
    for(auto& a:aa)for(auto& b:bb){
        vector<DFA> ds{a.d,b.d};bool block[]={a.blocked,b.blocked};
        Chart pre=initial;if(!add(pre,ar[0],0,ds[0],block[0])||!add(pre,ar[1],1,ds[1],block[1]))continue;
        using Sets=array<Cohorts,2>;map<Sets,vector<Alt>> live;vector<int> memo(queries.size(),-1);
        for(int k=0;k<int(original.size());++k)if((flags&~total)>>k&1)
            for(int j=0;j<int(original[k].size());++j)if(passes(pre,k,j,memo)){
                live[{allco(original[k][j],ar[0].a),allco(original[k][j],ar[1].a)}].emplace_back(k,j);}
        for(auto& [co,rows]:live)for(int sh=0;sh<2;++sh){
            int lo=ar[sh].l.size()+(ar[sh].r=="."?0:ar[sh].r.size());
            if(ar[1-sh].r=="." && int(ar[1-sh].l.size())<lo)continue;
            vector<DFA> d=ds;auto pending=rows;
            for(int i=0;i<iterations && !pending.empty();++i){
                int s=(sh+i)%2,t=1-s;Chart remote=initial;if(!add(remote,ar[t],t,d[t],block[t])){pending.clear();break;}
                for(auto& starts:co[s]){NFA g;
                    if(starts_language(remote,starts,ar[s].l,s==sh?t:-100,g))d[s]=meet(d[s],convert(g,0));}
                Chart narrowed=remote;if(!add(narrowed,ar[s],s,d[s],block[s])){pending.clear();break;}
                if(narrowed.g.size()>900)continue;vector<int> cache(queries.size(),-1);vector<Alt> fresh;
                for(auto [k,j]:pending)if(!(total>>k&1) && passes(narrowed,k,j,cache))fresh.emplace_back(k,j);
                pending.swap(fresh);
            }
            for(auto [k,j]:pending)total|=1<<k;if(total==int(flags))return total;
        }
    }
    return total;
 }
};
#ifndef universal_exit_dispatch
int main(int argc,char**argv){
 if(argc!=5)return 2;Feedback s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.iterations=stoi(argv[4]);s.read();s.prepare();
 ifstream f(argv[1]);string row;while(getline(f,row)){istringstream z(row);unsigned flag;z>>flag;vector<Arm> v;Arm arm;
 while(z>>arm.a>>arm.b>>arm.l>>arm.r)v.push_back(arm);cout<<s.run(v,flag)<<row.substr(row.find(' '))<<endl;}
}
#endif
