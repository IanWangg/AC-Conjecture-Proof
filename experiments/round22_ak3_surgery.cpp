// Independent decision via explicit oriented cuts of punctured spheres.
// A state consists of remaining regions and the literal edges fixed by preceding cuts.
#define ROUND22_CIRCUIT_LIBRARY
#include "round22_ak3_circuit_check.cpp"
#include <climits>
struct SurgeryCap{};
using Belt=std::vector<int>;
using Region=std::vector<Belt>;
struct Surgery {
    Words w;CircuitAudit g;string letters;
    std::vector<int> label,next,previous,owner,answer;
    std::vector<std::vector<long long>> edge;
    bool transverse=false;uint64_t calls=0,joins=0,limit=1000000;
    Region initial;
    void init(std::string line){
        std::istringstream scan(line),data(line);int n;scan>>n;w.resize(n);
        for(auto& v:w){scan>>v;v=canonical(v);}
        g.read(data,true,true);
        Words sorted=w;std::sort(sorted.begin(),sorted.end(),[](auto& a,auto& b){return std::pair{a.size(),a}<std::pair{b.size(),b};});
        sorted.erase(std::unique(sorted.begin(),sorted.end()),sorted.end());
        std::map<string,int> offsets;int t=0;
        for(auto& a:sorted){offsets[a]=t;t+=a.size();}
        for(auto& a:w){int k=letters.size(),sz=a.size();Belt rim;
            for(int j=0;j<sz;++j){
                rim.push_back(k+j);label.push_back(offsets[a]+j);next.push_back(k+(j+1)%sz);previous.push_back(k+(j+sz-1)%sz);owner.push_back(initial.size());
            }
            initial.push_back(std::move(rim));letters+=a;
        }
        edge.assign(t,std::vector<long long>(t,LLONG_MAX));
        std::vector<int> pre(t);for(int i=0;i<t;++i)pre[g.succ[i]]=i;
        for(int i=0;i<t;++i)for(auto a:g.adj[i])edge[i][pre[a.to]]=a.cost;
    }
    bool bind(int i,int j,Belt& mate){
        if(edge[label[i]][label[j]]==LLONG_MAX)return false;
        if(mate[i]>=0 || mate[j]>=0)throw std::logic_error("site assigned twice");
        mate[i]=j;mate[j]=i;return true;
    }
    string word(const Belt& v){string s;for(int i:v)s+=letters[i];return s;}
    Belt cut(const Belt& v,int start,int count){
        Belt r;for(int j=0;j<count;++j)r.push_back(v[(start+j)%v.size()]);return r;
    }
    bool normalize(std::vector<Region>& tasks,Belt& mate){
        for(auto& r:tasks){
            for(auto& v:r){
                Belt s;for(int i:v){
                    if(!s.empty() && letters[i]==invert(letters[s.back()])){if(!bind(i,s.back(),mate))return false;s.pop_back();}
                    else s.push_back(i);
                }
                int l=0,h=s.size();while(l+1<h && letters[s[l]]==invert(letters[s[h-1]])){
                    if(!bind(s[l++],s[--h],mate))return false;
                }
                v=Belt(s.begin()+l,s.begin()+h);
            }
            r.erase(std::remove_if(r.begin(),r.end(),[](auto& v){return v.empty();}),r.end());
            if(r.size()==1)return false;
            if(r.size()==2){
                if(r[0].size()!=r[1].size())return false;
                auto a=word(r[0]),b=inverse(word(r[1]));auto shift=(b+b).find(a);if(shift==string::npos)return false;
                int n=a.size();for(int p=0;p<n;++p)if(!bind(r[0][p],r[1][n-1-(shift+p)%n],mate))return false;
                r.clear();
            }
        }
        tasks.erase(std::remove_if(tasks.begin(),tasks.end(),[](auto& r){return r.empty();}),tasks.end());
        return true;
    }
    bool cross_sections(const Belt& mate,const std::vector<char>& closed,long long budget){
        std::vector<Belt> station(g.n);
        for(size_t u=0;u<label.size();++u)if(!closed[u])station[label[u]].push_back(u);
        for(auto& nodes:station){
            int m=nodes.size();if(m<2 || m>8)continue;
            bool used=false;for(int u:nodes)used|=mate[u]>=0 || mate[previous[u]]>=0;
            if(!used)continue;
            std::vector<long long> suffix(m);Belt from(m),assignment(m,-1);
            for(int j=0;j<m;++j){
                int u=nodes[j],v=u;
                while(mate[previous[v]]>=0){
                    int a=mate[previous[v]];suffix[j]+=edge[label[a]][label[previous[v]]];v=a;
                    if(label[v]==label[u])break;
                }
                from[j]=v;
            }
            std::vector<std::vector<long long>> cost(m,std::vector<long long>(m,1LL<<53));long long identity=0;
            for(int i=0;i<m;++i){
                long long sum=0;int u=nodes[i],v=u;bool done=false;
                while(mate[v]>=0){
                    int a=mate[v];sum+=edge[label[v]][label[a]];v=next[a];
                    if(label[v]==label[u]){int j=std::find(nodes.begin(),nodes.end(),v)-nodes.begin();cost[i][j]=sum-g.L;done=true;break;}
                }
                if(!done)for(int j=0;j<m;++j)cost[i][j]=std::max(0LL,sum+suffix[j]+g.dist[label[v]][label[from[j]]]-g.L);
                identity+=cost[i][i];
            }
            if(identity<=budget)continue;
            if(budget<g.L)return false;
            // For a section permutation, each joined cycle contributes one
            // vertex regardless of the number of visits it contains.
            auto permute=[&](auto&& self,int i,int mask,long long spent,int moved)->bool{
                if(spent+((moved+1)/2)*g.L>budget)return false;
                if(i==m){
                    int checked=0,cycles=0;for(int j=0;j<m;++j)if(!(checked>>j&1)){
                        int k=j;++cycles;while(!(checked>>k&1)){checked|=1<<k;k=assignment[k];}
                    }
                    return spent+(m-cycles)*g.L<=budget;
                }
                for(int j=0;j<m;++j)if(!(mask>>j&1)){assignment[i]=j;
                    if(self(self,i+1,mask|(1<<j),spent+cost[i][j],moved+(i!=j)))return true;
                }
                return false;
            };
            if(!permute(permute,0,0,0,0))return false;
        }return true;
    }
    bool dfs(std::vector<Region> tasks,Belt mate){
        if(++calls>limit)throw SurgeryCap{};
        if(!normalize(tasks,mate))return false;
        if(tasks.empty()){answer=std::move(mate);return true;}
        const int n=mate.size();
        Belt head(n),tail(n);std::vector<long long> weight(n);std::vector<char> seen(n);
        for(int i=0;i<n;++i)if(mate[previous[i]]<0){
            int j=i;long long z=0;while(mate[j]>=0){seen[j]=1;z+=edge[label[j]][label[mate[j]]];j=next[mate[j]];}
            seen[j]=1;head[j]=i;tail[i]=j;weight[i]=z;
        }
        std::vector<char> closed(n);long long left=g.slack;
        for(int i=0;i<n;++i)if(!seen[i]){int j=i;long long sum=0;
            do{seen[j]=1;closed[j]=1;sum+=edge[label[j]][label[mate[j]]];j=next[mate[j]];}while(i!=j);left-=sum-g.L;
        }
        if(left<0 || (transverse && !cross_sections(mate,closed,left)))return false;
        const auto bound=[&](int i,int j){
            int a=head[i],b=next[j];long long z=weight[a]+edge[label[i]][label[j]];
            if(b!=a)z+=weight[b]+g.dist[label[tail[b]]][label[a]];
            return z<=left+g.L;
        };
        const auto ok=[&](int i,int j){return edge[label[i]][label[j]]!=LLONG_MAX && bound(i,j)&&bound(j,i);};
        size_t task=0;for(size_t j=1;j<tasks.size();++j)if(tasks[j].size()<tasks[task].size())task=j;
        auto region=tasks[task];tasks.erase(tasks.begin()+task);
        int k=region.size();std::vector<std::pair<int,int>> vec;
        for(auto& r:region)vec.push_back(vector(word(r)));
        std::vector<std::pair<int,int>> sums(1<<k);
        for(int m=1;m<1<<k;++m){auto [x,y]=sums[m&(m-1)];auto [a,b]=vec[__builtin_ctz(m)];sums[m]={x+a,y+b};}
        struct Option{int q,j,mask;};
        std::vector<Option> best;int ri=-1,at=-1;size_t cost=SIZE_MAX;
        // Try the longest rim first, then any scarcer site on another rim.
        std::vector<int> order(k);std::iota(order.begin(),order.end(),0);
        std::sort(order.begin(),order.end(),[&](int i,int j){return region[i].size()>region[j].size();});
        for(int a:order)for(size_t p=0;p<region[a].size();++p){
            const auto& r=region[a];int i=r[p],sz=r.size();std::vector<Option> choices;std::set<std::pair<string,int>> used;
            for(int q=0;q<k;++q)if(q!=a){
                // Indistinguishable untouched input cuffs may be permuted exactly.
                bool fresh=region[q].size()==w[owner[region[q][0]]].size();
                if(fresh)for(int t:region[q])if(owner[t]!=owner[region[q][0]])fresh=false;
                for(size_t j=0;j<region[q].size();++j){
                    int s=region[q][j];if(!ok(i,s))continue;
                    if(fresh && !used.emplace(w[owner[s]],label[s]).second)continue;
                    choices.push_back({q,int(j),0});
                }
            }
            if(choices.size()>=cost)continue;
            int x=0,y=0;for(int d=1;d<sz;++d){
                int j=(p+d)%sz,s=r[j];if(ok(i,s)){
                    int all=((1<<k)-1)^(1<<a);
                    for(int m=(all-1)&all;m;m=(m-1)&all)if(sums[m]==std::pair{-x,-y}){
                        choices.push_back({a,j,m});if(choices.size()>=cost)break;
                    }
                }
                if(choices.size()>=cost)break;char c=letters[s];x+=(c=='x')-(c=='X');y+=(c=='y')-(c=='Y');
            }
            if(choices.empty())return false;
            if(choices.size()<cost){ri=a;at=p;best=std::move(choices);cost=best.size();}
        }
        if(ri<0)throw std::logic_error("no pivot");
        auto& r=region[ri];int n1=r.size(),site=r[at];
        for(auto [q,j,mask]:best){
            int other=region[q][j];auto next_tasks=tasks;auto m=mate;bind(site,other,m);
            if(q==ri){
                int distance=(j+n1-at)%n1;Region a{cut(r,at+1,distance-1)},b{cut(r,j+1,n1-distance-1)};
                for(int v=0;v<k;++v)if(v!=ri)(mask&(1<<v)?a:b).push_back(region[v]);
                next_tasks.push_back(std::move(a));next_tasks.push_back(std::move(b));
            }else{
                ++joins;Region a;for(int v=0;v<k;++v)if(v!=ri && v!=q)a.push_back(region[v]);
                auto s=cut(r,at+1,n1-1),t=cut(region[q],j+1,region[q].size()-1);s.insert(s.end(),t.begin(),t.end());a.push_back(std::move(s));
                next_tasks.push_back(std::move(a));
            }
            if(dfs(std::move(next_tasks),std::move(m)))return true;
        }
        return false;
    }
};
int main(int argc,char** argv){
    string line;while(std::getline(std::cin,line)){Surgery s;s.init(line);if(argc>1)s.limit=std::stoull(argv[1]);
        s.transverse=argc>2 && string(argv[2])=="transverse";
        try{bool yes=s.dfs({s.initial},Belt(s.letters.size(),-1));std::cout<<yes<<' '<<s.calls<<' '<<s.joins;
            if(yes)for(int j:s.answer)std::cout<<' '<<j;std::cout<<std::endl;
        }catch(const SurgeryCap&){std::cout<<"-1 "<<s.calls<<' '<<s.joins<<std::endl;}
    }
}
