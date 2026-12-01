// Independent exact capacity verifier with bipartite circulation and integer shortest cycles.
#define AC_ROUND19_THREE_PRODUCTS_LIBRARY
#include "round19_ak3_three_products.cpp"
#include <sstream>
#include <queue>
struct CapAudit{
    int n,T;std::vector<int> mult,step,lo,hi;string lab;std::vector<std::pair<int,int>> pairs;
    void init(Words ws){
        std::map<string,int> counts;int N=0;for(auto& w:ws){++counts[canonical(w)];N+=w.size();}
        T=N/2-ws.size()+2;Words types;for(auto& q:counts)types.push_back(q.first);
        std::sort(types.begin(),types.end(),[](auto& a,auto& b){return a.size()==b.size()?a<b:a.size()<b.size();});
        std::vector<std::tuple<string,int,bool>> id;
        for(auto& w:types){int off=lab.size(),len=w.size();string u=std::min(w,canonical(inverse(w)));
            int k=u==w?0:(u+u).find(inverse(w));for(int p=0;p<len;++p){lab+=w[p];mult.push_back(counts[w]);
                step.push_back(off+(p+1)%len);id.emplace_back(u,u==w?p:(k+len-p-1)%len,u==w);}
        }
        n=lab.size();for(int i=0;i<n;++i)for(int j=i+1;j<n;++j){
            auto [u,p,s]=id[i];auto [v,q,t]=id[j];if(lab[i]!=invert(lab[j]) || (u==v && p==q && s!=t))continue;
            pairs.emplace_back(i,j);lo.push_back(0);hi.push_back(std::min(mult[i],mult[j]));
        }
    }
    bool transport(){
        int s=n,t=n+1;std::vector<std::vector<int>> residual(n+2,std::vector<int>(n+2));auto rem=mult;
        for(size_t i=0;i<pairs.size();++i){auto [a,b]=pairs[i];if(std::isupper(lab[a]))std::swap(a,b);
            rem[a]-=lo[i];rem[b]-=lo[i];residual[a][b]=hi[i]-lo[i];if(hi[i]<lo[i])return false;}
        for(int i=0;i<n;++i){if(rem[i]<0)return false;if(std::islower(lab[i]))residual[s][i]=rem[i];else residual[i][t]=rem[i];}
        auto augment=[&](auto&& f,int u,int flow,std::vector<bool>& used)->int{
            if(u==t)return flow;used[u]=true;
            for(int v=0;v<n+2;++v)if(!used[v] && residual[u][v]>0){
                int sent=f(f,v,std::min(flow,residual[u][v]),used);
                if(sent){residual[u][v]-=sent;residual[v][u]+=sent;return sent;}
            }return 0;
        };
        while(true){std::vector<bool> used(n+2);if(!augment(augment,s,1<<20,used))break;}
        for(int i=0;i<n;++i)if(residual[s][i] || residual[i][t])return false;
        std::vector<std::vector<bool>> reach(n,std::vector<bool>(n));
        for(int i=0;i<n;++i)for(int j=0;j<n;++j)reach[i][j]=i==j || residual[i][j];
        for(int k=0;k<n;++k)for(int i=0;i<n;++i)if(reach[i][k])for(int j=0;j<n;++j)if(reach[k][j])reach[i][j]=true;
        for(size_t i=0;i<pairs.size();++i){auto [a,b]=pairs[i];if(std::isupper(lab[a]))std::swap(a,b);
            if(!reach[a][b]||!reach[b][a])hi[i]=lo[i]=lo[i]+residual[b][a];}
        return true;
    }
    bool bound(std::istream& in){
        int L;in>>L;std::vector<long long> th(n),edges(pairs.size()),pen(pairs.size());for(auto& z:th)in>>z;
        for(auto& z:edges)in>>z;int k;in>>k;while(k--){int j;long long z;in>>j>>z;pen.at(j)=z;}
        if(!in || L<=0)throw std::logic_error("bad weights");
        const long long inf=1LL<<53;std::vector<std::vector<long long>> d(n,std::vector<long long>(n,inf));
        long long excess=std::inner_product(mult.begin(),mult.end(),th.begin(),0LL)-1LL*L*T;
        for(size_t i=0;i<pairs.size();++i){
            auto [a,b]=pairs[i];excess+=pen[i]*(pen[i]>0?hi[i]:lo[i]);
            if(hi[i]){d[a][step[b]]=th[a]+edges[i]+pen[i];d[b][step[a]]=th[b]-edges[i];}
        }
        auto edge=d;
        for(int k=0;k<n;++k)for(int i=0;i<n;++i)if(d[i][k]<inf)for(int j=0;j<n;++j)if(d[k][j]<inf)
            d[i][j]=std::min(d[i][j],d[i][k]+d[k][j]);
        for(int i=0;i<n;++i)if(d[i][i]<L)throw std::logic_error("short cycle");
        if(excess<0)return false;
        for(size_t k=0;k<pairs.size();++k)if(hi[k]){
            auto [a,b]=pairs[k];for(auto [u,v]:{std::pair{a,step[b]},std::pair{b,step[a]}}){
                if(d[v][u]>=inf){hi[k]=0;break;}long long delta=edge[u][v]+d[v][u]-L;
                if(delta>0)hi[k]=std::min<long long>(hi[k],excess/delta);
            }
            if(hi[k]<lo[k])return false;
        }return true;
    }
};
int main(){
    string line;while(std::getline(std::cin,line)){std::istringstream in(line);int b;in>>b;Words w(b);for(auto& s:w)in>>s;
        CapAudit a;a.init(w);int k;in>>k;bool ok=true;for(int j=0;j<k && ok;++j)ok=a.transport() && a.bound(in);
        if(ok)ok=a.transport();std::cout<<ok;if(ok){for(int z:a.lo)std::cout<<' '<<z;for(int z:a.hi)std::cout<<' '<<z;}std::cout<<std::endl;
    }
}
