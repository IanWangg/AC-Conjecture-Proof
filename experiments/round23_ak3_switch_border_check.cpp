// Verify each admissible assignment in independently numbered graphs and partial actions.
#define ROUND23_SWITCH_BORDER
#include "round23_ak3_borders_check.cpp"
struct Batch:Test{
 vector<array<int,2>> src,don;vector<int> receivers,sites;vector<string> labels;string V;bool circle;int sat=-1;
 void readmarks(){cin>>V;int k;cin>>k;src.resize(n);don.resize(n);
    while(k--){int i,v,d;cin>>i>>v>>d;++(i?don:src)[v][d];}
    cin>>k;while(k--){string t;cin>>t;labels.push_back(t);}
    circle=true;for(int v=cut;v<n;++v)if(count(g[v].begin(),g[v].end(),-1)!=2)circle=false;
    for(int v=0;v<n;++v){if(src[v][0]+src[v][1])receivers.push_back(v);
        if(don[v][0]+don[v][1]){sites.push_back(v);if(v>=cut)sat=v;}}
 }
 unsigned allows(int a,int b,Fn const& f,Over const& over,Union space,unsigned flags)override{
    auto glue=[&](int u,int v,int p,int q){space.link(u*n+v,p*n+q);space.link(v*n+u,q*n+p);};
    for(int u=0;u<n;++u)if(f[u]>=0&&u!=a&&f[u]!=b)glue(a,u,b,f[u]);
    for(auto [i,j]:over)glue(a,i,j,b);
    Fn phase=id,back=trans(f);
    if(circle){int v=sat;for(char c:V){if(v==b)break;phase=then(phase,letters[code(c)]);v=g[v][code(c)];}if(v!=b)throw logic_error("phase");}
    unsigned out=0;
    for(size_t k=0;k<labels.size();++k)if(flags>>k&1){auto cap=don;
        auto stage=[&](auto&&self,int j)->bool{
            if(j==int(labels[k].size()))return true;int neg=labels[k][j]=='-';vector<int> ys;
            auto assign=[&](auto&&choose,int i)->bool{
                if(i==int(receivers.size())){
                    if(circle&&find(ys.begin(),ys.end(),sat)!=ys.end())
                        for(int t:ys)if(t<cut && (phase[t]<0||back[phase[t]]<0))return false;
                    return self(self,j+1);
                }
                int u=receivers[i];for(int v:sites){
                    auto needed=src[u];if(cap[v][neg]<needed[0]||cap[v][1-neg]<needed[1]||find(ys.begin(),ys.end(),v)!=ys.end())continue;
                    bool ok=true;for(int h=0;h<i;++h)if(space.root(receivers[h]*n+u)!=space.root(ys[h]*n+v))ok=false;
                    if(!ok)continue;ys.push_back(v);cap[v][neg]-=needed[0];cap[v][1-neg]-=needed[1];
                    ok=choose(choose,i+1);ys.pop_back();cap[v][neg]+=needed[0];cap[v][1-neg]+=needed[1];
                    if(ok)return true;
                }return false;
            };return assign(assign,0);
        };
        if(stage(stage,0))out|=1u<<k;
    }return out;
 }
};
int main(){Batch s;s.read();s.readmarks();int a,b;string p,q;unsigned flags;while(cin>>a>>b>>p>>q>>flags)s.run(a,b,p,q,flags);}
