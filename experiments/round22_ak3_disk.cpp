// A disk proof with one moving rim, explicit oriented face multisets and memoized subrims.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#include <memory>
#include <unordered_map>
#include <tuple>
using Counts=std::array<int,4>;
int size(const Counts& c){return c[0]+c[1]+c[2]+c[3];}
Word necklace(Word w){
    w=cycle(w);if(w.empty())return {};
    Word least=w;for(size_t i=1;i<w.size();++i)if(w[i]<=least[0]){Word candidate=rot(w,i);if(candidate<least)least.swap(candidate);}
    return least;
}
struct Disk {
    bool exterior_bound=std::getenv("AK_OUTER")!=nullptr;
    std::array<Word,4> cell;
    std::array<Vec,4> hom;
    std::map<Counts,std::map<Vec,std::vector<Counts>>> boxes;
    std::unordered_set<Word> dead,live;
    size_t memo_limit=std::getenv("AK_DISK_CACHE")?std::stoull(std::getenv("AK_DISK_CACHE")):650000;
    uint64_t joins=0,splits=0,calls=0;
    Solver emit;
    Word proof;
    Disk(Word a,Word b):cell{necklace(a),necklace(flip(a)),necklace(b),necklace(flip(b))}{
        for(int j=0;j<4;++j)hom[j]=abel(cell[j]);
    }
    List cuffs(const Counts& c,const Word& w){
        List ws;for(int j=0;j<4;++j)for(int t=0;t<c[j];++t)ws.push_back(cell[j]);if(!w.empty())ws.push_back(w);return ws;
    }
    Counts minus(Counts a,const Counts& b){for(int j=0;j<4;++j)a[j]-=b[j];return a;}
    Counts init(const Word& w,int a,int b){
        auto [u,v]=abel(w);auto [x,y]=hom[0];auto [p,q]=hom[2];int d=x*q-y*p;
        int h=(p*v-q*u)*d,k=(y*u-x*v)*d;
        return {(a+h)/2,(a-h)/2,(b+k)/2,(b-k)/2};
    }
    auto& subsets(const Counts& c){
        auto [it,added]=boxes.try_emplace(c);if(added){
            Counts v{};
            for(v[0]=0;v[0]<=c[0];++v[0])for(v[1]=0;v[1]<=c[1];++v[1])
            for(v[2]=0;v[2]<=c[2];++v[2])for(v[3]=0;v[3]<=c[3];++v[3]){
                int a=v[0]-v[1],b=v[2]-v[3];
                it->second[{-a*hom[0].first-b*hom[2].first,-a*hom[0].second-b*hom[2].second}].push_back(v);
            }
        }
        return it->second;
    }
    std::array<std::array<std::unordered_set<Word>,4>,4> pair_outputs;
    std::array<std::array<bool,4>,4> built{};
    std::array<std::unordered_map<Word,bool>,16> long_pairs;
    bool small(const Word& w,const Counts& c){
        if(w.empty())return c[0]==c[1] && c[2]==c[3];
        int first=-1,last=-1;for(int i=0;i<4;++i)if(c[i]){if(first<0)first=i;last=i;}
        if(first<0)return false;
        if(size(c)==1)return w.size()==cell[first].size() && conjugate(w,cell[first^1]);
        auto& a=cell[first];auto& b=cell[last];
        if(w.size()<=a.size()+b.size()){
            auto& outputs=pair_outputs[first][last];
            if(!built[first][last]){
                built[first][last]=true;
                for(size_t p=0;p<a.size();++p)for(size_t q=0;q<b.size();++q){
                    auto z=flip(cycle(rot(a,p)+rot(b,q)));
                    for(size_t k=0;k<z.size();++k)outputs.insert(rot(z,k));
                }
            }
            return outputs.count(w);
        }
        auto& memo=long_pairs[first*4+last];auto it=memo.find(w);if(it!=memo.end())return it->second;
        bool yes=pants(a,b,w);if(memo.size()<30000)memo.emplace(w,yes);return yes;
    }
    Word trimmed(const Word& w,size_t start,size_t n){
        size_t end=start+n;while(start+1<end && w[start]==inv(w[end-1])){++start;--end;}
        return w.substr(start,end-start);
    }
    Word state(const Word& w,const Counts& c){
        Word key=w;for(int x:c)key.push_back(char(x+1));return key;
    }
    bool decide(Word w,const Counts& c,bool trace=false){
        ++calls;w=necklace(w);
        bool paired=w.empty();
        for(int j=0;!paired && j<4;++j)paired=c[j] && conjugate(cell[j],flip(w));
        if(paired){if(trace)proof=emit.event('Z',cuffs(c,w));return true;}
        if(size(c)<=2){
            bool yes=small(w,c);
            if(yes && trace)proof=emit.event('L',cuffs(c,w));
            return yes;
        }
        auto key=state(w,c);
        auto opposite=state(necklace(flip(w)),{c[1],c[0],c[3],c[2]});
        if(opposite<key)key.swap(opposite);
        if(dead.count(key))return false;
        if(!trace && live.count(key))return true;
        bool yes=advance(w,c,trace);
        if(yes){if(live.size()<200000)live.insert(key);}
        else if(dead.size()<memo_limit)dead.insert(key);
        return yes;
    }
    struct Split{int p,d;Counts take;};
    bool advance(const Word& w,const Counts& count,bool trace){
        auto& sub=subsets(count);int n=w.size();Word doubled=w+w;
        std::array<int,128> exterior{},types{},forced{};
        for(int j=0;j<4;++j)if(count[j])for(char l:cell[j]){exterior[int(inv(l))]+=count[j];++types[int(inv(l))];}
        std::vector<std::vector<Split>> cuts(n);std::vector<std::vector<char>> possible(n,std::vector<char>(n));
        auto valid=[&](const Word& v,const Counts& c){return size(c)>2 || small(v,c);};
        for(int p=0;p<n;++p){
            Vec v{};
            for(int q=p+1;q<n;++q){
                char l=w[q];
                if(l==inv(w[p])){
                    auto it=sub.find(v);
                    if(it!=sub.end()){
                        auto left=trimmed(doubled,p+1,q-p-1),right=trimmed(doubled,q+1,n+p-q-1);
                        for(auto& c:it->second){
                            auto rem=minus(count,c);
                            if(!size(c) || !size(rem) || !valid(left,c)||!valid(right,rem))continue;
                            cuts[p].push_back({p,q-p,c});cuts[q].push_back({q,n+p-q,rem});
                            possible[p][q]=possible[q][p]=1;
                        }
                    }
                }
                v.first+=(l=='x')-(l=='X');v.second+=(l=='y')-(l=='Y');
            }
        }
        int pos=0,price=1<<25;
        for(int p=0;p<n;++p){
            int l=w[p];
            if(cuts[p].empty() && ++forced[l]>exterior[l])return false;
            int cost=types[l]+2*cuts[p].size();
            if(cost<price){price=cost;pos=p;}
        }
        // A self matching of letters on one rim is noncrossing. For a scarce
        // exterior letter, even a partial matching must leave at most its
        // exterior capacity uncovered. Interval DP computes this minimum.
        for(char l:Word("xXyY")){
            int freq=std::count(w.begin(),w.end(),l);
            if(freq<=exterior[int(l)] || n>110)continue;
            std::vector<int> dp((n+1)*(n+1));auto at=[&](int a,int b)->int&{return dp[a*(n+1)+b];};
            for(int a=n-1;a>=0;--a)for(int b=a+1;b<=n;++b){
                int m=(w[a]==l)+at(a+1,b);
                for(int k=a+1;k<b && m;++k)if(possible[a][k])m=std::min(m,at(a+1,k)+at(k+1,b));
                at(a,b)=m;
            }
            if(at(0,n)>exterior[int(l)])return false;
        }
        if(exterior_bound){
            for(char letter:Word("xXyY")){
                if(std::count(w.begin(),w.end(),letter)<=exterior[int(letter)])continue;
                int avail[4];for(int t=0;t<4;++t)avail[t]=std::count(cell[t].begin(),cell[t].end(),inv(letter));
                std::vector<int> least(n+1,n+1);least[0]=0;
                for(int i=0;i<n;++i){
                    least[i+1]=std::min(least[i+1],least[i]+(w[i]==letter));
                    for(auto& s:cuts[i]){
                        int j=i+s.d+1;if(j>n)continue;
                        int cost=least[i];for(int t=0;t<4;++t)cost+=s.take[t]*avail[t];
                        least[j]=std::min(least[j],cost);
                    }
                }if(least[n]>exterior[int(letter)])return false;
            }
        }
        auto options=cuts[pos];bool cross=true;
        for(char l:Word("xXyY")){
            std::vector<int> loc;for(int i=0;i<n;++i)if(w[i]==l)loc.push_back(i);
            int need=exterior[int(l)]+1;if(need>int(loc.size()))continue;
            std::sort(loc.begin(),loc.end(),[&](int a,int b){return cuts[a].size()<cuts[b].size();});
            int num=0;for(int k=0;k<need;++k)num+=cuts[loc[k]].size();
            if(num<=price){price=num;options.clear();cross=false;for(int k=0;k<need;++k)options.insert(options.end(),cuts[loc[k]].begin(),cuts[loc[k]].end());}
        }
        for(auto [p,d,c]:options){
            ++splits;Word u=rot(w,p),l=cycle(u.substr(1,d-1)),r=cycle(u.substr(d+1));auto other=minus(count,c);
            bool ok=size(c)<=size(other)?decide(l,c)&&decide(r,other):decide(r,other)&&decide(l,c);
            if(!ok)continue;
            if(trace){
                decide(l,c,true);Word a=proof;decide(r,other,true);Word b=proof;int mask=0,shift=0;
                for(int i=0;i<4;++i){for(int j=0;j<c[i];++j)mask|=1<<(shift+j);shift+=count[i];}
                proof=emit.event('S',cuffs(count,w),{p,d,mask},{a,b});
            }return true;
        }
        if(!cross)return false;
        Word root=rot(w,pos);
        std::vector<std::tuple<size_t,Word,int,int>> trials;
        for(int t=0;t<4;++t)if(count[t]){
            std::set<Word> seen;
            for(int q=0;q<int(cell[t].size());++q)if(cell[t][q]==inv(root[0])){
                auto z=necklace(root.substr(1)+rot(cell[t],q).substr(1));
                if(seen.insert(z).second)trials.emplace_back(z.size(),z,t,q);
            }
        }
        std::sort(trials.begin(),trials.end());
        for(auto& [len,z,t,q]:trials){
            ++joins;Counts c=count;--c[t];if(!decide(z,c))continue;
            if(trace){
                decide(z,c,true);auto child=proof;int j=0;for(int k=0;k<t;++k)j+=count[k];
                proof=emit.event('J',cuffs(count,root),{j,q},{child});
            }return true;
        }
        return false;
    }
};
int main(){Word a,b,w,pa,pb;int n,m;std::unique_ptr<Disk> d;
    while(std::cin>>a>>b>>w>>n>>m){
        if(a!=pa || b!=pb){d=std::make_unique<Disk>(a,b);pa=a;pb=b;}
        d->splits=d->joins=d->calls=0;auto c=d->init(w,n,m);if(*std::min_element(c.begin(),c.end())<0)return 1;
        bool yes=d->decide(w,c);auto j=d->joins,s=d->splits,v=d->calls;
        std::cout<<yes<<' '<<j<<' '<<s<<' '<<v;
        if(yes){d->decide(w,c,true);std::cout<<' '<<d->proof;}
        std::cout<<std::endl;
    }
}
