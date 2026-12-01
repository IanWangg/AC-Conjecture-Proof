// Cut an unknown connecting word in the middle. Until a coordinate reaches
// the cut, simultaneous reduced lifts stay in one of the two finite end graphs.
#include <algorithm>
#include <array>
#include <iostream>
#include <functional>
#include <map>
#include <set>
#include <vector>
#include <string>
#include <queue>
#include <unordered_set>
using namespace std;
using Graph=vector<array<int,4>>;using Map=vector<pair<int,int>>;
using Rule=vector<Map>;
int code(char c){return c=='x'?0:c=='X'?1:c=='y'?2:3;}
void edge(Graph& g,int i,int c,int j){if(g[i][c]>=0 || g[j][c^1]>=0)throw logic_error("nonimmersed contour");g[i][c]=j;g[j][c^1]=i;}
int extend(Graph&g,int root,const string& s){for(char c:s){int t=g.size();g.push_back({-1,-1,-1,-1});edge(g,root,code(c),t);root=t;}return root;}
struct Ends{
 Graph g;int n;set<int> frontier;map<Map,bool> cache;
 struct Component{bool hits=false;set<vector<int>> seen;};
 map<vector<int>,int> assigned;vector<Component> groups;
 int region(vector<int> seed){
    if(auto it=assigned.find(seed);it!=assigned.end())return it->second;
    int id=groups.size();groups.emplace_back();auto& z=groups.back();vector<vector<int>> todo{seed};
    assigned[seed]=id;
    for(size_t j=0;j<todo.size();++j){auto s=todo[j];if(any_of(s.begin(),s.end(),[&](int a){return frontier.count(a);}))z.hits=true;
        for(int c=0;c<4;++c){vector<int> t;for(int a:s){int b=g[a][c];if(b<0)break;t.push_back(b);}
        if(t.size()==s.size() && assigned.emplace(t,id).second)todo.push_back(t);}
    }return id;
 }
 bool possible(const Map& m){
    if(m.size()<2)return true;
    auto it=cache.find(m);if(it!=cache.end())return it->second;
    vector<int>a,b;for(auto [i,j]:m){a.push_back(i);b.push_back(j);}
    int x=region(a),y=region(b);return cache[m]=x==y || (groups[x].hits && groups[y].hits);
 }
 bool any(const vector<Rule>& alternatives){
    for(auto& rule:alternatives){bool ok=true;for(auto& r:rule)if(!possible(r)){ok=false;break;}if(ok)return true;}return false;
 }
};
vector<string> tails(const Graph&g,int i,int depth){
 vector<string> l{""};for(int n=0;n<depth;++n){vector<string> z;for(auto& w:l)for(char c:string("xXyY"))
 if(w.empty()?g[i][code(c)]<0:code(c)!=(code(w.back())^1))z.push_back(w+c);l.swap(z);}return l;
}
int main(int argc,char**argv){int depth=argc>1?stoi(argv[1]):1;
 for(string name;cin>>name;){
    int n,k,u;cin>>n>>k;Graph g(n,{-1,-1,-1,-1});for(int i=0;i<k;++i){int a,b;char c;cin>>a>>c>>b;edge(g,a,code(c),b);}
    string word;cin>>word;u=word.size();g.resize(n+u,{-1,-1,-1,-1});for(int i=0;i<u;++i)edge(g,n+i,code(word[i]),n+(i+1)%u);
    int signs;cin>>signs;vector<pair<string,vector<Rule>>> trials(signs);
    for(auto& [s,rr]:trials){int l;cin>>s>>l;rr.resize(l);for(auto& rule:rr){int t;cin>>t;rule.resize(t);
      for(auto& m:rule){int v;cin>>v;m.resize(v);for(auto& [a,b]:m)cin>>a>>b;}}}
    const bool recursive=argc>2;
    vector<vector<long long>> tested(depth+1,vector<long long>(signs+1)),finite(2*depth+2,vector<long long>(signs+1));
    auto inverse=[](string w){reverse(w.begin(),w.end());for(char& c:w)c^=32;return w;};
    auto check_all=[&](Ends& h,vector<long long>& counts){++counts[0];bool any=false;
        for(int t=0;t<signs;++t)if(h.any(trials[t].second)){++counts[t+1];any=true;}return any;};
    auto legal=[](const string& w){for(size_t i=1;i<w.size();++i)if(code(w[i])==(code(w[i-1])^1))return false;return true;};
    function<void(int,int,const string&,const string&)> scan;
    scan=[&](int v,int j,const string& p,const string& q){
        int L=p.size();Ends h;h.g=g;h.frontier.insert(extend(h.g,v,p));h.frontier.insert(extend(h.g,n+j,q));
        if(!check_all(h,tested[L]))return;
        if(recursive)for(string middle:{"","x","X","y","Y"}){
            string w=p+middle+inverse(q);if(!legal(w))continue;
            Ends full;full.g=g;int e=extend(full.g,v,w.substr(0,w.size()-1));edge(full.g,e,code(w.back()),n+j);
            if(check_all(full,finite[w.size()]))cout<<"candidate "<<name<<" "<<v<<" "<<j<<" "<<w<<"\n";
        }
        if(L==depth){
            if(recursive)cout<<"open "<<name<<" "<<v<<" "<<j<<" "<<p<<" "<<q<<"\n";return;
        }
        for(char a:string("xXyY"))if(code(a)!=(code(p.back())^1))for(char b:string("xXyY"))if(code(b)!=(code(q.back())^1))scan(v,j,p+a,q+b);
    };
    int start=recursive?1:depth;
    for(int v=0;v<n;++v)for(int j=0;j<u;++j)for(auto& p:tails(g,v,start))for(auto& q:tails(g,n+j,start))scan(v,j,p,q);
    for(size_t i=0;i<tested.size();++i)if(tested[i][0]){cout<<"sector "<<name<<" "<<i;for(auto t:tested[i])cout<<" "<<t;cout<<"\n";}
    for(size_t i=0;i<finite.size();++i)if(finite[i][0]){cout<<"length "<<name<<" "<<i;for(auto t:finite[i])cout<<" "<<t;cout<<"\n";}
    cout<<flush;
 }
return 0;
}
