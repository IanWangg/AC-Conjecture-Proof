// An internal zero keeps consecutive transports in a single product-free interval.
using Stems=pair<string,string>;
const set<Stems>& block_stems(const string& block){
    static map<string,set<Stems>> cache;
    if(cache.count(block))return cache.at(block);
    auto& out=cache[block];
    for(int mask=0;mask<(1<<block.size());mask++){
        string p[2];bool reduced=true;
        for(size_t i=0;i<block.size();i++){
            auto& w=p[(mask>>i)&1];char c=block[i];
            if(!w.empty() && (letters.find(w.front())^1)==letters.find(c)){reduced=false;break;}
            w=c+w;
        }
        if(reduced && p[0]<=p[1])out.emplace(p[0],p[1]);
    }
    return out;
}
int stem_join(int id,const Stems& p,int a,int b){
    if(p.first.empty() && p.second.size()==1)return advance(id,letters.find(p.second[0]),a,b);
    Fold f;f.vertex();const auto& g=cores[id];
    for(int side:{0,1}){
        const string& stem=side?p.second:p.first;
        const auto& sheets=binary_sheets(side?b:a);int n=sheets.size();
        int v=0;
        for(char c:stem){int u=f.vertex();f.edge(v,letters.find(c),u);v=u;}
        int offset=f.parent.size();
        for(size_t h=0;h<n*g.size()/4;h++)f.vertex();
        f.pending.emplace_back(v,offset);
        for(size_t i=0;i<g.size();i+=2)if(g[i]>=0)
            for(int h=0;h<n;h++)f.edge(offset+n*(i/4)+h,i%4,offset+n*g[i]+sheets[h][i%4]);
    }
    return intern(f.finish());
}
map<tuple<int,string,int>,bool> mask_scores;
bool mask_search(int id,const string& blocks,int depth){
    auto key=make_tuple(id,blocks,depth);
    if(mask_scores.count(key))return mask_scores.at(key);
    auto save=[&](bool v){return mask_scores[key]=v;};
    if(depth && !mask_search(id,blocks,0))return save(false);
    size_t cut=blocks.find('.');
    bool last=cut==string::npos;
    if(last && !joint(id))return save(false);
    string tail=last?"":blocks.substr(cut+1);
    for(const auto& p:block_stems(blocks.substr(0,cut)))
        for(int a=depth?1:0;a<=(depth?3:0);a++)
            for(int b=depth?1:0;b<=(depth?3:0);b++){
                if(depth && a==b)continue;
                int h=stem_join(id,p,a,b);
                if(last ? h==rose : mask_search(h,tail,max(0,depth-1)))return save(true);
            }
    return save(false);
}
void mask_census(int limit){
    int source=bouquet({"xxxYYYY","xyxYXY"});string s,m;int q;
    if(!mask_search(bouquet({"xxyyX","y"}),"x.y.X.y.X",5))throw runtime_error("masked transport control");
    while(cin>>s>>m>>q){
        if(q!=2 || m.size()+1!=s.size())throw runtime_error("invalid gap input");
        string blocks(1,s[0]);int count=1;
        for(size_t i=0;i<m.size();i++){
            if(m[i]=='1'){blocks+='.';count++;}
            blocks+=s[i+1];
        }
        int hi=min(count,limit),d=0;
        while(d<=hi && mask_search(source,blocks,d))d++;
        cout<<s<<" "<<m<<" "<<q<<" "<<(d>hi?"+":to_string(d))<<"\n";
        if(graph_bytes>=128ULL*1024*1024 || mask_scores.size()>250000){
            mask_scores.clear();graph_bytes=max(graph_bytes,size_t(256ULL*1024*1024));release_cache(source);
        }
    }
}
