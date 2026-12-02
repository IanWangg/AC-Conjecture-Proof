// Record the generator (a,b,c) of each cyclic subgroup of the order-32 quotient.
// Abelian rows store their two normal coordinates and a zero placeholder.
using FineStep=array<int,8>;
vector<FineStep> layer_witness(int fine,int middle,int coarse,string remaining,int count32,int count4){
    vector<FineStep> out;
    while(!remaining.empty() && fine!=rose){
        if(!count4 || (!count32 && fine==middle)){
            int old=root_sector;root_sector=-1;
            int upper=count4?coarse:middle;
            for(auto r:witness(fine,upper,remaining,count4))
                out.push_back({r.modulus,r.a[0],r.a[1],0,r.b[0],r.b[1],0,r.vertices});
            root_sector=old;return out;
        }
        int c=letters.find(remaining.front());string tail=remaining.substr(1);bool found=false;
        for(auto a:characters(4))for(auto b:characters(4)){
            auto line=[](Vector v){return v[1]%2+2*(v[0]%2);};
            if(found || line(a)==line(b) || (remaining==requested_word && !allows_sector(line(a),line(b))))continue;
            int top=advance(coarse,c,line(a),line(b));
            if(!test(top,tail,tail.size()))continue;
            int mid=cyclic_join(middle,c,4,a,b);
            if(!anchored(mid,top,tail,count4-1))continue;
            auto accept=[&](int child,FineStep record){
                if(!layers(child,mid,top,tail,max(0,count32-1),count4-1))return false;
                record.back()=cores[child].size()/4;out.push_back(record);
                fine=child;middle=mid;coarse=top;return true;
            };
            if(!count32){
                found=accept(cyclic_join(fine,c,4,a,b),{4,a[0],a[1],0,b[0],b[1],0,0});
                continue;
            }
            const auto& covers=family(1);
            auto perpendicular=[](Vector n,Vector v){return (n[0]*v[0]+n[1]*v[1])%4==0;};
            for(size_t i=0;i<covers.size() && !found;i++)if(perpendicular(a,covers[i].slope))
                for(size_t j=0;j<covers.size() && !found;j++)if(perpendicular(b,covers[j].slope)){
                    if(remaining==requested_word && first_pair>=0 && int(12*i+j)!=first_pair)continue;
                    const auto& u=covers[i];const auto& v=covers[j];
                    found=accept(coset_join(fine,c,1,i,j),
                                 {32,u.slope[0],u.slope[1],u.central,v.slope[0],v.slope[1],v.central,0});
                }
        }
        if(!found)throw runtime_error("missing order-32 witness child");
        remaining=tail;count32=max(0,count32-1);count4--;
    }
    if(fine!=rose)throw runtime_error("missing order-32 witness endpoint");
    return out;
}

int recorded_line(int a,int b,int c){
    if(a<0 || b<0 || a>=4 || b>=4 || c<0 || c>1 || !((a|b)&1))
        throw runtime_error("bad element of order 32 quotient");
    int found=-1;const auto& covers=family(1);
    for(int i=0;i<(int)covers.size();i++){
        int x=covers[i].slope[0],y=covers[i].slope[1],z=covers[i].central;
        if((x==a && y==b && z==c) || ((4-x)%4==a && (4-y)%4==b && ((z+x*y)&1)==c)){
            if(found>=0)throw runtime_error("duplicate cyclic subgroup");
            found=i;
        }
    }
    if(found<0)throw runtime_error("missing cyclic subgroup");
    return found;
}
void compute_recorded_branch(int q32,int four){
    string word;int size;
    while(cin>>word>>size){
        if(size<1 || size>(int)word.size())throw runtime_error("record length");
        int k=bouquet({"xxxYYYY","xyxYXY"});cout<<word;
        for(int j=0;j<size;j++){
            int m,a,b,c,d,e,f;cin>>m>>a>>b>>c>>d>>e>>f;int letter=letters.find(word[j]);
            if(k==rose || m!=(j<q32?32:(j<four?4:2)) || !((a*e-b*d)&1))
                throw runtime_error("invalid branch");
            if(j+1==(int)word.size() && !joint(k))throw runtime_error("missing integral incidence");
            if(m==32)k=coset_join(k,letter,1,recorded_line(a,b,c),recorded_line(d,e,f));
            else{
                if(c || f || min({a,b,d,e})<0 || max({a,b,d,e})>=m)throw runtime_error("bad character");
                k=cyclic_join(k,letter,m,{a,b},{d,e});
            }
            cout<<" "<<cores[k].size()/4;
        }
        if(k!=rose)throw runtime_error("terminal certificate");
        cout<<endl;
    }
}
