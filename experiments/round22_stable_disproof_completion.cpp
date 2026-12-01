#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <queue>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using Graph=std::vector<std::array<int,4>>;
static const std::array<int,4> blank{-1,-1,-1,-1};
static std::string letters="xXyY";
class Builder{
 Graph g;
 std::vector<int> parent;int count;
 int root(int x){while(parent[x]!=x){parent[x]=parent[parent[x]];x=parent[x];}return x;}
public:
 explicit Builder(Graph a):g(std::move(a)),parent(g.size()),count(g.size()){
  for(int i=0;i<count;i++)parent[i]=i;
 }
 int vertex(){int i=g.size();g.push_back(blank);parent.push_back(i);count++;return i;}
 void merge(int a,int b){
  std::vector<std::pair<int,int>> todo{{a,b}};
  while(!todo.empty()){
   auto [x,y]=todo.back();todo.pop_back();x=root(x);y=root(y);if(x==y)continue;
   parent[y]=x;count--;
   for(int i=0;i<4;i++){
    if(g[x][i]<0)g[x][i]=g[y][i];
    else if(g[y][i]>=0)todo.emplace_back(g[x][i],g[y][i]);
   }
  }
 }
 void edge(int a,int k,int b){
  a=root(a);b=root(b);
  if(g[a][k]>=0)merge(g[a][k],b);else g[a][k]=b;
  a=root(a);b=root(b);
  if(g[b][k^1]>=0)merge(g[b][k^1],a);else g[b][k^1]=a;
 }
 int attach(const Graph& h){
  int start=g.size();for(auto v:h){
   for(int& x:v)if(x>=0)x+=start;
   g.push_back(v);parent.push_back(parent.size());count++;
  }return start;
 }
 void loop(const std::string& w){int a=0;for(char c:w){int b=vertex();edge(a,letters.find(c),b);a=b;}merge(a,0);}
 bool all(){return count==1&&std::all_of(g[root(0)].begin(),g[root(0)].end(),[](int a){return a>=0;});}
 Graph core(){
  Graph out;std::vector<int> names(g.size(),-1),visit{root(0)};names[visit[0]]=0;
  for(size_t j=0;j<visit.size();j++){
   auto v=g[visit[j]];for(int &x:v)if(x>=0){x=root(x);if(names[x]<0){names[x]=visit.size();visit.push_back(x);}x=names[x];}
   out.push_back(v);
  }
  return out;
 }
};
Graph envelope(const Graph& h,int k){Builder b(h);int u=b.attach(h);b.edge(0,k,u);return b.core();}
bool completes(const Graph& h,int k){
 if(h.size()==1 && h[0]==std::array<int,4>{0,0,0,0})return true;
 Builder b(Graph{blank});auto u=b.attach(h);b.edge(0,k,u);auto d=b.core();
 // Inverse graph paths permit an unrestricted split at one principal identification.
 size_t n=h.size(),m=d.size();std::vector<uint8_t> front(n*m);std::vector<size_t> todo{0};front[0]=1;
 for(size_t j=0;j<todo.size();j++){
  int a=todo[j]/m,z=todo[j]%m;
  for(int l=0;l<4;l++)if(h[a][l]>=0&&d[z][l]>=0){size_t t=h[a][l]*m+d[z][l];if(!front[t]){front[t]=1;todo.push_back(t);}}
 }
 std::vector<std::vector<int>> pre(m);
 for(size_t v:todo)pre[v%m].push_back(v/m);
 std::vector<uint8_t> tried(n*n);
 for(auto& cells:pre)for(size_t i=1;i<cells.size();i++)for(size_t j=0;j<i;j++){
    int x=cells[i],y=cells[j];if(tried[x*n+y])continue;
    Builder test(h);test.merge(x,y);if(test.all())return true;
    todo={x*n+y};tried[x*n+y]=tried[y*n+x]=1;
    for(size_t k=0;k<todo.size();k++){
        auto a=todo[k]/n,b=todo[k]%n;
        for(int t=0;t<4;t++){
            int u=h[a][t],v=h[b][t];if(u<0||v<0||tried[u*n+v])continue;
            tried[u*n+v]=tried[v*n+u]=1;todo.push_back(u*n+v);
        }
    }
 }
 return false;
}
int main(){
 std::string line;
 while(std::getline(std::cin,line)){
  std::istringstream in(line);std::string prefix,w;in>>prefix;Builder b(Graph{blank});
  while(in>>w)b.loop(w);
  auto h=b.core();if(prefix!="-")for(char c:prefix)h=envelope(h,letters.find(c));
  int result=0;for(int i=0;i<4;i++)if(completes(h,i))result|=1<<i;
  std::cout<<h.size()<<" "<<result<<std::endl;
 }
}
