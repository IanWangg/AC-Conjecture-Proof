// Endpoint-capacity contraction. Includes original positive witness format.
#ifndef ROUND22_R19_IMPORTED
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#endif
#include <sstream>
namespace {
string cyclic_reduce(string w){
    size_t a=0,b=w.size();while(a+1<b && w[a]==invert(w[b-1])){++a;--b;}
    return canonical(w.substr(a,b-a));
}
struct Contract{
    uint64_t joins=0;
    std::unordered_set<string> dead;
    using V=std::pair<int,int>;
    using Sums=std::map<V,std::set<string>>;
    std::map<Words,Sums> subset_cache;
    const Sums& subsets(Words external){
        std::sort(external.begin(),external.end());
        if(subset_cache.size()>1500)subset_cache.clear();
        auto [it,added]=subset_cache.try_emplace(external);
        auto& sums=it->second;
        if(added){
            sums[{0,0}].insert("");
            for(const string& word:external){
                auto [x,y]=vector(word);
                string one=canonical(inverse(word));
                auto next=sums;
                for(const auto& [v,classes]:sums){
                    auto& dest=next[{x+v.first,y+v.second}];
                    for(auto& old:classes)dest.insert(old.empty()?one:"*");
                }
                sums.swap(next);
            }
        }
        return sums;
    }
    std::map<std::pair<string,string>,Menu> small_products;
    bool three_possible(Words v){
        std::sort(v.begin(),v.end(),[](auto& a,auto& b){return a.size()<b.size();});
        const auto goal=canonical(inverse(v[2]));
        if(v[2].size()>v[0].size()+v[1].size())return bool(positive_bridge(v[0],v[1],goal));
        if(small_products.size()>3000)small_products.clear();
        auto [it,added]=small_products.try_emplace(std::make_pair(v[0],v[1]));
        if(added)it->second=zero_bridge(v[0],v[1]);
        return it->second.count(goal);
    }
    string solve(Words words){
        for(auto& w:words)w=canonical(w);
        if(words.size()==3 && !three_possible(words))return {};
        if(words.size()<=3){Counters c; return Equation(c).solve(words);}
        auto sorted=words;std::sort(sorted.begin(),sorted.end());
        string key;for(auto& w:sorted){key+=w;key+=' ';}
        if(dead.count(key))return {};
        string result=branch(words);
        if(result.empty() && dead.size()<300000)dead.insert(std::move(key));
        return result;
    }
    string branch(const Words& words){
        std::array<int,128> total{};
        for(auto& w:words)for(char c:w)++total[c];
        std::vector<size_t> order(words.size());
        std::iota(order.begin(),order.end(),0);
        std::stable_sort(order.begin(),order.end(),[&](size_t a,size_t b){return words[a].size()>words[b].size();});
        size_t root=order.back(), pos=0;
        int best=999999;bool forced=false;
        for(auto i:order){
            const string& w=words[i];
            std::array<int,128> capacity=total,need{};
            for(char c:w)--capacity[c];
            // For a given homology, a singleton on the short side must
            // actually be the inverse cyclic class of the intervening segment.
            Words external;
            for(size_t j=0;j<words.size();++j)if(j!=i)external.push_back(words[j]);
            const auto& sums=subsets(external);
            const auto possible=[&](int x,int y,const string& s){
                auto it=sums.find({-x,-y});
                if(it==sums.end())return false;
                return it->second.count("*") || it->second.count(cyclic_reduce(s));
            };
            const string ww=w+w;
            auto [wx,wy]=vector(w);
            for(size_t p=0;p<w.size();++p){
                char mate=invert(w[p]);bool self=false;
                int x=0,y=0;
                for(size_t q=p+1;q<p+w.size();++q){
                    char c=ww[q];
                    if(c==mate && possible(x,y,ww.substr(p+1,q-p-1))
                        && possible(wx-x,wy-y,ww.substr(q+1,p+w.size()-q-1))){self=true;break;}
                    x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');
                }
                if(self)continue;
                if(++need[mate]>capacity[mate])return {};
                if(capacity[mate]<best){best=capacity[mate];root=i;pos=p;forced=true;}
            }
            if(forced)break;
        }
        std::set<string> donors;
        for(size_t j=0;j<words.size();++j)if(j!=root && donors.insert(words[j]).second){
            Words rest;
            for(size_t k=0;k<words.size();++k)if(k!=root && k!=j)rest.push_back(words[k]);
            std::set<string> tried;
            for(size_t p=(forced?pos:0);p<(forced?pos+1:words[root].size());++p){
                auto a=rotate(words[root],(p+1)%words[root].size());
                for(size_t q=0;q<words[j].size();++q)if(a.back()==invert(words[j][q])){
                    auto b=rotate(words[j],q),merged=canonical(product(a,b));
                    if(!tried.insert(merged).second)continue;
                    ++joins;
                    if(!merged.empty())rest.push_back(merged);
                    auto child=solve(rest);
                    if(!child.empty())return "{\"kind\":\"contract\",\"i\":"+std::to_string(root)+",\"j\":"+std::to_string(j)+",\"merge\":"+triple({a,b,{}})+",\"coefficient\":\""+merged+"\",\"child\":"+child+"}";
                    if(!merged.empty())rest.pop_back();
                }
            }
        }
        return {};
    }
};
}
#ifndef ROUND22_CONTRACT_LIBRARY
int main(){string line;while(std::getline(std::cin,line)){
    std::istringstream in(line);Words w;string s;while(in>>s)w.push_back(s);
    Contract solver;auto hit=solver.solve(w);
    std::cout<<!hit.empty()<<' '<<solver.joins<<" 0";
    if(!hit.empty())std::cout<<' '<<hit;
    std::cout<<std::endl;
}}
#endif
