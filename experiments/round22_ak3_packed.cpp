// Generic distinguished-rim surface decision. Four-bit counts identify equal
// remaining oriented cuffs, including a marked cuff created by the first sewing.
#define ROUND22_SPLIT_LIBRARY
#include "round22_ak3_split.cpp"
#include <unordered_map>
#include <string_view>
#include <memory>
using Stock=uint64_t;
using View=std::string_view;
Word least22(View a){
    size_t n=a.size();if(!n)return {};size_t i=0,j=1,k=0;
    while(i<n && j<n && k<n){auto x=a[(i+k)%n],y=a[(j+k)%n];if(x==y){++k;continue;}
        if(x>y){i+=k+1;if(i==j)++i;}else{j+=k+1;if(i==j)++j;}k=0;}
    size_t p=std::min(i,j);return Word(a.substr(p))+Word(a.substr(0,p));
}
View trim22(View w){while(w.size()>1 && w.front()==inv(w.back())){w.remove_prefix(1);w.remove_suffix(1);}return w;}
int let22(char c){return c=='x'?0:c=='X'?1:c=='y'?2:3;}
struct Packed{
    struct Sub{Stock stock;int size;};
    struct Info{int n=0;Stock opposite=0;std::array<int,4> supply{},joins{};std::vector<int> types;};
    std::vector<Word> face,twice;std::vector<int> anti;std::vector<Vec> vectors;
    std::map<Stock,Info> info;std::map<Stock,std::map<Vec,std::vector<Sub>>> splits;
    std::map<Stock,std::unordered_map<Word,bool>> memo;
    std::map<std::pair<int,int>,std::unordered_set<Word>> smallsets;
    uint64_t joins=0,returns=0,visits=0,used=0,limit=std::getenv("AK_DISK_CACHE")?std::stoull(std::getenv("AK_DISK_CACHE")):2500000;
    static Stock unit(int i){return Stock(1)<<(4*i);}
    int count(Stock c,int i)const{return (c>>(4*i))&15;}
    Word proof;Solver wire;
    explicit Packed(const List& ws){
        std::set<Word> labels;for(auto a:ws){labels.insert(least22(a));labels.insert(least22(flip(a)));}
        face.assign(labels.begin(),labels.end());if(face.size()>16)throw std::runtime_error("16 oriented interior types");
        for(auto& a:face){twice.push_back(a+a);vectors.push_back(abel(a));anti.push_back(index(least22(flip(a))));}
    }
    int index(const Word& s)const{return std::lower_bound(face.begin(),face.end(),s)-face.begin();}
    Info& get(Stock c){
        auto [it,fresh]=info.try_emplace(c);auto& z=it->second;if(!fresh)return z;
        for(int i=0;i<int(face.size());++i)if(int n=count(c,i)){
            z.n+=n;z.types.push_back(i);z.opposite+=unit(anti[i])*n;
            for(char ch:face[i]){int k=let22(inv(ch));z.supply[k]+=n;++z.joins[k];}
        }return z;
    }
    auto& limits(Stock c){
        auto [it,fresh]=splits.try_emplace(c);auto& z=it->second;if(fresh){
            auto rec=[&](auto&& f,size_t i,Stock b,int x,int y,int n)->void{
                if(i==face.size()){if(b && b!=c)z[{x,y}].push_back({b,n});return;}
                auto v=vectors[i];for(int j=0;j<=count(c,i);++j)f(f,i+1,b+unit(i)*j,x-v.first*j,y-v.second*j,n+j);
            };rec(rec,0,0,0,0,0);
        }return z;
    }
    List list(Stock c,const Word& rim={}){
        List ws;for(int t:get(c).types)for(int j=0;j<count(c,t);++j)ws.push_back(face[t]);if(!rim.empty())ws.push_back(rim);return ws;
    }
    bool small(View raw,Stock c,int n){
        if(raw.empty())return get(c).opposite==c;
        auto& t=get(c).types;int i=t.front();
        if(n==1)return raw.size()==face[i].size() && twice[anti[i]].find(raw)<raw.size();
        int j=t.back();if(raw.size()>face[i].size()+face[j].size())return pants(face[i],face[j],Word(raw));
        auto [it,add]=smallsets.try_emplace({i,j});if(add){
            for(size_t p=0;p<face[i].size();++p)for(size_t q=0;q<face[j].size();++q){
                Word z=flip(cycle(rot(face[i],p)+rot(face[j],q)));for(size_t k=0;k<z.size();++k)it->second.insert(rot(z,k));
            }
        }return it->second.count(Word(raw));
    }
    bool solve(Word w,Stock c,bool trace=false){
        ++visits;auto& orig=get(c);
        if(w.empty()){
            if(orig.opposite==c){if(trace)proof=wire.event('Z',list(c));return true;}
            int idx=*std::max_element(orig.types.begin(),orig.types.end(),[&](int a,int b){return face[a].size()<face[b].size();});
            return solve(face[idx],c-unit(idx),trace);
        }
        if(!c)return false;
        if(orig.n<=2){bool ans=small(w,c,orig.n);if(ans && trace)proof=wire.event('L',list(c,w));return ans;}
        Word key;
        if(!trace){
            if(orig.opposite<c){c=orig.opposite;w=flip(w);}
            key=least22(w);
            if(orig.opposite==c && get(c).opposite==c){auto f=least22(flip(w));if(f<key)key.swap(f);}
            auto& d=memo[c];if(auto it=d.find(key);it!=d.end())return it->second;
        }
        bool yes=advance(w,c,trace);
        if(!trace && used<limit){memo[c].emplace(std::move(key),yes);++used;}return yes;
    }
    struct Cut{int p,q;Stock sub;};
    bool advance(const Word& w,Stock c,bool trace){
        auto& z=get(c);int n=w.size();Word doubled=w+w;View dd(doubled);
        // In a wholly paired multiset we can use disjoint annuli.
        for(int t:z.types)if(w.size()==face[t].size() && twice[anti[t]].find(w)<w.size() && get(c-unit(t)).opposite==c-unit(t)){
            if(trace)proof=wire.event('Z',list(c,w));return true;}
        auto& partitions=limits(c);std::vector<std::vector<Cut>> cuts(n);std::array<int,4> forced{},frequency{};
        for(int p=0;p<n;++p){
            int x=0,y=0;for(int q=p+1;q<n;++q){
                char ch=w[q];if(ch==inv(w[p])){
                    auto it=partitions.find({x,y});if(it!=partitions.end()){
                        View left=trim22(dd.substr(p+1,q-p-1)),right=trim22(dd.substr(q+1,n+p-q-1));
                        for(auto [b,num]:it->second){
                            if(num<=2 && !small(left,b,num))continue;
                            if(z.n-num<=2 && !small(right,c-b,z.n-num))continue;
                            cuts[p].push_back({p,q,b});cuts[q].push_back({q,p+n,c-b});
                        }
                    }
                }x+=(ch=='x')-(ch=='X');y+=(ch=='y')-(ch=='Y');
            }
            int a=let22(w[p]);++frequency[a];if(cuts[p].empty() && ++forced[a]>z.supply[a])return false;
        }
        int pos=0,best=1<<28;bool exterior=true;std::vector<Cut> choice;
        for(int p=0;p<n;++p){int cost=3*int(cuts[p].size())+z.joins[let22(w[p])];
            if(cost<best){pos=p;best=cost;}}
        choice=cuts[pos];
        for(int a=0;a<4;++a)if(frequency[a]>z.supply[a]){
            std::vector<int> idx;for(int p=0;p<n;++p)if(let22(w[p])==a)idx.push_back(p);
            std::sort(idx.begin(),idx.end(),[&](int x,int y){return cuts[x].size()<cuts[y].size();});
            int cost=0;for(int j=0;j<=z.supply[a];++j)cost+=cuts[idx[j]].size();
            if(cost<=best){best=cost;exterior=false;choice.clear();for(int j=0;j<=z.supply[a];++j)choice.insert(choice.end(),cuts[idx[j]].begin(),cuts[idx[j]].end());}
        }
        for(auto [p,q,b]:choice){
            ++returns;Word l(trim22(dd.substr(p+1,q-p-1))),r(trim22(dd.substr((q+1)%n,n+p-q-1)));
            bool yes=get(b).n<=get(c-b).n?solve(l,b)&&solve(r,c-b):solve(r,c-b)&&solve(l,b);if(!yes)continue;
            if(trace){solve(l,b,true);Word L=proof;solve(r,c-b,true);Word R=proof;int mask=0,offset=0;
                for(int t:z.types){for(int j=0;j<count(b,t);++j)mask|=1<<(offset+j);offset+=count(c,t);}
                proof=wire.event('S',list(c,w),{p,q-p,mask},{L,R});}
            return true;
        }
        if(!exterior)return false;
        Word a=rot(w,pos);std::vector<std::tuple<size_t,int,int,Word>> trials;
        for(int t:z.types){std::set<Word> seen;
            for(int j=0;j<int(face[t].size());++j)if(face[t][j]==inv(a[0])){
                auto v=cycle(a.substr(1)+rot(face[t],j).substr(1));
                if(seen.insert(least22(v)).second)trials.emplace_back(v.size(),t,j,std::move(v));
            }}
        std::sort(trials.begin(),trials.end());for(auto& [len,t,j,v]:trials){++joins;
            if(!solve(v,c-unit(t)))continue;
            if(trace){solve(v,c-unit(t),true);int idx=0;for(int f:z.types){if(f==t)break;idx+=count(c,f);}
                proof=wire.event('J',list(c,a),{idx,j},{proof});}
            return true;
        }return false;
    }
};
int main(){std::string line;while(std::getline(std::cin,line)){std::istringstream in(line);List ws;Word s;while(in>>s)ws.push_back(least22(cycle(s)));
    if(ws.empty()){std::cout<<"1 0 0 0"<<std::endl;continue;}
    // With the special --rim input convention the distinguished boundary is last.
    Word rim=ws.back();ws.pop_back();Packed d(ws);Stock c=0;for(auto& w:ws)c+=Packed::unit(d.index(w));
    bool ans=d.solve(rim,c);std::cout<<ans<<' '<<d.joins<<' '<<d.returns<<' '<<d.visits;
    if(ans && std::getenv("AK_PACKED_TRACE")){d.solve(rim,c,true);std::cout<<' '<<d.proof;}
    std::cout<<std::endl;
}}
