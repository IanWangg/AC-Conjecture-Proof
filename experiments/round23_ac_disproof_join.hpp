// Fold a join of two based voltage covers from their two attachment points.
// Each cover is deterministic before gluing, so only merged vertices need
// mutable transition rows. A pair of loops at the base certifies the rose.
using Sheets=vector<array<int,4>>;
const Sheets& linear_sheets(int m,int x,int y){
    static map<array<int,3>,Sheets> cache;
    array<int,3> key{m,x,y};
    if(cache.count(key))return cache.at(key);
    auto& s=cache[key];
    for(int i=0;i<m;i++)s.push_back({(i+x)%m,(i+m-x)%m,(i+y)%m,(i+m-y)%m});
    return s;
}
const Sheets& binary_sheets(int l){
    return l?linear_sheets(2,l!=1,l!=2):linear_sheets(1,0,0);
}
int join_covers(int id,int c,const Sheets& a,const Sheets& b,bool only_rose=false){
    const auto& g=cores[id];
    if(g.size()/4 > (2147483647ULL-2)/(a.size()+b.size()))throw overflow_error("cover vertex numbering");
    int off=2+(g.size()/4)*a.size(),n=off+(g.size()/4)*b.size();
    vector<int> parent(n,-1),changed(n,-1);
    vector<array<int,4>> rows;
    vector<pair<int,int>> todo{{0,2},{1,off}};
    auto root=[&](int p){
        while(parent[p]>=0){
            if(parent[parent[p]]>=0)parent[p]=parent[parent[p]];
            p=parent[p];
        }
        return p;
    };
    auto edges=[&](int v)->array<int,4>{
        if(changed[v]>=0)return rows[changed[v]];
        array<int,4> out{-1,-1,-1,-1};
        if(v==0){out[c]=1;return out;}
        if(v==1){out[c^1]=0;return out;}
        int start=v<off?2:off;
        const auto& sheets=v<off?a:b;
        int degree=sheets.size(),base=(v-start)/degree,h=(v-start)%degree;
        for(int j=0;j<4;j++)if(g[4*base+j]>=0)
            out[j]=start+degree*g[4*base+j]+sheets[h][j];
        return out;
    };
    auto is_rose=[&](){
        int v=root(0);auto e=edges(v);
        return e[0]>=0 && e[2]>=0 && root(e[0])==v && root(e[2])==v;
    };
    int merges=0;
    while(!todo.empty()){
        auto [i,j]=todo.back();todo.pop_back();
        i=root(i);j=root(j);
        if(i==j)continue;
        if(parent[i]>parent[j])swap(i,j);
        auto u=edges(i),v=edges(j);
        parent[i]+=parent[j];parent[j]=i;
        for(int h=0;h<4;h++)if(v[h]>=0){
            if(u[h]<0)u[h]=v[h];else if(u[h]!=v[h])todo.emplace_back(u[h],v[h]);
        }
        if(changed[i]<0)changed[i]=changed[j];
        if(changed[i]<0){changed[i]=rows.size();rows.push_back(u);}
        else rows[changed[i]]=u;
        if((++merges%16)==0 && is_rose())return intern({0,0,0,0});
    }
    if(is_rose())return intern({0,0,0,0});
    if(only_rose)return -1;
    vector<int> queue{root(0)},index(n,-1);
    index[queue.front()]=0;
    Graph out;
    for(size_t i=0;i<queue.size();i++){
        for(int w:edges(queue[i])){
            if(w>=0){
                w=root(w);
                if(index[w]<0){index[w]=queue.size();queue.push_back(w);}
                w=index[w];
            }
            out.push_back(w);
        }
    }
    return intern(out);
}
