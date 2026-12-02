// Independently rebase by conjugating the generating words before intersecting.
int carry(int k,const Word& stem){
    vector<Word> ws;
    for(const auto& w:basis(k))ws.push_back(stem+w+inv(stem));
    return wordfold(ws);
}
int common_part(int a,int b){
    const auto& x=groups[a];const auto& y=groups[b];
    vector<pair<int,int>> todo{{0,0}};map<pair<int,int>,int> seen{{todo[0],0}};G product;
    for(size_t i=0;i<todo.size();i++){
        auto [u,v]=todo[i];array<int,4> row=missing;
        for(int c=3;c>=0;c--){
            int p=x[u][c],q=y[v][c];if(min(p,q)<0)continue;
            pair<int,int> point{p,q};auto [it,new_point]=seen.emplace(point,todo.size());
            if(new_point)todo.push_back(point);
            row[c]=it->second;
        }
        product.push_back(row);
    }
    // The accessible product may include finite trees. Refolding its based
    // generators removes them and gives the usual canonical numbering.
    int raw=save(move(product));return wordfold(basis(raw));
}
int put_together(int a,int b){
    auto ws=basis(a);const auto& more=basis(b);ws.insert(ws.end(),more.begin(),more.end());
    return wordfold(ws);
}
map<tuple<int,int,Word>,bool> feasible_runs;
bool compatible_run(int old,int post,const Word& run){
    auto key=make_tuple(old,post,run);
    if(feasible_runs.count(key))return feasible_runs.at(key);
    auto& ok=feasible_runs[key];
    Word t=run.substr(0,1);int axis=wordfold({t});
    if(put_together(old,axis)!=put_together(post,axis))return false;
    if(run.size()==1){
        int stationary=common_part(old,post),donor=common_part(old,carry(post,inv(t)));
        if(basis(stationary).empty() || basis(donor).empty())return false;
        return ok=put_together(stationary,donor)==old && put_together(stationary,carry(donor,t))==post;
    }
    int envelope=post;
    for(char c:inv(run))envelope=put_together(envelope,carry(envelope,Word(1,c)));
    return ok=put_together(old,envelope)==envelope;
}
