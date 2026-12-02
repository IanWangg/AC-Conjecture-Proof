// Novelty beams biased by the shortest length of a coordinate in its Aut orbit.
#define ROUND23_PRIMITIVE_LIBRARY
#include "round23_ak3_search_primitive.cpp"
#include <fstream>
#include <random>
struct Step{int row;string u,v,q;};
struct Node{array<string,2> p;vector<Step> path;};
struct Candidate{
    array<string,2> p;size_t parent;Step edge;
    int changed,other,total;uint32_t noise;
};
static void trace(const Node& n,const Step& e,int root,int pass){
    cerr<<"primitive candidate root "<<root<<" pass "<<pass<<"\n";
    auto emit=[](const Step& x){cerr<<x.row<<" "<<x.u<<" "<<x.v<<" "<<x.q<<"\n";};
    for(auto& x:n.path)emit(x);emit(e);
}
int main(int argc,char**argv){
    if(argc!=5 && argc!=7)return 2;
    bool backward=std::getenv("ROUND23_REVERSE_BEAM")!=nullptr;
    ifstream rs(argv[1]);int pass=stoi(argv[2]),shard=stoi(argv[3]);
    ofstream out(argv[4]);array<string,2> root;int index=-1;
    const auto tails=bridges(5);unordered_map<string,int> cache;
    set<P> saved;size_t proposals=0,kept=0,started=0;
    auto score=[&](const string& s){
        auto it=cache.find(s);if(it!=cache.end())return it->second;
        int k=minimum_length(s);assert((k==1)==slope(s));
        if(cache.size()>200000)cache.clear();
        cache.emplace(s,k);return k;
    };
    while(rs>>root[0]>>root[1]){
        ++index;if(index%128!=shard)continue;
        ++started;
        mt19937 rng(70687U*pass+index+2300U);
        vector<Node> beam{{root,{}}};
        set<array<string,2>> seen{root};
        int cap=backward?64+8*(pass%3):96+12*(pass%3);
        auto rotation=[&](string s){
            if(rng()%2)s=inverse(s);
            size_t n=rng()%s.size();return s.substr(n)+s.substr(0,n);
        };
        for(int d=0;d<(backward?18:32);++d){
            vector<Candidate> options;
            set<array<string,2>> local;
            for(size_t h=0;h<beam.size();++h){
                auto& p=beam[h].p;
                for(int k=0;k<24;++k){
                    int i=(!backward&&d<3&&index<3564)?(1-d%2):int(rng()%2);
                    string u=rotation(p[i]),v=rotation(p[1-i]);
                    string q=k%7==0?tails[rng()%tails.size()]:"";
                    ++proposals;
                    string w=cyclic(u+q+v+inverse(q));
                    int energy=w.size()+v.size();
                    if(energy>cap)continue;
                    w=round01::canonical_reduced(w);
                    auto t=p;t[i]=w;
                    if(seen.count(t)||!local.insert(t).second)continue;
                    Step edge{i,u,v,q};int a=score(w),b=score(p[1-i]);
                    if(!backward&&(a==1||b==1)){trace(beam[h],edge,index,pass);return 42;}
                    options.push_back({t,h,edge,a,b,energy,static_cast<uint32_t>(rng())});
                }
            }
            if(options.empty())break;
            vector<size_t> order(options.size());iota(order.begin(),order.end(),0);
            set<size_t> used;
            vector<Node> next;
            auto take=[&](int n,auto cost){
                sort(order.begin(),order.end(),[&](auto i,auto j){
                    return make_pair(cost(options[i]),i)<make_pair(cost(options[j]),j);});
                for(size_t i:order){
                    if(!used.insert(i).second)continue;
                    auto& t=options[i];
                    if(argc==7 && canonpair(t.p[0],t.p[1])==P(argv[5],argv[6])){
                        trace(beam[t.parent],t.edge,index,pass);std::exit(43);
                    }
                    auto path=beam[t.parent].path;
                    path.push_back(t.edge);next.push_back({t.p,move(path)});
                    seen.insert(t.p);
                    if(!backward||(t.changed>1 && t.other>1))saved.insert(minmax(t.p[0],t.p[1]));
                    ++kept;
                    if(--n==0)break;
                }
            };
            if(backward){
                int target=32+int((index+pass)%29);
                take(4,[&](auto& t){return 5*(abs(t.changed-9)+abs(t.other-9))+abs(t.total-target)+int(t.noise%19);});
                take(2,[&](auto& t){return abs(t.total-target)+(min(t.changed,t.other)==1?12:0)+int(t.noise%15);});
            }else{
            take(4,[](auto& t){return t.changed*5+t.total/5+int(t.noise%11);});
            take(2,[](auto& t){return (t.changed+t.other)*3+t.total/4+int(t.noise%13);});
            }
            take(2,[](auto& t){return t.noise;});
            beam=move(next);
        }
    }
    if(!rs.eof()||!started)return 2;
    out<<"{\"proposed\":"<<proposals<<",\"retained\":"<<kept<<",\"roots\":"<<started<<"}\n";
    for(const auto& [a,b]:saved)out<<a<<"\t"<<b<<"\n";
    return !out;
}
