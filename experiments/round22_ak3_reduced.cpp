// Decide in reduced diagrams after separately trying every aligned inverse pair.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#include <numeric>
#include <optional>
using Strip=std::vector<short>;
using Holes=std::vector<Strip>;
struct Reduced {
    Word alphabet=" ";uint64_t joins=0,splits=0;
    std::unordered_set<Word> dead;
    char ch(short t)const{return t>0?alphabet[t]:inv(alphabet[-t]);}
    std::vector<std::vector<unsigned char>> allowed;
    bool mate(short a,short b)const{
        return allowed.empty()?(a!=-b && ch(a)==inv(ch(b))):allowed[int(alphabet.size())+a][int(alphabet.size())+b];
    }
    Word raw(const Strip& s)const{Word w;for(auto t:s)w+=ch(t);return w;}
    static Word canon(const Word& w){Word a=w;for(size_t j=1;j<w.size();++j)a=std::min(a,rot(w,j));return a;}
    Holes mark(const List& words){
        std::map<Word,int> offset;Holes out;
        for(auto& w:words){
            Word f=canon(w),b=canon(flip(w)),base=std::min(f,b);bool back=f!=base;
            if(!offset.count(base)){offset[base]=alphabet.size();alphabet+=base;}
            int start=offset[base],n=w.size();int shift=(base+base).find(back?flip(w):w);
            Strip s;
            for(int i=0;i<n;++i)s.push_back(back?-(start+(shift+n-1-i)%n):start+(shift+i)%n);
            out.push_back(s);
        }
        return out;
    }
    bool simplify(Strip& s)const{
        Strip out;for(auto t:s){
            if(!out.empty() && ch(t)==inv(ch(out.back()))){
                if(!mate(t,out.back()))return false;
                out.pop_back();
            }else out.push_back(t);
        }
        size_t a=0,b=out.size();
        while(a+1<b && ch(out[a])==inv(ch(out[b-1]))){if(!mate(out[a],out[b-1]))return false;++a;--b;}
        s=Strip(out.begin()+a,out.begin()+b);return true;
    }
    bool solve(Holes h){
        h.erase(std::remove_if(h.begin(),h.end(),[](auto& s){return s.empty();}),h.end());
        std::sort(h.begin(),h.end(),[](auto& a,auto& b){return a.size()!=b.size()?a.size()<b.size():a<b;});
        int count=h.size();
        if(count<2)return !count;
        if(count==2)return conjugate(raw(h[0]),flip(raw(h[1])));
        if(count==3)return pants(raw(h[0]),raw(h[1]),raw(h[2]));
        Word key;for(auto& s:h){key.append(reinterpret_cast<const char*>(s.data()),s.size()*sizeof(short));key.append(sizeof(short),'\0');}
        if(dead.count(key))return false;
        bool hit=branch(h);if(!hit && dead.size()<200000)dead.insert(std::move(key));
        return hit;
    }
    bool branch(Holes& h){
        if(!allowed.empty()){
            std::map<short,int> total;
            for(auto& s:h)for(auto t:s)++total[t];
            short pivot=0;int best=100000;
            for(auto [a,count]:total){
                int n=0;for(auto [b,m]:total)if(mate(a,b))n+=m;
                if(n<count)return false;
                if(n<best){best=n;pivot=a;}
            }
            if(best<=3)for(size_t i=h.size();i-->0;)if(std::find(h[i].begin(),h[i].end(),pivot)!=h[i].end()){
                std::swap(h[i],h.back());break;
            }
        }
        Strip root=h.back();h.pop_back();int n=root.size(),k=h.size();
        std::vector<Vec> ab;std::array<int,128> external{};
        std::map<short,int> ids;
        for(auto& s:h){ab.push_back(abel(raw(s)));for(short t:s){++external[inv(ch(t))];++ids[t];}}
        std::vector<Vec> vec(1u<<k);
        std::map<Vec,std::vector<unsigned>> subsets;
        for(unsigned m=0;m<vec.size();++m){
            if(m){int j=__builtin_ctz(m);auto [x,y]=vec[m&(m-1)];vec[m]={x+ab[j].first,y+ab[j].second};}
            bool ok=true;for(int j=1;j<k;++j)if(h[j]==h[j-1] && ((m>>(j-1))&3)==2){ok=false;break;}
            if(ok)subsets[vec[m]].push_back(m);
        }
        Word w=raw(root),ww=w+w;
        std::vector<Word> comps;for(auto& s:h)comps.push_back(raw(s));
        auto one=[&](unsigned m,int start,int len){
            return (m&(m-1)) || conjugate(cycle(ww.substr(start,len)),flip(comps[__builtin_ctz(m)]));
        };
        struct Return{int p,d;unsigned m;};
        std::array<std::vector<std::vector<Return>>,128> groups;
        std::array<int,128> forced{};std::map<short,int> forced_id;
        int pos=0,best=1000000;std::vector<Return> choices;
        for(int i=0;i<n;++i){
            std::vector<Return> cuts;Vec v{};
            for(int d=1;d<n;++d){
                short t=root[(i+d)%n];char c=ch(t);
                if(mate(root[i],t)){
                    auto it=subsets.find(v);
                    if(it!=subsets.end())for(unsigned m:it->second){
                        unsigned other=(vec.size()-1)^m;
                        if(m && other && one(m,i+1,d-1) && one(other,(i+d+1)%n,n-d-1))cuts.push_back({i,d,m});
                    }
                }
                v.first-=(c=='x')-(c=='X');v.second-=(c=='y')-(c=='Y');
            }
            char c=w[i];int cross=0;
            if(allowed.empty())cross=external[c]-ids[-root[i]];
            else for(auto [t,m]:ids)if(mate(root[i],t))cross+=m;
            if(cuts.empty() && (++forced[c]>external[c] || ++forced_id[root[i]]>cross))return false;
            int price=cross+cuts.size();if(price<best){best=price;choices=cuts;pos=i;}
            groups[c].push_back(std::move(cuts));
        }
        bool split_only=false;
        for(char c:Word("xXyY")){
            auto& groups_c=groups[c];size_t need=1+external[c];
            if(groups_c.size()<need)continue;
            std::sort(groups_c.begin(),groups_c.end(),[](auto& a,auto& b){return a.size()<b.size();});
            int size=0;for(size_t j=0;j<need;++j)size+=groups_c[j].size();
            if(size<=3*best){split_only=true;best=(size+2)/3;choices.clear();for(size_t j=0;j<need;++j)choices.insert(choices.end(),groups_c[j].begin(),groups_c[j].end());}
        }
        for(auto [p,d,m]:choices){
            Strip a,b;for(int j=1;j<n;++j)if(j!=d)(j<d?a:b).push_back(root[(p+j)%n]);
            if(!simplify(a)||!simplify(b))continue;
            Holes l{a},r{b};
            for(int j=0;j<k;++j)((m>>j)&1?l:r).push_back(h[j]);
            ++splits;if(l.size()>r.size())l.swap(r);if(solve(l)&&solve(r))return true;
        }
        if(split_only)return false;
        for(int j=0;j<k;++j){
            if(j && h[j]==h[j-1])continue;
            for(int q=0;q<int(h[j].size());++q)if(mate(root[pos],h[j][q])){
                Strip s;for(int i=1;i<n;++i)s.push_back(root[(pos+i)%n]);
                for(size_t i=1;i<h[j].size();++i)s.push_back(h[j][(q+i)%h[j].size()]);
                ++joins;if(!simplify(s))continue;Holes child=h;child[j]=std::move(s);
                if(solve(child))return true;
            }
        }
        return false;
    }
};
struct Dipoles{
    std::map<List,bool> cache;uint64_t joins=0,splits=0;
    bool solve(List w){
        for(auto& s:w)s=Reduced::canon(s);
        std::sort(w.begin(),w.end());
        if(auto it=cache.find(w);it!=cache.end())return it->second;
        for(size_t i=0;i<w.size();++i){
            if(i && w[i]==w[i-1])continue;
            auto v=Reduced::canon(flip(w[i]));
            if(v<=w[i])continue;
            auto it=std::find(w.begin()+i+1,w.end(),v);
            if(it==w.end())continue;
            auto next=w;next.erase(next.begin()+(it-w.begin()));next.erase(next.begin()+i);++joins;
            if(solve(next))return cache[w]=true;
        }
        Reduced r;auto h=r.mark(w);bool yes=r.solve(h);joins+=r.joins;splits+=r.splits;
        return cache[w]=yes;
    }
};
#ifndef ROUND22_REDUCED_LIBRARY
int main(){
    Word line;while(std::getline(std::cin,line)){std::istringstream in(line);List w;Word s;while(in>>s)w.push_back(cycle(s));
        Dipoles d;bool yes=d.solve(w);std::cout<<yes<<' '<<d.joins<<' '<<d.splits<<std::endl;
    }
}
#endif
