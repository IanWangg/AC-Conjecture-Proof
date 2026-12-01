// Exhaustive paired-site search on the literal surface of partial edge bands.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
#include <climits>
struct ArcLimit {};
struct Bands {
    Words ws;string letters;int n,b,L,threshold;long long slack;
    std::vector<int> slot,pos,succ,prev,typ,project,tweight;
    std::vector<std::vector<int>> weight;std::vector<std::vector<long long>> dist;
    bool transverse=false;std::vector<std::vector<int>> copies;std::vector<int> mate,answer;uint64_t calls=0,products=0,cap=1000000;
    static constexpr long long INF=1LL<<47;
    void read(std::istream& in){
        in>>b;ws.resize(b);for(auto& s:ws){in>>s;s=canonical(s);}
        Words types=ws;std::sort(types.begin(),types.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        types.erase(std::unique(types.begin(),types.end()),types.end());std::map<string,int> off;
        string alphabet;std::vector<int> step;std::vector<std::tuple<string,int,bool>> orient;
        for(auto& s:types){
            int k=alphabet.size(),l=s.size();off[s]=k;auto r=canonical(inverse(s)),base=std::min(r,s);
            int shift=base==s?0:(base+base).find(inverse(s));
            for(int j=0;j<l;++j){
                step.push_back(k+(j+1)%l);orient.emplace_back(base,base==s?j:(shift+l-1-j)%l,base==s);
            }
            alphabet+=s;
        }
        int d=alphabet.size();std::set<std::pair<int,int>> banned;in>>L;
        if(L<0){int k=-L-1;for(int j=0;j<k;++j){int x,y;in>>x>>y;if(x>y)std::swap(x,y);banned.emplace(x,y);}in>>L;}tweight.resize(d);for(int& v:tweight)in>>v;
        for(int i=0;i<b;++i){
            int k=letters.size(),l=ws[i].size();
            for(int j=0;j<l;++j){slot.push_back(i);pos.push_back(j);succ.push_back(k+(j+1)%l);prev.push_back(k+(j+l-1)%l);project.push_back(off.at(ws[i])+j);}
            letters+=ws[i];typ.push_back(off.at(ws[i]));
        }
        n=letters.size();threshold=n/2-b+2;slack=-1LL*L*threshold;
        for(int k:project)slack+=tweight[k];
        dist.assign(d,std::vector<long long>(d,INF));weight.assign(d,std::vector<int>(d,INT_MAX));
        for(int i=0;i<d;++i)for(int j=i+1;j<d;++j){
            if(banned.count({i,j}) || alphabet[i]!=invert(alphabet[j]))continue;
            auto [a,p,sg]=orient[i];auto [z,q,t]=orient[j];if(a==z && p==q && sg!=t)continue;
            int v;in>>v;weight[i][j]=tweight[i]+v;weight[j][i]=tweight[j]-v;
            dist[i][step[j]]=weight[i][j];dist[j][step[i]]=weight[j][i];
        }
        for(int k=0;k<d;++k)for(int i=0;i<d;++i)if(dist[i][k]<INF)
            for(int j=0;j<d;++j)if(dist[k][j]<INF)dist[i][j]=std::min(dist[i][j],dist[i][k]+dist[k][j]);
        for(int i=0;i<d;++i)if(dist[i][i]<L)throw std::logic_error("vertex bound");
        copies.resize(d);for(int i=0;i<n;++i)copies[project[i]].push_back(i);mate.assign(n,-1);
    }
    struct Region{int component;std::vector<int> open;string rim;};
    // Trace consecutive visits to the same projected turn. Segments through
    // that turn all cost at least L. Closing them in fewer than m vertices
    // spends an extra L for every lost vertex.
    bool sections(const std::vector<int>& m,const std::vector<char>& closed,long long spare){
        for(const auto& group:copies){
            std::vector<int> sites;bool touched=false;
            for(int a:group)if(!closed[a]){sites.push_back(a);touched|=m[a]>=0||m[prev[a]]>=0;}
            int count=sites.size();if(count<2 || !touched || count>10)continue;
            long long costs[10][10]{};int dest[10],ends[10],begins[10];long long front[10]{},back[10]{};
            for(int k=0;k<count;++k){
                int a=sites[k],r=a;dest[k]=-1;
                while(m[r]>=0){
                    front[k]+=weight[project[r]][project[m[r]]];r=succ[m[r]];
                    if(project[r]==project[a]){dest[k]=std::find(sites.begin(),sites.end(),r)-sites.begin();break;}
                }
                ends[k]=r;r=a;
                while(m[prev[r]]>=0){
                    int j=m[prev[r]];back[k]+=weight[project[j]][project[prev[r]]];r=j;
                    if(project[r]==project[a])break;
                }
                begins[k]=r;
            }
            for(int i=0;i<count;++i)for(int j=0;j<count;++j){
                long long v=dest[i]<0?front[i]+back[j]+dist[project[ends[i]]][project[begins[j]]]:
                    (dest[i]==j?front[i]:INF);
                costs[i][j]=std::max<long long>(0,v-L);
            }
            if(spare<L){long long z=0;for(int i=0;i<count;++i)z+=costs[i][i];if(z>spare)return false;continue;}
            // A permutation moving h sites loses at least h/2 vertices.
            std::vector<long long> dp(1<<count,INF);dp[0]=0;
            for(int mask=0;mask<(1<<count)-1;++mask)if(dp[mask]<=2*spare){
                int i=__builtin_popcount(mask);for(int j=0;j<count;++j)if(!(mask&(1<<j))){
                    auto& val=dp[mask|(1<<j)];val=std::min(val,dp[mask]+2*costs[i][j]+(i!=j?L:0));
                }
            }
            if(dp.back()>2*spare)return false;
        }return true;
    }
    bool dfs(std::vector<int> m){
        if(++calls>cap)throw ArcLimit{};
        std::vector<int> parent(b);std::iota(parent.begin(),parent.end(),0);
        auto root=[&](int x){while(x!=parent[x])x=parent[x];return x;};
        int bands=0;for(int i=0;i<n;++i)if(i<m[i]){++bands;parent[root(slot[i])]=root(slot[m[i]]);}
        std::vector<int> comp(b);int cc=0;
        for(int i=0;i<b;++i)if(i==root(i))comp[i]=cc++;
        for(int i=0;i<b;++i)comp[i]=comp[root(i)];
        std::vector<bool> seen(n);std::vector<Region> regs;std::vector<int> face(n,-1);
        for(int i=0;i<n;++i)if(!seen[i]){
            Region f{comp[slot[i]],{},""};int j=i;
            do{seen[j]=true;if(m[j]<0){face[j]=regs.size();f.open.push_back(j);f.rim.push_back(letters[j]);j=succ[j];}else j=succ[m[j]];}while(j!=i);
            regs.push_back(std::move(f));
        }
        if(2*cc-b+bands!=int(regs.size()))return false;
        if(bands*2==n){answer=std::move(m);return true;}
        // Pair adjacent inverse letters in the cut surface. Any solution can be
        // surgered to contain that band. A forbidden aligned contact is excluded
        // beforehand by the separate inverse-pair deletion decisions.
        bool changed=false;
        for(auto& r:regs){
            std::vector<int> st;for(auto j:r.open){
                if(!st.empty() && letters[st.back()]==invert(letters[j])){
                    int i=st.back();st.pop_back();if(weight[project[i]][project[j]]==INT_MAX)return false;
                    m[i]=j;m[j]=i;changed=true;
                }else st.push_back(j);
            }
            size_t lo=0,hi=st.size();while(hi>lo+1 && letters[st[lo]]==invert(letters[st[hi-1]])){
                int i=st[lo++],j=st[--hi];if(weight[project[i]][project[j]]==INT_MAX)return false;
                m[i]=j;m[j]=i;changed=true;
            }
        }
        if(changed)return dfs(std::move(m));
        if(cc==1)return false;
        std::vector<int> nonempty(cc),cx(cc),cy(cc);std::vector<string> single(cc);
        for(auto& r:regs)if(!r.open.empty()){
            ++nonempty[r.component];single[r.component]=canonical(r.rim);
            auto [x,y]=vector(r.rim);cx[r.component]+=x;cy[r.component]+=y;
        }
        for(int c=0;c<cc;++c)if(nonempty[c]>1){
            std::vector<int> peers;for(int j=0;j<cc;++j)if(c!=j && nonempty[j])peers.push_back(j);
            if(nonempty[c]>int(peers.size()))return false;
            int sz=1<<peers.size();std::vector<int> x(sz),y(sz);
            for(int k=1;k<sz;++k){int h=peers[__builtin_ctz(k)];x[k]=x[k&(k-1)]+cx[h];y[k]=y[k&(k-1)]+cy[h];}
            std::vector<std::vector<int>> options;
            for(auto& r:regs)if(r.component==c && !r.open.empty()){
                auto [u,v]=vector(r.rim);string other=canonical(inverse(r.rim));std::vector<int> allowed;
                for(int k=1;k<sz;++k)if(u+x[k]==0 && v+y[k]==0){
                    int h=peers[__builtin_ctz(k)];
                    if((k&(k-1)) || (nonempty[h]==1 && single[h]==other))allowed.push_back(k);
                }
                if(allowed.empty())return false;options.push_back(std::move(allowed));
            }
            std::sort(options.begin(),options.end(),[](auto& a,auto& b){return a.size()<b.size();});
            auto distribute=[&](auto&& self,size_t j,int used)->bool{
                if(j==options.size())return true;for(int k:options[j])if(!(k&used)&&self(self,j+1,used|k))return true;return false;
            };
            if(!distribute(distribute,0,0))return false;
        }
        // Partially traced vertex links are directed paths and closed circuits.
        // Every still-open path needs a return to its own start. The unspent
        // excess bounds that vertex's weight even when several paths merge.
        std::vector<int> start(n),end(n);std::vector<long long> cost(n);std::fill(seen.begin(),seen.end(),false);
        for(int i=0;i<n;++i)if(m[prev[i]]<0){
            int j=i;long long sum=0;
            while(m[j]>=0){seen[j]=true;sum+=weight[project[j]][project[m[j]]];j=succ[m[j]];}
            seen[j]=true;end[i]=j;start[j]=i;cost[i]=sum;
        }
        std::vector<char> closed(n);long long free=slack;
        for(int i=0;i<n;++i)if(!seen[i]){
            int j=i;long long sum=-L;do{seen[j]=true;closed[j]=1;sum+=weight[project[j]][project[m[j]]];j=succ[m[j]];}while(i!=j);
            free-=sum;
        }
        if(free<0 || (transverse && !sections(m,closed,free)))return false;
        const auto admissible=[&](int a,int j){
            int st=start[a],k=succ[j];long long z=cost[st]+weight[project[a]][project[j]];
            if(st!=k)z+=cost[k]+dist[project[end[k]]][project[st]];
            return z<=L+free;
        };
        int pivot=-1;std::vector<int> best;std::vector<bool> touched(b);
        for(int i=0;i<n;++i)if(m[i]>=0)touched[slot[i]]=true;
        for(int i=0;i<n;++i)if(m[i]<0){
            if(cost[start[i]]+dist[project[i]][project[start[i]]]>L+free)return false;
            std::vector<int> opts;std::set<int> fresh;
            for(int j=0;j<n;++j)if(i!=j && m[j]<0 && weight[project[i]][project[j]]!=INT_MAX){
                if(comp[slot[i]]==comp[slot[j]] && face[i]!=face[j])continue;
                if(!admissible(i,j)||!admissible(j,i))continue;
                if(slot[i]!=slot[j] && !touched[slot[j]] && !fresh.insert(project[j]).second)continue;
                opts.push_back(j);
            }
            if(opts.empty())return false;
            if(pivot<0 || opts.size()<best.size()){pivot=i;best=std::move(opts);}
        }
        for(int j:best){if(comp[slot[pivot]]!=comp[slot[j]])++products;m[pivot]=j;m[j]=pivot;
            if(dfs(m))return true;m[j]=m[pivot]=-1;}
        return false;
    }
};
int main(int argc,char** argv){
    string line;while(std::getline(std::cin,line)){
        Bands s;std::istringstream in(line);s.read(in);if(argc>1)s.cap=std::stoull(argv[1]);
        s.transverse=argc>2 && string(argv[2])=="transverse";
        try{bool hit=s.slack>=0 && s.dfs(s.mate);std::cout<<hit<<' '<<s.calls<<' '<<s.products;
            if(hit)for(int j:s.answer)std::cout<<' '<<j;std::cout<<std::endl;
        }catch(const ArcLimit&){std::cout<<"-1 "<<s.calls<<' '<<s.products<<std::endl;}
    }
}
