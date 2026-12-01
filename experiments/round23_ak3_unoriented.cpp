// Eliminate bands of a signed pairing, allowing twisted self bands and either cuff orientation.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#include <tuple>
struct Unoriented{
    std::map<std::pair<List,int>,bool> seen;
    bool solve(List ws,int k){
        if(k<0)return false;
        int parity=0;
        for(auto& w:ws){
            w=cycle(w);Word v=flip(w),best=w;for(size_t p=0;p<w.size();++p){best=std::min(best,rot(w,p));best=std::min(best,rot(v,p));}w=best;
            for(char c:w)parity^=tolower(c)=='x'?1:2;
        }
        if(parity)return false;
        ws.erase(std::remove(ws.begin(),ws.end(),""),ws.end());
        if(ws.empty())return true;
        std::sort(ws.begin(),ws.end(),[](auto&a,auto&b){return a.size()!=b.size()?a.size()<b.size():a<b;});
        auto key=std::make_pair(ws,k);auto it=seen.find(key);if(it!=seen.end())return it->second;
        bool ok=test(ws,k);if(seen.size()<180000)seen.emplace(key,ok);return ok;
    }
    bool test(List ws,int genus){
        Word w=ws.front();ws.erase(ws.begin());char c=w[0];
        std::set<List> joins;
        for(size_t i=0;i<ws.size();++i)for(auto v:{ws[i],flip(ws[i])})for(size_t t=0;t<v.size();++t)if(v[t]==inv(c)){
            auto child=ws;child[i]=cycle(rot(v,t).substr(1)+w.substr(1));joins.insert(child);}
        for(auto& child:joins)if(solve(child,genus))return true;
        for(size_t t=1;t<w.size();++t){
            Word a=w.substr(1,t-1),b=w.substr(t+1);
            if(w[t]==c && genus>0){List child=ws;child.push_back(flip(a)+b);if(solve(child,genus-1))return true;}
            if(w[t]!=inv(c))continue;
            if(genus>=2){List child=ws;child.push_back(a);child.push_back(b);if(solve(child,genus-2))return true;}
            for(size_t mask=0;mask<(1ull<<ws.size());++mask){
                List left{a},right{b};for(size_t h=0;h<ws.size();++h)(mask>>h&1?left:right).push_back(ws[h]);
                for(int g=0;g<=genus;++g)if(solve(left,g)&&solve(right,genus-g))return true;
            }
        }return false;
    }
};
int main(int argc,char**argv){
 if(argc!=2)return 2;std::string line;while(std::getline(std::cin,line)){std::istringstream in(line);List ws;Word w;while(in>>w)ws.push_back(w);
 if(ws.size()>20)return 2;Unoriented u;std::cout<<u.solve(ws,std::stoi(argv[1]))<<' '<<u.seen.size()<<std::endl;}
}
