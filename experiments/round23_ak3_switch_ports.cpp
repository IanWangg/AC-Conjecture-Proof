// One first-block conjugator moves all receiver marks; consume their images with multiplicity.
#define main old_corridors_main
#include "round22_ak3_corridors.cpp"
#undef main
#include <sstream>
struct Image{Map moves;vector<pair<int,int>> need[2];bool usable[2]{};};
struct PrefixTest{
 Graph base;int cut,n;vector<int> sources,targets;vector<array<int,2>> src,tgt;vector<Image> ims;vector<string> patterns;
 void prepare(){
    for(int i=0;i<n;++i){if(src[i][0]+src[i][1])sources.push_back(i);if(tgt[i][0]+tgt[i][1])targets.push_back(i);}
    vector<int> to;
    auto rec=[&](auto&&self,int k)->void{
        if(k<int(sources.size())){for(int v:targets)if(find(to.begin(),to.end(),v)==to.end()){to.push_back(v);self(self,k+1);to.pop_back();}return;}
        Image im;for(int j=0;j<k;++j)im.moves.emplace_back(sources[j],to[j]);
        for(int s:{0,1}){bool ok=true;for(int j=0;j<k;++j)for(int d:{0,1})if(int cnt=src[sources[j]][d]){
            if(cnt>tgt[to[j]][d^s])ok=false;im.need[s].emplace_back(2*to[j]+(d^s),cnt);}
            im.usable[s]=ok;
        }if(im.usable[0]||im.usable[1])ims.push_back(move(im));
    };rec(rec,0);
 }
 unsigned run(Ends& graph,unsigned flags){
    vector<vector<int>> live(2);for(int j=0;j<int(ims.size());++j)if(graph.possible(ims[j].moves))for(int d:{0,1})if(ims[j].usable[d])live[d].push_back(j);
    unsigned bits=0;vector<int> cap(2*n);
    for(int i=0;i<n;++i)for(int d:{0,1})cap[2*i+d]=tgt[i][d];
    for(size_t k=0;k<patterns.size();++k)if(flags&(1u<<k)){
        auto const& pat=patterns[k];auto choose=[&](auto&&self,int at,int low)->bool{
            if(at==int(pat.size()))return true;int d=pat[at]=='-';
            for(int j:live[d])if(j>=low){
                auto& need=ims[j].need[d];bool ok=true;for(auto [v,c]:need)if(cap[v]<c)ok=false;
                if(!ok)continue;for(auto [v,c]:need)cap[v]-=c;
                ok=self(self,at+1,(at+1<int(pat.size())&&pat[at+1]==pat[at])?j:0);
                for(auto [v,c]:need)cap[v]+=c;if(ok)return true;
            }return false;
        };if(choose(choose,0,0))bits|=1u<<k;
    }return bits;
 }
};
string backwards23(string w){reverse(w.begin(),w.end());for(char& c:w)c^=32;return w;}
int main(int argc,char** argv){
 if(argc!=2)return 2;int D=stoi(argv[1]);string line;
 while(getline(cin,line)){
    istringstream z(line);string name;PrefixTest s;int edges,marks,np;
    z>>name>>s.n>>s.cut>>edges;s.base.resize(s.n,{-1,-1,-1,-1});s.src.resize(s.n);s.tgt.resize(s.n);
    for(int i=0;i<edges;++i){int a,b;char c;z>>a>>c>>b;edge(s.base,a,code(c),b);}
    z>>marks;while(marks--){int typ,v,neg;z>>typ>>v>>neg;(typ?s.tgt:s.src)[v][neg]++;}
    z>>np;while(np--){string p;z>>p;s.patterns.push_back(p);}if(!z)return 2;s.prepare();
    unsigned full=(1u<<s.patterns.size())-1;string abc="xXyY";vector<long long> probes(D+1),finite(2*D+2);
    auto exact=[&](int a,int b,string w,unsigned flags){for(int j=1;j<int(w.size());++j)if(w[j]==(w[j-1]^32))return;
        Ends h;h.g=s.base;int u=extend(h.g,a,w.substr(0,w.size()-1));edge(h.g,u,code(w.back()),b);++finite[w.size()];
        if(auto f=s.run(h,flags))cout<<"hit "<<name<<' '<<a<<' '<<b<<' '<<w<<' '<<f<<'\n';
    };
    auto rec=[&](auto&&self,int a,int b,string p,string q,unsigned flags)->void{
        Ends h;h.g=s.base;h.frontier.insert(extend(h.g,a,p));h.frontier.insert(extend(h.g,b,q));++probes[p.size()];
        auto bits=s.run(h,flags);if(!bits)return;
        for(string t:{"","x","X","y","Y"})exact(a,b,p+t+backwards23(q),bits);
        if(int(p.size())==D){cout<<"open "<<name<<' '<<a<<' '<<b<<' '<<p<<' '<<q<<' '<<bits<<'\n';return;}
        for(char c:abc)if(c!=(p.back()^32))for(char d:abc)if(d!=(q.back()^32))self(self,a,b,p+c,q+d,bits);
    };
    for(int a=0;a<s.cut;++a)for(int b=s.cut;b<s.n;++b)for(char c:abc)if(s.base[a][code(c)]<0){
        if(s.base[b][code(c)^1]<0)exact(a,b,string(1,c),full);
        for(char d:abc)if(s.base[b][code(d)]<0)rec(rec,a,b,string(1,c),string(1,d),full);}
    cout<<"counts "<<name;for(auto v:probes)cout<<' '<<v;cout<<" |";for(auto v:finite)cout<<' '<<v;cout<<endl;
 }
}
