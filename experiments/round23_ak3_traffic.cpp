// Reduced simultaneous lifts on intervals. Track order is stored throughout each crossing.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <memory>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using U=uint64_t;
int letter(char c){return string("xXyY").find(c);}
string rev(string w){reverse(w.begin(),w.end());for(auto&c:w)c^=32;return w;}
struct Arc{int to,track;};
struct Vertex{array<vector<Arc>,4> next;int identity,track;};
using Graph=vector<Vertex>;
using Pair=pair<int,int>;
using Move=vector<Pair>;
struct Arm{int a,b;string l,r;};
struct State{array<unsigned short,5> pos{},age{};int avoid=4;};
struct Chart{
 shared_ptr<vector<vector<unsigned char>>> incompatible;
 bool clash(int a,int b)const{return incompatible && a<int(incompatible->size()) && b<int(incompatible->size()) && (*incompatible)[a][b];}
 Graph g;int ids=0;unsigned forbidOverlap=0;vector<int> lengths;
 int add(int phys,int arm){g.push_back({{},phys,arm});return g.size()-1;}
 void arc(int a,char c,int b,int arm){g[a].next[letter(c)].push_back({b,arm});}
 void extend(Arm const&arm,int index){
    bool fixed=arm.r==".";
    vector<int> left(arm.l.size()),right(arm.r.size());
    for(auto& i:left)i=ids++;
    for(auto& i:right)i=ids++;
    for(int d:{1,-1}){
        int at=d==1?arm.a:arm.b,end=d==1?arm.b:arm.a,key=d*index;
        if(fixed){
            string w=d==1?arm.l:rev(arm.l);
            for(int j=0;j<int(w.size());++j){
                int b=j+1==int(w.size())?end:add(left[d==1?j:int(w.size())-2-j],key);
                arc(at,w[j],b,key);at=b;
            }
        }else{
            string p=d==1?arm.l:arm.r,q=rev(d==1?arm.r:arm.l);
            auto& pre=d==1?left:right;auto& post=d==1?right:left;
            for(int i=0;i<int(p.size());++i){
                int b=add(i+1==int(p.size())?-1:pre[i],key);arc(at,p[i],b,key);at=b;}
            for(char c:string("xXyY"))arc(at,c,at,key);
            for(int i=0;i<int(q.size());++i){
                int b=i+1==int(q.size())?end:add(post[q.size()-2-i],key);arc(at,q[i],b,key);at=b;}
        }
    }
 }
 bool reaches(Move const& m){
    int k=m.size();if(k>5||g.size()>4000)throw runtime_error("state width");
    U limit=4;for(int j=0;j<k;++j){U b=g.size()*(k+1);if(limit>(~U(0)-b)/b)throw runtime_error("state key width");limit=limit*b+b-1;}
    State init;array<unsigned short,5> target{};
    for(int i=0;i<k;++i){init.pos[i]=m[i].first;target[i]=m[i].second;}
    if(init.pos==target)return true;
    auto encode=[&](State const& s){U z=s.avoid;for(int i=0;i<k;++i)z=(z*g.size()+s.pos[i])*(k+1)+s.age[i];return z;};
    vector<State> work{init};unordered_set<U> seen{encode(init)};
    for(size_t qi=0;qi<work.size();++qi){State now=work[qi];
      for(int c=0;c<4;++c)if(c!=now.avoid){
        State to;to.avoid=c^1;array<int,5> keys{};
        auto step=[&](auto&&self,int i)->bool{
            if(i==k){
                for(int j=0;j<k;++j){
                    int entered=now.age[j]?now.age[j]:k+1,order=1;
                    for(int l=0;l<k;++l)if(keys[j] && keys[l] && l!=j){
                        int other=now.age[l]?now.age[l]:k+1;
                        if(other<entered && g[to.pos[l]].track)++order;
                        if(!g[to.pos[j]].track && (abs(keys[j])==abs(keys[l]) || !lengths.empty())){
                            int x=lengths.empty()?0:lengths[abs(keys[j])-1];
                            int y=lengths.empty()?0:lengths[abs(keys[l])-1];
                            if(other<=entered && y<=x && (other<entered || y<x || g[to.pos[l]].track))return false;
                        }
                    }
                    to.age[j]=g[to.pos[j]].track?order:0;
                }
                if(to.pos==target)return true;
                if(seen.insert(encode(to)).second)work.push_back(to);return false;
            }
            if(i>=5)throw logic_error("tuple width");
            for(auto [v,key]:g[now.pos[i]].next[c]){
                bool ok=true;
                for(int j=0;j<i;++j){
                    if(key && (keys[j]==-key || (keys[j]==key && (forbidOverlap>>(abs(key)-1)&1))))ok=false;
                    if(g[v].identity>=0 && g[v].identity==g[to.pos[j]].identity)ok=false;
                    if(clash(v,to.pos[j]))ok=false;
                }
                if(ok){to.pos[i]=v;keys[i]=key;if(self(self,i+1))return true;}
            }return false;
        };
        if(step(step,0))return true;
      }
    }return false;
 }
};
struct Engine{
 Graph base;vector<vector<vector<Move>>> original;vector<Move> queries;vector<vector<vector<int>>> trials;int cap=3;
 void read(){
    string name;int comps;cin>>name>>comps;
    for(int ii=0;ii<comps;++ii){int n,l;cin>>n>>l;int off=base.size();
        for(int j=0;j<n;++j)base.push_back({{},j+off,0});
        while(l--){int a,b;char c;cin>>a>>c>>b;a+=off;b+=off;int j=letter(c);
            base[a].next[j].push_back({b,0});base[b].next[j^1].push_back({a,0});}}
    int ns;cin>>ns;trials.resize(ns);original.resize(ns);map<Move,int> ids;
    for(auto& alts:trials){int m;cin>>m;alts.resize(m);auto& full=original[&alts-trials.data()];full.resize(m);
        for(auto& alt:alts){int n;cin>>n;set<int> unique;
            while(n--){int k;cin>>k;Move v(k);for(auto& [a,b]:v)cin>>a>>b;full[&alt-alts.data()].push_back(v);
                for(int bits=1;bits<1<<k;++bits){int s=__builtin_popcount((unsigned)bits);
                    if(s<2||s>cap)continue;Move t;for(int j=0;j<k;++j)if(bits>>j&1)t.push_back(v[j]);
                    auto [it,fresh]=ids.emplace(t,queries.size());if(fresh)queries.push_back(t);unique.insert(it->second);}
            }
            alt.assign(unique.begin(),unique.end());
            stable_sort(alt.begin(),alt.end(),[&](int a,int b){return queries[a].size()<queries[b].size();});
        }
    }
 }
 unsigned eval(const vector<Arm>& arms,unsigned flags,vector<int> lengths={}){
    Chart C;C.g=base;C.lengths=lengths;
    for(auto& a:arms)if(max(a.a,a.b)==int(C.g.size()))C.add(C.g.size(),0);
    C.ids=C.g.size();
    for(int j=0;j<int(arms.size());++j)C.extend(arms[j],j+1);
    vector<int> cache(queries.size(),-1);unsigned live=0;
    for(int i=0;i<int(trials.size());++i)if(flags>>i&1)
        for(auto& alt:trials[i]){bool ok=true;
            for(int j:alt){if(cache[j]<0)cache[j]=C.reaches(queries[j]);if(!cache[j]){ok=false;break;}}
            if(ok){live|=1u<<i;break;}}
    return live;
 }
};
int main(int argc,char**argv){
 if(argc<3 || argc>4)return 2;Engine e;e.cap=stoi(argv[2]);e.read();ifstream in(argv[1]);string line;
 while(getline(in,line)){istringstream s(line);unsigned flags;s>>flags;vector<Arm> arms;Arm a;
    while(s>>a.a>>a.b>>a.l>>a.r)arms.push_back(a);
    unsigned live=0;
    if(argc==3)live=e.eval(arms,flags);
    else{
        int n=arms.size(),count=1;for(int j=0;j<n;++j)count*=n;
        for(int t=0;t<count && live!=flags;++t){
            int z=t,levels=0;vector<int> order;vector<int> lo(n),hi(n,100000000);
            for(auto& arm:arms){
                int r=z%n;z/=n;order.push_back(r);levels|=1<<r;
                int lower=arm.l.size()+(arm.r=="."?0:arm.r.size());
                lo[r]=max(lo[r],lower);if(arm.r==".")hi[r]=min(hi[r],lower);
            }
            if(levels&(levels+1))continue;bool ok=true;
            for(int i=0;levels>>i;++i){if(i)lo[i]=max(lo[i],lo[i-1]+1);if(lo[i]>hi[i])ok=false;}
            if(ok)live|=e.eval(arms,flags&~live,order);
        }
    }cout<<live<<line.substr(line.find(' '))<<'\n';}
    return 0;
}
