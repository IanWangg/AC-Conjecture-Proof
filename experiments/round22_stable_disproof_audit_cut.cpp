// Independent homogeneous-polynomial arithmetic and signed-duplicate transition engine.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using Id=uint32_t;
#ifndef AC_CUT_DEGREE
#define AC_CUT_DEGREE 8
#endif
constexpr unsigned monomials=2u<<AC_CUT_DEGREE;
using P=std::array<uint64_t,(monomials+63)/64>;
using S=std::array<Id,4>;
struct Hash{
    template<class T>size_t operator()(const T& a)const{
        uint64_t h=1;
        for(auto x:a)h=(h^x)*0x9e3779b185ebca87ull+(h>>31);
        return h;
    }
};
#if __has_include(<boost/unordered/unordered_flat_set.hpp>)
#include <boost/unordered/unordered_flat_set.hpp>
template<class Key>using Table=boost::unordered_flat_set<Key,Hash>;
#else
template<class Key>using Table=std::unordered_set<Key,Hash>;
#endif
using Set=Table<S>;
class Ring{
    std::unordered_map<P,Id,Hash> ids;
    std::vector<P> values;
    std::vector<Id> inv;
    std::vector<std::array<Id,4>> conj;
    struct Memo{uint64_t key=UINT64_MAX;Id value=0;};
    std::vector<Memo> memo=std::vector<Memo>(1<<19);
    Id intern(P p){
        auto [it,fresh]=ids.emplace(p,values.size());
        if(fresh){values.push_back(p);inv.push_back(UINT32_MAX);conj.push_back({UINT32_MAX,UINT32_MAX,UINT32_MAX,UINT32_MAX});}
        return it->second;
    }
public:
    std::array<Id,4> letters;
    Ring(){
        P p{};p[0]=2;intern(p);
        p[0]=6;letters[0]=intern(p);p[0]=10;letters[2]=intern(p);
        letters[1]=inverse(letters[0]);letters[3]=inverse(letters[2]);
    }
    Id product(Id a,Id b){
        uint64_t key=(uint64_t(a)<<32)|b;
        auto& m=memo[((a*0x85ebca6bu)^(b*0xc2b2ae35u))%memo.size()];
        if(m.key==key)return m.value;
        const P &p=values[a],&q=values[b];
        P r=q;
        // Remove the constant prefix from p. For each remaining prefix i,
        // concatenate an entire homogeneous suffix of q by a single XOR.
        for(unsigned block=0;block<p.size();block++){
            uint64_t bits=p[block];
            if(!block)bits &= ~uint64_t(2);
            while(bits){
                unsigned i=block*64+__builtin_ctzll(bits);bits &= bits-1;
                for(unsigned width=1;i*width<monomials;width*=2){
                    unsigned dest=i*width;
                    if(width<64)r[dest/64]^=((q[width/64]>>(width%64))&((1ull<<width)-1))<<(dest%64);
                    else for(unsigned k=0;k<width/64;k++)r[dest/64+k]^=q[width/64+k];
                }
            }
        }
        Id id=intern(r);m={key,id};return id;
    }
    Id inverse(Id a){
        if(inv[a]!=UINT32_MAX)return inv[a];
        Id b=a;
        // All units have exponent dividing 16 by truncation. a^15 is the inverse.
        for(int i=0;i<3;i++)b=product(product(b,b),a);
        inv[a]=b;inv[b]=a;return b;
    }
    Id conjugate(Id a,int i){
        if(conj[a][i]==UINT32_MAX){auto b=product(product(letters[i],a),letters[i^1]);conj[a][i]=b;conj[b][i^1]=a;}
        return conj[a][i];
    }
    Id word(std::string w){Id a=0;for(char c:w)a=product(a,letters[std::string("xXyY").find(c)]);return a;}
};
using Triple=std::array<Id,3>;
using Pair=std::array<Id,2>;
static Triple omit(S s,int i){Triple t{};int k=0;for(int j=0;j<4;j++)if(j!=i)t[k++]=s[j];return t;}
template<class Accept,class Emit>
void edges(Ring& ring,S s,int n,int m,Accept accept,Emit emit){
    for(int i=0;i<4;i++){
        if(m>n?i!=0:i<4-n)continue;
        if(!accept(omit(s,i)))continue;
        auto put=[&](Id v){if(v==s[i] || (v==0)!=(m<n))return;auto u=s;u[i]=v;std::sort(u.begin(),u.end());emit(u);};
        if(m>n){for(int j=4-n;j<4;j++){put(s[j]);put(ring.inverse(s[j]));}}
        else if(m<n){for(int j=4-n;j<4;j++)if(i!=j && (s[j]==s[i]||s[j]==ring.inverse(s[i]))){put(0);break;}}
        else{
            put(ring.inverse(s[i]));
            for(int k=0;k<4;k++)put(ring.conjugate(s[i],k));
            for(int j=4-n;j<4;j++)if(i!=j){put(ring.product(s[i],s[j]));put(ring.product(s[i],ring.inverse(s[j])));}
        }
    }
}
template<class F>void unchanged(S s,int before,int after,F visit){
    for(int i=0;i<4;i++)if(after>before?i==0:i>=4-before)visit(omit(s,i));
}
struct Filter{
    std::vector<uint64_t> bits;
    explicit Filter(size_t rows){size_t n=1;while(n<rows)n*=2;bits.resize(n);}
    size_t hash(Triple t){
        uint64_t x=Hash{}(t);x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;x*=0x94d049bb133111ebULL;
        return (x^(x>>31))%(64*bits.size());
    }
    void add(Triple t){auto h=hash(t);bits[h/64]|=1ULL<<(h%64);}
    bool has(Triple t){auto h=hash(t);return (bits[h/64]>>(h%64))&1;}
};
#ifndef AC_R22_CUT_LIBRARY
int main(int argc,char** argv){
    if(argc<4)return 1;
    Ring ring;
    std::string h=argv[1];int cut=std::stoi(argv[2]);
    int gap=argc>=5?(argc==6?std::stoi(argv[5]):2):0;
    size_t cap=gap?std::stoull(argv[4]):SIZE_MAX;
    auto walk=[&](S start,std::string path){
        std::sort(start.begin(),start.end());Set cur{start};
        for(size_t t=1;t<path.size();t++){
            Set next;
            for(auto s:cur)edges(ring,s,path[t-1]-'0',path[t]-'0',[](Triple){return true;},[&](S v){
                next.insert(v);if(next.size()>cap)std::exit(75);
            });
            cur.swap(next);
        }
        return cur;
    };
    S basis{0,0,ring.word("x"),ring.word("y")},ak{0,0,ring.word("xxxYYYY"),ring.word("xyxYXY")};
    auto l=walk(std::stoi(argv[3])?basis:ak,h.substr(0,cut+1));
    auto suffix=h.substr(cut+gap);std::reverse(suffix.begin(),suffix.end());
    auto r=walk(basis,suffix);size_t hits=0,L=l.size(),R=r.size();
    if(!gap){for(auto s:l)hits+=r.count(s);}
    else if(gap==3){
        int n=h[cut]-'0',m=h[cut+1]-'0',p=h[cut+2]-'0',q=h[cut+3]-'0';
        bool switched=L>R;
        if(switched){l.swap(r);std::swap(n,q);std::swap(m,p);}
        Table<Pair> allowed;
        std::unordered_set<Id> singles;
        auto pairs=[](Triple t,auto emit){emit(Pair{t[0],t[1]});emit(Pair{t[0],t[2]});emit(Pair{t[1],t[2]});};
        for(auto s:r)unchanged(s,q,p,[&](Triple t){pairs(t,[&](Pair v){allowed.insert(v);});for(auto x:t)singles.insert(x);});
        Set middle;
        for(auto s:l)edges(ring,s,n,m,[&](Triple t){return singles.count(t[0])||singles.count(t[1])||singles.count(t[2]);},[&](S v){
            for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(allowed.count({v[i],v[j]})){middle.insert(v);return;}
        });
        l.clear();l.rehash(0);allowed.clear();allowed.rehash(0);
        Filter filter(middle.size());
        for(auto s:middle)unchanged(s,m,p,[&](Triple t){filter.add(t);pairs(t,[&](Pair v){allowed.insert(v);});});
        Set forward_hits;
        for(auto s:r)edges(ring,s,q,p,[&](Triple t){return allowed.count({t[0],t[1]})||allowed.count({t[0],t[2]})||allowed.count({t[1],t[2]});},[&](S v){
            edges(ring,v,p,m,[&](Triple t){return filter.has(t);},[&](S w){
                if(switched){if(middle.count(w))forward_hits.insert(v);}else hits+=middle.erase(w);
            });
        });
        if(switched)hits=forward_hits.size();
    }
    else{
        int n=h[cut]-'0',m=h[cut+1]-'0',p=h[cut+2]-'0';
        if(L>R){l.swap(r);std::swap(n,p);}
        Filter filter(r.size());
        Table<Pair> right_pairs;
        for(auto s:r)unchanged(s,p,m,[&](Triple t){
            filter.add(t);right_pairs.insert({t[0],t[1]});right_pairs.insert({t[0],t[2]});right_pairs.insert({t[1],t[2]});
        });
        Set middle;
        Table<Pair> pairs;
        for(auto s:l){
            unchanged(s,n,m,[&](Triple t){
                pairs.insert({t[0],t[1]});pairs.insert({t[0],t[2]});pairs.insert({t[1],t[2]});
            });
            edges(ring,s,n,m,[&](Triple t){
                return right_pairs.count({t[0],t[1]})||right_pairs.count({t[0],t[2]})||right_pairs.count({t[1],t[2]});
            },[&](S v){
                unchanged(v,m,p,[&](Triple t){if(filter.has(t))middle.insert(v);});
            });
        }
        for(auto s:r)edges(ring,s,p,m,[&](Triple t){
            return pairs.count({t[0],t[1]})||pairs.count({t[0],t[2]})||pairs.count({t[1],t[2]});
        },[&](S v){hits+=middle.erase(v);});
    }
    std::cout<<"{\"word\":\""<<h<<"\",\"split\":"<<cut<<",\"gap\":"<<gap<<",\"layers\":["<<L<<","<<R<<"],\"hits\":"<<hits<<"}\n";
}
#endif
