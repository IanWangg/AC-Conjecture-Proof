// Distinguished-boundary split/join decision. Input lines: cyclic boundary words.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <unordered_set>
#include <vector>
using Word=std::string;
using List=std::vector<Word>;
using Vec=std::pair<int,int>;
char inv(char c){return c^32;}
Word flip(Word s){std::reverse(s.begin(),s.end());for(char& c:s)c=inv(c);return s;}
Word cycle(const Word& s){
    Word t;
    for(char c:s){if(!t.empty() && t.back()==inv(c))t.pop_back();else t+=c;}
    size_t i=0,j=t.size();while(i+1<j && t[i]==inv(t[j-1])){++i;--j;}
    return t.substr(i,j-i);
}
Vec abel(const Word& w){Vec v{};for(char c:w){v.first+=(c=='x')-(c=='X');v.second+=(c=='y')-(c=='Y');}return v;}
Word rot(const Word& s,size_t i){return s.substr(i)+s.substr(0,i);}
bool conjugate(const Word& a,const Word& b){return a.size()==b.size() && (a+a).find(b)!=Word::npos;}
// Three polygons form a theta graph or two loops joined by a path.
bool pants(const Word& a,const Word& b,const Word& target){
    Word t=flip(target), aa=a+a, bb=b+b, tt=t+t;
    size_t n=a.size(),m=b.size(),h=t.size();
    if(h>n+m){
        size_t gap=(h-n-m)/2;
        for(size_t k=0;k<h;++k){
            if(aa.find(tt.substr(k,n))>=n || bb.find(tt.substr(k+n+gap,m))>=m)continue;
            if(flip(tt.substr(k+n,gap))==tt.substr(k+n+gap+m,gap))return true;
        }
        return false;
    }
    // Rotate until the common inverse segment ends a and begins b.
    size_t overlap=(n+m-h)/2;
    for(size_t i=0;i<n;++i)for(size_t j=0;j<m;++j){
        size_t k=0;while(k<overlap && aa[i+n-1-k]==inv(bb[j+k]))++k;
        if(k==overlap && tt.find(aa.substr(i,n-k)+bb.substr(j+k,m-k))<h)return true;
    }
    return false;
}
struct Solver{
    uint64_t joins=0,splits=0;
    bool trace=false;Word proof;
    Word event(char tag,const List& ws,const std::vector<int>& data={},const List& children={}){
        Word out="[\""+Word(1,tag)+"\",[";
        for(size_t i=0;i<ws.size();++i){if(i)out+=",";out+="\""+ws[i]+"\"";}
        out+="],[";for(size_t i=0;i<data.size();++i){if(i)out+=",";out+=std::to_string(data[i]);}
        out+="]";for(auto& c:children)out+=","+c;return out+"]";
    }
    std::unordered_set<Word> rejected;
    bool solve(List w){
        w.erase(std::remove(w.begin(),w.end(),""),w.end());
        std::sort(w.begin(),w.end(),[](auto& a,auto& b){return a.size()!=b.size()?a.size()<b.size():a<b;});
        if(w.size()<=3){
            bool yes=w.empty() || (w.size()==2 && conjugate(w[0],flip(w[1]))) || (w.size()==3 && pants(w[0],w[1],w[2]));
            if(yes && trace)proof=event('L',w);return yes;
        }
        Word key;for(auto& a:w){key+=a;key+=' ';}
        if(rejected.count(key))return false;
        bool yes=branch(w);
        if(!yes && rejected.size()<200000)rejected.insert(std::move(key));
        return yes;
    }
    bool branch(List w){
        Word r=w.back();w.pop_back();
        int k=w.size(),n=r.size();
        std::vector<Vec> v(1<<k);
        std::map<Vec,std::vector<unsigned>> subset;
        for(unsigned mask=0;mask<v.size();++mask){
            if(mask){unsigned i=__builtin_ctz(mask);auto [x,y]=abel(w[i]);auto [a,b]=v[mask&(mask-1)];v[mask]={x+a,y+b};}
            subset[v[mask]].push_back(mask);
        }
        std::array<int,128> external{},forced{};
        for(auto& a:w)for(char c:a)++external[inv(c)];
        struct Cut{int position,offset;unsigned mask;};
        std::array<std::vector<std::vector<Cut>>,128> by_letter;
        std::vector<unsigned> representative;
        for(unsigned m=0;m<v.size();++m){
            bool unique=true;
            for(int j=1;j<k;++j)if(w[j]==w[j-1] && ((m>>(j-1))&3)==2){unique=false;break;}
            if(unique)representative.push_back(m);
        }
        subset.clear();for(auto m:representative)subset[v[m]].push_back(m);
        const auto singleton_ok=[&](unsigned m,int from,int len){
            if(m&(m-1))return true;
            return conjugate(cycle((r+r).substr(from,len)),flip(w[__builtin_ctz(m)]));
        };
        int pos=0,best=1000000;
        std::vector<Cut> cuts;
        for(int i=0;i<n;++i){
            std::vector<Cut> options;
            Vec balance{};
            for(int d=1;d<n;++d){
                char c=r[(i+d)%n];
                if(c==inv(r[i])){
                    auto it=subset.find(balance);
                    if(it!=subset.end())for(auto m:it->second){
                        // A nonempty segment of this reduced cycle cannot bound an empty disk.
                        if(!m || m+1==v.size())continue;
                        unsigned complement=(v.size()-1)^m;
                        if(!singleton_ok(m,i+1,d-1) || !singleton_ok(complement,(i+d+1)%n,n-d-1))continue;
                        options.push_back({i,d,m});
                    }
                }
                balance.first-=(c=='x')-(c=='X');balance.second-=(c=='y')-(c=='Y');
            }
            if(options.empty() && ++forced[r[i]]>external[r[i]])return false;
            int cost=options.size()+external[r[i]];
            if(cost<best){best=cost;pos=i;cuts=options;}
            by_letter[r[i]].push_back(std::move(options));
        }
        bool only_splits=false;
        for(char c:Word("xXyY")){
            auto& groups=by_letter[c];size_t needed=external[c]+1;
            if(groups.size()<needed)continue;
            std::sort(groups.begin(),groups.end(),[](auto& a,auto& b){return a.size()<b.size();});
            size_t count=0;for(size_t j=0;j<needed;++j)count+=groups[j].size();
            // A split costs fewer holes than a join, so prefer it even
            // when there are several more feasible separating arcs.
            if(count<=size_t(best)*3){
                only_splits=true;best=(count+2)/3;cuts.clear();
                for(size_t j=0;j<needed;++j)cuts.insert(cuts.end(),groups[j].begin(),groups[j].end());
            }
        }
        for(auto cut:cuts){
            Word outer=rot(r,cut.position);
            List lhs{cycle(outer.substr(1,cut.offset-1))},rhs{cycle(outer.substr(cut.offset+1))};
            for(int i=0;i<k;++i)((cut.mask>>i)&1?lhs:rhs).push_back(w[i]);
            ++splits;
            bool swap=lhs.size()>rhs.size();if(swap)lhs.swap(rhs);
            if(!solve(lhs))continue;auto one=trace?proof:Word{};
            if(solve(rhs)){
                if(trace){List ws=w;ws.push_back(r);List child{one,proof};if(swap)std::swap(child[0],child[1]);
                    proof=event('S',ws,{cut.position,cut.offset,int(cut.mask)},child);}
                return true;
            }
        }
        if(only_splits)return false;
        r=rot(r,pos);
        for(int i=0;i<k;++i){
            if(i && w[i]==w[i-1])continue;
            for(size_t j=0;j<w[i].size();++j)if(w[i][j]==inv(r[0])){
                List child=w;
                child[i]=cycle(r.substr(1)+rot(w[i],j).substr(1));
                ++joins;if(solve(child)){
                    if(trace){List ws=w;ws.push_back(r);proof=event('J',ws,{i,int(j)},{proof});}
                    return true;
                }
            }
        }
        return false;
    }
};
#ifndef ROUND22_SPLIT_LIBRARY
int main(){
    Word line;
    while(std::getline(std::cin,line)){
        std::istringstream in(line);List w;Word s;while(in>>s)w.push_back(cycle(s));
        Solver solver;solver.trace=std::getenv("AK_SPLIT_PROOF")!=nullptr;bool hit=solver.solve(w);
        std::cout << hit << ' ' << solver.joins << ' ' << solver.splits;
        if(solver.trace && hit)std::cout<<' '<<solver.proof;
        std::cout<<std::endl;
    }
}
#endif
