// Identify the intrinsic parity-kernel cover by reading an ambient lift of g.
// The chosen lift y^b x^a [x,y]^c has coordinates (a,b,c).
int parity_cover_for(int a,int b,int c){
    if(a<0 || a>=4 || b<0 || b>=4 || c<0 || c>=2 || !((a|b)&1))
        throw runtime_error("invalid cyclic generator");
    string lift=string(b,'y')+string(a,'x')+(c?"xyXY":"");
    int answer=-1;
    const auto& shapes=parity_covers();
    for(int idx=0;idx<(int)shapes.size();idx++){
        const auto& action=shapes[idx].action;int sheet=0;
        for(char token:encode(lift)){
            int letter=token-'0';
            if(!(letter&1))sheet=action[sheet][letter/2];
            else{
                int previous=0;while(previous<(int)action.size() && action[previous][letter/2]!=sheet)previous++;
                if(previous==(int)action.size())throw runtime_error("invalid permutation");
                sheet=previous;
            }
        }
        if(!sheet){
            if(answer!=-1)throw runtime_error("ambiguous cyclic generator");
            answer=idx;
        }
    }
    if(answer<0)throw runtime_error("missing parity cover");
    return answer;
}
void replay_central(int k,int depth4,int depth32){
    string word;int steps;
    while(cin>>word>>steps){
        if(steps<1 || steps>(int)word.size())throw runtime_error("invalid order-32 branch length");
        int cur=k;
        for(int j=0;j<steps;j++){
            int m,a,b,c,d,e,f,vertices;
            if(!(cin>>m>>a>>b>>c>>d>>e>>f>>vertices))throw runtime_error("short branch");
            if(m!=(j<depth32?32:(j<depth4?4:2)) || !((a*e-b*d)&1))
                throw runtime_error("nonunimodular lines");
            if(j+1==(int)word.size() && !integral(cur))throw runtime_error("primitive incidence");
            Pair p{"",encode(word.substr(j,1))};
            if(m==32){
                int l=parity_cover_for(a,b,c),r=parity_cover_for(d,e,f);
                cur=step(cur,p,-1,Normals{Normal{l,0},Normal{r,0}});
            }else{
                if(c || f || min({a,b,d,e})<0 || max({a,b,d,e})>=m)throw runtime_error("bad normal");
                cur=step(cur,p,m,Normals{Normal{a,b},Normal{d,e}});
            }
            if((int)groups[cur].size()!=vertices)throw runtime_error("order-32 witness vertex count");
        }
        if(cur!=rose)throw runtime_error("order-32 witness endpoint");
        cout<<word<<" verified"<<endl;
    }
}
