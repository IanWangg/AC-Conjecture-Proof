// Compare evaluated three-row balls modulo one terminal equality. Every
// rewrite is a consequence of that equality, even without confluence.
#define AC_ROUND06_INSTRUCTION_DISTANCE_LIBRARY
#include "round06_free_instruction_distance.cpp"
#include <map>
#include <optional>
#include <sstream>
using namespace free_distance;
using T=State<3>;
using Set=std::unordered_set<T,StateHash<3>>;
class Compare{
    WordTable g;
    std::vector<std::pair<std::string,std::string>> rules;
    std::unordered_map<Id,Id> canonical;
    std::unordered_map<T,bool,StateHash<3>> cached;
    Set ball;
    char eliminated=0;
    std::string image,invimage;
    std::string inv(std::string w){return g.at(g.inverse(g.intern(w)));}
    std::string reduce(std::string s){
        std::string w;
        for(char c:s){if(!w.empty()&&w.back()==inverse_letter(c))w.pop_back();else w+=c;}
        return w;
    }
    Id norm(Id x){
        auto it=canonical.find(x);if(it!=canonical.end())return it->second;
        std::string w=g.at(x);
        if(eliminated){
            std::string v;
            for(char c:w){if(c==eliminated)v+=image;else if(c==inverse_letter(eliminated))v+=invimage;else v+=c;}
            w=reduce(v);
        }else{
            bool change=true;
            while(change){
                change=false;
                for(auto& rule:rules){
                    auto p=w.find(rule.first);
                    if(p!=std::string::npos){
                        w=reduce(w.replace(p,rule.first.size(),rule.second));change=true;break;
                    }
                }
            }
        }
        Id y=g.intern(w);canonical[x]=y;return y;
    }
    T norm(T t){for(auto &x:t)x=norm(x);std::sort(t.begin(),t.end());return t;}
public:
    int reverse_radius;
    Compare(std::string r,bool cap=false,int collar=0):reverse_radius(cap?3+collar:2){
        if(r=="-")r="";
        for(char c:std::string("abc")){
            char C=inverse_letter(c);
            if(std::count(r.begin(),r.end(),c)+std::count(r.begin(),r.end(),C)!=1)continue;
            size_t k=r.find_first_of(std::string()+c+C);
            image=reduce(inv(r.substr(0,k))+inv(r.substr(k+1)));
            if(r[k]==C)image=inv(image);
            invimage=inv(image);eliminated=c;break;
        }
        if(!eliminated){
            for(auto s:{r,inv(r)})for(size_t k=0;k<s.size();k++){
                auto t=s.substr(k)+s.substr(0,k);
                for(size_t n=(t.size()+1)/2;n<=t.size();n++){
                    auto u=t.substr(0,n),v=inv(t.substr(n));
                    if(u.size()>v.size() || u>v)rules.emplace_back(u,v);
                }
            }
            std::sort(rules.begin(),rules.end());
            rules.erase(std::unique(rules.begin(),rules.end()),rules.end());
        }
        T start=norm(T{g.intern("a"),g.intern("b"),g.intern(cap?"":"c")});
        Set front{start};ball=front;
        for(int i=0;i<3;i++){
            Set next;
            for(auto t:front)visit_neighbors(g,t,false,[&](T v){v=norm(v);if(ball.insert(v).second)next.insert(v);return false;});
            front.swap(next);
        }
    }
    bool covers(std::array<std::string,3> rows){
        T target=norm(T{g.intern(rows[0]),g.intern(rows[1]),g.intern(rows[2])});
        if(cached.count(target))return cached.at(target);
        auto near=[&](T t){return ball.count(t) || visit_neighbors(g,t,false,[&](T v){return ball.count(norm(v))!=0;});};
        Set front{target},seen=front;
        bool ok=near(target);
        for(int i=1;i<reverse_radius&&!ok;i++){
            Set next;
            for(T t:front){
                ok=visit_neighbors(g,t,false,[&](T v){
                    v=norm(v);
                    if(!seen.insert(v).second)return false;
                    if(near(v))return true;
                    next.insert(v);return false;
                });
                if(ok)break;
            }
            front.swap(next);
        }
        return cached[target]=ok;
    }
};
int main(int argc,char** argv){
    std::string r,previous,removed,donor;
    std::array<std::string,3> rows;
    std::optional<Compare> test;unsigned batch=0;
    while(std::cin>>r){
        if(argc==1)std::cin>>removed>>donor;
        std::cin>>rows[0]>>rows[1]>>rows[2];
        if(r!=previous || batch==512){batch=0;test.emplace(r,argc>1,argc>1?std::stoi(argv[1]):0);previous=r;}
        ++batch;
        if(!test->covers(rows))std::cout<<r<<" "<<removed<<" "<<donor<<" "<<rows[0]<<" "<<rows[1]<<" "<<rows[2]<<"\n";
    }
}
