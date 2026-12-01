// Independently enumerate permitted simple turn circuits and verify the integer branch proof.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
struct Arc{int to,index;long long cost;};
struct Col{std::vector<int> turns,edges;int high;long long excess;};
struct CircuitAudit{
    int n,np,dimen,T;long long L,slack,total;
    std::vector<int> m,succ;
    std::vector<std::vector<Arc>> adj;
    std::vector<Col> columns;
    std::vector<std::vector<long long>> dist;
    std::vector<bool> seen;std::vector<int> path,edges;
    size_t leaves=0;
    void visit(int root,int v,long long sum,int cap){
        seen[v]=true;path.push_back(v);cap=std::min(cap,m[v]);
        for(auto a:adj[v]){
            if(a.to<root)continue;auto z=sum+a.cost;edges.push_back(a.index);
            if(a.to==root && z<=L+slack){
                if(z<L)throw std::logic_error("short link");
                int hi=z==L?cap:std::min<long long>(cap,slack/(z-L));
                columns.push_back({path,edges,hi,z-L});
            }else if(!seen[a.to] && z+dist[a.to][root]<=L+slack)visit(root,a.to,z,cap);
            edges.pop_back();
        }
        path.pop_back();seen[v]=false;
    }
    void node(std::istream& in,std::vector<int>& lo,std::vector<int>& hi,int count){
        int flag;in>>flag;if(!in)throw std::logic_error("short proof");
        if(flag==0){
            int k;in>>k;std::vector<long long> y(dimen);
            for(int j=0;j<k;++j){int i;long long v;in>>i>>v;if(y.at(i))throw std::logic_error("duplicate");y[i]=v;}
            long long gain=count*y.back();for(int i=0;i<n;++i)gain+=m[i]*y[i];
            for(size_t j=0;j<columns.size();++j){
                const auto& c=columns[j];long long z=y.back();
                for(int i:c.turns)z+=y[i];for(int e:c.edges)z+=(e>0?1:-1)*y[n+std::abs(e)-1];
                gain-=z*(z>0?hi[j]:lo[j]);
            }
            if(gain<=0)throw std::logic_error("invalid separating inequality");++leaves;return;
        }
        int j,k;in>>j>>k;if(flag!=1 || k<lo.at(j) || k>=hi.at(j))throw std::logic_error("bad cut");
        int lower=lo[j],upper=hi[j];hi[j]=k;node(in,lo,hi,count);hi[j]=upper;
        lo[j]=k+1;node(in,lo,hi,count);lo[j]=lower;
    }
    void read(std::istream& in,bool only_graph=false,bool no_columns=false){
        int b;in>>b;Words ws(b);std::map<string,int> counts;int N=0;
        for(auto& s:ws){in>>s;++counts[canonical(s)];N+=s.size();}
        Words types;for(auto& [s,k]:counts)types.push_back(s);
        std::sort(types.begin(),types.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        std::vector<std::tuple<string,int,bool>> keys;string letters;
        for(auto& s:types){
            int off=letters.size(),len=s.size();auto other=canonical(inverse(s)),base=std::min(s,other);bool reverse=base!=s;
            int sh=reverse?(base+base).find(inverse(s)):0;
            for(int p=0;p<len;++p){keys.emplace_back(base,reverse?(sh+len-1-p)%len:p,reverse);
                letters+=s[p];succ.push_back(off+(p+1)%len);m.push_back(counts[s]);}
        }
        n=letters.size();std::vector<long long> t(n);std::set<std::pair<int,int>> banned;in>>L;
        if(L<0){int k=-L-1;for(int j=0;j<k;++j){int x,y;in>>x>>y;if(x>y)std::swap(x,y);banned.emplace(x,y);}in>>L;}if(L<=0)throw std::logic_error("scale");
        for(auto& z:t)in>>z;total=std::inner_product(t.begin(),t.end(),m.begin(),0LL);T=N/2-b+2;slack=total-T*L;
        if(slack<0)throw std::logic_error("regular dual suffices");adj.resize(n);np=0;
        const long long inf=1LL<<52;dist.assign(n,std::vector<long long>(n,inf));
        for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
            auto [a,p,f]=keys[i];auto [b,q,h]=keys[j];
            if(banned.count({i,j}) || letters[i]!=invert(letters[j]) || (a==b && p==q && f!=h))continue;
            long long beta;in>>beta;++np;
            adj[i].push_back({succ[j],np,t[i]+beta});adj[j].push_back({succ[i],-np,t[j]-beta});
            dist[i][succ[j]]=t[i]+beta;dist[j][succ[i]]=t[j]-beta;
        }
        for(int k=0;k<n;++k)for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(dist[i][k]<inf && dist[k][j]<inf)
            dist[i][j]=std::min(dist[i][j],dist[i][k]+dist[k][j]);
        for(int i=0;i<n;++i)if(dist[i][i]<L)throw std::logic_error("invalid link bound");
        if(no_columns)return;
        seen.resize(n);for(int i=0;i<n;++i)visit(i,i,0,0x7fffffff);
        dimen=n+np+1;if(only_graph)return;
        std::vector<int> lo(columns.size()),hi;for(auto& c:columns)hi.push_back(c.high);
        for(int v=T;v<=total/L;++v)node(in,lo,hi,v);
        string extra;if(in>>extra)throw std::logic_error("trailing proof");
        std::cout<<columns.size()<<' '<<leaves<<std::endl;
    }
};
#ifndef ROUND22_CIRCUIT_LIBRARY
int main(){string line;while(std::getline(std::cin,line)){std::istringstream in(line);CircuitAudit audit;audit.read(in);}}

#endif
