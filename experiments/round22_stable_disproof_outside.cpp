// Compare all requested returns with the opposite idle endpoint at its actual budget.
#define AC_ROUND08_MAGNUS_NATIVE_LIBRARY
#include "round07_magnus_native.cpp"
#include <fstream>
using namespace free_distance;
using P=State<2>;using Set=std::unordered_set<P,StateHash<2>>;
template<class Group>void run(std::string a,std::string b,const char* source){
    Group g;auto pair=[&](std::string a,std::string b){P p{g.intern(a),g.intern(b)};std::sort(p.begin(),p.end());return p;};
    std::unordered_map<P,uint8_t,StateHash<2>> distance;
    P start=pair(a,b);
    auto edges=[&](P p,auto f){return visit_neighbors(g,p,false,[&](P v){std::sort(v.begin(),v.end());return f(v);});};
    Set front{start};distance.emplace(start,0);
    for(unsigned depth=1;depth<=7;depth++){
        Set next;for(auto p:front)edges(p,[&](P v){
            if(distance.emplace(v,depth).second)next.insert(v);return false;});
        front.swap(next);
    }
    auto test=[&](P p,int n){auto it=distance.find(p);return it!=distance.end() && it->second<=n;};
    std::ifstream in(source);if(!in)throw std::runtime_error("missing query list");
    size_t tested=0,hits=0;int n;std::string u,v;
    while(in>>n>>u>>v){
        P p=pair(u,v);tested++;
        bool ok=test(p,n);
        if(!ok&&n>=8)ok=edges(p,[&](P q){
            if(test(q,n-1))return true;
            return n==9&&edges(q,[&](P r){return test(r,n-2);});});
        if(ok){hits++;std::cerr<<n<<" "<<u<<" "<<v<<"\n";}
    }
    std::cout<<"{\"ball_seven\":"<<distance.size()<<",\"queries\":"<<tested<<",\"hits\":"<<hits<<"}\n";
}
int main(int argc,char** argv){
    if(argc!=5)return 1;
    if(std::string(argv[1])=="free")run<WordTable>(argv[2],argv[3],argv[4]);
    else run<magnus_native::Elements<10>>(argv[2],argv[3],argv[4]);
}
