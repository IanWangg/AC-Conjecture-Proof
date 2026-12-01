// On a tripod, take the shorter satellite interval. Every companion starts in a fixed core.
// In the complement it may cross the hub and enter the other satellite, whose complete crossing
// cannot be followed by another letter during this shorter read.
#define star_dispatch
#include "round23_ak3_shorter.cpp"
struct Star : Short{
 int bound=1000,flavor=0;
 bool starts_language(Chart const& remote,vector<int> const& starts,string pre,int terminal,NFA& out){
    using Tuple=vector<int>;
    auto transitions=[&](Tuple const& pos,int c){
        vector<Tuple> next;Tuple dest(pos.size()),keys(pos.size());
        auto walk=[&](auto&& self,int i)->void{
            if(i==int(pos.size())){next.push_back(dest);return;}
            if(pos[i]<0)return;
            for(auto arc:remote.g[pos[i]].next[c]){
                int v=arc.to,key=arc.track;bool ok=true;
                for(int h=0;h<i;++h){
                    if(key && (keys[h]==-key || (keys[h]==key && (remote.forbidOverlap>>(abs(key)-1)&1))))ok=false;
                    if(dest[h]>=0 && remote.clash(v,dest[h]))ok=false;
                    if(dest[h]>=0 && remote.g[v].identity>=0 && remote.g[v].identity==remote.g[dest[h]].identity)ok=false;
                }
                if(!ok)continue;
                dest[i]=(abs(key)==terminal+1 && !remote.g[v].track)?-1:v;keys[i]=key;self(self,i+1);
            }
        };walk(walk,0);return next;
    };
    set<Tuple> current{starts};int chain=pre.size();out=NFA(chain);
    for(int i=0;i<chain;++i){
        set<Tuple> next;int c=letter(pre[i]);for(auto& q:current)for(auto v:transitions(q,c))next.insert(v);
        current.swap(next);if(i+1<chain)out[i][c].push_back(i+1);
    }
    vector<Tuple> todo;map<Tuple,int> ids;
    auto add=[&](Tuple const& q){int v=todo.size()+chain;auto [it,fresh]=ids.emplace(q,v);
        if(fresh){todo.push_back(q);out.emplace_back();}return it->second;};
    for(auto& q:current){int ix=add(q);out[chain-1][letter(pre.back())].push_back(ix);}
    for(size_t i=0;i<todo.size();++i){Tuple pos=todo[i];
        for(int c=0;c<4;++c)for(auto& q:transitions(pos,c)){int ix=add(q);out[chain+i][c].push_back(ix);}
        if(int(todo.size())>bound)return false;
    }return true;
 }
 unsigned tripod(vector<Arm>const& arms,unsigned flags){
    vector<int> degree(first.size(),1);vector<int> leaf(3),side(3),armof(first.size(),-1);
    for(int i=0;i<3;++i){bool forward=arms[i].a<n;leaf[i]=forward?arms[i].a:arms[i].b;side[i]=forward?1:-1;armof[comp[leaf[i]]]=i;}
    Chart seed;seed.g=base;seed.add(n,0);seed.ids=n+1;unsigned total=0;
    for(int sequence=0;sequence<2 && total!=flags;++sequence){
        int s=armof[1+sequence],l=armof[2-sequence],r=armof[0];auto& sm=arms[s];
        int minlen=sm.l.size()+(sm.r=="."?0:sm.r.size());
        if(arms[l].r=="." && int(arms[l].l.size())<minlen)continue;
        map<vector<int>,vector<pair<int,int>>> groups;
        for(int k=0;k<int(original.size());++k)if((flags&~total)>>k&1)
            for(int a=0;a<int(original[k].size());++a)groups[cohort(original[k][a],leaf[s])].emplace_back(k,a);
        auto rootChoices=choices(arms[r],degree),longChoices=choices(arms[l],degree);
        if(flavor==0)rootChoices={{1,-2,0}};
        for(auto rf:rootChoices){
            Chart partial=seed;if(!extend(partial,arms[r],r+1,rf))continue;
            for(auto lf:longChoices){
                Chart remote=partial;if(!extend(remote,arms[l],l+1,lf))continue;
                for(auto& [co,alts]:groups){
                    if(none_of(alts.begin(),alts.end(),[&](auto v){return (flags&~total)>>v.first&1;}))continue;
                    NFA M;string pre=side[s]==1?sm.l:(sm.r=="."?rev(sm.l):sm.r);
                    bool restrict=!co.empty() && starts_language(remote,co,pre,l,M);
                    Chart test=remote;
                    if(restrict){
                        // Only states after the prescribed prefix are accepting.
                        vector<int> accept(M.size()-pre.size());iota(accept.begin(),accept.end(),pre.size());
                        // intersect() needs the entire transition table for reversal.
                        vector<int> all(M.size());iota(all.begin(),all.end(),0);
                        // Allowing a chain-interior endpoint introduces only words shorter than the prescribed collar.
                        if(!intersect(test,sm,s+1,side[s],M,0,all))continue;
                        if(test.g.size()>850){test=remote;test.extend(sm,s+1);}
                    }else test.extend(sm,s+1);
                    vector<int> memo(queries.size(),-1);
                    for(auto [k,a]:alts)if((flags&~total)>>k&1){
                        bool ok=true;
                        for(int j:trials[k][a]){
                            if(memo[j]<0)memo[j]=test.reaches(queries[j]);if(!memo[j]){ok=false;break;}
                        }
                        if(ok)total|=1u<<k;
                    }
                }
                if(total==flags)break;
            }
            if(total==flags)break;
        }
    }return total;
 }
};
#ifndef restart_dispatch
int main(int argc,char**argv){
 if(argc<5)return 2;Star s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.flavor=stoi(argv[4]);s.read();s.prepare();
 ifstream f(argv[1]);string line;while(getline(f,line)){unsigned flags;istringstream in(line);in>>flags;Arm arm;vector<Arm>a;
 while(in>>arm.a>>arm.b>>arm.l>>arm.r)a.push_back(arm);cout<<s.tripod(a,flags)<<line.substr(line.find(' '))<<endl;}
}

#endif
