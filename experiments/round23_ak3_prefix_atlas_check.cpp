// Independently assign each distinct receiver marking to a donor site, then test that
// assignment by simultaneous lifting in the folded graph. Consume all its cuff occurrences.
#define ROUND23_PREFIX_ATLAS
#include "round23_ak3_first_atlas_check.cpp"
#undef main
bool accepts(Loops const& graph,array<vector<int>,4> const& pts,int f,string const& signs){
    map<int,array<int,2>> use,remaining;
    for(int sg=0;sg<2;++sg){
        for(int v:pts[2*f+sg])++use[v][sg];
        for(int v:pts[2*(1-f)+sg])++remaining[v][sg];
    }
    vector<int> src,targets;
    for(auto [v,_]:use)src.push_back(v);
    for(auto [v,_]:remaining)targets.push_back(v);
    map<vector<int>,bool> seen;
    auto reachable=[&](vector<int> const& dst){
        if(auto i=seen.find(dst);i!=seen.end())return i->second;
        set<vector<int>> visited{dst};vector<vector<int>> q{dst};
        for(size_t j=0;j<q.size();++j){
            if(q[j]==src)return seen[dst]=true;
            for(char c:string("xyXY")){
                vector<int> z;for(int v:q[j]){
                    auto it=graph.move.find({v,c});if(it==graph.move.end())break;z.push_back(it->second.first);
                }if(z.size()==src.size()&&visited.insert(z).second)q.push_back(z);
            }
        }return seen[dst]=false;
    };
    auto stage=[&](auto&& self,int j)->bool{
        if(j==int(signs.size()))return true;
        vector<int> dst;int neg=signs[j]=='-';
        auto assign=[&](auto&&assign,int k)->bool{
            if(k==int(src.size()))return reachable(dst)&&self(self,j+1);
            auto needs=use.at(src[k]);
            for(int v:targets){
                auto& cap=remaining.at(v);
                if(find(dst.begin(),dst.end(),v)!=dst.end()||needs[0]>cap[neg]||needs[1]>cap[1-neg])continue;
                dst.push_back(v);cap[neg]-=needs[0];cap[1-neg]-=needs[1];
                bool yes=assign(assign,k+1);cap[neg]+=needs[0];cap[1-neg]+=needs[1];dst.pop_back();
                if(yes)return true;
            }return false;
        };return assign(assign,0);
    };return stage(stage,0);
}
int main(){
    string a,b,ss;int f,k;
    while(cin>>a>>b>>f>>ss>>k){
        vector<string> terms(k);for(auto& t:terms)cin>>t;
        Loops graph(terms,false);array<vector<int>,4> pts;
        for(auto t:terms)for(int i:{0,1})for(int s:{0,1}){
            int v=marking(graph,s?backwards(t):t,i?b:a);
            if(v>=0)pts[2*i+s].push_back(v);
        }cout<<accepts(graph,pts,f,ss)<<'\n';
    }
}
