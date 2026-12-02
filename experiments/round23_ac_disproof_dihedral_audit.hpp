struct CheckedCover{Normals ns;int k;};
bool checked_source(int root,const Word& w,int depth,const vector<CheckedCover>& rows,bool sectors){
    Blocks tail;for(size_t i=1;i<w.size();i++)tail.push_back(w.substr(i,1));
    Pair p{"",w.substr(0,1)};
    for(auto r:rows){
        auto ns=r.ns;for(auto& v:ns)for(int& x:v)x%=2;
        if(sectors && !allows_sector(ns[0][1]+2*ns[0][0],ns[1][1]+2*ns[1][0]))continue;
        int top=step(root,p,2,ns);
        if(!check(top,tail,2,tail.size()))continue;
        int mid=step(root,p,4,r.ns);
        if(!fixed_profile(mid,top,tail,depth-1))continue;
        if(layer_check(r.k,mid,top,tail,0,depth-1))return true;
    }
    return false;
}
int verify_dihedral(int src,int ctrl,int depth,const char* path){
    ifstream in(path);char tag;int n;Normals ns;
    vector<CheckedCover> control,domain;
    while(in>>tag>>ns[0][0]>>ns[0][1]>>ns[1][0]>>ns[1][1]>>n){
        G g(n);for(auto& line:g)for(int& t:line)if(!(in>>t))return 2;
        int id=save(move(g));
        if(tag=='B')src=id;
        else (tag=='C'?control:domain).push_back({ns,id});
    }
    if(control.empty() || domain.empty())return 2;
    if(!checked_source(ctrl,encode("xyXyX"),min(5,depth),control,false))
        throw runtime_error("independent dihedral control");
    string word;
    while(cin>>word)cout<<word<<" "<<(checked_source(src,encode(word),depth,domain,true)?"+":"excluded")<<endl;
    return 0;
}
