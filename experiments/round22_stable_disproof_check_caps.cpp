// Recheck conditional comparisons with independent free-word arithmetic and a
// memoized depth-first suffix search.
#define AC_R22_AUDIT_LIBRARY
#include "round22_stable_disproof_check_nine.cpp"
#include <optional>
class Cap{
    Words g;
    std::vector<std::pair<std::string,std::string>> substitutions;
    char solved=0;
    std::string value;
    std::unordered_map<Id,Id> forms;
    std::unordered_set<Triple,Hash> front;
    std::unordered_map<Triple,int,Hash> failed;
    Id normal(Id x){
        auto it=forms.find(x);if(it!=forms.end())return it->second;
        auto w=g.str(x);
        if(solved){
            std::string v;for(char c:w)if(c==solved)v+=value;else if(c==flip(solved))v+=inverse(value);else v+=c;
            w=reduce(v);
        }else{
            for(;;){
                bool changed=false;
                for(auto& [prefix,suffix]:substitutions)if(size_t at=w.find(prefix);at!=w.npos){
                    w=reduce(w.substr(0,at)+suffix+w.substr(at+prefix.size()));changed=true;break;
                }
                if(!changed)break;
            }
        }
        return forms[x]=g.intern(w);
    }
    Triple standard(Triple t){for(auto& v:t)v=normal(v);std::sort(t.begin(),t.end());return t;}
    template<class F>bool steps(Triple t,F accept){
        for(int i=0;i<3;i++){
            auto test=[&](Id v){auto u=t;u[i]=v;return accept(standard(u));};
            if(test(g.inv(t[i])))return true;
            for(int j=0;j<3;j++)if(i!=j && (test(g.mul(t[i],t[j]))||test(g.mul(t[i],g.inv(t[j])))))return true;
            for(int c=0;c<4;c++)if(test(g.conj(t[i],c)))return true;
        }
        return false;
    }
    bool back(Triple q,int distance){
        if(front.count(q))return true;
        if(!distance)return false;
        auto it=failed.find(q);if(it!=failed.end()&&it->second>=distance)return false;
        if(steps(q,[&](Triple v){return v!=q&&back(v,distance-1);}))return true;
        failed[q]=std::max(failed[q],distance);return false;
    }
public:
    explicit Cap(std::string r,bool generic=false){
        if(r=="-")r.clear();
        for(char c:std::string("abc")){
            auto n=std::count(r.begin(),r.end(),c)+std::count(r.begin(),r.end(),flip(c));if(n!=1)continue;
            auto pos=r.find_first_of(std::string(1,c)+flip(c));solved=c;
            value=reduce(inverse(r.substr(0,pos))+inverse(r.substr(pos+1)));if(r[pos]!=c)value=inverse(value);
            break;
        }
        if(!solved){
            for(auto s:{r,inverse(r)})for(size_t i=0;i<s.size();i++){
                std::rotate(s.begin(),s.begin()+1,s.end());
                for(size_t k=1;k<=s.size();k++){
                    auto a=s.substr(0,k),b=inverse(s.substr(k));
                    if(a.size()>b.size()||(a.size()==b.size()&&a>b))substitutions.emplace_back(a,b);
                }
            }
            std::sort(substitutions.begin(),substitutions.end());
            substitutions.erase(std::unique(substitutions.begin(),substitutions.end()),substitutions.end());
        }
        front.insert(standard({g.intern("a"),g.intern("b"),g.intern(generic?"c":"")}));
        auto layer=front;
        for(int k=0;k<3;k++){
            decltype(front) next;
            for(auto q:layer)steps(q,[&](Triple v){if(front.insert(v).second)next.insert(v);return false;});
            layer.swap(next);
        }
    }
    bool test(std::string a,std::string b,std::string c,int n){return back(standard({g.intern(a),g.intern(b),g.intern(c)}),n);}
};
int main(int argc,char** argv){
    if(argc!=2)return 1;
    const bool generic=std::string(argv[1])=="generic";
    const int depth=generic?2:3+std::stoi(argv[1]);
    std::optional<Cap> cap;std::string r,last,a,b,c,removed,donor;size_t checked=0,missing=0;int group=0;
    while(std::cin>>r){
        if(generic)std::cin>>removed>>donor;
        if(!(std::cin>>a>>b>>c))throw std::runtime_error("truncated cap");
        if(last!=r||group==512){cap.emplace(r,generic);last=r;group=0;}
        if(!cap->test(a,b,c,depth)){
            missing++;
            if(generic)std::cerr<<r<<" "<<removed<<" "<<donor<<" "<<a<<" "<<b<<" "<<c<<"\n";
        }
        checked++;group++;
    }
    std::cout<<"{\"cases\":"<<checked<<",\"unresolved\":"<<missing<<"}\n";
}
