int test_tail_axis=-1;
map<tuple<int,Word,int,int>,bool> preterminal;
bool primitive_after(int k,const Word& rest,int modular,int split){
    if(rest.empty())return test_tail_axis<0 ? integral(k) : axis_completion_possible(k,test_tail_axis);
    if(k==rose)return true;
    auto key=make_tuple(k,rest,modular,split);
    if(preterminal.count(key))return preterminal.at(key);
    auto& found=preterminal[key];
    if(split && !primitive_after(k,rest,0,0))return false;
    if(modular && !primitive_after(k,rest,0,split))return false;
    int m=modular?4:(split?2:1);
    Pair p{"",rest.substr(0,1)};
    auto suffix=rest.substr(1);
    for(auto ns:normals(m)){
        if(modular){
            auto upper=ns;
            for(auto& line:upper)for(int& h:line)h%=2;
            if(!primitive_after(step(k,p,2,upper),suffix,0,split-1))continue;
        }
        if(primitive_after(step(k,p,m,ns),suffix,max(0,modular-1),max(0,split-1)))return found=true;
    }
    return false;
}

Word endpoint_root;
map<tuple<int,Word,int,int>,bool> central_endpoints;
bool intrinsic_before(int k,const Word& s,int four,int central){
    if(!central)return primitive_after(k,s,four,s.size());
    if(s.empty())return test_tail_axis<0?integral(k):axis_completion_possible(k,test_tail_axis);
    if(k==rose)return true;
    auto key=make_tuple(k,s,four,central);
    if(central_endpoints.count(key))return central_endpoints.at(key);
    auto& answer=central_endpoints[key];
    if(!primitive_after(k,s,four,s.size()))return false;
    Pair stems{"",s.substr(0,1)};auto tail=s.substr(1);
    const auto& covers=parity_covers();
    for(const auto& n:normals(4)){
        if(s==endpoint_root && !allows_sector((n[0][1]&1)+2*(n[0][0]&1),(n[1][1]&1)+2*(n[1][0]&1)))continue;
        if(!primitive_after(step(k,stems,4,n),tail,four-1,tail.size()))continue;
        auto match=[](Normal a,Normal b){return (a[0]*b[1]-a[1]*b[0])%4==0;};
        for(int i=0;i<(int)covers.size();i++)if(match(n[0],covers[i].normal4))
            for(int j=0;j<(int)covers.size();j++)if(match(n[1],covers[j].normal4)){
                Normals pair{Normal{i,0},Normal{j,0}};
                if(intrinsic_before(step(k,stems,-1,pair),tail,four-1,central-1))return answer=true;
            }
    }
    return false;
}
