// Synchronized restrictions in both satellite directions of a tripod.
#define universal_exit_dispatch
#include "round23_ak3_feedback.cpp"
struct Tripod:Feedback{
 virtual vector<Chart> root_models(Chart const& seed,Arm const& ar,int i,vector<int> const& src,bool reset){
    Chart main=seed;if(!rooted(main,ar,i+1,src,reset))return {};if(!reset)main.forbidOverlap|=1u<<i;return {move(main)};
 }
 unsigned triple(vector<Arm>const& ar,unsigned flags){
    int root=-1;array<int,2> sat;for(int j=0;j<3;++j){if(comp[ar[j].a]==0)root=j;else sat[comp[ar[j].a]-1]=j;}
    auto& ra=ar[root];vector<int> dg{1,1,1};Chart seed;seed.g=base;seed.add(n,0);seed.ids=n+1;
    Chart simple=seed;for(int j=0;j<3;++j)simple.extend(ar[j],j+1);
    auto passes=[&](Chart& g,int k,int j,vector<int>& cache){
        for(int q:trials[k][j]){if(cache[q]<0)cache[q]=g.reaches(queries[q]);if(!cache[q])return false;}return true;
    };
    unsigned total=0;vector<int> cm(queries.size(),-1);vector<vector<bool>> allowed(original.size());
    for(int k=0;k<int(original.size());++k){allowed[k].resize(original[k].size());
        if(flags>>k&1)for(int j=0;j<int(original[k].size());++j)allowed[k][j]=passes(simple,k,j,cm);}
    auto aa=leaf(ar[sat[0]],dg),bb=leaf(ar[sat[1]],dg);
    for(auto& [orig,alts]:filter[{ra.a,ra.l}]){
        vector<Alt> act;for(auto [k,j]:alts)if(allowed[k][j] && !(total>>k&1))act.emplace_back(k,j);
        if(act.empty())continue;vector<pair<vector<int>,bool>> roots{{orig,false}};
        if(!orig.empty())roots.push_back({orig,true});else for(int u=0;u<n;++u)
            if(comp[u]==0 && u!=ra.a && !base[u].next[letter(ra.l[0])].empty())roots.push_back({{u},true});
        for(auto& [v,reset]:roots)for(auto& main:root_models(seed,ra,root,v,reset)){
            Chart pre=main;for(int j:sat)pre.extend(ar[j],j+1);vector<int> memo(queries.size(),-1);
            vector<Alt> candidates;for(auto [k,a]:act)if(!(total>>k&1) && passes(pre,k,a,memo))candidates.emplace_back(k,a);
            if(candidates.empty())continue;
            for(auto& a:aa)for(auto& b:bb){
                bool block[]={a.blocked,b.blocked};vector<DFA> ds{a.d,b.d};
                Chart model=main;if(!add(model,ar[sat[0]],sat[0],ds[0],block[0])||!add(model,ar[sat[1]],sat[1],ds[1],block[1]))continue;
                using Sets=array<Cohorts,2>;map<Sets,vector<Alt>> live;vector<int> cache(queries.size(),-1);
                for(auto [k,j]:candidates)if(!(total>>k&1) && passes(model,k,j,cache)){
                    live[{allco(original[k][j],ar[sat[0]].a),allco(original[k][j],ar[sat[1]].a)}].emplace_back(k,j);}
                for(auto& [co,rows]:live)for(int sh=0;sh<2;++sh){
                    int small=sat[sh],large=sat[1-sh];int lo=ar[small].l.size()+(ar[small].r=="."?0:ar[small].r.size());
                    if(ar[large].r=="." && int(ar[large].l.size())<lo)continue;
                    vector<DFA> d=ds;auto pending=rows;
                    for(int i=0;i<iterations&&!pending.empty();++i){
                        int s=(sh+i)%2,t=1-s;Chart remote=main;if(!add(remote,ar[sat[t]],sat[t],d[t],block[t])){pending.clear();break;}
                        for(auto& starts:co[s]){NFA g;if(starts_language(remote,starts,ar[sat[s]].l,s==sh?sat[t]:-100,g))
                            d[s]=meet(d[s],convert(g,0));}
                        Chart narrowed=remote;if(!add(narrowed,ar[sat[s]],sat[s],d[s],block[s])){pending.clear();break;}
                        if(narrowed.g.size()>900)continue;vector<int> results(queries.size(),-1);vector<Alt> fresh;
                        for(auto [k,j]:pending)if(!(total>>k&1) && passes(narrowed,k,j,results))fresh.emplace_back(k,j);
                        pending.swap(fresh);
                    }
                    for(auto [k,j]:pending)total|=1<<k;if(total==flags)return total;
                }
            }
        }
    }return total;
 }
};
#ifndef triple_project_dispatch
int main(int argc,char**argv){
 if(argc!=6)return 2;Tripod s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.iterations=stoi(argv[4]);s.read();s.prepare();s.load(argv[5]);
 ifstream f(argv[1]);string row;while(getline(f,row)){istringstream z(row);unsigned flag;z>>flag;vector<Arm> v;Arm arm;
 while(z>>arm.a>>arm.b>>arm.l>>arm.r)v.push_back(arm);cout<<s.triple(v,flag)<<row.substr(row.find(' '))<<endl;}
}
#endif
