// Use ordered pairs and keep the second point outside the core only until its
// unique return edge is traversed. Store attainable second points by first point.
struct BasedRelation{
    vector<vector<int>> from;
    void compute(const G& graph,int axis){
        if(!from.empty())return;
        int n=graph.size(),v=graph[0][axis^1];
        from.resize(n);
        deque<pair<int,int>> todo;
        if(v<0){
            // A reduced common path must begin with c. If it cannot do so
            // from the first basepoint, no nontrivial cyclic loops can meet.
            int head=graph[0][axis];
            if(head>=0)todo.emplace_back(head,0);
        }else todo.emplace_back(0,v);
        map<int,unordered_set<int>> visited;
        while(!todo.empty()){
            auto [i,j]=todo.front();todo.pop_front();
            if(!visited[i].insert(j).second)continue;
            from[i].push_back(j);
            for(int c=0;c<4;c++){
                int a=graph[i][c],b=graph[j][c];
                if(a>=0 && b>=0)todo.emplace_back(a,b);
            }
        }
    }
    bool accepts(const G& graph,int axis,const vector<int>& names,const Action& a,const Action& b){
        compute(graph,axis);
        for(size_t i=0;i<graph.size();i++){
            int l=names[i];if(l<0 || (a[l]!=l && b[l]!=l))continue;
            for(int j:from[i]){
                int r=names[j];if(r>=0 && ((a[l]==l && b[r]==r)||(b[l]==l && a[r]==r)))return true;
            }
        }
        return false;
    }
};
bool require_common_base=false;
map<pair<int,int>,bool> based_incidence;
