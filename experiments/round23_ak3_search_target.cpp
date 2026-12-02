// Beam toward fixed reverse witnesses in their homology-normalized charts.
#define ROUND23_FRAME_LIBRARY
#include "round23_ak3_search_frame.cpp"
#include <random>
#include <numeric>
struct Profile{array<int,64> counts{};};
using Features=array<Profile,2>;
static Profile profile(const string& w){
    Profile out;
    const string letters="xXyY";int n=w.size();
    for(int i=0;i<n;++i){
        int a=letters.find(w[i]),b=letters.find(w[(i+1)%n]),c=letters.find(w[(i+2)%n]);
        ++out.counts[min(16*a+4*b+c,16*(c^1)+4*(b^1)+(a^1))];
    }
    return out;
}
static int distance(const Features& a,const Features& b){
    int direct=0,swap=0;
    for(int i=0;i<2;++i)for(int j=0;j<64;++j){
        direct+=abs(a[i].counts[j]-b[i].counts[j]);swap+=abs(a[i].counts[j]-b[1-i].counts[j]);
    }
    return min(direct,swap);
}
struct Edge{int i;string u,v,q;};
struct Node{Words p;vector<Edge> path;};
struct Item{Words t;size_t parent;Edge edge;int dist,energy;uint32_t noise;};
int main(int argc,char**argv){
    if(argc!=5&&argc!=7)return 2;
    ifstream file(argv[1]);int first=stoi(argv[2]),runs=stoi(argv[3]);
    ofstream out(argv[4]);Words root,target;int source=-1;size_t proposed=0,retained=0;
    auto tails=bridges(5);set<P> saved;int closest=1000000;
    while(file>>root[0]>>root[1]>>target[0]>>target[1]){
        ++source;vector<Features> refs;
        auto v=frame(target);
        for(char x:string("xXyY"))for(char y:string("xXyY"))if(tolower(x)!=tolower(y)){
            auto im=image(v,string(1,x),string(1,y));refs.push_back({profile(im[0]),profile(im[1])});
        }
        for(int rep=first;rep<first+runs;++rep){
            mt19937 rng(source+37027U*rep+23077U);vector<Node> beam{{root,{}}};set<Words> seen{root};
            auto rot=[&](string w){
                if(rng()%2)w=inverse(w);size_t k=rng()%w.size();return w.substr(k)+w.substr(0,k);
            };
            for(int depth=0;depth<22;++depth){
                vector<Item> opts;set<Words> local;
                for(size_t h=0;h<beam.size();++h){
                    auto& p=beam[h].p;
                    for(int k=0;k<20;++k){
                        int i=rng()%2;string u=rot(p[i]),b=rot(p[1-i]);
                        string q=k%6==0?tails[rng()%tails.size()]:"";++proposed;
                        string w=cyclic(u+q+b+inverse(q));int en=w.size()+b.size();
                        if(en>80+8*(rep%4))continue;
                        Words t=p;t[i]=round01::canonical_reduced(w);
                        if(seen.count(t)||!local.insert(t).second)continue;
                        auto norm=frame(t);Features ft{profile(norm[0]),profile(norm[1])};int d=1000000;
                        for(auto& r:refs)d=min(d,distance(ft,r));
                        opts.push_back({t,h,{i,u,b,q},d,en,static_cast<uint32_t>(rng())});
                    }
                }
                if(opts.empty())break;
                vector<size_t> order(opts.size());iota(order.begin(),order.end(),0);vector<Node> next;set<size_t> used;
                auto take=[&](int n,auto score){
                    sort(order.begin(),order.end(),[&](size_t i,size_t j){return make_pair(score(opts[i]),i)<make_pair(score(opts[j]),j);});
                    for(auto i:order){
                        if(!used.insert(i).second)continue;
                        auto& t=opts[i];auto path=beam[t.parent].path;path.push_back(t.edge);
                        if(argc==7&&canonpair(t.t[0],t.t[1])==P(argv[5],argv[6])){
                            cerr<<source<<' '<<rep<<'\n';for(auto& e:path)cerr<<e.i<<' '<<e.u<<' '<<e.v<<' '<<e.q<<'\n';exit(43);
                        }
                        next.push_back({t.t,move(path)});seen.insert(t.t);saved.insert(minmax(t.t[0],t.t[1]));
                        closest=min(closest,t.dist);++retained;if(--n==0)break;
                    }
                };
                take(5,[](auto& t){return t.dist+int(t.noise%13);});
                take(2,[](auto& t){return t.energy+int(t.noise%11);});take(1,[](auto& t){return t.noise;});
                beam=move(next);
            }
        }
    }
    assert(file.eof()&&source>=0);
    out<<"{\"proposed\":"<<proposed<<",\"retained\":"<<retained<<",\"minimum_trigram_discrepancy\":"<<closest<<"}\n";
    for(auto& [a,b]:saved)out<<a<<"\t"<<b<<"\n";
}
