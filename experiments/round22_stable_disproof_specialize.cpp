// Intersect all auxiliary constraints with the complete short old endpoint balls.
#define AC_ROUND06_INSTRUCTION_DISTANCE_LIBRARY
#include "round06_free_instruction_distance.cpp"
#include <map>
#include <set>
#include <sstream>
#include <numeric>
using namespace free_distance;
using P=State<2>;using Set=std::unordered_set<P,StateHash<2>>;
using Q=State<4>;
class Specialize{
    WordTable g;
    Id one=g.intern("");
    struct Seed{P p;std::array<int,4> ex;std::array<int,2> perm;};
    std::vector<Seed> seeds;
    using Perm=std::array<int,5>;
    std::vector<Perm> perms;
    std::array<std::array<unsigned char,120>,120> mul{};
    std::array<unsigned char,120> inv{};
    std::array<unsigned char,4> gen{};
    std::map<std::array<int,2>,std::vector<unsigned>> buckets;
    std::map<std::string,std::vector<unsigned>> accepted;
    static P order(P p){std::sort(p.begin(),p.end());return p;}
    void init(){
        Perm p{0,1,2,3,4};do{perms.push_back(p);}while(std::next_permutation(p.begin(),p.end()));
        auto index=[&](Perm q){return int(std::lower_bound(perms.begin(),perms.end(),q)-perms.begin());};
        for(int i=0;i<120;i++)for(int j=0;j<120;j++){Perm v;for(int k=0;k<5;k++)v[k]=perms[i][perms[j][k]];
            mul[i][j]=index(v);if(!mul[i][j])inv[i]=j;}
        gen[0]=index({1,2,3,4,0});gen[2]=index({1,2,0,4,3});gen[1]=inv[gen[0]];gen[3]=inv[gen[2]];
        Set seen,all;
        for(P start:{P{g.intern("x"),g.intern("y")},P{g.intern("xxxYYYY"),g.intern("xyxYXY")}}){
            Set front{order(start)};seen=front;
            for(int d=0;d<4;d++){
                Set next;for(auto u:front)visit_neighbors(g,u,false,[&](P v){
                    v=order(v);if(seen.insert(v).second)next.insert(v);return false;});front.swap(next);
            }
            for(auto u:seen)for(int swap=0;swap<2;swap++)for(int sx=0;sx<2;sx++)for(int sy=0;sy<2;sy++){
                P v;for(int i=0;i<2;i++){auto w=g.at(u[i]);for(char& c:w){
                    bool y=std::tolower(c)=='y',upper=std::isupper(c);
                    c=(y^swap)?'y':'x';if(upper^(y?sy:sx))c=inverse_letter(c);
                }v[i]=g.intern(w);}
                all.insert(v);std::swap(v[0],v[1]);all.insert(v);
            }
        }
        for(auto p:all){
            Seed s{p,{},{}};for(int i=0;i<2;i++)for(char c:g.at(p[i])){
                auto k=letters.find(c);s.ex[2*i+k/2]+=k%2?-1:1;s.perm[i]=mul[s.perm[i]][gen[k]];
            }
            buckets[s.perm].push_back(seeds.size());seeds.push_back(s);
        }
    }
    std::string evaluate(std::string_view w,P p){
        std::string r;
        for(char c:w){
            char l=std::tolower(c);
            std::string_view v=(l=='a'||l=='b')?std::string_view(g.at(c==l?p[l-'a']:g.inverse(p[l-'a']))):std::string_view(&c,1);
            for(char d:v){if(!r.empty()&&r.back()==inverse_letter(d))r.pop_back();else r+=d;}
        }
        return r;
    }
    const std::vector<unsigned>& allowed(const std::string& r){
        auto [it,fresh]=accepted.try_emplace(r);
        if(!fresh)return it->second;
        int ex[4]={};
        for(char c:r){char l=std::tolower(c);ex[std::string("abxy").find(l)]+=l==c?1:-1;}
        for(auto& [old,indices]:buckets){
            int v=0;for(char c:r){
                char l=std::tolower(c);int x=(l=='a'||l=='b')?old[l-'a']:gen[l=='x'?0:2];
                v=mul[v][c==l?x:inv[x]];
            }
            if(v)continue;
            for(auto i:indices){
                auto& s=seeds[i];
                if(ex[0]*s.ex[0]+ex[1]*s.ex[2]+ex[2] || ex[0]*s.ex[1]+ex[1]*s.ex[3]+ex[3])continue;
                if(evaluate(r,s.p).empty())it->second.push_back(i);
            }
        }
        std::sort(it->second.begin(),it->second.end());return it->second;
    }
public:
    void run(){
        init();std::unordered_set<Q,StateHash<4>> remaining;size_t tested=0,total=0,satisfied=0;
        std::string line;
        while(std::getline(std::cin,line)){
            std::istringstream in(line);std::string a,b,r;in>>a>>b;
            std::vector<std::string> rels;while(in>>r)rels.push_back(r);
            // Prefer short equations with nonzero old abelianization.
            std::sort(rels.begin(),rels.end(),[](auto& a,auto& b){return a.size()<b.size();});
            std::vector<unsigned> matches;
            if(rels.empty()){matches.resize(seeds.size());std::iota(matches.begin(),matches.end(),0);}
            else matches=allowed(rels[0]);
            for(size_t k=1;k<rels.size()&&!matches.empty();k++){
                auto& r=rels[k];
                matches.erase(std::remove_if(matches.begin(),matches.end(),[&](unsigned i){return !evaluate(r,seeds[i].p).empty();}),matches.end());
            }
            total++;satisfied+=!matches.empty();tested+=matches.size();
            for(unsigned i:matches){
                P seed=seeds[i].p;
                P target=order({g.intern(evaluate(a,seed)),g.intern(evaluate(b,seed))});seed=order(seed);
                remaining.insert({seed[0],seed[1],target[0],target[1]});
            }
        }
        for(auto q:remaining)std::cout<<g.at(q[0])<<" "<<g.at(q[1])<<" "<<g.at(q[2])<<" "<<g.at(q[3])<<"\n";
        std::cerr<<"seeds "<<seeds.size()<<" buckets "<<buckets.size()<<" systems "<<total<<" satisfied "<<satisfied<<" incidences "<<tested<<" unique "<<remaining.size()<<"\n";
    }
};
int main(){Specialize{}.run();}
