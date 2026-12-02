// Stream the large reverse frontier past all donor charts of selected forward sources.
#define ROUND23_TWO_LIBRARY
#include "round23_ak3_search_two.cpp"
#define ROUND23_RUNS_LIBRARY
// Avoid same-named local helpers from the independent implementations.
#define flip mark_flip
#include "round23_ak3_search_runs.cpp"
#undef flip
int main(int argc,char**argv){
    if(argc!=3)return 2;
    ifstream f(argv[1]),r(argv[2]);Words p;
    using Partner=unordered_map<string,string>;
    unordered_map<string,Partner> wants,ends;
    size_t forward=0,reverse=0;
    while(f>>p[0]>>p[1]){
        ++forward;auto v=frame(p);auto g=normalize_mark(p);
        for(int i:{0,1})assert(round01::canonical_reduced(v[i])==round01::canonical_reduced(g[i]));
        for(int i:{0,1})for(auto s:{"y","Y"}){
            auto changed=i==0?image(v,string("x")+s,"y"):image(v,"x",string("y")+(s[0]=='y'?"x":"X"));
            for(char x:string("xXyY"))for(char y:string("xXyY")){
                if(tolower(x)==tolower(y))continue;
                auto m=image(changed,string(1,x),string(1,y));
                for(auto& a:m)a=round01::canonical_reduced(a);
                wants[m[1-i]].try_emplace(m[i],code(p));
            }
        }
    }
    while(r>>p[0]>>p[1]){
        ++reverse;auto g=normalize_mark(p);auto v=frame(p);
        for(int i:{0,1}){
            g[i]=round01::canonical_reduced(g[i]);v[i]=round01::canonical_reduced(v[i]);assert(g[i]==v[i]);
        }
        for(int i:{0,1})if(wants.count(v[i]))ends[v[i]].try_emplace(v[1-i],code(p));
    }
    size_t comparisons=0,cases=0,matched=0;
    for(auto& [d,targets]:ends){
        for(auto& [u,src]:wants.at(d)){
            ++cases;comparisons+=targets.size();Probe from_u(u),from_d(d);
            auto rims=touching(u,d,false);assert(rims==touching(u,d,true));
            for(auto& [t,dest]:targets){
                bool ok=rims.count(t);
                if(t.size()>u.size()+d.size()){
                    string tt=t+t;
                    bool a=from_u.possible(tt)&&pants({u,d,t});
                    bool b=from_d.possible(tt)&&contact({u,d,t});
                    assert(a==b);ok=a;
                }
                if(ok&&matched++<20)cerr<<"candidate "<<src<<" => "<<dest<<'\n';
            }
        }
    }
    if(!r.eof()||!f.eof()||!forward||!reverse)return 2;
    cout<<"{\"forward\":"<<forward<<",\"reverse\":"<<reverse<<",\"shared_donors\":"<<ends.size()
        <<",\"receiver_donor_cases\":"<<cases<<",\"triples\":"<<comparisons<<",\"hits\":"<<matched<<"}\n";
}
