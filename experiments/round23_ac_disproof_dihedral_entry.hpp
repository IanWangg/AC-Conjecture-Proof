struct SourceCover{Vector a,b;int fine;};
bool source_fibre(int k,const string& s,int depth,const vector<SourceCover>& covers,bool sectors){
    int c=letters.find(s[0]);string tail=s.substr(1);
    for(const auto& g:covers){
        int a=g.a[1]%2+2*(g.a[0]%2),b=g.b[1]%2+2*(g.b[0]%2);
        if(sectors && !allows_sector(a,b))continue;
        int coarse=advance(k,c,a,b);
        if(!test(coarse,tail,tail.size()))continue;
        int mid=cyclic_join(k,c,4,g.a,g.b);
        if(!anchored(mid,coarse,tail,depth-1))continue;
        if(layers(g.fine,mid,coarse,tail,0,depth-1))return true;
    }
    return false;
}
int dihedral_entry(int depth,const char* path){
    ifstream file(path);if(!file)return 2;
    vector<SourceCover> control,family;char tag;
    int src=bouquet({"xxxYYYY","xyxYXY"});
    Vector a,b;int n;
    while(file>>tag>>a[0]>>a[1]>>b[0]>>b[1]>>n){
        Graph graph(4*n);for(int& t:graph)if(!(file>>t))return 2;
        int id=intern(graph);
        if(tag=='B')src=id;
        else (tag=='C'?control:family).push_back({a,b,id});
    }
    if(control.empty() || family.empty())return 2;
    if(!source_fibre(bouquet({"xxyyX","y"}),"xyXyX",min(depth,5),control,false))
        throw runtime_error("intrinsic dihedral control");
    string s;
    while(cin>>s)cout<<s<<" "<<(source_fibre(src,s,depth,family,true)?"+":"excluded")<<endl;
    return 0;
}
