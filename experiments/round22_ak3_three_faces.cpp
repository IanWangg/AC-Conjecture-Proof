// Exact disk test with three interior faces. Included after the Round 18 word primitives.
struct ThreeFaces {
    std::array<string,4> rel;
    using Signatures=std::array<int,3>;
    std::map<std::pair<int,int>,std::set<string>> pairs;
    std::map<Signatures,std::set<string>> plain;
    explicit ThreeFaces(const std::array<string,4>& r):rel(r){}
    const std::set<string>& contact(int i,int j){
        if(i>j)std::swap(i,j);auto [it,add]=pairs.try_emplace({i,j});
        if(add)for(size_t p=0;p<rel[i].size();++p)for(size_t q=0;q<rel[j].size();++q)
            it->second.insert(canonical(product(rotate(rel[i],p),rotate(rel[j],q))));
        return it->second;
    }
    bool pair_of(int i,int j,const string& rim){
        string goal=canonical(inverse(rim));
        if(goal.size()<=rel[i].size()+rel[j].size())return contact(i,j).count(goal);
        return bool(positive_bridge(rel[i],rel[j],goal));
    }
    bool solve(const string& rim,Signatures sig){
        // Rotating two meeting interior cuffs gives a finite set of possible merged rims.
        auto [it,fresh]=plain.try_emplace(sig);
        if(fresh){
            for(int k=0;k<3;++k){int i=sig[(k+1)%3],j=sig[(k+2)%3];auto& c=rel[sig[k]];
                for(auto& m:contact(i,j)){
                    if(m.empty()){it->second.insert(c);continue;}
                    for(size_t p=0;p<m.size();++p)for(size_t q=0;q<c.size();++q)
                        it->second.insert(canonical(product(rotate(m,p),rotate(c,q))));
                }
            }
        }
        string goal=canonical(inverse(rim));if(it->second.count(goal))return true;
        string dd=goal+goal;int n=goal.size();
        for(int k=0;k<3;++k){
            auto& c=rel[sig[k]];int l=c.size();if(n<=l+2)continue;
            auto& choices=contact(sig[(k+1)%3],sig[(k+2)%3]);
            string cc=c+c;
            for(int st=0;st<n;++st)if(cc.find(dd.substr(st,l))<c.size()){
                for(int g=1;2*g+l<n;++g){
                    int width=n-l-2*g;
                    if(width>int(rel[sig[(k+1)%3]].size()+rel[sig[(k+2)%3]].size()))continue;
                    if(inverse(dd.substr(st+l,g))!=dd.substr(st+n-g,g))continue;
                    if(choices.count(canonical(dd.substr(st+l+g,width))))return true;
                }
            }
        }
        // A returning arc of the outer boundary separates one face from two.
        // With no such arc, either two interior cuffs meet directly or two
        // adjacent outer letters with different mates give a vertex contact.
        string doubled=rim+rim;
        for(int p=0;p<n;++p)for(int q=p+1;q<n;++q)if(rim[p]==invert(rim[q])){
            auto u=product(doubled.substr(p+1,q-p-1),{}),v=product(doubled.substr(q+1,n+p-q-1),{});
            auto a=canonical(inverse(u)),b=canonical(inverse(v));
            for(int k=0;k<3;++k){
                if(a==rel[sig[k]] && pair_of(sig[(k+1)%3],sig[(k+2)%3],v))return true;
                if(b==rel[sig[k]] && pair_of(sig[(k+1)%3],sig[(k+2)%3],u))return true;
            }
        }
        return false;
    }
};
