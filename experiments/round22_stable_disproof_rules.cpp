// Find certified length-at-most-eleven comparisons for marked width-nine templates.
// Length descent limits only the attempt to find a replacement.
#define AC_ROUND06_INSTRUCTION_DISTANCE_LIBRARY
#include "round06_free_instruction_distance.cpp"
#include <sstream>
using namespace free_distance;
using P=State<2>;using Set=std::unordered_set<P,StateHash<2>>;
class Rules{
    WordTable g;
    const int max_depth=std::getenv("AC_INTERVAL_WIDTH")?std::stoi(std::getenv("AC_INTERVAL_WIDTH"))-4:5;
    Set ball;
    std::unordered_map<P,unsigned char,StateHash<2>> left;
    static P pair(Id a,Id b){return a<b?P{a,b}:P{b,a};}
    static std::string inv(std::string w){std::reverse(w.begin(),w.end());for(auto& c:w)c=inverse_letter(c);return w;}
    bool descend(P p,int depth){
        if(ball.count(p))return true;
        if(!depth)return false;
        auto it=left.find(p);
        if(it!=left.end() && (it->second==255||it->second>=depth))return it->second==255 && depth==max_depth;
        size_t size=g.at(p[0]).size()+g.at(p[1]).size();
        bool ok=visit_neighbors(g,p,false,[&](P v){
            size_t n=g.at(v[0]).size()+g.at(v[1]).size();
            if(n>=size)return false;
            return descend(pair(v[0],v[1]),depth-1);
        });
        if(!ok)left[p]=std::max<unsigned char>(left[p],depth);
        else if(depth==max_depth)left[p]=255;
        return ok;
    }
    static std::string reduced(std::string s){
        std::string out;
        for(char c:s){if(!out.empty()&&out.back()==inverse_letter(c))out.pop_back();else out+=c;}
        return out;
    }
    std::vector<std::string> rewrite(std::string word,std::string rel){
        std::vector<std::string> values{word};
        for(auto s:{rel,inv(rel)})for(size_t i=0;i<s.size();i++){
            auto rot=s.substr(i)+s.substr(0,i);
            for(size_t k=rot.size()/2+1;k<=rot.size();k++){
                auto head=rot.substr(0,k),tail=inv(rot.substr(k));
                for(auto j=word.find(head);j!=std::string::npos;j=word.find(head,j+1))
                    values.push_back(reduced(word.substr(0,j)+tail+word.substr(j+k)));
            }
        }
        std::sort(values.begin(),values.end());values.erase(std::unique(values.begin(),values.end()),values.end());return values;
    }
public:
    void run(){
        Set front{pair(g.intern("a"),g.intern("b"))};ball=front;
        for(int i=0;i<6;i++){
            Set next;for(auto p:front)visit_neighbors(g,p,false,[&](P v){v=pair(v[0],v[1]);if(ball.insert(v).second)next.insert(v);return false;});
            front.swap(next);
        }
        std::string u,v,a,b;std::array<size_t,5> counts{};
        while(std::cin>>u>>v>>a>>b){
            std::string r=reduced(u+inv(v));
            while(r.size()>1&&r.front()==inverse_letter(r.back()))r=r.substr(1,r.size()-2);
            if(!r.empty()&&r.find_first_of("xXyY")==std::string::npos){counts[0]++;continue;}
            auto check=[&](std::string a,std::string b){return descend(pair(g.intern(a),g.intern(b)),max_depth);};
            if(check(a,b)){counts[1]++;continue;}
            std::string c=a,d=b;
            if(c==v)c=u;else if(c==inv(v))c=inv(u);else if(d==v)d=u;else if(d==inv(v))d=inv(u);
            if(check(c,d)){counts[2]++;continue;}
            bool ok=false;
            if(!r.empty())for(auto target:{std::make_pair(a,b),std::make_pair(c,d)}){
                auto ls=rewrite(target.first,r),rs=rewrite(target.second,r);
                for(auto& l:ls)for(auto& rr:rs)if(!ok)ok=check(l,rr);
            }
            if(ok){counts[3]++;continue;}
            counts[4]++;std::cout<<u<<" "<<v<<" "<<a<<" "<<b<<"\n";
        }
        std::cerr<<"rules";for(auto v:counts)std::cerr<<" "<<v;std::cerr<<"\n";
    }
};
int main(){Rules{}.run();}
