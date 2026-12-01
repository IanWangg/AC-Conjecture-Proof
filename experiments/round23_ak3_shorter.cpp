// Combine forced starts at a pendant circle with the order of two arm lengths.
// Rename the outer entry point while leaving the included basic entry point private.
#define main_leaf_dispatch
#include "round23_ak3_leaf.cpp"
#undef main
#include <numeric>
struct Short : Leaf{
 int kind=0;
 vector<int> cohort(vector<Move> const& marks,int port){
    int leaf=comp[port];set<int> best;
    for(auto mv:marks)for(int reverse=0;reverse<2;++reverse){
        if(reverse)for(auto& [a,b]:mv)swap(a,b);
        for(auto [s,e]:mv)if(comp[s]==leaf && comp[e]!=leaf){
            // If the marked peripheral lap is readable as a loop at every starting point,
            // travelling around this circle before the first exit has a unique effect.
            vector<int> lap;int len=-1,v=s,last=-1;
            do{
                if(v==port && len<0)len=lap.size();
                int c=0;while(c<4 && (c==last||base[v].next[c].empty()))++c;
                if(c==4)return {};lap.push_back(c);v=base[v].next[c][0].to;last=c^1;
            }while(v!=s);
            bool ok=true;set<int> starts;
            for(auto [u,t]:mv)if(u!=s){
                int v=u;for(int i=0;i<int(lap.size());++i){if(i==len)starts.insert(v);
                    auto& p=base[v].next[lap[i]];if(p.empty()){ok=false;break;}v=p[0].to;}
                if(v!=u)ok=false;
            }
            if(ok && starts.size()>best.size())best=starts;
        }
    }
    return {best.begin(),best.end()};
 }
 // Prefix automaton for a shorter interval. Among its companion tracks, one that
 // enters the longer arm cannot leave and take another step during this prefix.
 bool prefix(Chart const& large,vector<int> const& start,int j,NFA& a,int bound,bool shortest){
    map<vector<int>,int> ids{{start,0}};vector<vector<int>> todo{start};a.clear();a.emplace_back();
    for(size_t ix=0;ix<todo.size();++ix){
        auto pos=todo[ix];vector<int> dest(pos.size()),keys(pos.size());
        for(int c=0;c<4;++c){
            auto advance=[&](auto&&self,size_t k)->void{
                if(k==pos.size()){
                    auto [it,fresh]=ids.emplace(dest,todo.size());if(fresh){todo.push_back(dest);a.emplace_back();}
                    a[ix][c].push_back(it->second);return;
                }
                if(pos[k]<0)return;
                for(auto arc:large.g[pos[k]].next[c]){
                    int u=arc.to,dir=arc.track;bool ok=true;
                    for(size_t h=0;h<k;++h){
                        if(dir && (dir==-keys[h] || (dir==keys[h] && large.forbidOverlap>>(abs(dir)-1)&1)))ok=false;
                        if(dest[h]>=0 && large.g[u].identity>=0 && large.g[u].identity==large.g[dest[h]].identity)ok=false;
                    }
                    if(!ok)continue;
                    // A completed long-arm entry consumes at least the entire short word.
                    dest[k]=(shortest && dir && !large.g[u].track)?-1:u;keys[k]=dir;self(self,k+1);
                }
            };
            advance(advance,0);
        }
        if(int(todo.size())>bound)return false;
    }return true;
 }
 unsigned screen(vector<Arm>const& arms,unsigned flags,int bound){
    if(arms.size()!=2)return solve(arms,flags,true);
    vector<int> dg(first.size());for(auto& a:arms){++dg[comp[a.a]];++dg[comp[a.b]];}
    Chart seed;seed.g=base;seed.ids=base.size();unsigned result=0;
    for(int small=0;small<2 && (kind || result!=flags);++small){
        unsigned prior=result;if(kind)result=0;
        int big=1-small;auto L=choices(arms[big],dg),S=choices(arms[small],dg);
        int p=S[0].leaf;bool circle=true;for(int v=0;v<n;++v)if(comp[v]==comp[p]){
            int d=0;for(auto& es:base[v].next)d+=es.size();if(d!=2)circle=false;}
        int smin=arms[small].l.size()+(arms[small].r=="."?0:arms[small].r.size());
        if(!kind && arms[big].r=="." && int(arms[big].l.size())<smin)continue;
        if(kind && !circle){result=prior;continue;}
        using Trial=pair<int,int>;map<vector<int>,vector<Trial>> groups;
        for(int k=0;k<int(original.size());++k)if((flags&~result)>>k&1)
            for(int r=0;r<int(original[k].size());++r)groups[circle?cohort(original[k][r],p):vector<int>{}].emplace_back(k,r);
        for(auto lf:L){
            Chart larger=seed;if(!extend(larger,arms[big],big+1,lf))continue;
            for(auto& [co,alts]:groups){
                if(none_of(alts.begin(),alts.end(),[&](Trial t){return !(result>>t.first&1);}))continue;
                NFA language;bool restricted=!co.empty() && prefix(larger,co,big+1,language,bound,!kind);
                vector<int> states(language.size());iota(states.begin(),states.end(),0);
                auto test=[&](Chart& actual){
                    vector<int> cache(queries.size(),-1);
                    for(auto [k,r]:alts)if(!(result>>k&1)){
                        bool ok=true;for(int h:trials[k][r]){
                            if(cache[h]<0)cache[h]=actual.reaches(queries[h]);if(!cache[h]){ok=false;break;}}
                        if(ok)result|=1u<<k;
                    }
                };
                if(restricted){
                    Chart z=larger;
                    if(intersect(z,arms[small],small+1,S[0].dir,language,0,states)){
                        // This necessary constraint applies with or without overlaps on the short arm.
                        if(z.g.size()<850)test(z);else{z=larger;z.extend(arms[small],small+1);test(z);}
                    }
                }else{
                    for(auto sf:S){Chart z=larger;if(extend(z,arms[small],small+1,sf))test(z);if(result==flags)break;}
                }
                if(result==flags)break;
            }
            if(result==flags)break;
        }
        if(kind){flags&=result;if(!flags)return 0;result=flags;}
    }return kind?flags:result;
 }
};
#ifndef star_dispatch
int main(int argc,char**argv){
 if(argc<4)return 2;Short s;s.cap=stoi(argv[2]);s.kind=argc>4;s.read();s.prepare();ifstream f(argv[1]);string line;
 while(getline(f,line)){istringstream in(line);unsigned flags;in>>flags;Arm v;vector<Arm>a;while(in>>v.a>>v.b>>v.l>>v.r)a.push_back(v);
    cout<<s.screen(a,flags,stoi(argv[3]))<<line.substr(line.find(' '))<<endl;}
}

#endif
