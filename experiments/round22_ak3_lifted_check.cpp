// Literal-cover decision by live row counts and reversible matching constraints.
#define ROUND22_CIRCUIT_LIBRARY
#include "round22_ak3_circuit_check.cpp"
struct Limit{};
struct Lift {
    struct Row {std::vector<int> ts;std::vector<std::pair<int,int>> pairs;int cost;};
    Words ws;CircuitAudit g;std::vector<int> slot,pos,typ,prev,succ,labels;
    std::vector<std::vector<int>> copies,users,byturn;
    std::vector<Row> rows;std::vector<int> live_count,mate,cuff_used;std::vector<char> active,covered;
    std::vector<std::vector<bool>> admissible;
    uint64_t calls=0,maxcalls=2000000;size_t maxrows=450000;
    bool planar(){
        int b=ws.size(),n=slot.size(),v=0;std::vector<int> parent(b);std::iota(parent.begin(),parent.end(),0);
        auto root=[&](int x){while(parent[x]!=x)x=parent[x];return x;};
        for(int i=0;i<n;++i)parent[root(slot[i])]=root(slot[mate[i]]);
        std::set<int> comps;for(int i=0;i<b;++i)comps.insert(root(i));
        std::vector<bool> seen(n);
        for(int i=0;i<n;++i)if(!seen[i]){++v;int j=i;while(!seen[j]){seen[j]=true;j=succ[mate[j]];}}
        return v+b==n/2+2*int(comps.size());
    }
    int visit(std::vector<int>& ts,const Col& col,int k){
        if(k<int(col.turns.size())){
            for(int site:copies[col.turns[k]]){ts.push_back(site);visit(ts,col,k+1);ts.pop_back();}return 0;
        }
        std::vector<std::pair<int,int>> edges;
        for(size_t j=0;j<ts.size();++j){
            int a=ts[j],b=prev[ts[(j+1)%ts.size()]];if(!admissible[a][b])return 0;
            if(a>b)std::swap(a,b);bool duplicate=false;
            for(auto [p,q]:edges){
                if(a==p && b==q){duplicate=true;break;}
                if(a==p || a==q || b==p || b==q)return 0;
            }
            if(!duplicate)edges.emplace_back(a,b);
        }
        int index=rows.size();if(rows.size()>=maxrows)throw Limit{};
        for(int t:ts)byturn[t].push_back(index);
        for(auto [i,j]:edges){users[i].push_back(index);users[j].push_back(index);}
        rows.push_back({ts,std::move(edges),int(col.excess)});return 0;
    }
    void initialize(){
        Words types=ws;std::sort(types.begin(),types.end(),[](const auto& u,const auto& v){return u.size()==v.size()?u<v:u.size()<v.size();});
        types.erase(std::unique(types.begin(),types.end()),types.end());copies.resize(g.n);
        int n=0;for(size_t i=0;i<ws.size();++i){
            int off=0,t=0;while(types[t]!=ws[i])off+=types[t++].size();
            int begin=n,len=ws[i].size();
            for(int j=0;j<len;++j){copies[off+j].push_back(n++);slot.push_back(i);pos.push_back(j);typ.push_back(t);labels.push_back(off+j);
                prev.push_back(begin+(j+len-1)%len);succ.push_back(begin+(j+1)%len);}
        }
        byturn.resize(n);users.resize(n);admissible.assign(n,std::vector<bool>(n,true));
        for(size_t i=0;i<ws.size();++i){
            std::set<std::pair<int,int>> ss{{0,0}};
            for(size_t j=0;j<ws.size();++j)if(i!=j){
                auto [x,y]=vector(ws[j]);auto extra=ss;for(auto [u,v]:ss)extra.emplace(u+x,v+y);ss.swap(extra);
            }
            for(int a=0;a<n;++a)if(slot[a]==int(i))for(int b=a+1;b<n&&slot[b]==int(i);++b){
                auto [x,y]=vector(ws[i].substr(pos[a]+1,pos[b]-pos[a]-1));
                if(!ss.count({-x,-y}))admissible[a][b]=admissible[b][a]=false;
            }
        }
        for(auto& c:g.columns){std::vector<int> ts;visit(ts,c,0);}
        active.assign(rows.size(),1);covered.assign(n,0);mate.assign(n,-1);cuff_used.assign(ws.size(),0);
        for(auto& v:byturn)live_count.push_back(v.size());
    }
    bool walk(int remaining,int slack){
        if(++calls>maxcalls)throw Limit{};
        if(!remaining)return planar();
        int pivot=-1,best=0x7fffffff;
        for(size_t i=0;i<covered.size();++i)if(!covered[i] && live_count[i]<best){best=live_count[i];pivot=i;if(!best)return false;}
        std::set<std::vector<int>> seen;
        for(int candidate:byturn[pivot])if(active[candidate]){
            const auto& row=rows[candidate];if(row.cost>slack)continue;
            auto at=std::find(row.ts.begin(),row.ts.end(),pivot)-row.ts.begin();
            std::vector<int> signature;std::map<int,int> local;
            for(size_t j=0;j<row.ts.size();++j){int t=row.ts[(at+j)%row.ts.size()],c=slot[t];
                int label=c;if(!cuff_used[c] && c!=slot[pivot]){auto [it,add]=local.emplace(c,-1-int(local.size()));label=it->second;}
                signature.push_back(labels[t]);signature.push_back(label);
            }
            if(!seen.insert(signature).second)continue;
            std::vector<int> undo,assigned;
            auto forbid=[&](int r){if(active[r]){active[r]=0;undo.push_back(r);for(int i:rows[r].ts)--live_count[i];}};
            for(int i:row.ts){covered[i]=1;++cuff_used[slot[i]];for(int r:byturn[i])forbid(r);}
            for(auto [i,j]:row.pairs)if(mate[i]<0){
                mate[i]=j;mate[j]=i;assigned.push_back(i);
                for(int p:{i,j})for(int r:users[p])if(active[r]){
                    bool ok=false;for(auto e:rows[r].pairs)if(e==std::pair{i,j}){ok=true;break;}
                    if(!ok)forbid(r);
                }
            }
            if(walk(remaining-row.ts.size(),slack-row.cost))return true;
            for(int i:assigned){mate[mate[i]]=-1;mate[i]=-1;}
            for(int r:undo){active[r]=1;for(int i:rows[r].ts)++live_count[i];}
            for(int i:row.ts){covered[i]=0;--cuff_used[slot[i]];}
        }
        return false;
    }
};
int main(int argc,char** argv){
    string line;while(std::getline(std::cin,line)){
        std::istringstream a(line),b(line);int n;a>>n;Lift s;if(argc>1)s.maxcalls=std::stoull(argv[1]);
        if(argc>2)s.maxrows=std::stoull(argv[2]);s.ws.resize(n);for(auto& w:s.ws)a>>w;
        try{
            s.g.read(b,true);if(s.g.slack>=s.g.L)throw Limit{};s.initialize();bool yes=s.walk(s.slot.size(),s.g.slack);
            std::cout<<yes<<' '<<s.calls<<' '<<s.rows.size();if(yes)for(auto v:s.mate)std::cout<<' '<<v;std::cout<<std::endl;
        }catch(const Limit&){std::cout<<"-1 "<<s.calls<<' '<<s.rows.size()<<std::endl;}
    }
}
