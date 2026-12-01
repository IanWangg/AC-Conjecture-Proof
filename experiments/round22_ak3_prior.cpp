// Enumerate the exact one-product graph on the supplied low-energy catalogue.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
using Mark=std::pair<string,string>;
string un(const string& w){return std::min(canonical(w),canonical(inverse(w)));}
int main(){
    std::vector<Mark> rows;string a,b;while(std::cin>>a>>b)rows.emplace_back(a,b);
    std::multimap<Mark,std::pair<int,int>> wanted;
    for(size_t j=0;j<rows.size();++j)for(char x:string("xXyY"))for(char y:string("xXyY")){
        if(x==y || x==invert(y))continue;
        auto mark=[&](string s){for(auto& c:s)c=c=='x'?x:c=='X'?invert(x):c=='y'?y:invert(y);return un(s);};
        for(int d:{0,1})wanted.emplace(Mark{mark(d?rows[j].second:rows[j].first),mark(d?rows[j].first:rows[j].second)},std::pair{int(j+1),d});
    }
    std::set<std::array<int,4>> edges;
    for(size_t j=0;j<rows.size();++j)for(int d:{0,1}){
        auto fixed=d?rows[j].second:rows[j].first,old=d?rows[j].first:rows[j].second;
        for(auto donor:{fixed,inverse(fixed)})for(auto& [w,split]:zero_bridge(old,donor)){
            auto interval=wanted.equal_range({un(fixed),un(w)});
            for(auto it=interval.first;it!=interval.second;++it)if(it->second.first!=int(j+1))
                edges.insert({int(j+1),d,it->second.first,it->second.second});
        }
    }
    for(auto e:edges)std::cout<<e[0]<<' '<<e[1]<<' '<<e[2]<<' '<<e[3]<<'\n';
}
