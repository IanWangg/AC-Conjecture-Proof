// Compare two exact rank-two switch groups across a homogeneous run.
int reduced_join(vector<string> words){
    for(auto& w:words){
        string reduced;
        for(char c:w){
            if(!reduced.empty() && (letters.find(reduced.back())^1)==letters.find(c))reduced.pop_back();
            else reduced.push_back(c);
        }
        w=move(reduced);
    }
    return bouquet(move(words));
}
vector<string> marked_words(const Graph& graph){
    int n=graph.size()/4;vector<string> paths(n);vector<int> entered(n,-1),todo{0};entered[0]=4;
    for(size_t i=0;i<todo.size();i++)for(int c=0;c<4;c++){
        int v=todo[i],w=graph[4*v+c];if(w<0 || entered[w]>=0)continue;
        entered[w]=c;paths[w]=paths[v]+letters[c];todo.push_back(w);
    }
    vector<string> out;
    for(int v=0;v<n;v++)for(int c:{0,2}){
        int w=graph[4*v+c];if(w<0 || entered[w]==c || entered[v]==(c^1))continue;
        string word=paths[v]+letters[c];
        for(auto i=paths[w].rbegin();i!=paths[w].rend();i++)word+=letters[letters.find(*i)^1];
        out.push_back(word);
    }
    return out;
}
map<pair<int,int>,int> with_axis;
int enlarged(int k,int c){
    auto key=make_pair(k,c&2);
    if(with_axis.count(key))return with_axis.at(key);
    auto ws=marked_words(cores[k]);ws.push_back(string(1,letters[c&2]));
    return with_axis[key]=reduced_join(ws);
}
vector<string> meeting(int a,int b,int c){
    const auto& x=cores[a];const auto& y=cores[b];int size=y.size()/4,j=0;
    bool exterior=false;
    if(c>=0){j=y[c];if(j<0){exterior=true;j=size;}}
    auto step=[&](int q,int d){
        if(q==size)return d==(c^1)?0:-1;
        if(exterior && !q && d==c)return size;
        return y[4*q+d];
    };
    vector<pair<int,int>> queue{{0,j}};map<pair<int,int>,int> ids{{queue[0],0}};Graph graph;
    for(size_t i=0;i<queue.size();i++){
        auto [l,r]=queue[i];
        for(int d=0;d<4;d++){
            int u=x[4*l+d],v=step(r,d);
            if(u<0 || v<0){graph.push_back(-1);continue;}
            auto key=make_pair(u,v);auto [it,added]=ids.emplace(key,queue.size());
            if(added)queue.push_back(key);
            graph.push_back(it->second);
        }
    }
    return marked_words(graph);
}
map<tuple<int,int,string>,bool> links;
bool phase_link(int old,int fresh,const string& run){
    auto key=make_tuple(old,fresh,run);
    if(links.count(key))return links.at(key);
    auto& pass=links[key];int c=letters.find(run[0]);
    if(enlarged(old,c)!=enlarged(fresh,c))return false;
    if(run.size()>1){
        int reverse=fresh;
        for(auto it=run.rbegin();it!=run.rend();it++)reverse=advance(reverse,letters.find(*it)^1,0,0);
        return pass=contained(old,reverse);
    }
    auto u=meeting(old,fresh,-1),v=meeting(old,fresh,c);
    if(u.empty() || v.empty())return false;
    auto start=u,end=u;start.insert(start.end(),v.begin(),v.end());
    for(auto& word:v)end.push_back(letters[c]+word+letters[c^1]);
    return pass=reduced_join(start)==old && reduced_join(end)==fresh;
}
