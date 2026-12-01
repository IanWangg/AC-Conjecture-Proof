// Enumerate an entire open outer prefix before imposing the one death equality.
#define AC_ROUND06_INSTRUCTION_DISTANCE_LIBRARY
#include "round06_free_instruction_distance.cpp"
#include <map>
using namespace free_distance;
using S=State<4>;using T=State<3>;
template<size_t N>using Set=std::unordered_set<State<N>,StateHash<N>>;
int main(int argc,char** argv){
    if(argc!=2)return 1;
    int collar=std::stoi(argv[1]);
    WordTable g;
    Id one=g.intern(""),a=g.intern("a"),b=g.intern("b");
    Set<3> triples;
    // Both old donor choices; allowing only the first is also sufficient by relabelling.
    for(Id donor:{a,b})for(Id copy:{donor,g.inverse(donor)}){
        T t{a,b,copy};std::sort(t.begin(),t.end());triples.insert(t);
    }
    for(int k=0;k<collar;k++){
        Set<3> next;
        for(auto t:triples)visit_neighbors(g,t,false,[&](T v){
            if(std::find(v.begin(),v.end(),one)==v.end()){std::sort(v.begin(),v.end());next.insert(v);}return false;
        });
        triples.swap(next);
    }
    Set<4> layer;for(auto t:triples)for(auto d:t)for(auto v:{d,g.inverse(d)}){
        S s{t[0],t[1],t[2],v};std::sort(s.begin(),s.end());layer.insert(s);
    }
    for(int k=0;k<3;k++){
        Set<4> next;for(auto s:layer)visit_neighbors(g,s,false,[&](S v){
            if(std::find(v.begin(),v.end(),one)==v.end()){std::sort(v.begin(),v.end());next.insert(v);}return false;
        });
        layer.swap(next);
    }
    std::map<Id,Set<3>> cases;
    std::unordered_map<Id,Id> rels;
    for(auto s:layer)for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)for(Id v:{s[j],g.inverse(s[j])}){
        Id id=g.product(s[i],v);
        if(!rels.count(id)){
            auto w=g.at(id);int x=0,y=0;
            for(char c:w){x+=(c=='a')-(c=='A');y+=(c=='b')-(c=='B');}
            if(x%16||y%16)rels[id]=missing;
            else{
                while(w.size()>1&&w.front()==inverse_letter(w.back()))w=w.substr(1,w.size()-2);
                auto best=w;for(auto q:{w,g.at(g.inverse(g.intern(w)))})for(size_t r=0;r<q.size();r++)best=std::min(best,q.substr(r)+q.substr(0,r));
                rels[id]=g.intern(best);
            }
        }
        if(rels[id]==missing)continue;
        T t;int k=0;for(int j=0;j<4;j++)if(j!=i)t[k++]=s[j];
        cases[rels[id]].insert(t);
    }
    for(auto& [r,ts]:cases)for(auto t:ts)std::cout<<(r==one?"-":g.at(r))<<" "<<g.at(t[0])<<" "<<g.at(t[1])<<" "<<g.at(t[2])<<"\n";
}
