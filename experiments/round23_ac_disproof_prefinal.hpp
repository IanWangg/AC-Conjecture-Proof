// Stop immediately after the chosen transports, before a hypothetical final block.
int required_axis=-1;
map<tuple<int,string,int,int>,bool> before_scores;
bool before_final(int k,const string& s,int four,int binary){
    if(k==rose || (required_axis<0 && joint(k)))return true; // Independently conjugating these primitives preserves their slopes.
    if(s.empty())return required_axis>=0 && adjoin_axis_fills(k,required_axis);
    auto key=make_tuple(k,s,four,binary);
    if(before_scores.count(key))return before_scores.at(key);
    auto& pass=before_scores[key];
    if(four && !before_final(k,s,0,binary))return false;
    if(!four && binary && !before_final(k,s,0,binary-1))return false;
    int c=letters.find(s[0]);string rest=s.substr(1);
    if(!binary)return pass=before_final(advance(k,c,0,0),rest,0,0);
    if(!four){
        for(int h:maximal_children(k,c))
            if(before_final(h,rest,0,binary-1))return pass=true;
        return false;
    }
    for(auto a:characters(4))for(auto b:characters(4)){
        auto line=[](Vector v){return v[1]%2+2*(v[0]%2);};
        int x=line(a),y=line(b);if(x==y)continue;
        if(!before_final(advance(k,c,x,y),rest,0,binary-1))continue;
        if(before_final(cyclic_join(k,c,4,a,b),rest,four-1,binary-1))return pass=true;
    }
    return false;
}

map<tuple<int,string,int,int>,bool> before_central_scores;
bool before_central(int k,const string& s,int four,int extra){
    if(!extra)return before_final(k,s,four,s.size());
    if(k==rose || (required_axis<0 && joint(k)))return true;
    if(s.empty() || !before_final(k,s,four,s.size()))return false;
    auto key=make_tuple(k,s,four,extra);
    if(before_central_scores.count(key))return before_central_scores.at(key);
    auto& answer=before_central_scores[key];int c=letters.find(s[0]);string tail=s.substr(1);
    const auto& covers=family(1);
    for(auto a:characters(4))for(auto b:characters(4)){
        if(!((a[0]*b[1]-a[1]*b[0])&1))continue;
        if(s==requested_word && !allows_sector((a[1]&1)+2*(a[0]&1),(b[1]&1)+2*(b[0]&1)))continue;
        if(!before_final(cyclic_join(k,c,4,a,b),tail,four-1,tail.size()))continue;
        auto match=[](Vector n,Vector v){return (n[0]*v[0]+n[1]*v[1])%4==0;};
        for(int i=0;i<(int)covers.size();i++)if(match(a,covers[i].slope))
            for(int j=0;j<(int)covers.size();j++)if(match(b,covers[j].slope) &&
                before_central(coset_join(k,c,1,i,j),tail,four-1,extra-1))return answer=true;
    }
    return false;
}
