// The orbit of {K, K c^-1} on the Schreier graph, restricted to possible
// endpoints of a common conjugator of two cyclically reduced basis words.
struct PairOrbit {
    vector<pair<int,int>> entries;
    bool initialized=false;
    void build(const Graph& graph,int axis){
        if(initialized)return;
        initialized=true;
        int n=graph.size()/4,second=graph[axis^1];
        bool exterior=second<0;
        if(exterior)second=n;
        auto next=[&](int v,int c){
            if(v==n)return c==axis?0:-1;
            if(exterior && v==0 && c==(axis^1))return n;
            return graph[4*v+c];
        };
        auto key=[](int a,int b){return (uint64_t)(unsigned)a<<32 | (unsigned)b;};
        unordered_set<uint64_t> seen;
        vector<pair<int,int>> queue{{0,second}};seen.insert(key(0,second));
        for(size_t i=0;i<queue.size();i++){
            auto [u,v]=queue[i];
            if(v<n)entries.emplace_back(u,v);
            for(int c=0;c<4;c++){
                int a=next(u,c),b=next(v,c);
                if(a<0 || b<0)continue;
                if(a>b)swap(a,b);
                if(seen.insert(key(a,b)).second)queue.emplace_back(a,b);
            }
        }
    }
    bool accepts(const Graph& g,int axis,const Map& a,const Map& b){
        build(g,axis);int n=g.size()/4;vector<unsigned char> mask(n);
        for(auto [v,u]:a)if(v==u)mask[v]|=1;
        for(auto [v,u]:b)if(v==u)mask[v]|=2;
        for(auto [i,j]:entries)
            if(((mask[i]&1)&&(mask[j]&2)) || ((mask[i]&2)&&(mask[j]&1)))return true;
        return false;
    }
};
bool enforce_placement=false;
map<pair<int,int>,bool> placed_scores;
