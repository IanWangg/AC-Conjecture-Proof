// Generate all short chords of a reverse-order geodesic tree and refold them.
map<pair<int,int>,int> short_words;
int short_chords(int k,int radius){
    auto key=make_pair(k,radius);
    if(short_words.count(key))return short_words.at(key);
    const G& g=groups[k];
    vector<Word> paths(g.size());
    vector<bool> seen(g.size());seen[0]=true;
    vector<int> q{0};
    for(size_t i=0;i<q.size();i++){
        int v=q[i];
        if((int)paths[v].size()*2>=radius)continue;
        for(int c=3;c>=0;c--){
            int w=g[v][c];
            if(w>=0 && !seen[w]){
                seen[w]=true;paths[w]=paths[v]+char('0'+c);q.push_back(w);
            }
        }
    }
    vector<Word> short_loops;
    for(int i:q)for(int c:{0,2}){
        int j=g[i][c];
        if(j<0 || !seen[j] || paths[i].size()+1+paths[j].size()>(size_t)radius)continue;
        Word w=red(paths[i]+char('0'+c)+inv(paths[j]));
        if(!w.empty())short_loops.push_back(move(w));
    }
    return short_words[key]=wordfold(short_loops);
}
bool needs_short_pair=false;
map<pair<int,int>,bool> halves;
bool half_pair(int k,int limit){
    auto key=make_pair(k,limit);
    if(halves.count(key))return halves.at(key);
    const auto& g=groups[k];int hi=(limit+1)/2;
    using Slope=pair<int,int>;
    vector<map<Slope,int>> paths(g.size());
    vector<array<int,4>> q{{0,0,0,0}};paths[0][{0,0}]=0;
    for(size_t i=0;i<q.size();i++){
        auto [v,x,y,d]=q[i];if(d==hi)continue;
        for(int c=0;c<4;c++){
            int w=g[v][c];if(w<0)continue;
            int a=x+(c==0)-(c==1),b=y+(c==2)-(c==3);
            if(paths[w].emplace(Slope{a,b},d+1).second)q.push_back({w,a,b,d+1});
        }
    }
    set<Slope> loops;
    for(const auto& fibre:paths)
        for(auto [left,d]:fibre)if(d<=limit/2)
            for(auto [right,e]:fibre){
                int x=left.first-right.first,y=left.second-right.second;
                if(x<0 || (x==0 && y<0)){x=-x;y=-y;}
                if(gcd(x,abs(y))!=1 || !loops.emplace(x,y).second)continue;
                for(auto [a,b]:loops)if(abs(a*y-b*x)==1)return halves[key]=true;
            }
    return halves[key]=false;
}

map<array<int,3>,bool> limited;
bool short_marking(int k,const Word& w,int pos,int count,int bound){
    if(pos==(int)w.size())return k==rose;
    if(!pos || ((w[pos]^w[pos-1]) & 2)){
        k=short_chords(k,bound);
        if(needs_short_pair && !half_pair(k,bound))return false;
    }
    if(k==rose)return true;
    array<int,3> key{k,pos,count};
    if(limited.count(key))return limited.at(key);
    auto& answer=limited[key];
    if(count && !short_marking(k,w,pos,0,bound))return false;
    Blocks tail;
    for(size_t i=pos;i<w.size();i++)tail.push_back(w.substr(i,1));
    if(!check(k,tail,1,0))return false;
    if(pos+1==(int)w.size() && !integral(k))return false;
    Pair p{"",w.substr(pos,1)};
    int m=count?4:2;
    for(const auto& ns:normals(m))
        if(short_marking(step(k,p,m,ns),w,pos+1,max(0,count-1),bound))return answer=true;
    return false;
}
