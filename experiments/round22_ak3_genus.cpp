// Cut an inverse-letter arc. A nonseparating same-boundary cut spends one handle.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
struct Handles {
    Solver sphere;std::unordered_set<Word> dead;
    bool solve(List w,int genus){
        w.erase(std::remove(w.begin(),w.end(),""),w.end());
        std::array<int,128> net{};
        for(auto& a:w)for(char c:a){++net[c];--net[inv(c)];}
        if(std::any_of(net.begin(),net.end(),[](int v){return v!=0;}))return false;
        if(!genus)return sphere.solve(w);
        if(w.empty())return true;
        std::sort(w.begin(),w.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        Word key=std::to_string(genus)+" ";for(auto& a:w)key+=a+" ";
        if(dead.count(key))return false;
        auto r=w.back();w.pop_back();
        std::array<int,128> counts{};
        for(auto& a:w)for(char c:a)++counts[c];for(char c:r)++counts[c];
        auto at=std::min_element(r.begin(),r.end(),[&](char a,char b){return counts[inv(a)]<counts[inv(b)];});
        r=rot(r,at-r.begin());char mate=inv(r[0]);
        for(size_t j=1;j<r.size();++j)if(r[j]==mate){
            auto a=cycle(r.substr(1,j-1)),b=cycle(r.substr(j+1));
            List next=w;next.push_back(a);next.push_back(b);
            if(genus && solve(next,genus-1))return true;
            for(unsigned mask=0;mask<(1u<<w.size());++mask){
                Vec bal=abel(a);List l{a},rr{b};
                for(unsigned i=0;i<w.size();++i){
                    if(mask&(1u<<i)){l.push_back(w[i]);auto [x,y]=abel(w[i]);bal.first+=x;bal.second+=y;}
                    else rr.push_back(w[i]);
                }
                if(bal!=Vec{})continue;
                for(int g=0;g<=genus;++g)if(solve(l,g) && solve(rr,genus-g))return true;
            }
        }
        for(size_t i=0;i<w.size();++i){
            if(i && w[i]==w[i-1])continue;
            for(size_t j=0;j<w[i].size();++j)if(w[i][j]==mate){
                auto next=w;next[i]=cycle(r.substr(1)+rot(w[i],j).substr(1));
                if(solve(next,genus))return true;
            }
        }
        if(dead.size()<200000)dead.insert(std::move(key));
        return false;
    }
};
int main(){
    Word line;while(std::getline(std::cin,line)){std::istringstream in(line);
        int genus;in>>genus;List w;Word s;while(in>>s)w.push_back(cycle(s));
        std::cout<<Handles().solve(w,genus)<<std::endl;
    }
}
