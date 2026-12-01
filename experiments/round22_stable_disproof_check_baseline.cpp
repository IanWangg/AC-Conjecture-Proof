// Independent two-block check by six crossing times and factored finite languages.
#define AC_R22_CUT_LIBRARY
#include "round22_stable_disproof_audit_cut.cpp"
#include <map>
#include <set>
using Language=std::set<std::string>;
using Relation=std::map<std::string,Language>;
using Factors=std::map<Language,Language>;
struct Census{
    std::array<Relation,3> cases;
    std::array<int,3> counts{};
    Census(){
        for(unsigned mask=0;mask<65536;mask++){
            if(__builtin_popcount(mask)!=6)continue;
            std::array<int,6> c;int n=0;
            for(int i=0;i<16;i++)if(mask&(1u<<i))c[n++]=i+1;
            if(c[2]-c[1]<4||c[4]-c[3]<4)continue;
            std::string h;
            for(int t=0;t<=16;t++)h+=char('2'+(c[0]<=t&&t<c[5])+(c[1]<=t&&t<c[2])+(c[3]<=t&&t<c[4]));
            int part=(h[8]=='3')?0:(8<c[2]?1:2);
            if(part==2)std::reverse(h.begin(),h.end());
            auto suffix=h.substr(8);std::reverse(suffix.begin(),suffix.end());
            cases[part][h.substr(0,part?8:9)].insert(suffix);counts[part]++;
        }
    }
};
Set evaluate(Ring& ring,S endpoint,const Language& paths){
    std::sort(endpoint.begin(),endpoint.end());
    // Prefixes with identical accepted continuations can share their tuple layer.
    std::map<Language,Set> current;
    current[paths].insert(endpoint);
    for(size_t t=1;t<paths.begin()->size();t++){
        std::map<Language,Set> next;
        for(auto& [language,layer]:current){
            std::map<char,Language> children;
            for(auto& sequence:language)children[sequence[1]].insert(sequence.substr(1));
            int before=language.begin()->front()-'0';
            for(auto& [height,tail]:children){
                auto& out=next[tail];
                for(auto s:layer)edges(ring,s,before,height-'0',[](Triple){return true;},[&](S u){out.insert(u);});
            }
        }
        current.swap(next);
    }
    if(current.size()!=1)throw std::runtime_error("terminal height mismatch");
    return std::move(current.begin()->second);
}
int main(){
    Census census;Ring ring;
    S ak{0,0,ring.word("xxxYYYY"),ring.word("xyxYXY")};
    S basis{0,0,ring.word("x"),ring.word("y")};
    std::array<size_t,3> hits{};
    for(int part=0;part<3;part++){
        Factors factors;
        for(auto& [prefix,suffixes]:census.cases[part])factors[suffixes].insert(prefix);
        Set matched;
        for(auto& [suffixes,prefixes]:factors){
            auto left=evaluate(ring,part==2?basis:ak,prefixes);
            auto right=evaluate(ring,part==2?ak:basis,suffixes);
            for(auto s:right){
                if(!part){if(left.count(s))matched.insert(s);continue;}
                bool ok=false;
                edges(ring,s,4,4,[&](Triple){return !ok;},[&](S u){ok=ok||left.count(u);});
                if(ok)matched.insert(s);
            }
        }
        hits[part]=matched.size();
    }
    std::cout<<"{\"degree\":"<<AC_CUT_DEGREE<<",\"words_by_cut\":["<<census.counts[0]<<","<<census.counts[1]<<","<<census.counts[2]
             <<"],\"hits\":["<<hits[0]<<","<<hits[1]<<","<<hits[2]<<"]}\n";
}
