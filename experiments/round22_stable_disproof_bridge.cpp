// Two central edges. Filter by exact unchanged pairs, then by unchanged triples.
// Uses shared interned row IDs across the two sides.
#define AC_ROUND08_MAGNUS_NATIVE_LIBRARY
#include "round07_magnus_native.cpp"
#ifndef AC_CUT_DEGREE
#define AC_CUT_DEGREE 8
#endif
using namespace free_distance;
using S=State<4>;using T=State<3>;using P=State<2>;
template<size_t N>using Set=std::unordered_set<State<N>,StateHash<N>>;
class Bridge{
    magnus_native::Elements<AC_CUT_DEGREE> g;
    Id one=g.intern("");
    size_t cap;
    static T triple(S s,int i){T t;int k=0;for(int j=0;j<4;j++)if(j!=i)t[k++]=s[j];return t;}
    template<class Filter,class F>void edges(S s,int n,int m,Filter filter,F emit){
        for(int i=(m>n?0:4-n);i<4;i++){
            if(m>n&&i>0)break;
            if(!filter(i))continue;
            auto add=[&](Id v){
                if((m<n)!=(v==one)||s[i]==v)return;
                S t=s;t[i]=v;std::sort(t.begin(),t.end());emit(t);
            };
            if(m>n){for(int j=4-n;j<4;j++){add(s[j]);add(g.inverse(s[j]));}}
            else if(m<n){
                for(int j=4-n;j<4;j++)if(i!=j&&(s[j]==s[i]||s[j]==g.inverse(s[i]))){add(one);break;}
            }else{
                add(g.inverse(s[i]));
                for(int k=0;k<4;k++)add(g.conjugate(s[i],k));
                for(int j=4-n;j<4;j++)if(i!=j){add(g.product(s[i],s[j]));add(g.product(s[i],g.inverse(s[j])));}
            }
        }
    }
    Set<4> half(S s,std::string h){
        std::sort(s.begin(),s.end());Set<4> layer{s};
        for(size_t i=1;i<h.size();i++){
            Set<4> next;
            for(auto u:layer)edges(u,h[i-1]-'0',h[i]-'0',[](int){return true;},[&](S v){
                next.insert(v);
                if(next.size()>cap)throw std::length_error("layer cap");
            });
            layer.swap(next);
        }
        return layer;
    }
public:
    Bridge(size_t limit):cap(limit){}
    void run(std::string h,int split,bool control,int gap){
        S basis{one,one,g.intern("x"),g.intern("y")};
        S ak{one,one,g.intern("xxxYYYY"),g.intern("xyxYXY")};
        auto left=half(control?basis:ak,h.substr(0,split+1));
        auto suffix=h.substr(split+gap);std::reverse(suffix.begin(),suffix.end());
        auto right=half(basis,suffix);
        auto l=left.size(),r=right.size();
        int from=h[split]-'0',mid=h[split+1]-'0',last=h[split+gap-1]-'0',to=h[split+gap]-'0';
        bool reverse=left.size()<right.size();
        if(reverse){left.swap(right);std::swap(from,to);std::swap(mid,last);}
        // The larger layer is scanned. Only the smaller layer needs an index.
        Set<3> triples;Set<2> pairs;std::unordered_set<Id> singles;
        for(auto s:right)for(int i=0;i<4;i++)if((to<last&&i==0)||(to>=last&&i>=4-to)){
            T t=triple(s,i);triples.insert(t);if(gap==3)for(auto v:t)singles.insert(v);
            for(int j=0;j<3;j++)pairs.insert({t[(j==0)?1:0],t[(j==2)?1:2]});
        }
        Set<4> hits;size_t first=0,second=0;
        auto has_pair=[&](T t){return pairs.count({t[0],t[1]})||pairs.count({t[0],t[2]})||pairs.count({t[1],t[2]});};
        auto close=[&](S v,S anchor){
            edges(v,last,to,[&](int j){return triples.count(triple(v,j));},[&](S w){
                second++;if(right.count(w))hits.insert(reverse?v:anchor);
            });
        };
        for(auto s:left)edges(s,from,mid,[&](int i){
            T t=triple(s,i);
            if(gap==3)return bool(singles.count(t[0])||singles.count(t[1])||singles.count(t[2]));
            return has_pair(t);
        },[&](S u){
            first++;
            if(gap==2)close(u,u);
            else edges(u,mid,last,[&](int i){return has_pair(triple(u,i));},[&](S v){close(v,u);});
        });
        std::cout<<"{\"word\":\""<<h<<"\",\"degree\":"<<AC_CUT_DEGREE<<",\"control\":"<<control<<",\"split\":"<<split
                 <<",\"gap\":"<<gap<<",\"layers\":["<<l<<","<<r<<"],\"first_edges\":"<<first<<",\"second_edges\":"<<second
                 <<",\"hits\":"<<hits.size()<<"}\n";
    }
};
int main(int argc,char** argv){
    if(argc!=5&&argc!=6)return 1;
    try{Bridge(std::stoull(argv[4])).run(argv[1],std::stoi(argv[2]),std::stoi(argv[3]),argc==6?std::stoi(argv[5]):2);}
    catch(const std::length_error&){return 75;}
}
