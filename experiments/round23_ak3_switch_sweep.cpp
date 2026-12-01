// Explore one ordered source triple once and retain every reachable marked target.
#define first_period_dispatch
#include "round23_ak3_splitroot.cpp"
using T3=array<int,3>;
struct Sweep:SplitRoot{
 int sync1=-1,sync2=-1;bool linked(int a,int b)const{return abs(a)==abs(b)||(sync1>0 && ((abs(a)==sync1&&abs(b)==sync2)||(abs(b)==sync1&&abs(a)==sync2)));}
 T3 src{};vector<T3> ys;map<T3,int> by;vector<array<int,3>> rows;vector<unsigned> sign;
 map<pair<int,int>,vector<vector<int>>> rootopt;
 void init(){
    prepare();
    for(size_t k=0;k<original.size();++k)for(auto const& r:original[k]){
        if(r.size()!=3)throw logic_error("requires three distinct common transports");
        array<int,3> z{};int j=0;
        for(auto const& m:r){
            if(m.size()!=3)throw logic_error("source triple");T3 y{},x{};
            for(int i=0;i<3;++i){x[i]=m[i].first;y[i]=m[i].second;}
            if(ys.empty())src=x;else if(src!=x)throw logic_error("inconsistent source");
            auto [it,fresh]=by.emplace(y,ys.size());if(fresh)ys.push_back(y);z[j++]=it->second;
        }
        rows.push_back(z);sign.push_back(1u<<k);
    }
    set<T3> reached{src};vector<T3> front{src};
    for(size_t j=0;j<front.size();++j)for(int c=0;c<4;++c){
        T3 q=front[j],dest{};vector<int> absent,other;
        for(int i=0;i<3;++i){auto const& es=base[q[i]].next[c];if(es.empty())absent.push_back(q[i]);else{dest[i]=es[0].to;other.push_back(q[i]);}}
        if(absent.empty()&&reached.insert(dest).second)front.push_back(dest);
        if(absent.size()==1)rootopt[{absent[0],c}].push_back(other);
    }
 }
 vector<int> sites(Chart const& C){
    vector<int> ans(ys.size());using Pos=array<unsigned short,3>;
    struct Item{Pos v{},order{};int avoid=4;};
    auto key=[&](Item const& q){U h=q.avoid;for(int j=0;j<3;++j)h=(h*C.g.size()+q.v[j])*4+q.order[j];return h;};
    if(C.g.size()>4000)return vector<int>(ys.size(),1);
    Item one;copy(src.begin(),src.end(),one.v.begin());vector<Item> todo{one};unordered_set<U> seen{key(one)};
    for(size_t index=0;index<todo.size();++index){Item q=todo[index];T3 t{q.v[0],q.v[1],q.v[2]};
        auto hit=by.find(t);if(hit!=by.end())ans[hit->second]=1;
        if(todo.size()>65000)return vector<int>(ys.size(),1);
        for(int c=0;c<4;++c)if(c!=q.avoid){
            Item b;b.avoid=c^1;T3 tracks{};
            auto step=[&](auto&&self,int j)->void{
                if(j==3){
                    for(int i=0;i<3;++i){
                        int age=q.order[i]?q.order[i]:4,pos=1;
                        for(int h=0;h<3;++h)if(h!=i&&tracks[i]&&tracks[h]){
                            int other=q.order[h]?q.order[h]:4;
                            if(other<age&&C.g[b.v[h]].track)++pos;
                            if(!C.g[b.v[i]].track&&linked(tracks[i],tracks[h])&&other<=age&&(other<age||C.g[b.v[h]].track))return;
                        }
                        b.order[i]=C.g[b.v[i]].track?pos:0;
                    }
                    if(seen.insert(key(b)).second)todo.push_back(b);return;
                }
                for(auto [v,tr]:C.g[q.v[j]].next[c]){
                    bool ok=true;for(int k=0;k<j;++k){
                        if(tr&&((linked(tr,tracks[k])&&tr*tracks[k]<0)||(tr==tracks[k]&&(C.forbidOverlap>>(abs(tr)-1)&1))))ok=false;
                        if((C.g[v].identity>=0&&C.g[v].identity==C.g[b.v[k]].identity)||C.clash(v,b.v[k]))ok=false;
                    }
                    if(ok){b.v[j]=v;tracks[j]=tr;self(self,j+1);}
                }
            };step(step,0);
        }
    }return ans;
 }
 vector<int> reduce_rows(Chart const& C,vector<int> const& active,unsigned flag){
    auto hits=sites(C);vector<int> out;
    for(int ix:active){auto q=rows[ix];if((flag&sign[ix])&&hits[q[0]]&&hits[q[1]]&&hits[q[2]])out.push_back(ix);}return out;
 }
 unsigned mask(vector<int> const& active){unsigned z=0;for(int q:active)z|=sign[q];return z;}
 vector<int> phased(int p,T3 const& y){
    int at=-1;for(int u:y)if(comp[u]==comp[p]){if(at>=0)return {};at=u;}
    if(at<0)return {};vector<int> others;for(int u:y)if(u!=at)others.push_back(u);
    int taken=0,prev=-1;
    while(at!=p){
        if(taken++>n)throw logic_error("mark on circle");
        int c=0;while(c<4&&(c==prev||base[at].next[c].empty()))++c;
        if(c==4)throw logic_error("not circle");at=base[at].next[c][0].to;prev=c^1;
        for(int& v:others){auto& es=base[v].next[c];if(es.empty())throw logic_error("peripheral phase");v=es[0].to;}
    }
    return others;
 }
 unsigned test(vector<Arm> const& a,unsigned flag,int level){
    Chart seed;seed.g=base;if(a.size()==3)seed.add(n,0);seed.ids=seed.g.size();
    vector<int> root,sats;int m=a.size();for(int j=0;j<m;++j){if(!comp[a[j].a])root.push_back(j);else sats.push_back(j);}
    Chart ambient=seed;for(int j=0;j<m;++j)ambient.extend(a[j],j+1);
    vector<int> all(rows.size());iota(all.begin(),all.end(),0);
    auto pass=reduce_rows(ambient,all,flag);if(!level||pass.empty())return mask(pass);
    vector<Chart> roots;
    if(root.empty())roots={seed};
    else{int j=root[0];auto& r=a[j];
        for(auto const& S:rootopt[{r.a,letter(r.l[0])}]){
            if(r.r=="."){Chart C=seed;C.extend(r,j+1);roots.push_back(move(C));break;}
            for(auto C:root_models(seed,r,j,S,true))roots.push_back(move(C));
        }
    }
    unsigned total=0;
    for(auto const& initial:roots){
        Chart any=initial;for(int s:sats)any.extend(a[s],s+1);
        auto current=reduce_rows(any,pass,flag&~total);if(level==1){total|=mask(current);continue;}
        using Coh=vector<vector<int>>;map<Coh,vector<int>> groups;vector<vector<vector<int>>> table(m);
        for(int j:sats){for(auto y:ys)table[j].push_back(phased(a[j].a,y));}
        for(int ix:current){
            Coh needs(m);
            for(int j:sats){set<int> must;for(int k:rows[ix])for(int v:table[j][k])must.insert(v);
                needs[j]={must.begin(),must.end()};}
            groups[needs].push_back(ix);
        }
        vector<vector<Option>> variants(m);
        for(int j:sats){
            if(level<3)variants[j]={{universal(),false}};
            else{vector<int> deg(3,1);variants[j]=leaf(a[j],deg);}
        }
        auto visit=[&](auto&& self,int at,Chart const& graph,vector<Option>& states)->void{
            if(total==flag)return;
            if(at<int(sats.size())){
                int j=sats[at];for(auto const& opt:variants[j]){
                    Chart next=graph;if(!add(next,a[j],j,opt.d,opt.blocked))continue;
                    states[j]=opt;self(self,at+1,next,states);if(total==flag)break;
                }return;
            }
            auto reachable=sites(graph);unsigned origWant=flag&~total;
            for(auto& [needs,opts]:groups){
                vector<int> alive;for(int id:opts){auto q=rows[id];if((sign[id]&origWant)&&reachable[q[0]]&&reachable[q[1]]&&reachable[q[2]])alive.push_back(id);}
                unsigned pending=mask(alive)&~total;if(!pending)continue;
                auto order=sats;sort(order.begin(),order.end());
                do{
                    if(!(pending&~total))break;
                    if(order.size()==2&&a[order[1]].r=="."&&a[order[1]].l.size()<a[order[0]].l.size()+(a[order[0]].r=="."?0:a[order[0]].r.size()))continue;
                    vector<DFA> languages(m);for(int j:sats)languages[j]=states[j].d;auto candidates=alive;
                    for(int it=0;it<iterations&&!candidates.empty();++it){
                        int j=order[it%order.size()];Chart remote=initial;
                        for(int k:sats)if(k!=j&&!add(remote,a[k],k,languages[k],states[k].blocked)){candidates.clear();break;}
                        if(candidates.empty())break;
                        int stop=order.size()==2&&j==order[0]?order[1]:-100;
                        if(!needs[j].empty()){
                            NFA lang;if(starts_language(remote,needs[j],a[j].l,stop,lang))languages[j]=meet(languages[j],convert(lang,0));
                        }
                        if(!add(remote,a[j],j,languages[j],states[j].blocked)){candidates.clear();break;}
                        candidates=reduce_rows(remote,candidates,pending&~total);
                    }
                    total|=mask(candidates);
                }while(next_permutation(order.begin(),order.end()));
                if(total==flag)return;
            }
        };
        vector<Option> states(m);visit(visit,0,initial,states);
    }
    return total;
 }
};
#ifndef switch_sweep_library
int main(int argc,char** argv){
 if(argc<4||argc>5)return 2;Sweep s;s.cap=2;s.iterations=stoi(argv[3]);s.bound=450;s.read();s.init();
 if(argc==5){for(size_t i=0;i<s.rows.size();++i){bool both=false;for(int j:s.rows[i]){int sat=0;for(int v:s.ys[j])sat+=(s.comp[v]!=0);both|=sat>=2;}
   if((string(argv[4])=="single"&&both)||(string(argv[4])=="double"&&!both))s.sign[i]=0;}}
 string line;ifstream f(argv[1]);
 while(getline(f,line)){istringstream z(line);unsigned flag;z>>flag;vector<Arm> arms;Arm a;while(z>>a.a>>a.b>>a.l>>a.r)arms.push_back(a);
 cout<<s.test(arms,flag,stoi(argv[2]))<<line.substr(line.find(' '))<<endl;}
}

#endif
