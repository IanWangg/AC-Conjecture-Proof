// Fix the joint endpoint of every compulsory rooted read. All traversals must use the same root word.
#define triple_project_dispatch
#include "round23_ak3_tripod.cpp"
struct SplitRoot:Tripod{
 vector<Chart> root_models(Chart const& seed,Arm const& a,int j,vector<int> const& S,bool reset)override{
    if(S.empty() || a.r==".")return Tripod::root_models(seed,a,j,S,reset);
    Chart raw=seed;raw.extend(a,j+1);int port=a.a,hub=a.b,c0=letter(a.l[0]);using Key=pair<int,vector<int>>;
    map<Key,int> ix;vector<Key> todo;vector<array<vector<int>,4>> edges;vector<vector<int>> pred;vector<int> finals;
    auto put=[&](Key q){auto [it,fresh]=ix.emplace(q,todo.size());if(fresh){todo.push_back(move(q));edges.emplace_back();pred.emplace_back();}return it->second;};
    put({port,S});
    for(size_t k=0;k<todo.size();++k){
        auto [u,states]=todo[k];if(u==hub){finals.push_back(k);continue;}
        for(int c=0;c<4;++c){auto z=states;bool ok=true;
            for(size_t h=0;h<z.size();++h){auto& e=base[z[h]].next[c];
                if(!e.empty())z[h]=e[0].to;
                else if(reset&&z[h]==port&&c==c0&&!base[S[h]].next[c].empty())z[h]=base[S[h]].next[c][0].to;
                else{ok=false;break;}
            }
            if(!ok)continue;
            for(auto e:raw.g[u].next[c])if(e.track==j+1){int m=put({e.to,z});edges[k][c].push_back(m);pred[m].push_back(k);}
        }
        if(todo.size()>12000)return Tripod::root_models(seed,a,j,S,reset);
    }
    vector<Chart> out;for(int end:finals){
        Chart graph=seed;graph.ids=raw.ids;if(!reset)graph.forbidOverlap|=1u<<j;vector<int> queue{end};vector<Pair> nodes(todo.size(),{-1,-1});nodes[end]={hub,hub};
        for(size_t k=0;k<queue.size();++k)for(int p:pred[queue[k]])if(nodes[p].first<0){
            int orig=todo[p].first;nodes[p]=orig==port?Pair{port,port}:Pair{graph.add(raw.g[orig].identity,j+1),graph.add(raw.g[orig].identity,-j-1)};
            queue.push_back(p);}
        for(int u:queue)for(int c=0;c<4;++c)for(int v:edges[u][c])if(nodes[v].first>=0){
            graph.g[nodes[u].first].next[c].push_back({nodes[v].first,j+1});
            graph.g[nodes[v].second].next[c^1].push_back({nodes[u].second,-j-1});
        }
        if(graph.g.size()>850)return Tripod::root_models(seed,a,j,S,reset);
        out.push_back(move(graph));
    }return out;
 }
};
#ifndef first_period_dispatch
int main(int argc,char**argv){
 if(argc!=6)return 2;SplitRoot s;s.cap=stoi(argv[2]);s.bound=stoi(argv[3]);s.iterations=stoi(argv[4]);s.read();s.prepare();s.load(argv[5]);
 ifstream f(argv[1]);string row;while(getline(f,row)){istringstream z(row);unsigned flag;z>>flag;vector<Arm> v;Arm a;
 while(z>>a.a>>a.b>>a.l>>a.r)v.push_back(a);cout<<s.triple(v,flag)<<row.substr(row.find(' '))<<endl;}
}

#endif
