// A track still in the pendant root can follow the known graph, or restart its read
// when it first leaves through the common port and overlaps the leading copy.
#define restart_dispatch
#include "round23_ak3_star.cpp"
struct Restart : Star{
 using Alt=pair<int,int>;
 map<pair<int,string>,map<vector<int>,vector<Alt>>> filter;
 void load(string const& file){
    ifstream f(file);int a,k,r,n;string p;
    while(f>>a>>p>>k>>r>>n){vector<int> v(n);for(int& x:v)f>>x;filter[{a,p}][v].emplace_back(k,r);}
 }
 bool rooted(Chart& out,Arm const& arm,int index,vector<int> const& S,bool reset){
    if(S.empty()){out.extend(arm,index);return true;}
    int port=arm.a,c0=letter(arm.l[0]);using T=vector<int>;
    auto step=[&](T const& q,int c,T& z){
        z=q;for(size_t i=0;i<q.size();++i){
            auto const& e=base[q[i]].next[c];if(!e.empty()){z[i]=e[0].to;continue;}
            if(!reset || q[i]!=port || c!=c0 || base[S[i]].next[c].empty())return false;
            z[i]=base[S[i]].next[c][0].to;
        }return true;
    };
    int begin=arm.l.size();NFA g(begin);T t=S;
    for(int j=0;j<begin;++j){
        int c=letter(arm.l[j]);T v;if(!step(t,c,v))return false;t=v;g[j][c].push_back(j+1);
    }
    if(arm.r=="."){out.extend(arm,index);return true;}
    vector<T> todo{t};map<T,int> ids{{t,begin}};g.emplace_back();
    for(size_t i=0;i<todo.size();++i){T q=todo[i];for(int c=0;c<4;++c){T z;
        if(!step(q,c,z))continue;auto [it,fresh]=ids.emplace(z,begin+todo.size());if(fresh){todo.push_back(z);g.emplace_back();}
        g[i+begin][c].push_back(it->second);}
        if(todo.size()>4000){out.extend(arm,index);return true;}
    }
    vector<int> states(g.size());iota(states.begin(),states.end(),0);
    return intersect(out,arm,index,1,g,0,states);
 }
 unsigned search(vector<Arm>const& arms,unsigned flags){
    vector<int> degree(first.size(),1),index(3);for(int i=0;i<3;++i)index[comp[arms[i].a]]=i;
    int root=index[0];auto const& rootarm=arms[root];unsigned total=0;Chart seed;seed.g=base;seed.add(n,0);seed.ids=n+1;
    for(auto& [orig,alts]:filter[{rootarm.a,rootarm.l}]){
        vector<vector<int>> roots{orig};
        // If any overlap occurs, some initial root point shadows a period winding.
        // With no overlap, every mandatory companion instead reads entirely in the root.
        if(flavor>0){roots.clear();if(!orig.empty())roots.push_back(orig);
            else for(int v=0;v<n;++v)if(comp[v]==0 && v!=rootarm.a && !base[v].next[letter(rootarm.l[0])].empty())roots.push_back({v});}
        for(int stage=0;stage<(flavor?2:1);++stage){
          auto options=stage?vector<vector<int>>{orig}:roots;
          for(auto& src:options){
            Chart main=seed;if(!rooted(main,rootarm,root+1,src,stage==0))continue;
            if(stage)main.forbidOverlap|=1u<<root;
            for(int seq=0;seq<2 && total!=flags;++seq){
                int s=index[1+seq],l=index[2-seq];auto& sm=arms[s];auto& la=arms[l];int low=sm.l.size()+(sm.r=="."?0:sm.r.size());
                if(la.r=="." && int(la.l.size())<low)continue;
                map<vector<int>,vector<Alt>> plan;
                for(auto [k,a]:alts)if((flags&~total)>>k&1)plan[cohort(original[k][a],sm.a)].emplace_back(k,a);
                if(plan.empty())continue;
                for(auto lf:choices(la,degree)){
                    Chart remote=main;if(!extend(remote,la,l+1,lf))continue;
                    for(auto& [co,rows]:plan){
                        if(none_of(rows.begin(),rows.end(),[&](Alt v){return (flags&~total)>>v.first&1;}))continue;
                        NFA M;bool ok=!co.empty() && starts_language(remote,co,sm.l,l,M);Chart actual=remote;
                        if(ok){
                            vector<int> states(M.size());iota(states.begin(),states.end(),0);
                            if(!intersect(actual,sm,s+1,1,M,0,states))continue;
                            if(actual.g.size()>850){actual=remote;actual.extend(sm,s+1);}
                        }else actual.extend(sm,s+1);
                        vector<int> seen(queries.size(),-1);
                        for(auto [k,a]:rows)if((flags&~total)>>k&1){
                            bool pass=true;for(int m:trials[k][a]){if(seen[m]<0)seen[m]=actual.reaches(queries[m]);if(!seen[m]){pass=false;break;}}
                            if(pass)total|=1u<<k;
                        }
                    }
                    if(total==flags)break;
                }
            }
            if(total==flags)return total;
          }
        }
    }return total;
 }
};
#ifndef root_pair_dispatch
int main(int argc,char**argv){
 if(argc!=6)return 2;Restart s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.flavor=stoi(argv[4]);s.read();s.prepare();s.load(argv[5]);
 ifstream f(argv[1]);string row;while(getline(f,row)){istringstream in(row);unsigned flags;in>>flags;vector<Arm>a;Arm arm;
 while(in>>arm.a>>arm.b>>arm.l>>arm.r)a.push_back(arm);cout<<s.search(a,flags)<<row.substr(row.find(' '))<<endl;}
}

#endif
