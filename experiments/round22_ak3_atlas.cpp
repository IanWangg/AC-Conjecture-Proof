// For an atlas node, enumerate every permitted sewing, retaining all positive children.
// Pass "joins" to check each subordinate decision with the independent join solver.
#define ROUND22_CONTRACT_LIBRARY
#include "round22_ak3_contract.cpp"
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
struct Atlas{
    Solver split;Contract native;bool other=false,all=false;uint64_t queries=0;
    std::map<Words,bool> memo;
    bool positive(const Words& ws){
        auto it=memo.find(ws);if(it!=memo.end())return it->second;
        ++queries;bool yes=other?!native.solve(ws).empty():split.solve(ws);
        if(memo.size()<1000000)memo.emplace(ws,yes);return yes;
    }
    using Choice=std::array<int,4>;
    std::pair<int,int> pivot(const Words& ws){
        std::pair<int,int> found{-1,-1};int best=1<<29;std::set<string> checked;
        for(size_t i=0;i<ws.size();++i)if(checked.insert(ws[i]).second){
            auto u=ws[i];std::set<std::pair<int,int>> ss{{0,0}};std::map<char,int> costs;std::set<string> others;
            for(size_t j=0;j<ws.size();++j)if(i!=j){auto [x,y]=vector(ws[j]);auto extra=ss;for(auto [a,b]:ss)extra.emplace(a+x,b+y);ss.swap(extra);
                if(others.insert(ws[j]).second)for(char c:ws[j])++costs[invert(c)];}
            int all=0;for(size_t p=0;p<u.size();++p){
                all+=costs[u[p]];bool ret=false;int x=0,y=0;
                for(size_t d=1;d<u.size();++d){char c=u[(p+d)%u.size()];if(c==invert(u[p]) && ss.count({-x,-y})){ret=true;break;}
                    x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');}
                if(!ret && costs[u[p]]<best){best=costs[u[p]];found={i,p};}
            }
            if(all<best){best=all;found={i,-1};}
        }return found;
    }
    void run(Words w,int i,int p){
        if(i<0)std::tie(i,p)=pivot(w);
        auto u=w.at(i);std::set<string> used;std::vector<Choice> okay;int trial=0;
        for(size_t j=0;j<w.size();++j)if(int(j)!=i && used.insert(w[j]).second){
            for(size_t pos=0;pos<u.size();++pos)if(p<0 || int(pos)==p){
                auto a=rotate(u,(pos+1)%u.size());
                for(size_t q=0;q<w[j].size();++q)if(u[pos]==invert(w[j][q])){
                    auto merged=canonical(product(a,rotate(w[j],q)));Words v;
                    for(size_t s=0;s<w.size();++s)if(s!=j && int(s)!=i)v.push_back(w[s]);
                    if(!merged.empty())v.push_back(merged);std::sort(v.begin(),v.end());++trial;
                    if(all || positive(v))okay.push_back({i,int(pos),int(j),int(q)});
                }
            }
        }
        std::cout<<i<<' '<<p<<' '<<trial<<' '<<okay.size();for(auto a:okay)for(auto x:a)std::cout<<' '<<x;std::cout<<std::endl;
    }
};
int main(int argc,char** argv){Atlas a;a.other=argc>1 && string(argv[1])=="joins";a.all=argc>1 && string(argv[1])=="all";string line;
    while(std::getline(std::cin,line)){std::istringstream in(line);int i,p;in>>i>>p;Words w;string s;while(in>>s)w.push_back(s);a.run(w,i,p);}}
